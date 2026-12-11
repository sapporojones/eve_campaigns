from django.shortcuts import render

# Create your views here.

import urllib3
import json
import calendar
import time
import datetime
import csv
import pickle

# import snoop

# define objects

http = urllib3.PoolManager()


# @snoop
def index(request):
    with open("current_timers_obj", "rb") as f:
        timer_list = pickle.load(f)
    with open("timestamp.txt", "r") as t:
        timestamp = t.read()
    context = {}
    context["timer_list"] = timer_list
    context["timestamp"] = timestamp
    return render(request, "timers/index.html", context=context)
