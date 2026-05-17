from tkinter import *
import random

# إعدادات اللعبة
SPEED = 100
SPACE_SIZE = 50
BODY_PARTS = 3
SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
BACKGROUND_COLOR = "#000000"

# متغيرات اللعبة
score = 0
direction = 'down'
snake = None
food = None
game_running = False

# كلاس الثعبان
class Snake:
    def __init__(self):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []
        for i in range(BODY_PARTS):
            self.coordinates.append([0, 0])
        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(square)

# كلاس الطعام
class Food:
    def __init__(self):
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()
        x = random.randint(0, (canvas_width // SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, (canvas_height // SPACE_SIZE) - 1) * SPACE_SIZE
        self.coordinates = [x, y]
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")

# حركة الثعبان
def next_turn():
    global snake, food, score, game_running
    if not game_running:
        return
    x, y = snake.coordinates[0]
    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, (x, y))
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        score += 1
        score_label.config(text=f"Score: {score}")
        canvas.delete("food")
        food = Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collisions():
        game_over()
    else:
        window.after(SPEED, next_turn)

# تغيير الاتجاه
def change_direction(new_direction):
    global direction
    if new_direction == 'left' and direction != 'right':
        direction = new_direction
    elif new_direction == 'right' and direction != 'left':
        direction = new_direction
    elif new_direction == 'up' and direction != 'down':
        direction = new_direction
    elif new_direction == 'down' and direction != 'up':
        direction = new_direction

# التحقق من الاصطدام
def check_collisions():
    x, y = snake.coordinates[0]
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    
    if x < 0 or x >= canvas_width or y < 0 or y >= canvas_height:
        return True
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
    return False

# نهاية اللعبة
def game_over():
    global game_running
    game_running = False
    canvas.delete(ALL)
    canvas.create_text(
        canvas.winfo_width() / 2,
        canvas.winfo_height() / 2,
        font=('consolas', 70),
        text="GAME OVER",
        fill="red",
        tag="gameover",
        anchor="center"
    )

# بدء اللعبة
def start_game():
    global snake, food, score, direction, game_running
    canvas.delete(ALL)
    score = 0
    direction = 'down'
    game_running = True
    score_label.config(text=f"Score: {score}")
    snake = Snake()
    food = Food()
    next_turn()

# إعداد النافذة
window = Tk()
window.title("SNAKE GAME")
window.resizable(True, True)

# فريم أعلى للسكور وزر Start
top_frame = Frame(window)
top_frame.pack(side=TOP, fill=X)

score_label = Label(top_frame, text=f"Score: {score}", font=('consolas', 40))
score_label.pack(side=LEFT, padx=10, pady=10)

start_button = Button(top_frame, text="Start", font=('consolas', 20), command=start_game, bg="#00CCFF")
start_button.pack(side=RIGHT, padx=10, pady=10)

canvas = Canvas(window, bg=BACKGROUND_COLOR, height=600, width=600)
canvas.pack(fill="both", expand=True)

# توسيط النافذة
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))
window.geometry(f"{window_width}x{window_height}+{x}+{y}")

# تحكم الأسهم
window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))

window.mainloop()