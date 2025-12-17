import tkinter as tk
import math

# Create window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("380x520")
root.resizable(False, False)

# Entry box
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief=tk.RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10)

# Functions
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def backspace():
    entry.delete(len(entry.get()) - 1, tk.END)

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def scientific(func):
    try:
        value = float(entry.get())
        if func == "sin":
            result = math.sin(math.radians(value))
        elif func == "cos":
            result = math.cos(math.radians(value))
        elif func == "tan":
            result = math.tan(math.radians(value))
        elif func == "log":
            result = math.log10(value)
        elif func == "sqrt":
            result = math.sqrt(value)
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Button layout
buttons = [
    ("sin", 1, 0), ("cos", 1, 1), ("tan", 1, 2), ("log", 1, 3), ("√", 1, 4),
    ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("/", 2, 3), ("←", 2, 4),
    ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("*", 3, 3), ("x²", 3, 4),
    ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("-", 4, 3), ("π", 4, 4),
    ("0", 5, 0), (".", 5, 1), ("+", 5, 2), ("=", 5, 3), ("C", 5, 4)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=calculate)
    elif text == "C":
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=clear)
    elif text == "←":
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=backspace)
    elif text == "x²":
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=lambda: entry.insert(tk.END, "**2"))
    elif text == "π":
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=lambda: entry.insert(tk.END, str(math.pi)))
    elif text == "√":
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=lambda: scientific("sqrt"))
    elif text in ["sin", "cos", "tan", "log"]:
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=lambda t=text: scientific(t))
    else:
        btn = tk.Button(root, text=text, width=6, height=2, font=("Arial", 14),
                        command=lambda t=text: click(t))

    btn.grid(row=row, column=col, padx=5, pady=5)

# Run
root.mainloop()
