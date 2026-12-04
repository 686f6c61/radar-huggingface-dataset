# Davveell/employee-attrition-model

## Resumen

`Davveell/employee-attrition-model` es un clasificador binario tabular para predecir la rotación de empleados (attrition) a partir de 30 variables de perfil y trayectoria laboral. Lo desarrolla el usuario Davveell como proyecto de la asignatura Business Data Science (MN1135) del programa de Management, y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un pipeline de scikit-learn serializado con joblib, con una regresión logística como estimador final, un `StandardScaler` y una lista de nombres de columnas.

El problema que aborda es acotado y bien definido: dada una ficha de empleado (edad, ingresos, satisfacción, años en la empresa, horas extra, rol, etc.), estimar la probabilidad de que abandone la organización. Está pensado para que los equipos de recursos humanos prioricen qué empleados conviene incluir en conversaciones de retención. El conjunto de datos es el IBM HR Analytics Employee Attrition & Performance, con 1.470 filas y una tasa de rotación del 16,1 %, lo que lo convierte en un caso de clasificación claramente desbalanceada.

Su relevancia es limitada y muy específica: sirve como referencia didáctica de un flujo completo de clasificación tabular (codificación one-hot, escalado, búsqueda de hiperparámetros con validación cruzada y evaluación con F1 sobre la clase minoritaria), no como componente listo para producción. El rendimiento publicado es modesto (F1 de 0,4595 y recall de 0,3617 en la clase de rotación), y el propio autor documenta varias limitaciones metodológicas serias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn) sobre pipeline tabular con one-hot encoding y `StandardScaler` |
| Parámetros totales | no disponible (no es un modelo neuronal; el número de coeficientes depende de las 44 columnas de entrada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de una fila con 30 variables de perfil) |
| Tipos de cuantización | no aplica (pesos serializados en joblib; no hay cuantización) |
| Idiomas soportados | no disponible (el modelo no procesa texto; las etiquetas de categorías están en inglés, p. ej. `JobRole`, `OverTime`) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_attrition.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |
| Pipeline en Hugging Face | tabular-classification |
| Versión de scikit-learn | 1.6.1 (fijada en `requirements.txt`) |
| Tamaño del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una regresión logística con penalización L2 sobre un espacio de 44 características: las 7 variables categóricas (`BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime`) se expanden con one-hot encoding y `drop_first=True`, y 14 variables numéricas continuas se estandarizan con `StandardScaler`. Los hiperparámetros se seleccionaron mediante búsqueda en rejilla con validación cruzada de 5 particiones; la configuración ganadora fue `C=5`, `class_weight=None` y `penalty='l2'`. No se aplicó ningún tratamiento explícito del desbalance de clases más allá de la elección de la métrica de selección.

Los datos provienen del dataset público IBM HR Analytics Employee Attrition & Performance (1.470 filas, 30 variables de entrada tras descartar `EmployeeNumber`, `EmployeeCount`, `StandardHours` y `Over18`). La partición es 80/20 estratificada, con 294 filas de prueba y 47 empleados que abandonan. El autor reconoce que el escalador se ajustó sobre el conjunto completo antes de la partición, lo que introduce una fuga leve de información del test al entrenamiento. No hay entrenamiento con datos propios, RLHF, DPO ni ninguna innovación arquitectónica: es un flujo clásico de aprendizaje supervisado tabular.

## Capacidades

- Clasificación binaria tabular: devuelve `predict` (clase 0/1) y `predict_proba` (probabilidad de rotación).
- Entrada estructurada: 30 variables de perfil laboral (7 categóricas y 23 numéricas u ordinales).
- Salida probabilística calibrada de forma aproximada, útil para ordenar empleados por riesgo relativo.
- Serialización portable: los artefactos joblib se cargan con scikit-learn 1.6.1 y `huggingface_hub`.
- Aplicación de demostración incluida (`app.py`) construida con Gradio para probar predicciones manualmente.
- Metadatos de soporte (`metadata.joblib`) con columnas, categorías válidas, rangos de entrada, métricas y versión de scikit-learn.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Priorización de retención en recursos humanos: el equipo de personas puede ordenar a los empleados por probabilidad estimada de abandono y centrar las conversaciones de retención en el decil superior, usando el modelo como filtro inicial y no como decisión final.
- Análisis exploratorio de factores de riesgo: combinando los coeficientes de la regresión logística con las variables estandarizadas se puede identificar qué factores (horas extra, años sin promoción, satisfacción) pesan más en la predicción de rotación dentro de este dataset.
- Prototipado rápido de un sistema de alertas: al ser un artefacto joblib de pocos kilobytes, se puede integrar en un endpoint ligero que reciba una ficha de empleado y devuelva una puntuación de riesgo en milisegundos.
- Material docente y de referencia: sirve como ejemplo reproducible de un pipeline completo de clasificación tabular desbalanceada, con codificación, escalado, búsqueda de hiperparámetros y evaluación con F1 sobre la clase minoritaria.
- Pruebas de integración de flujos de datos de RR. HH.: útil para validar el esquema de entrada (44 columnas tras codificación) antes de conectar una fuente de datos real de empleados.
- Demostración interactiva con Gradio: la `app.py` incluida permite a perfiles no técnicos introducir un perfil y ver la probabilidad estimada, útil en talleres o presentaciones internas.
- Comparación de metodologías: como línea base de regresión logística frente a modelos más complejos (gradient boosting, random forest) sobre el mismo dataset de IBM.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 20 % reservado (294 filas, 47 empleados que abandonan):

