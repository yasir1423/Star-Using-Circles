from turtle import *
color('aqua')
bgcolor('black')
pensize(2)
speed(0)
goto(0,0)
for i in range(60):
    circle(50+i,150)
    fd(i)
    rt(150)
    left(150)
    circle(60-i,150)
done()