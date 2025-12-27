from tkinter import *
from tkinter import messagebox
from pyautogui import password
Fi = open("File.txt","r")
t = Fi.read()
Fp = open("PASS.txt","r")
tp = Fp.read()
Fl = open("List of students.txt","w")
Fn = open("NUM.txt","r")
Fnc = open("NC.txt","r")
tnc = Fnc.read()
tn = Fn.read()
Fi.close()
Fp.close()
Fl.close()
Fn.close()
Fnc.close()
if t == ""or tp == "" or tn == "" or tnc =="":
      w = Tk()
      w.geometry("200x275")
      w.title("Enter your name School")
      la = Label(w,text="Enter your name School",bd=20,font=("ErasBoldITC",10),borderwidth=6,relief="raised")
      la.pack()
      ee1 = Entry(w,bd=20,borderwidth=6,relief="raised")
      ee1.pack()
      lae = Label(w,text="Enter your password",bd=20,font=("ErasBoldITC",10),borderwidth=6,relief="raised")
      lae.pack()
      ee2 = Entry(w,bd=20,borderwidth=6,relief="raised")
      ee2.pack()
      la3 = Label(w,text="Enter number of students",bd=20,font=("ErasBoldITC",10),borderwidth=6,relief="raised")
      la3.pack()
      ee3 = Entry(w,bd=20,borderwidth=6,relief="raised")
      ee3.pack()
      la4 = Label(w,text="Enter number of grade",bd=20,font=("ErasBoldITC",10),borderwidth=6,relief="raised")
      la4.pack()
      ee4 = Spinbox(w,from_=1,to=12,bd=20,borderwidth=6,relief="raised")
      ee4["state"] = "readonly"
      ee4.pack()
      def djd():
            if ee1.get() != ""or" "or"  ":
                  tif = ee1.get()
                  tip = ee2.get()
                  tin = ee3.get()
                  tinc = ee4.get()
                  nFi = open("File.txt","w")
                  nFp = open("PASS.txt","w")
                  nFn = open("NUM.txt","w")
                  nFnc = open("NC.txt","w")
                  nFi.write(tif)
                  nFp.write(tip)
                  nFn.write(tin)
                  nFnc.write(tinc)
                  nFi.close()
                  nFp.close()
                  nFn.close()
                  nFnc.close()
                  messagebox.showinfo("Close","Please close the window and open the program")
      bb = Button(w,text="Start!",bd=20,borderwidth=6,relief="raised",font=("ErasBoldITC",10),command=djd)
      bb.pack()
      w.mainloop()
