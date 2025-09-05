from tkinter import *
from PIL import Image,ImageTk
import time
import mysql.connector
win=Tk()
win.geometry("800x800")
win.minsize(800,800)
win.maxsize(800,800)
win.title("Evmloginpage")
img=Image.open("registration.jpg").resize(size=(800,800))
img1=ImageTk.PhotoImage(img)
lb1=Label(win,image=img1)
lb1.place(x=0,y=0)
bjp=0
con=0
bsp=0
sp=0
global e_num1
global e_num2
def login():
    win=Toplevel()
    win.minsize(800,800)
    win.maxsize(800,800)
    login_fr=Frame(win,highlightthickness=5,highlightbackground="black")
    login_fr.place(relx=0,rely=0,width=800,height=800)
    img=Image.open("login2.jpg").resize(size=(800,800))
    img2=ImageTk.PhotoImage(img)
    lb2=Label(login_fr,image=img2)
    lb2.photo=img2
    lb2.place(x=0,y=0)
    lb3_title=Label(login_fr,text="Voter Login",font=(" ",40,"bold","underline"))
    lb3_title.pack()
    lb4_num1=Label(login_fr,text="Voter voter ID",font=(" ",20,"bold"),bg="white",fg="blue")
    lb4_num1.place(x=100,y=150)
    e_num1=Entry(login_fr,font=(" ",20,"bold"),bd=5)
    e_num1.place(x=420,y=150)
    lb5_num1=Label(login_fr,text="Enter Voter Name",font=(" ",20,"bold"),bg="white",fg="blue")
    lb5_num1.place(x=100,y=250)
    e_num2=Entry(login_fr,font=(" ",20,"bold"),bd=5)
    e_num2.place(x=420,y=250)
    def evmgui():
        win=Toplevel()
        win.minsize(800,800)
        win.maxsize(800,800)
        color="green"
        canvas_width=60
        canvas_height=60
        win.geometry("800x800")
        win.title("evmguiapplication")
        win.configure(bg="orange")
        login_fr=Frame(win,highlightthickness=5,highlightbackground="black",bg="orange")
        login_fr.place(relx=0,rely=0,width=800,height=800)
        '''img=Image.open("spell3.jpg").resize(size=(800,800))
        img7=ImageTk.PhotoImage(img)
        lb1=Label(login_fr,image=img7)
        lb1.photo=img7
        lb1.place(x=0,y=0)
        img=Image.open("evm5.jpeg").resize(size=(300,200))
        img5=ImageTk.PhotoImage(img)
        lb10=Label(login_fr,image=img5)
        lb10.photo=img5
        lb10.place(x=500,y=450)'''
        lb1_title=Label(login_fr,text="EVM Project",font=(" ",40,"bold","underline"))
        lb1_title.pack()
        lb1_num1=Label(login_fr,text="Please select the party",font=(" ",20,"bold"),bg="white",fg="blue")
        lb1_num1.place(x=100,y=150)
        lb2_num1=Label(login_fr,text="1:bjp",font=(" ",20,"bold"),bg="orange",fg="blue")
        lb2_num1.place(x=100,y=250)
        img=Image.open("evm1.jpeg").resize(size=(50,50))
        img1=ImageTk.PhotoImage(img)
        lb3=Label(login_fr,image=img1)
        lb3.photo=img1
        lb3.place(x=200,y=250)
        def click():
            global bjp
            if (bjp==0)and (con==0)and (bsp==0)and (sp==0):
                bjp=bjp+1
                def w1(event):
                    time.sleep(0.5)
                w=Canvas(login_fr,width=canvas_width,height=canvas_height,bg="orange",highlightthickness=0)
                w.bind("<Enter>",w1)
                w.place(x=400,y=250)
                r=w.create_oval(50,50,10,10,fill=color)
                w.after(2000,w.delete,r)
                try:
                    print("yash")
                    db=mysql.connector.connect(  host="localhost",user="root",
                    password="yash",database="voted")
                    cursor=db.cursor()
                    voter_id=e_num1.get()
                    voter_name=e_num2.get()
                    votedparty="bjp"
                    print(voter_id,voter_name,votedparty)
                    s="insert into voted values(%s,%s,%s)"
                    t=(voter_id,voter_name,votedparty)
                    cursor.execute(s,t)
                    db.commit()
                    lb1_num10=Label(login_fr,text="successfully voted",
                    font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num10.place(x=280,y=550)
                except:
                    lb1_num11=Label(login_fr,text="Something went wrong try again",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num11.place(x=280,y=550)
                    print("Something went wrong!")
            else:
                lb1_numb1=Label(login_fr,text="YOU ALREADY VOTED",font=(" ",25,"bold"),bg="white",fg="blue")
                lb1_numb1.place(x=400,y=350)
        def bg1(event):
            btn.configure(bg="pink")
        def bg2(event):
            btn.configure(bg="white")
        btn=Button(login_fr,text="vote",font=("",15,"bold"),bd=3,command=click)
        btn.bind("<Enter>",bg1)
        btn.place(x=300,y=250)
        btn.bind("<Leave>",bg2)
        lb4_num1=Label(login_fr,text="2:con",font=(" ",20,"bold"),bg="orange",fg="blue")
        lb4_num1.place(x=100,y=350)
        img=Image.open("evm2.png").resize(size=(50,50))
        img2=ImageTk.PhotoImage(img)
        lb5=Label(login_fr,image=img2)
        lb5.photo=img2
        lb5.place(x=200,y=350)
        def click1():
            global con
            if (bjp==0)and (con==0)and (bsp==0)and (sp==0):
                con=con+1
                w=Canvas(login_fr,width=canvas_width,height=canvas_height,bg="orange",highlightthickness=0)
                time.sleep(0.5)
                w.place(x=400,y=350)
                r=w.create_oval(50,50,10,10,fill=color)
                w.after(2000,w.delete,r)
                try:
                    print("yash")
                    db=mysql.connector.connect(
                    host="localhost",user="root", password="yash",database="voted")
                    cursor=db.cursor()
                    voter_id=e_num1.get()
                    voter_name=e_num2.get()
                    votedparty="con"
                    print(voter_id,voter_name,votedparty)
                    s="insert into voted values(%s,%s,%s)"
                    t=(voter_id,voter_name,votedparty)
                    cursor.execute(s,t)
                    db.commit()
                    lb1_num10=Label(login_fr,text="successfully voted",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num10.place(x=280,y=550)
                except:
                    lb1_num11=Label(login_fr,text="Something went wrong try again",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num11.place(x=280,y=550)
                    print("Something went wrong!")
            else:
                lb1_numc1=Label(login_fr,text="YOU ALREADY VOTED",font=(" ",25,"bold"),bg="white",fg="blue")
                lb1_numc1.place(x=400,y=350)
        def bg1(event):
            btn1.configure(bg="pink")
        def bg2(event):
            btn1.configure(bg="white")
        btn1=Button(login_fr,text="vote",font=("",15,"bold"),bd=3,command=click1)
        btn1.bind("<Enter>",bg1)
        btn1.place(x=300,y=350)
        btn1.bind("<Leave>",bg2)
        lb6_num1=Label(login_fr,text="3:bsp",font=(" ",20,"bold"),bg="orange",fg="blue")
        lb6_num1.place(x=100,y=450)
        img=Image.open("evm3.png").resize(size=(50,50))
        img3=ImageTk.PhotoImage(img)
        lb7=Label(login_fr,image=img3)
        lb7.photo=img3
        lb7.place(x=200,y=450)
        def click2():
            global bsp
            if (bjp==0)and (con==0)and (bsp==0)and (sp==0):
                bsp=bsp+1
                w=Canvas(login_fr,width=canvas_width,height=canvas_height,bg="orange",highlightthickness=0)
                w.place(x=400,y=450)
                r=w.create_oval(50,50,10,10,fill=color)
                w.after(2000,w.delete,r)
                try:
                    print("yash")
                    db=mysql.connector.connect( host="localhost",user="root",
                    password="yash",database="voted")
                    cursor=db.cursor()
                    voter_id=e_num1.get()
                    voter_name=e_num2.get()
                    votedparty="bsp"
                    print(voter_id,voter_name)
                    s="insert into voted values(%s,%s,%s)"
                    t=(voter_id,voter_name,votedparty)
                    cursor.execute(s,t)
                    db.commit()
                    lb1_num10=Label(login_fr,text="successfully voted",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num10.place(x=280,y=550)
                except:
                    lb1_num11=Label(login_fr,text="Something went wrong try again",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num11.place(x=280,y=550)
                    print("Something went wrong!")
            else:
                lb1_numd1=Label(login_fr,text="YOU ALREADY VOTED",font=(" ",25,"bold"),bg="white",fg="blue")
                lb1_numd1.place(x=400,y=350)
        def bg1(event):
            btn2.configure(bg="pink")
        def bg2(event):
            btn2.configure(bg="white")
        btn2=Button(login_fr,text="vote",font=("",15,"bold"),bd=3,command=click2)
        btn2.bind("<Enter>",bg1)
        btn2.place(x=300,y=450)
        btn2.bind("<Leave>",bg2)
        lb8_num1=Label(login_fr,text="4:sp",font=(" ",20,"bold"),bg="orange",fg="blue")
        lb8_num1.place(x=100,y=550)
        img=Image.open("evm4.png").resize(size=(50,50))
        img4=ImageTk.PhotoImage(img)
        lb9=Label(login_fr,image=img4)
        lb9.photo=img4
        lb9.place(x=200,y=550)
        def click3():
            global sp
            if (bjp==0)and (con==0)and (bsp==0)and (sp==0):
                sp=sp+1
                w=Canvas(login_fr,width=canvas_width,height=canvas_height,bg="orange",highlightthickness=0)
                time.sleep(0.5)
                w.place(x=400,y=550)
                r=w.create_oval(50,50,10,10,fill=color)
                w.after(2000,w.delete,r)
                try:
                    print("yash")
                    db=mysql.connector.connect(
                    host="localhost",user="root", password="yash",database="voted")
                    cursor=db.cursor()
                    voter_id=e_num1.get()
                    voter_name=e_num2.get()
                    votedparty="sp"
                    print(voter_id,voter_name,votedparty)
                    s="insert into voted values(%s,%s,%s)"
                    t=(voter_id,voter_name,votedparty)
                    cursor.execute(s,t)
                    db.commit()
                    lb1_num10=Label(login_fr,text="successfully voted",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num10.place(x=280,y=550)
                except:
                    lb1_num11=Label(login_fr,text="Something went wrong try again",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num11.place(x=280,y=550)
                    print("Something went wrong!")
            else:
                lb1_nume1=Label(login_fr,text="YOU ALREADY VOTED",font=(" ",25,"bold"),bg="white",fg="blue")
                lb1_nume1.place(x=400,y=350)
        def bg1(event):
            btn4.configure(bg="pink")
        def bg2(event):
            btn4.configure(bg="white")
        btn4=Button(login_fr,text="vote",font=("",15,"bold"),bd=3,command=click3)
        btn4.bind("<Enter>",bg1)
        btn4.place(x=300,y=550)
        btn4.bind("<Leave>",bg2)
        def click4():
            lb1_nume1=Label(login_fr,text="YOUR VOTE REGISTERED",font=(" ",20,"bold"),bg="white",fg="blue")
            lb1_nume1.place(x=400,y=350)
            for i in range(0,1):
                time.sleep(1)
                if i==0:
                    login()
                    break;
        btn6=Button(login_fr,text="SUMBIT",font=("",18,"bold"),bd=3,command=click4)
        btn6.bind("<Enter>",bg1)
        btn6.place(x=200,y=650)
        btn6.bind("<Leave>",bg2)
    def submit():
            try:
                db=mysql.connector.connect(host="localhost",user="root", password="yash",database="voter")
                cursor=db.cursor()
                voter_id=int(e_num1.get())
                query="select voter_id from voter  where voter_id=%s"
                cursor.execute(query,(voter_id,))
                rows=cursor.fetchall()
                for row in rows:
                    t=row[0]
                    if voter_id==t:
                        evmgui()
                        break;
                else:
                    lb1_num11=Label(login_fr,text="First register yourself",font=(" ",15,"bold"),bg="white",fg="blue")
                    lb1_num11.place(x=280,y=550)
                    print("first register yourself")
                    db.close()
            except:
                print("Something went wrong!")
    btn1=Button(login_fr,text="Submit",command=submit,font=("",15,"bold"),bd=3)
    btn1.place(x=350,y=450)
btn=Button(win,text="Login",font=("",15,"bold"),command=login,bd=3,bg="yellow")
btn.place(x=100,y=600)
def registration():
    win.title("Voters Registration")
    login_fr1=Frame(win,highlightthickness=5,highlightbackground="black")
    login_fr1.place(relx=0,rely=0,width=800,height=800)
    img=Image.open("login2.jpg").resize(size=(800,800))
    img3=ImageTk.PhotoImage(img)
    lb1=Label(login_fr1,image=img3)
    lb1.photo=img3
    lb1.place(x=0,y=0)
    lb1_title=Label(login_fr1,text="Voter Registration",font=(" ",40,"bold","underline"))
    lb1_title.pack()
    lb1_num1=Label(login_fr1,text="Enter Voter ID",font=(" ",20,"bold"),bg="white",fg="blue")
    lb1_num1.place(x=100,y=100)
    e_num1=Entry(login_fr1,font=(" ",20,"bold"),bd=5)
    e_num1.place(x=420,y=100)
    lb1_num1=Label(login_fr1,text="Enter Voter Name",font=(" ",20,"bold"),bg="white",fg="blue")
    lb1_num1.place(x=100,y=200)
    e_num2=Entry(login_fr1,font=(" ",20,"bold"),bd=5)
    e_num2.place(x=420,y=200)
    lb1_num1=Label(login_fr1,text="Gender",font=(" ",20,"bold"),bg="white",fg="blue")
    lb1_num1.place(x=100,y=300)
    e_num3=Entry(login_fr1,font=(" ",20,"bold"),bd=5)
    e_num3.place(x=420,y=300)
    lb1_num1=Label(login_fr1,text="Address",font=(" ",20,"bold"),bg="white",fg="blue")
    lb1_num1.place(x=100,y=400)
    e_num4=Entry(login_fr1,font=(" ",20,"bold"),bd=5)
    e_num4.place(x=420,y=400)
    lb1_num1=Label(login_fr1,text="Mobileno",font=(" ",20,"bold"),bg="white",fg="blue")
    lb1_num1.place(x=100,y=500)
    e_num5=Entry(login_fr1,font=(" ",20,"bold"),bd=5)
    e_num5.place(x=420,y=500)
    lb1_num1=Label(login_fr1,text="age",font=(" ",20,"bold"),bg="white",fg="blue")
    lb1_num1.place(x=100,y=600)
    e_num6=Entry(login_fr1,font=(" ",20,"bold"),bd=5)
    e_num6.place(x=420,y=600)
    def submit():
        try:
            db=mysql.connector.connect(
                host="localhost",user="root", password="yash",database="voter")
            cursor=db.cursor()
            voter_id=e_num1.get()
            voter_name=e_num2.get()
            gender=e_num3.get()
            address=e_num4.get()
            mobileno=e_num5.get()
            age=e_num6.get()
            s="insert into voter values(%s,%s,%s,%s,%s,%s)"
            t=(voter_id,voter_name,gender,address,mobileno,age)
            cursor.execute(s,t)
            db.commit()
            print("value inserted successfully")
            lb1_num10=Label(login_fr1,text="value inserted successfully",font=(" ",15,"bold"),bg="white",fg="blue")
            lb1_num10.place(x=280,y=550)
        except:
                lb1_num11=Label(login_fr1,text="Something went wrong try again",font=(" ",15,"bold"),bg="white",fg="blue")
                lb1_num11.place(x=280,y=550)
                print("Something went wrong!")
    btn=Button(login_fr1,text="Submit",command=submit,font=("",15,"bold"),bd=3)
    btn.place(x=250,y=650)
    def go():
        login()
    btn=Button(login_fr1,text="GO TO VOTE",command=go,font=("",15,"bold"),bd=3)
    btn.place(x=450,y=650)
btn=Button(win,text="Registration",font=("",15,"bold"),bd=3,command=registration,bg="yellow")
btn.place(x=350,y=600)
def result():
    win.title("RESULT")
    login_fr1=Frame(win,highlightthickness=5,highlightbackground="black")
    login_fr1.place(relx=0,rely=0,width=800,height=800)
    img=Image.open("result1.jpg").resize(size=(800,800))
    img3=ImageTk.PhotoImage(img)
    lb1=Label(login_fr1,image=img3)
    lb1.photo=img3
    lb1.place(x=0,y=0)
    try:
                db=mysql.connector.connect(host="localhost",user="root", password="yash",database="voted")
                cursor=db.cursor()
                cursor.execute("select * from voted")
                i=10
                for info in cursor:
                    for j in range(len(info)):
                        e=Label(win,text=info[j],anchor="w",width=20,font=(" ",15,"bold"),fg='#000000',).grid(row=i,column=j)
                    i=i+1
                    continue
                        #line break at the end of one row
                cursor.execute("select votedparty from voted ")
                for i in cursor:
                    if('bjp>con' and 'bjp>bsp' and 'bjp>sp'):
                        lb1_num10=Label(login_fr1,text="Bjp is the winner",font=(" ",20,"bold"),bg="white",fg="blue")
                        lb1_num10.place(x=280,y=550)
                        break;
                    elif('con>bjp' and 'con>bsp' and 'con>sp'):
                        lb1_num10=Label(login_fr1,text="Con is the winner",font=(" ",20,"bold"),bg="white",fg="blue")
                        lb1_num10.place(x=280,y=550)
                        break;
                    elif('bsp>bjp' and 'bsp>con' and 'bsp>sp'):
                        lb1_num10=Label(login_fr1,text="Bsp is the winner",font=(" ",20,"bold"),bg="white",fg="blue")
                        lb1_num10.place(x=280,y=550)
                        break;
                    elif('sp>bsp' and 'sp>bjp' and 'sp>con'):
                        lb1_num10=Label(login_fr1,text="Sp is the winner",font=(" ",20,"bold"),bg="white",fg="blue")
                        lb1_num10.place(x=280,y=550)
                        break;
                    else:
                        lb1_num10=Label(login_fr1,text="Two or more party get the same amount of vote",font=(" ",20,"bold"),bg="white",fg="blue")
                        lb1_num10.place(x=280,y=550)                   
    except:
         print("Something went wrong!")
btn=Button(win,text="Result",font=("",15,"bold"),bd=3,command=result,bg="yellow")
btn.place(x=650,y=600)