| Métrica | Valor |
|---|---|
| F1-score (clase rotación) | 0,4595 |
| Recall (clase rotación) | 0,3617 |
| Precision (clase rotación) | 0,6296 |
| Accuracy | 0,8639 |
| ROC-AUC | 0,8092 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: suficiente. El modelo es una regresión logística sobre 44 características; no requiere GPU.
- VRAM estimada: 0 GB (no usa GPU).
- GPU recomendadas: ninguna; cualquier CPU moderna sirve.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y los artefactos joblib son de pocos kilobytes.
- Opciones de despliegue: script Python con scikit-learn 1.6.1 y joblib, servicio HTTP ligero (FastAPI, Flask), o la app Gradio incluida en el repositorio.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del estimador, la inferencia por fila es del orden de microsegundos a milisegundos en CPU, y el cuello de botella real será la preparación de características (one-hot encoding y escalado).
- Dependencias críticas: scikit-learn fijado a 1.6.1; cargar los artefactos con otra versión puede romper la deserialización.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Davveell/employee-attrition-model | Regresión logística tabular | 30 variables de perfil laboral | F1 0,4595 / ROC-AUC 0,8092 | MIT | Hugging Face |
| Alternativas de gradient boosting (XGBoost, LightGBM) sobre el mismo dataset de IBM | Ensembles de árboles tabulares | Mismas 30 variables | No disponible en esta información | Según implementación | Bibliotecas de código abierto |
| Alternativas de random forest sobre el mismo dataset de IBM | Ensemble de árboles | Mismas 30 variables | No disponible en esta información | Según implementación | Bibliotecas de código abierto |

No se dispone de resultados publicados de estos modelos comparables en la información proporcionada, por lo que la comparación numérica no está disponible.

## Limitaciones y advertencias

- Recall bajo: solo detecta el 36,17 % de los empleados que realmente abandonan; el resto pasa desapercibido. Debe usarse como herramienta de priorización, no como único filtro.
- Conjunto de prueba muy pequeño: 294 filas con solo 47 casos positivos, de modo que un único empleado desplaza el recall en torno a 2 puntos porcentuales. Las métricas son estimaciones gruesas.
- Dataset sintético de una única empresa ficticia: lo generaron científicos de datos de IBM y no refleja datos reales; los patrones pueden no transferirse a otras organizaciones o periodos.
- Fuga metodológica leve: el `StandardScaler` se ajustó sobre todos los datos antes de la partición train/test, por lo que la media y la desviación típica del test influyen en el escalado. El efecto es pequeño, pero invalida la separación estricta.
- Correlación no implica causalidad: las horas extra se asocian fuertemente con la rotación en estos datos, pero eliminarlas no garantiza reducirla.
- No apto para decisiones automatizadas sobre personas (promociones, despidos, evaluaciones de desempeño); el propio autor lo advierte.
- Riesgo de alucinación no aplica (no genera texto), pero sí de sobreinterpretación: las probabilidades no están calibradas para uso individual y pueden inducir falsa confianza.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el dataset de origen (IBM HR Analytics) tiene sus propias condiciones en Kaggle que conviene revisar antes de un uso comercial.
- Dependencia estricta de la versión de scikit-learn (1.6.1); otras versiones pueden fallar al deserializar los joblib.
- El modelo no procesa texto ni lenguaje natural; no admite idiomas ni entradas no estructuradas.
- La preparación de características es frágil: usar `pd.get_dummies(drop_first=True)` sobre una sola fila elimina columnas dummy y produce predicciones erróneas sin lanzar error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davveell/employee-attrition-model
- Dataset IBM HR Analytics Employee Attrition & Performance en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Repositorio de scikit-learn: https://github.com/scikit-learn/scikit-learn
- Documentación de joblib: https://joblib.readthedocs.io/
- Documentación de Gradio: https://www.gradio.app/docs
- Documentación de huggingface_hub: https://huggingface.co/docs/huggingface_hub
