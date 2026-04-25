import tkinter as tk

def widget(window):
    label = tk.Label(window,text = "test")
    entry = tk.Entry(window,width = 20)
    button = tk.Button(window,text = "button")
    label.pack()
    entry.pack()
    button.pack()

def main():
    window = tk.Tk()
    window.title("test")
    window.geometry('600x600')
    widget(window)
    window.mainloop()

if __name__=="__main__":
    main()