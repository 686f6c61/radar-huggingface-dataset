# Kusuma990/Airline_Passenger_Satisfaction

## Resumen

`Kusuma990/Airline_Passenger_Satisfaction` es un repositorio de Hugging Face que aloja un pipeline de clasificacion binaria entrenado con Scikit-learn y serializado en formato joblib, orientado a predecir la satisfaccion de pasajeros de aerolineas. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un clasificador tabular clasico (regresion logistica, Random Forest o HistGradientBoosting, segun la comparativa descrita en la model card) que consume 23 variables de entrada y devuelve una de dos clases: "Satisfied" o "Neutral or Dissatisfied".

El proyecto lo publica el usuario Kusuma990 como trabajo practico de machine learning, con notebook de Jupyter, script de Streamlit y pipeline guardado en `models/airline_satisfaction_pipeline.joblib`. El dataset de referencia tiene 129.880 registros y 24 columnas, con variables demograficas, de viaje, de retrasos y 14 valoraciones de servicio a bordo.

Su relevancia es acotada: sirve como ejemplo reproducible de un flujo completo de ML tabular (EDA, preprocesado, comparacion de algoritmos, evaluacion y despliegue), pero no aporta pesos de un modelo fundacional ni resultados de rendimiento publicados. Para desarrolladores e investigadores que evaluan modelos, conviene tratarlo como una demo educativa y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular clasico de Scikit-learn (regresion logistica, Random Forest o HistGradientBoosting; no se especifica cual se serializa en el artefacto final) |
| Parametros totales | no disponible (el artefacto es un pipeline joblib; el numero de arboles, profundidades y coeficientes no se documenta) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular; 23 caracteristicas de entrada por instancia) |
| Tipos de cuantizacion | no disponible (artefacto joblib, sin versiones cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto libre; las etiquetas del target son "Satisfied" y "Neutral or Dissatisfied") |
| Licencia | no disponible |
| Formato de pesos | joblib (`airline_satisfaction_pipeline.joblib`) |

## Arquitectura y entrenamiento

El proyecto plantea una comparativa entre tres clasificadores supervisados de Scikit-learn: regresion logistica, Random Forest y HistGradientBoosting. El flujo declarado incluye recogida y comprension de datos, limpieza, analisis exploratorio, preprocesado, seleccion de caracteristicas, particion train-test, entrenamiento, evaluacion, comparativa de modelos, guardado y despliegue con Streamlit. Las caracteristicas de entrada cubren datos del pasajero (genero, edad, tipo de cliente), del viaje (tipo de viaje, clase, distancia), retrasos (salida y llegada) y 14 valoraciones de servicio (comodidad del asiento, espacio para las piernas, limpieza, comida, wifi, entretenimiento a bordo, gestion de equipajes, etc.).

