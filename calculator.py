from tkinter import *
import math

w = Tk()
w.title("Advanced Calculator")
w.geometry("350x500")
w.resizable(0, 0)
w.configure(bg="lightblue")

entry = Entry(w, width=18, font=("Arial", 24), justify="right", bd=5)
entry.pack(pady=20)

def click(value):
    entry.insert(END, value)

def clear():
    entry.delete(0, END)

def backspace():
    current = entry.get()
    entry.delete(0, END)
    entry.insert(END, current[:-1])

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(END, result)
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

def square():
    try:
        num = float(entry.get())
        entry.delete(0, END)
        entry.insert(END, num * num)
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

def square_root():
    try:
        num = float(entry.get())
        entry.delete(0, END)
        entry.insert(END, math.sqrt(num))
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

def percentage():
    try:
        num = float(entry.get())
        entry.delete(0, END)
        entry.insert(END, num / 100)
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

def keyboard(event):
    key = event.char

    if key in "0123456789+-*/.":
        click(key)
    elif event.keysym == "Return":
        equal()
    elif event.keysym == "BackSpace":
        backspace()
    elif event.keysym == "Escape":
        clear()

buttons = [
    "C", "⌫", "%", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",
    "1", "2", "3", "+",
    "0", ".", "x²", "√",
    "="
]

frame = Frame(w, bg="lightblue")
frame.pack()

row = 0
col = 0

for b in buttons:
    if b == "C":
        cmd = clear
    elif b == "⌫":
        cmd = backspace
    elif b == "=":
        cmd = equal
    elif b == "x²":
        cmd = square
    elif b == "√":
        cmd = square_root
    elif b == "%":
        cmd = percentage
    else:
        cmd = lambda x=b: click(x)

    Button(frame, text=b, width=6, height=2, font=("Arial", 14), command=cmd).grid(row=row, column=col, padx=3, pady=3)

    col += 1
    if col == 4:
        col = 0
        row += 1

w.bind("<Key>", keyboard)

w.mainloop()
