import os
import customtkinter as ctk

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme("blue")

class CalculatorApp(ctk.CTk):
    def __init__(calc):
        super().__init__()
        calc.title("CalcApp")
        calc.geometry("350x550")
        calc.resizable(False,False)

        calc.result_display_label = ctk.CTkEntry(calc,placeholder_text = "Luck Calc",font = ctk.CTkFont("Algerian",size = 32,weight = "bold"),text_color = "#4CE007",fg_color = "#000000",justify = "right",height = 200,width = 500,border_width = 0)
        calc.result_display_label.pack(pady = 1)

        calc.C_button = ctk.CTkButton(calc,text = "C",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda: calc.choice("C"))
        calc.C_button.place(relx = 0.20,rely= 0.4,anchor = 'ne')

        calc.seven_button = ctk.CTkButton(calc,text = 7 , font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda : calc.choice(7))
        calc.seven_button.place(relx = 0.20,rely = 0.5,anchor = 'ne')

        calc.four_button = ctk.CTkButton(calc,text = 4,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda: calc.choice(4))
        calc.four_button.place(relx = 0.20,rely = 0.6,anchor = 'ne')

        calc.one_button = ctk.CTkButton(calc,text = 1,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice(1))
        calc.one_button.place(relx = 0.20,rely = 0.7,anchor = 'ne')

        calc.zero_button = ctk.CTkButton(calc,text = 0,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 130,corner_radius = 25,command = lambda:calc.choice(0))
        calc.zero_button.place(relx = 0.39,rely = 0.8,anchor = 'ne')

        calc.cut_button = ctk.CTkButton(calc,text = "<",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda: calc.choice("<"))
        calc.cut_button.place(relx = 0.40,rely = 0.4,anchor = 'ne')

        calc.eight_button = ctk.CTkButton(calc,text = 8,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice(8))
        calc.eight_button.place(relx = 0.40,rely = 0.5,anchor = 'ne')

        calc.five_button = ctk.CTkButton(calc,text = 5,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",width = 50, height = 50,corner_radius = 25,command = lambda:calc.choice(5))
        calc.five_button.place(relx = 0.40,rely = 0.6,anchor = 'ne')

        calc.two_button = ctk.CTkButton(calc,text = 2,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice(2))
        calc.two_button.place(relx = 0.40,rely = 0.7,anchor = 'ne')

        calc.percentage_button = ctk.CTkButton(calc,text = "%",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice("%"))
        calc.percentage_button.place(relx = 0.52,rely = 0.4,anchor = 'n')

        calc.nine_button = ctk.CTkButton(calc,text = 9,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice(9))
        calc.nine_button.place(relx = 0.52,rely = 0.5,anchor = 'n')

        calc.six_button = ctk.CTkButton(calc,text = 6,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice(6))
        calc.six_button.place(relx = 0.52,rely = 0.6,anchor = 'n')

        calc.three_button = ctk.CTkButton(calc,text = 3,font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice(3))
        calc.three_button.place(relx = 0.52,rely = 0.7,anchor = 'n')

        calc.point_button = ctk.CTkButton(calc,text = ".",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 50,corner_radius = 25,command = lambda:calc.choice("."))
        calc.point_button.place(relx = 0.52,rely = 0.8,anchor = 'n' )

        calc.divide_button = ctk.CTkButton(calc,text = "/",font = ctk.CTkFont("Algerian",size =18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 85,corner_radius = 25,command = lambda:calc.choice("/"))
        calc.divide_button.place(relx = 0.66,rely = 0.4,anchor = 'nw')

        calc.multiply_button = ctk.CTkButton(calc,text = "X",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 85,corner_radius = 25,command = lambda:calc.choice("X"))
        calc.multiply_button.place(relx = 0.66,rely = 0.5,anchor = 'nw')

        calc.plus_button = ctk.CTkButton(calc,text = "+",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 85,corner_radius = 25,command = lambda:calc.choice("+"))
        calc.plus_button.place(relx = 0.66,rely = 0.6,anchor = 'nw')

        calc.minus_button = ctk.CTkButton(calc,text = "-",font = ctk.CTkFont("Algerian",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 85,corner_radius = 25,command = lambda:calc.choice("-"))
        calc.minus_button.place(relx = 0.66,rely = 0.7,anchor = 'nw')

        calc.equal_button = ctk.CTkButton(calc,text = "=",font = ctk.CTkFont("Algerain",size = 18),text_color = "#888888",fg_color = "#3E3D3D",hover_color = "#F01096",height = 50,width = 85,corner_radius = 25,command = lambda:calc.choice("="))
        calc.equal_button.place(relx = 0.66,rely = 0.8,anchor = 'nw')

    def choice(calc,value):
        current_text = calc.result_display_label.get()
        if(value == "C"):
            calc.result_display_label.delete(0,"end")
        elif(value == "<"):
            calc.result_display_label.delete(len(current_text)-1,"end")
        elif(value == "="):
            try:
                expression = current_text.replace("X","*")
                result = eval(expression)
                calc.result_display_label.delete(0,'end')
                calc.result_display_label.insert(0,str(result))
            except Exception:
                calc.result_display_label.delete(0,"end")
                calc.result_display_label.insert(0,"Error")
        else:
            calc.result_display_label.insert('end',value)

if __name__ == '__main__':
    app = CalculatorApp()
    app.mainloop()