from tkinter import *

screen = Tk()
screen.title("Newsletter")
screen.geometry("400x200")
screen.config(background="light blue")


title = Label(screen, text="Subscribe to our Newsletter", font=("Arial", 12, "bold")).place(x=80, y=20)

email = Label(screen, text="Email:").place(x=50, y=80)


enter = Entry(screen, width=25).place(x=100, y=80)


button = Button(screen, text="Subscribe").place(x=150, y=130)

screen.mainloop()