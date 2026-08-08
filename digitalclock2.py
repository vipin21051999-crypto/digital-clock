import tkinter as tki
from time import strftime

root = tki.Tk()
root.title("Digital clock")

def time():
    string = strftime('%I:%M:%S %p\n%d')
    label.config(text=string)
    label.after(1000, time)

label = tki.Label(
    root,
    font=('calibri', 50, 'bold'),
    background='yellow',
    foreground='black'
)
label.pack(anchor='center')

time()

root.mainloop()