import random
import tkinter as tk
from tkinter import messagebox

class HexColorGenerator:
    def __init__(self,root):
        self.root=root
        self.root.title('Hex Color Generator')
        self.root.geometry('350x450')
        self.root.configure(bg='#f4f4f9')

        self.color_box=tk.Frame(self.root,width=200,height=200,bg='#ffffff',bd=1,relief='solid')
        self.color_box.pack(pady=30)

        self.lb_frame=tk.Frame(self.root,width=99,height=45,bg="#5e5b5b")
        self.lb_frame.pack_propagate(False)
        self.lb_frame.pack(pady=20)

        self.color_lb=tk.Label(self.lb_frame,text='#f f f f f f',font=('Arial',16,'bold'),bg="#777373",fg='white')
        self.color_lb.pack(expand=True,fill='both')

        self.gen_btn=tk.Button(self.root,text='Generate',font=('Arial',14,'bold'),bg="#8881e4",fg='white',command=self.generate_btn)
        self.gen_btn.pack(side=tk.LEFT,padx=30)

        self.copy_btn=tk.Button(self.root,text='Copy',font=('Arial',14,'bold'),bg="#acacac",fg='white',command=self.copy_code)
        self.copy_btn.pack(side=tk.LEFT,padx=30)

        self.current_hex= '#ffffff'
        

    def generate_btn(self):
        random_no=random.randint(0,0xffffff)
        self.current_hex=f'#{random_no:06x}'

        self.color_box.config(bg=self.current_hex)
        spaced_text=''.join(self.current_hex)
        self.color_lb.config(text=spaced_text)


    def copy_code(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.current_hex)
        messagebox.showinfo('Copied!',f'{self.current_hex} copied to clipboard')





if __name__=='__main__':
    window=tk.Tk()
    app=HexColorGenerator(window)
    window.mainloop()
