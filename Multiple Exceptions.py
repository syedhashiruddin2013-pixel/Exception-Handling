try:
    num1,num2=eval(inut("enter two numbers seprated by a comma : "))
    result=num1/num2
    print("result is",result)

except ZeroDivisionError:
    print("division by zero error")

except SyntaxError:
    print("comma missing, enter two numbers separated by a comma")

except:
    print("wrong input")

else:
    print("no exception")

finally:
    print("this is the of the code")