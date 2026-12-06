# leekuan21/customer-segmentation-classifier

## Resumen

El Customer Segmentation Classifier es un modelo de clasificación tabular multiclase desarrollado por el usuario leekuan21 que predice el segmento de cliente (A, B, C o D) a partir de nueve características demográficas y de comportamiento: género, estado civil, edad, nivel educativo, profesión, experiencia laboral, puntuación de gasto, tamaño familiar y una categoría anónima. Está pensado para equipos de marketing del sector automovilístico que quieran clasificar clientes potenciales en los mismos segmentos que los clientes históricos, de modo que la comunicación y las ofertas puedan adaptarse por segmento.

Técnicamente no es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn compuesto por imputación de valores ausentes, codificación ordinal y one-hot, estandarización de variables numéricas y una regresión logística multiclase, serializado con joblib. El modelo se entrenó sobre 8.068 filas del dataset Customer Segmentation de la competición JanataHack de Analytics Vidhya, con una partición de 6.454 muestras de entrenamiento y 1.614 de prueba (80:20, estratificada, `random_state=42`).

Su relevancia es limitada y de carácter didáctico: fue creado como trabajo de la asignatura Business Data Science (MN1135) y el propio autor lo describe como material de aprendizaje, no como sistema de producción. La accuracy en test es de 0,5167, lo que significa que se equivoca en aproximadamente el 48 % de los clientes, con un recall especialmente bajo para el segmento B (0,21).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multiclase dentro de un pipeline de scikit-learn (imputacion, encoding, estandarizacion, clasificador) |
| Parametros totales | no disponible (coeficientes de regresion logistica, no se reporta el numero exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (pesos en joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (las etiquetas de categoria estan en ingles: Male/Female, Yes/No, Low/Average/High) |
| Licencia | MIT |
| Formato de pesos | joblib (`customer_segmentation_model.joblib`, mas `scaler.joblib`, `feature_columns.joblib` y `label_encoder.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular clasico. El pipeline integra imputacion de valores ausentes (mediana para variables numericas, moda para categoricas), codificacion ordinal de `Spending_Score` (Low=0, Average=1, High=2), codificacion binaria 0/1 de `Gender`, `Ever_Married` y `Graduated`, one-hot encoding con `drop_first=True` para `Profession` y `Var_1`, y estandarizacion de `Age`, `Work_Experience` y `Family_Size`. Sobre esas features se entrena una regresion logistica multiclase con hiperparametros seleccionados mediante GridSearchCV de 5 folds, resultando en `C=10.0` y `class_weight=None`.

No hay datos de entrenamiento autoregresivo, RLHF ni DPO: el entrenamiento se limita al ajuste supervisado sobre las 6.454 muestras de entrenamiento. La accuracy de validacion cruzada fue de 0,5039, ligeramente inferior a la de test (0,5167). El repositorio incluye el modelo completo con todos los objetos de preprocesamiento empaquetados, de modo que la inferencia requiere solo pasar las features codificadas sin escalar.

## Capacidades

- Clasificacion multiclase tabular en cuatro clases (A, B, C, D) a partir de nueve features de entrada.
- Prediccion de segmento de cliente para clientes nuevos con el mismo esquema de columnas que el dataset de entrenamiento.
- Manejo interno de valores ausentes mediante imputacion con estadisticos calculados en entrenamiento (medianas y modas almacenadas en el paquete).
- Preprocesamiento integrado: el usuario no necesita escalar ni codificar manualmente las variables numericas.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades de generacion de texto, codigo, matematicas, vision ni audio.
- Sin capacidades multilingues ni de agente.
- Sin modo de razonamiento (thinking mode).

## Casos de uso

- Segmentacion de leads en marketing automovilistico: clasificar clientes potenciales recien captados en los segmentos A-D para adaptar el mensaje y la oferta comercial, siempre que el lead comparta el perfil demografico del dataset original.
- Priorizacion de campanas por segmento: usar la prediccion para decidir que campana asignar a cada contacto, con la cautela de que el modelo acierta en torno al 52 % de los casos.
- Prototipado academico de pipelines de ciencia de datos: el repositorio sirve como ejemplo completo de pipeline de scikit-learn con imputacion, encoding, estandarizacion y busqueda de hiperparametros.
- Analisis exploratorio de cohortes de clientes: agrupar clientes historicos por segmento predicho para estudiar diferencias de comportamiento entre segmentos, sin inferir causalidad.
- Enriquecimiento de CRM con etiquetas de segmento: poblar un campo de segmento en un CRM para filtrado y reporting interno, aceptando el margen de error del modelo.
- Baseline para comparaciones internas: servir como referencia sencilla frente a modelos mas complejos (gradient boosting, random forest) en un mismo problema de segmentacion tabular.
- Docencia y evaluacion: ejemplo de clasificacion multiclase con metricas macro y analisis por clase, util para asignaturas de ciencia de datos de negocio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (n = 1.614):

| Metrica | Valor |
|---|---|
| Accuracy | 0,5167 |
| Precision (macro) | 0,4980 |
| Recall (macro) | 0,5041 |
| F1 (macro) | 0,4893 |
| Accuracy en validacion cruzada (5 folds) | 0,5039 |

Desglose por clase:

| Segmento | Precision | Recall | F1 | Muestras |
|---|---|---|---|---|
| A | 0,41 | 0,44 | 0,43 | 394 |
| B | 0,43 | 0,21 | 0,28 | 372 |
| C | 0,51 | 0,62 | 0,56 | 394 |
| D | 0,64 | 0,74 | 0,69 | 454 |

Referencia del autor: predecir siempre la clase mayoritaria (D) acertaria en torno al 28 % de los casos, por lo que el modelo supera ese baseline pero sigue fallando en cerca de la mitad de los clientes.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un clasificador tabular de regresion logistica que se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente para la inferencia.
- Memoria RAM: unos pocos cientos de MB para cargar el modelo y el dataframe de entrada; el repositorio ocupa 0,0 GB.
- Cabe en cualquier equipo de consumo, incluidos portatiles basicos y entornos de CI.
- Opciones de despliegue: script de Python con `joblib` y `scikit-learn==1.6.1`, API ligera con FastAPI o Flask, o integracion en un notebook o pipeline de datos.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de una regresion logistica, la inferencia por lote es de orden de microsegundos a milisegundos por fila en CPU.
- Dependencias: `scikit-learn==1.6.1`, `joblib`, `pandas` y `huggingface_hub`.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Como referencia cualitativa, para el mismo problema de segmentacion tabular serian alternativas habituales Random Forest, Gradient Boosting (XGBoost, LightGBM) o CatBoost, que suelen superar a la regresion logistica en accuracy y F1 macro, pero no se dispone de resultados medidos sobre este dataset en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Customer Segmentation Classifier (leekuan21) | no disponible | no aplica | MIT | Hugging Face |
| Alternativas de boosting (XGBoost, LightGBM, CatBoost) | no disponible | no aplica | licencias propias | amplia |

## Limitaciones y advertencias

- Accuracy moderada: solo el 51,7 % de las muestras de test se clasifican correctamente; el modelo falla en aproximadamente el 48 % de los clientes.
- El segmento B es especialmente problematico: recall de 0,21, por lo que no debe usarse para decisiones que dependan de identificar ese segmento.
- Validez limitada a la poblacion y periodo del dataset de entrenamiento (competicion JanataHack de Analytics Vidhya); mercados, regiones o periodos distintos pueden degradar el rendimiento.
- Modelo asociativo, no causal: no explica por que un cliente pertenece a un segmento ni garantiza exito comercial.
- La variable `Var_1` es anonima, lo que dificulta la interpretabilidad y la validacion del significado de la prediccion.
- El autor lo declara explicitamente como trabajo academico de la asignatura MN1135, no como sistema listo para produccion.
- Requiere la misma version de scikit-learn (1.6.1) que en el entrenamiento para cargar el pipeline sin incompatibilidades.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias.
- Sin datos publicados sobre sesgos demograficos; al usar genero, estado civil y profesion como features, existe riesgo de reproducir sesgos presentes en los datos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leekuan21/customer-segmentation-classifier
- Dataset de referencia usado por el autor: https://raw.githubusercontent.com/Jen-uis/Customer-Segmentation-Analysis/main/Data/train.csv
- Repositorio de analisis asociado: https://github.com/Jen-uis/Customer-Segmentation-Analysis
- Competicion de origen (JanataHack, Analytics Vidhya): no disponible en la informacion proporcionada
