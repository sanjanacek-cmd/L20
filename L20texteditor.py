from tkinter.filedialog import askopenfilename, asksaveasfilename

#import from tkinter library
from tkinter import *

#creating the output window
window = Tk()

#give the window title
window.title("GROCERY SHOPING APP")

#size of the window
window.geometry("1000x1000")

#backround colour
window.configure(bg = "red")

heading = Label(window,text = "Text editor", fg = "white" , bg = "dark blue", font = ("Bodoni Mt",20),width = 55)
heading.place(x = 10, y = 20)
def openfile():
    #open text files only
    filepath = askopenfilename(filetypes = [("text file","*.txt")] )
    #clear the text editor before opening the file
    textedit.delete(1.0,END)
   #open the the in readable format
    with open(filepath,"r")as inputfile:
      #read the file
        text = inputfile.read()
       #insert the content of the file in the text editor
        textedit.insert(END,text) 
        inputfile.close()

def savefile():
    #save the files
    filepath = asksaveasfilename(filetypes = [("text file","*.txt")] )
    with open(filepath,"w")as outputfile:
      #to insert content in the file
        text = textedit.get(1.0,END)
       #insert the content of the file in the text editor
        outputfile.write(text)








textedit = Text(window)
textedit.place(x = 200, y = 70)

openbtn = Button(window,text = "OPEN", command = openfile)
openbtn.place(x = 140, y = 200)

savebtn = Button(window,text = "SAVE", command = savefile)
savebtn.place(x = 140, y = 290)












































































































































window.mainloop()





















































