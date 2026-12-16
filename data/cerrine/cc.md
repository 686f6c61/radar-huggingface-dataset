# Cerrine/CC

## Resumen

Cerrine/CC es un modelo de clasificación tabular binaria entrenado con scikit-learn para predecir la baja (attrition) de clientes de tarjeta de crédito. Lo desarrolla el usuario Cerrine como trabajo académico de la asignatura MN1135 Business Data Science y se publica en Hugging Face con el pipeline `tabular-classification`. El artefacto es un Random Forest serializado en joblib, no una red neuronal ni un modelo de lenguaje: no tiene parámetros en el sentido habitual de un transformer, ni ventana de contexto, ni capacidades generativas.

El modelo toma 19 variables originales (14 numéricas, 2 categóricas nominales y 3 categóricas ordinales) procedentes del dataset público Credit Card Customers (BankChurners) de Kaggle, con 10.127 filas, y devuelve una predicción binaria (cliente que abandona frente a cliente activo) junto con una probabilidad. Se entrenó con un split estratificado 80:20 y ajuste de hiperparámetros mediante Grid Search CV, alcanzando un ROC-AUC de 0,9836 en el conjunto de prueba.

Su relevancia es acotada: sirve como ejemplo reproducible de un flujo completo de ciencia de datos tabular (preprocesado, tuning, evaluación con métricas sensibles al desequilibrio de clases) y como punto de partida para equipos de retención bancaria que quieran prototipar modelos de churn, pero no es un componente de propósito general ni está pensado para producción sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), clasificación binaria tabular |
| Parametros totales | no disponible (árboles de decisión; no se publica el número de árboles ni de nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (artefacto joblib, no cuantizable) |
| Idiomas soportados | no disponible (no procesa texto libre; los nombres de columna y categorías están en inglés) |
| Licencia | no disponible |
| Formato de pesos | joblib (`model_saya.joblib`, `feature_names.joblib`) |
| Libreria | scikit-learn 1.6.1 |
| Tarea | Clasificación binaria (attrited = 1, existing = 0) |
| Numero de features | 19 originales antes de encoding |
| Tamano del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un Random Forest de scikit-learn, es decir, un ensamblado de árboles de decisión entrenados sobre submuestras bootstrap con selección aleatoria de features en cada división. No hay información pública sobre el número de estimadores, la profundidad máxima, el criterio de impureza ni los hiperparámetros finales seleccionados por Grid Search CV; la model card solo indica que se aplicó búsqueda en rejilla y que el modelo final es el de mejores parámetros según validación cruzada.

Los datos de entrenamiento provienen del dataset Credit Card Customers (BankChurners) de Kaggle: 10.127 filas y 19 features originales, divididas en 8.101 ejemplos de entrenamiento y 2.026 de prueba con `random_state=42` y estratificación. La clase positiva (abandono) representa aproximadamente el 16,07 % del total, por lo que el conjunto está desequilibrado. El modelo se entrena sin escalado de variables, y la model card advierte de que los datos nuevos deben pasar por el mismo preprocesado (encoding de categóricas y reordenación de columnas según `feature_names.joblib`). No se menciona uso de técnicas de remuestreo, ponderación de clases ni calibración de probabilidades.

## Capacidades

- Clasificación binaria tabular: predice si un cliente de tarjeta de crédito abandonará el servicio (clase 1) o seguirá activo (clase 0).
- Estimación de probabilidad de abandono mediante `predict_proba`, útil para priorizar clientes en campañas de retención.
- Manejo de variables numéricas, categóricas nominales (Gender, Marital_Status) y ordinales (Education_Level, Income_Category, Card_Category), siempre que se hayan codificado previamente como en el entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural, solo columnas estructuradas.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Priorización de campañas de retención en banca: el modelo asigna una probabilidad de abandono a cada cliente; el equipo de CRM ordena la cartera por esa probabilidad y concentra llamadas o incentivos en el decil superior, donde el recall de 0,8554 permite capturar la mayoría de bajas reales.
- Segmentación de riesgo en tarjetas de crédito: combinando la probabilidad predicha con variables como `Total_Trans_Ct` o `Months_Inactive_12_mon`, se pueden definir tramos de riesgo y diseñar acciones diferenciadas (límites, promociones, revisión de comisiones).
- Análisis exploratorio de churn en un curso o proyecto de ciencia de datos: el repositorio incluye el modelo entrenado y la lista de features, lo que permite reproducir el pipeline completo (carga, reindexado de columnas, predicción) con pocas líneas de código.
- Prototipado de un servicio de scoring batch: el artefacto joblib se puede cargar en un script o en un job programado que lea un CSV preprocesado y genere predicciones y probabilidades para el día siguiente.
- Validación de hipótesis de negocio: al ser un Random Forest, es posible inspeccionar la importancia de variables (aunque no se publica) para contrastar qué factores demográficos y transaccionales se asocian con la baja.
- Benchmark interno de modelos tabulares: sirve como línea base (ROC-AUC 0,9836) frente a la que comparar modelos alternativos (gradient boosting, regresión logística) sobre el mismo dataset público.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba (2.026 ejemplos):

| Tahap | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Antes de tuning | 0,9595 | 0,9418 | 0,7969 | 0,8633 | 0,9859 |
| Después de tuning | 0,9497 | 0,8348 | 0,8554 | 0,8450 | 0,9836 |

Referencia indicada por el autor: un clasificador trivial que siempre predice "Existing Customer" obtendría una accuracy de aproximadamente 0,8393, pero con recall nulo para la clase positiva. El tuning mejora el recall (de 0,7969 a 0,8554) a costa de reducir la precisión (de 0,9418 a 0,8348) y el F1 (de 0,8633 a 0,8450), con un ROC-AUC prácticamente estable.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. El artefacto joblib ocupa una fracción muy pequeña del repositorio (0,0 GB según Hugging Face), por lo que cabe en cualquier máquina.
- GPU recomendadas: ninguna; no se requiere GPU ni se acelera con ella.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada y entornos de CI/CD.
- Despliegue: carga directa con `joblib.load` en Python; también es posible servirlo con FastAPI, Flask, BentoML o integrarlo en un pipeline de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no publicados. En la práctica, la predicción sobre miles de filas es del orden de milisegundos a segundos en CPU, pero no hay cifras medidas en la información disponible.
- Dependencias: `scikit-learn==1.6.1`, `joblib`, `pandas` y `huggingface_hub`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, cualquier modelo tabular de clasificación binaria entrenado sobre el mismo dataset (regresión logística, XGBoost, LightGBM, CatBoost) sería un competidor directo, pero no hay resultados de esos modelos en la documentación proporcionada para establecer una comparación numérica.

| Modelo | Tipo | Features | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cerrine/CC | Random Forest (sklearn) | 19 | 0,9836 | no disponible | Hugging Face |
| Alternativas tabulares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y generalización: el modelo se entrenó con un único dataset público (BankChurners); su comportamiento sobre carteras de clientes con distribuciones distintas no está garantizado.
- Falsos negativos: existen clientes que abandonan y no son detectados (recall de 0,8554 tras el tuning), lo que implica pérdidas de oportunidades de retención.
- Falsos positivos: parte de los clientes activos se clasifican como riesgo de abandono (precisión de 0,8348), lo que puede generar costes innecesarios en campañas.
- Correlación, no causalidad: las predicciones reflejan patrones del dataset, no relaciones causa-efecto; no deben usarse para inferir por qué un cliente se va.
- Desequilibrio de clases: la clase positiva es solo el 16,07 % del total; la accuracy por sí sola es engañosa y hay que evaluar con F1, recall y ROC-AUC.
- Dependencia estricta del preprocesado: los datos nuevos deben pasar por el mismo encoding y reordenarse con `feature_names.joblib`; un desajuste de columnas o de categorías produce predicciones inválidas.
- Versión de librería: requiere scikit-learn 1.6.1; cargar el joblib con otra versión puede fallar o dar resultados inconsistentes.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en un producto.
- Uso responsable: la model card recomienda usar las predicciones solo como apoyo a la decisión, no como único criterio.
- Idiomas y texto: al no procesar texto libre, no hay soporte multilingüe ni capacidad de interpretar campos no estructurados.

## Enlaces

- Hugging Face: https://huggingface.co/Cerrine/CC
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/sakshigoyal7/credit-card-customers/data
