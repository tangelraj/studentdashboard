from django.contrib import admin
from .models import Attendance, Grade


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'present')
    list_filter = ('present', 'date')
    search_fields = ('student__username',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'score')
    search_fields = ('student__username', 'course')
