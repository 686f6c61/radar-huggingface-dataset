# jacksonwinata/bank-marketing-deposit-model

## Resumen

`jacksonwinata/bank-marketing-deposit-model` es un modelo de clasificación tabular binaria publicado en Hugging Face por el usuario jacksonwinata. No es un modelo de lenguaje ni una red neuronal: se trata de un clasificador K-Nearest Neighbors (KNN) entrenado con scikit-learn sobre el conjunto de datos Bank Marketing del repositorio UCI, y distribuido como artefactos serializados con joblib. Su propósito es predecir si un cliente de banca suscribirá un depósito a plazo tras ser contactado en una campaña de telemarketing.

El modelo resuelve un problema de priorización comercial: en lugar de llamar aleatoriamente a toda la base de clientes, el equipo de marketing puede ordenar los contactos por probabilidad de suscripción y concentrar el esfuerzo en los perfiles con mayor propensión. El conjunto de datos original contiene 41.188 filas y 21 columnas, con una tasa de positivos del 11,3 %, lo que lo convierte en un caso clásico de clasificación desbalanceada.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas y 0 likes, está etiquetado únicamente en indonesio y su rendimiento es modesto (F1 de 0,3859 en la clase positiva). Se documenta aquí como referencia técnica de un artefacto tabular concreto, no como alternativa a modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K-Nearest Neighbors (KNN), `KNeighborsClassifier` de scikit-learn |
| Parametros totales | no disponible (modelo basado en instancias; almacena el conjunto de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 52 columnas tras codificación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (metadatos); las variables de entrada están en inglés y portugués |
| Licencia | no disponible |
| Formato de pesos | joblib (`.joblib`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un `KNeighborsClassifier` con hiperparámetros `n_neighbors=7`, `weights=uniform` y `metric=manhattan`, seleccionados mediante `GridSearchCV` con validación cruzada de 5 particiones y puntuación F1 sobre el conjunto de entrenamiento. No hay fase de preentrenamiento, ajuste fino ni RLHF: el "entrenamiento" consiste en almacenar las instancias escaladas y resolver cada predicción por vecindad.

El preprocesamiento aplica `StandardScaler` ajustado solo sobre el entrenamiento a las 9 variables numéricas y one-hot encoding con `drop_first=True` a las 10 variables categóricas, generando 52 columnas de features. La columna `duration` (duración de la llamada) se elimina explícitamente por fuga de datos, ya que no está disponible antes de realizar la llamada. El conjunto se divide en 80 % entrenamiento (32.940 filas) y 20 % prueba (8.236 filas) con `random_state=42` y estratificación por clase. Se eliminaron 12 filas duplicadas del total original de 41.188.

## Capacidades

- Clasificación binaria tabular: predice suscripción (`yes`) o no suscripción (`no`) a un depósito a plazo.
- Entrada de 19 variables crudas (9 numéricas y 10 categóricas) que describen perfil demográfico, historial de contacto y contexto macroeconómico.
- Salida de clase y, presumiblemente, probabilidad asociada mediante el método `predict_proba` de scikit-learn.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades de generación de texto, código, matemáticas, visión ni audio.
- No es multilingüe en sentido funcional: procesa valores categóricos fijos definidos en el dataset original.
- Requiere que las features se construyan manualmente respetando el orden de las 52 columnas guardadas en `feature_names.joblib`.

## Casos de uso

- Priorización de campañas de telemarketing: ordenar la base de clientes por probabilidad de suscripción para que los agentes llamen primero a los perfiles con mayor propensión, reduciendo el número de llamadas necesarias por conversión.
- Segmentación de cartera para productos de ahorro: identificar subgrupos con mayor afinidad al depósito a plazo y diseñar acciones comerciales diferenciadas por segmento demográfico y macroeconómico.
- Análisis exploratorio de sensibilidad macroeconómica: evaluar cómo varía la propensión estimada al modificar variables como `euribor3m`, `emp.var.rate` o `cons.conf.idx`, útil para estudios de demanda de ahorro.
- Prototipado de pipelines de clasificación tabular: servir como referencia mínima de un flujo completo (limpieza, codificación, escalado, tuning y evaluación) en entornos docentes o de validación interna.
- Baseline en competiciones o proyectos de scoring bancario: establecer un punto de partida con KNN antes de probar modelos más complejos como gradient boosting o random forest.
- Filtro previo en sistemas de recomendación de productos financieros: descartar clientes con probabilidad muy baja de suscripción para no consumir presupuesto de campaña en contactos de baja conversión.
- Integración en cuadros de mando de marketing: alimentar informes periódicos con la probabilidad estimada por cliente, siempre que se respete el preprocesamiento exacto del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba (8.236 filas):

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| K-Nearest Neighbors (final) | 0,8945 | 0,5606 | 0,2942 | 0,3859 | 0,7507 |
| K-Nearest Neighbors (pre-tuning) | 0,8930 | 0,5455 | 0,3039 | 0,3903 | 0,7407 |
| Random Forest | 0,8945 | 0,5616 | 0,2899 | 0,3824 | 0,7801 |
| Decision Tree | 0,8380 | 0,3021 | 0,3341 | 0,3173 | 0,6200 |
| Logistic Regression | 0,8983 | 0,6520 | 0,2080 | 0,3154 | 0,8003 |

Matriz de confusión del modelo final: TN 7094, FP 214, FN 655, TP 273. El ajuste de hiperparámetros no mejoró el F1 de forma significativa (variación de -0,0044, por debajo del umbral de 0,02 declarado por el autor).

## Requisitos de hardware

- Inferencia en CPU: el modelo KNN con 32.940 instancias de entrenamiento y 52 dimensiones es ligero y puede ejecutarse en cualquier CPU moderna sin GPU.
- VRAM estimada: 0 GB; no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB según Hugging Face.
- Opciones de despliegue: script Python con `joblib` y `scikit-learn==1.6.1`; también puede servirse mediante FastAPI, Flask o un contenedor Docker. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, la predicción por instancia es de milisegundos, pero el coste crece linealmente con el número de instancias de entrenamiento almacenadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 (test) | ROC-AUC | Licencia |
|---|---|---|---|---|---|---|
| KNN (este modelo) | Basado en instancias | no aplica | 52 features | 0,3859 | 0,7507 | no disponible |
| Random Forest (mismo dataset) | Ensemble de árboles | no aplica | 52 features | 0,3824 | 0,7801 | no disponible |
| Logistic Regression (mismo dataset) | Lineal | no aplica | 52 features | 0,3154 | 0,8003 | no disponible |
| Decision Tree (mismo dataset) | Árbol único | no aplica | 52 features | 0,3173 | 0,6200 | no disponible |

La comparación se limita a los modelos evaluados por el propio autor sobre el mismo conjunto de prueba. No se dispone de comparación con modelos fundacionales tabulares (TabPFN, XGBoost, LightGBM) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en la clase positiva: recall de 0,2942, lo que implica que el 70,6 % de los clientes que realmente suscribirían el depósito no son detectados por el modelo.
- El ajuste de hiperparámetros no aportó mejora significativa (F1 pasó de 0,3903 a 0,3859), lo que sugiere que KNN no es la familia adecuada para este problema.
- Fuga de datos evitada solo parcialmente: la eliminación de `duration` es correcta, pero variables macroeconómicas como `euribor3m` o `nr.employed` pueden no estar disponibles en el momento real de la predicción según el contexto de despliegue.
- Dependencia estricta de la versión de scikit-learn (1.6.1): otras versiones pueden producir incompatibilidades al deserializar los objetos joblib.
- Construcción manual de features: el uso de `pd.get_dummies` sobre una sola fila con `drop_first=True` genera predicciones incorrectas sin lanzar error, tal como advierte el autor.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución del artefacto.
- Idiomas: los metadatos declaran indonesio, pero las variables de entrada están en inglés y portugués; no hay soporte para texto libre en ningún idioma.
- Sesgos potenciales: el dataset procede de una única entidad bancaria portuguesa en un periodo macroeconómico concreto, por lo que la generalización a otras geografías o coyunturas es dudosa.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero el modelo puede producir probabilidades mal calibradas por la naturaleza de KNN y el desbalance de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jacksonwinata/bank-marketing-deposit-model
- Dataset original (UCI Machine Learning Repository): https://archive.ics.uci.edu/dataset/222/bank+marketing
- Copia del CSV usada por el autor: https://raw.githubusercontent.com/HegdeChaitra/Bank-Marketing-Campaign-Analysis/master/bank-additional-full.csv
- Documentación de scikit-learn sobre KNeighborsClassifier: https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html
- Documentación de joblib: https://joblib.readthedocs.io/