No se documenta el numero de tokens equivalente, la composicion exacta del dataset tras la limpieza, ni si se aplicaron tecnicas de regularizacion, busqueda de hiperparametros o validacion cruzada. Tampoco se indica que algoritmo resulta seleccionado como modelo final, ni se publican metricas: la model card afirma explicitamente que "actual model performance results will be added after executing the notebook", por lo que el rendimiento real es desconocido. No hay RLHF, DPO ni ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion binaria tabular: predice si un pasajero queda en la clase "Satisfied" o en "Neutral or Dissatisfied" a partir de 23 caracteristicas.
- Salida de probabilidad: la aplicacion Streamlit descrita muestra la prediccion junto con la probabilidad asociada.
- Analisis exploratorio de factores: el proyecto contempla identificar que variables (retrasos, clase, valoraciones de servicio) correlacionan con la satisfaccion.
- Inferencia sobre registros individuales o lotes tabulares mediante el pipeline joblib.
- Interfaz interactiva de demostracion con Streamlit para introducir datos de pasajero, viaje, retrasos y valoraciones.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Segmentacion de riesgo de insatisfaccion en aerolineas: aplicar el pipeline sobre la base de pasajeros de un vuelo para identificar que perfiles (clase, tipo de viaje, retrasos) caen en la clase "Neutral or Dissatisfied" y priorizar acciones de recuperacion.
- Analisis post-vuelo de encuestas: cargar los resultados de encuestas de satisfaccion en el formato de 23 caracteristicas y obtener una clasificacion consistente que complemente las respuestas declaradas.
- Priorizacion de mejoras de servicio: usar la importancia de variables de los modelos basados en arboles para decidir si conviene invertir primero en wifi a bordo, espacio para las piernas o gestion de equipajes.
- Prototipo educativo de pipeline de ML tabular: reproducir el flujo completo (limpieza, EDA, comparativa de algoritmos, evaluacion con accuracy, precision, recall, F1 y ROC-AUC) en cursos o talleres de ciencia de datos.
- Demo interactiva para stakeholders: desplegar `app.py` con Streamlit en local (`http://localhost:8501`) para que equipos de operaciones prueben escenarios hipoteticos introduciendo retrasos y valoraciones.
- Monitorizacion de deriva en produccion (con reservas): siempre que se validen antes la calidad del dataset y las metricas, el pipeline puede servir como base para comparar la distribucion de predicciones entre periodos.
- Analisis de retrasos y satisfaccion: estudiar la relacion entre las columnas de retraso de salida y llegada y la clase predicha para cuantificar el impacto operativo percibido por el pasajero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas (accuracy, precision, recall, F1-score, ROC-AUC y matriz de confusion) se anadiran tras ejecutar el notebook, pero no incluye cifras. Tampoco hay comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el pipeline es un artefacto joblib de modelos tabulares de Scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU (ni A100, ni H100, ni RTX 4090).
- Cabe en cualquier equipo consumer: si, en CPU convencional; el cuello de botella es la memoria RAM para cargar el dataset (129.880 registros x 24 columnas), del orden de decenas o centenas de MB.
- Opciones de despliegue: Streamlit (`streamlit run app.py`) segun la documentacion del proyecto, o carga directa con `joblib.load` en un script de Python. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; para modelos de arboles sobre 23 caracteristicas se espera inferencia por instancia en el orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.
- Tamano del repositorio reportado por Hugging Face: 0.0 GB, lo que sugiere que los archivos de datos y el artefacto joblib no estan subidos o son muy pequenos.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables publicados en Hugging Face para esta misma tarea de satisfaccion de pasajeros. Como referencia generica de la categoria, cualquier pipeline tabular de Scikit-learn (regresion logistica, Random Forest, HistGradientBoosting) sobre el mismo dataset es funcionalmente equivalente; la diferencia estaria en los hiperparametros y en las metricas finales, que este repositorio no publica.

## Limitaciones y advertencias

- Ausencia total de metricas: sin accuracy, F1 ni ROC-AUC publicados no es posible evaluar si el modelo supera a un clasificador trivial o a la clase mayoritaria.
- Licencia no disponible: no se puede asumir uso comercial libre; habria que contactar con el autor.
- Sin ficha de datos: se desconoce el origen exacto del CSV, si procede de un dataset publico de Kaggle y bajo que condiciones de uso.
- El propio autor advierte de que las predicciones dependen de la calidad del dataset y de que el modelo no establece relaciones causales.
- Riesgo de sesgo: variables como genero, edad, tipo de cliente y clase pueden inducir disparidades entre grupos; la model card reconoce que falta una evaluacion de fairness antes de un despliegue real.
- Riesgo de alucinacion no aplica en el sentido de un LLM, pero si existe riesgo de sobreajuste y de extrapolacion incorrecta ante combinaciones de caracteristicas fuera de la distribucion de entrenamiento.
- Ambiguedad en la etiqueta: el proyecto habla de tres clases en la vision general ("Satisfied", "Neutral", "Dissatisfied") pero declara clasificacion binaria con dos clases ("Satisfied" y "Neutral or Dissatisfied"), lo que puede confundir a quien integre el modelo.
- El repositorio aparece con 0 descargas, 0 likes y sin README de Hugging Face que documente el artefacto joblib concreto; la informacion procede de la model card y puede no reflejar el contenido real del repo.
- No hay garantia de reproducibilidad: no se especifican versiones de Scikit-learn ni el codigo de entrenamiento dentro del repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Kusuma990/Airline_Passenger_Satisfaction
- No se han encontrado en la busqueda web papers, blogs, repositorios de GitHub ni demos adicionales asociados a este proyecto.
