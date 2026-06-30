from django.shortcuts import render , redirect
from django.contrib.auth import authenticate , login , logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# DashboardView ( Protected )
@login_required(login_url='Login')
def DashboardView(request):
    return render(request , 'dashboard.html' , {'user':request.user})

# Register
def Register(request):
    if request.method =='POST':
        username = request.POST['username']    
        password = request.POST['password']    
        user = User.objects.create_user(username=username,password=password)
        messages.success(request,"Created SuccessFully")
        return redirect('Login')
    return render(request , 'register.html')

# Login
def Login(request):
    if request.method=='POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username ,password=password)
        if user:
            login(request,user)
            messages.success(request,"Logined SuccessFully")
            return redirect('DashboardView')
        else:
            messages.success(request,"Invalid Credentials")
            return redirect('Login')
    return render(request , 'login.html')

# Logout    
def Logout(request):
    logout(request)
    return redirect("Login")