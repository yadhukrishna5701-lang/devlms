from django.urls import path
from modules.views import ModuleCreateView,ModuleRetrieveUpdateDeleteView

urlpatterns = {
    path('create/<int:pk>/',ModuleCreateView.as_view()),

    path('retrieve/<int:pk>/',ModuleRetrieveUpdateDeleteView.as_view()),
}