else:
      psw = password("Enter your password","Enter your password")
      nsil = 0
      if psw == tp:
            lt = []
            wn = Tk()
            wn.geometry("1260x750")

            wn.title(f"School: {t}")
            l1 = Label(wn,text="Enter name of student(first name)",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
            l1.grid()
            la = Label(wn,text=f"Number of Students :{nsil}",bd=30,font=("ErasBoldITC",40),borderwidth=10,relief="raised")
            la.place(x=400,y=0)
            lcs = Label
            e1 = Entry(wn,bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
            e1.grid()
            l2 = Label(wn,text="Enter name of student(last name)",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
            l2.grid()
            e2 = Entry(wn,bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
            e2.grid()
            l3 = Label(wn,text="Enter Age of student",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
            l3.grid()
            e3 = Entry(wn,bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
            e3.grid()
            def Add():
                  global nsil
                  g1 = e1.get()
                  g2 = e2.get()
                  g3 = e3.get()
                  if int(g3) == (int(tnc)+6):
                        lt.insert(0,g1+" "+g2+" "+g3)
                        e1.delete(0,END)
                        e2.delete(0,END)
                        e3.delete(0,END)
                        nsil += 1
                        la.config(text=f"Number of Students :{nsil}")
                  else:
                        messagebox.showwarning("Error",f"{g1} He cannot enter the classroom")
            def RMV():
                  global nsil
                  g1 = e1.get()
                  g2 = e2.get()
                  g3 = e3.get()
                  wh = Tk()
                  wh.geometry("400x190")
                  wh.title("Are you sure")
                  nameR = g1+" "+g2+" "+g3
                  lC1 = Label(wh,text=f"Are you sure remove {nameR} ?",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
                  lC1.pack()
                  def Cd1(NC):
                        global nsil
                        if NC == "t":
                              lt.remove(g1+" "+g2+" "+g3)
                              wh.withdraw()
                              nsil -= 1
                              la.config(text=f"Number of Students :{nsil}")
                              e1.delete(0,END)
                              e2.delete(0,END)
                              e3.delete(0,END)
                        else:
                              wh.withdraw()
                  bC1 = Button(wh,text="Yes",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=lambda:Cd1("t"))
                  bC2 = Button(wh,text="No",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=lambda:Cd1("f"))
                  bC1.pack()
                  bC2.pack()
                  wh.mainloop()
            def C():
                  wh = Tk()
                  wh.geometry("400x190")            
                  wh.title("Are you sure")
                  lC1 = Label(wh,text="Are you sure clear all?",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
                  lC1.pack()
                  def Cd1(NC):
                        if NC == "t":
                              global nsil
                              lt.clear()
                              nsil = 0
                              la.config(text=f"Number of Students :{nsil}")
                              wh.withdraw()
                        else:
                              wh.withdraw()
                  bC1 = Button(wh,text="Yes",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=lambda:Cd1("t"))
                  bC2 = Button(wh,text="No",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=lambda:Cd1("f"))
                  bC1.pack()
                  bC2.pack()
                  wh.mainloop()
            def s():
                  ws = Tk()
                  ws.title("Search")
                  ws.geometry("510x250")
                  es1 = Entry(ws,border=5,width=38,bd=60,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
                  es1.grid()
                  def sD1():
                        ls1 = Label(ws,text="",bd=60)
                        ls1.grid()
                        gs1 = es1.get()
                        nop = open("NUM.txt","r")
                        rnop = nop.read()
                        rnop = int(rnop)
                        if gs1 != "":
                              for n in range (0,rnop):
                                    n -=1
                                    if lt[n] == gs1:
                                          lsr = lt[n]
                                          ys = f"Student ({lsr}) in list!"
                                          ls1.config(text=ys,font=("ErasBoldITC",20),borderwidth=10,relief="raised") 
                                    else:
                                          n += 1                                                    
                  bs1 = Button(ws,text="Search",bd=60,font=("ErasBoldITC",10),borderwidth=10,relief="raised",command=sD1)
                  bs1.grid(row=0,column=1)
                  ws.mainloop()
            def se():
                  lo = open("List of students.txt","w")
                  lo.write("")
                  lo.write(str(lt))
            def LST():
                  WL = Tk()
                  WL.title("List of student")
                  LFn = open("NUM.txt","r")
                  nnLr = LFn.read()
                  nil = int(nnLr)
                  lL1 = Label(WL,text="",font=("ErasBoldITC",15))
                  lL1.pack()
                  for i in range (0,nil):
                        lL1.config(text=f"{lt}",bd=20,borderwidth=10,relief="raised")
                  WL.mainloop()
            def CLE():
                  global wn
                  wh = Tk()
                  wh.geometry("400x190")                  
                  wh.title("Are you sure")
                  lC1 = Label(wh,text="Are you sure close the program ?",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised")
                  lC1.pack()
                  def Cd1(NC):
                        if NC == "t":
                              wn.withdraw()
                              wh.withdraw()
                        else:
                              wh.withdraw()
                  bC1 = Button(wh,text="Yes",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=lambda:Cd1("t"))
                  bC2 = Button(wh,text="No",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=lambda:Cd1("f"))
                  bC1.pack()
                  bC2.pack()
                  wh.mainloop()
            b1 = Button(wn,text="Add student",bd=300,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=Add)
            b2 = Button(wn,text="Remove student",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=RMV)
            b3 = Button(wn,text="Clear all student",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=C)
            b4 = Button(wn,text="Search",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=s)
            b5 = Button(wn,text="Save",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=se)
            b6 = Button(wn,text="Show List of student",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=LST)
            b7 = Button(wn,text="Close the program",bd=30,font=("ErasBoldITC",15),borderwidth=10,relief="raised",command=CLE)
            b1.grid()
            b2.grid()
            b3.grid()
            b4.place(x=1165,y=0)            
            b5.grid(row=10,column=0)
            b6.place(x=1045,y=60)
            b7.place(x=540,y=660)
            wn.mainloop()
      else:
            messagebox.showerror("Error","The password invalid")
