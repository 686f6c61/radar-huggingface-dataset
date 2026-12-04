# fino8888/high-value-customer-prediction

## Resumen

El modelo "High-Value Customer Prediction" es un clasificador binario de tipo Random Forest desarrollado por el usuario fino8888 como trabajo academico para la asignatura Business Data Science (MN1135). No es un modelo de lenguaje ni una red neuronal: se trata de un artefacto de machine learning clasico serializado con joblib que predice si un cliente de comercio electronico pertenece al segmento de alto valor (high-value) a partir de seis caracteristicas agregadas de su comportamiento de compra.

El modelo se entrena sobre el dataset publico "Basket Details Market Analysis" (derivado de `basket_details.csv` de Kaggle) y resuelve un problema de segmentacion de clientes para equipos de marketing y CRM: identificar que clientes generan un volumen de transacciones superior a la mediana poblacional para orientar programas de fidelizacion y optimizar el gasto en promociones. Se distribuye unicamente como ficheros `.joblib` (modelo, scaler y lista de nombres de caracteristicas) y esta etiquetado para el idioma indonesio.

Su relevancia es limitada fuera del ambito academico: el repositorio tiene 0 descargas y 0 "likes", el tamano del repo es practicamente nulo (0.0 GB) y no se publican resultados de benchmarks comparativos con otros modelos. La model card reporta metricas internas muy altas (accuracy del 99,9279% sobre 2.775 filas de test), si bien estas deben interpretarse con cautela dado el caracter binario y desbalanceado del problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn) |
| Parametros totales | no disponible (50 arboles de decision, profundidad maxima 5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 6 caracteristicas) |
| Tipos de cuantizacion | no disponible (serializacion joblib, sin cuantizacion) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn (version 1.6.1 en el entorno de desarrollo) configurado con `n_estimators=50` y `max_depth=5` tras un proceso de ajuste de hiperparametros. La version por defecto (sin tuning) empleaba 100 arboles y profundidad ilimitada; el autor reporta que la configuracion final reduce a la mitad el coste computacional manteniendo identicas las metricas de evaluacion. Antes de la prediccion, las cuatro caracteristicas numericas (`avg_basket_size`, `unique_products`, `first_transaction_month`, `last_transaction_month`) se estandarizan con un `StandardScaler` serializado aparte; las dos caracteristicas one-hot (`basket_category_Low`, `basket_category_Medium`) se pasan tal cual.

El entrenamiento se realizo sobre 13.871 filas agregadas procedentes de `basket_details.csv`, con un split 80/20 (11.096 filas de entrenamiento y 2.775 de test). La variable objetivo `is_high_value` es binaria y se define por umbral en la mediana del total de la cesta: clase 1 si el gasto total supera la mediana poblacional, clase 0 en caso contrario. No se documenta el uso de validacion cruzada, ponderacion de clases, busqueda de hiperparametros concreta (grid o random search) ni tecnicas de calibracion de probabilidades; tampoco se detalla la composicion temporal del dataset mas alla de la referencia a los datos de mayo-junio de 2019.

## Capacidades

- Clasificacion binaria tabular: predice la etiqueta `is_high_value` (1 = alto valor, 0 = regular) a partir de seis caracteristicas numericas y one-hot.
- Estimacion de probabilidad: expone `predict_proba`, devolviendo la probabilidad de pertenencia a la clase de alto valor.
- Preprocesado integrado: incluye un `StandardScaler` entrenado para las cuatro variables numericas, lo que permite reproducir el pipeline de inferencia sin reajustar la normalizacion.
- Persistencia reproducible: los tres artefactos joblib (modelo, scaler y nombres de columnas) permiten reconstruir el predictor en produccion con `joblib.load`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador tabular puro.
- Capacidad multilingue: no aplica; el modelo no procesa texto, solo el etiquetado del repositorio esta en indonesio.

## Casos de uso

- Segmentacion de cartera de clientes en e-commerce: aplicar el modelo por lotes sobre la tabla agregada de comportamiento de cesta para etiquetar cada cliente como high-value o regular y alimentar campanas de CRM diferenciadas.
- Priorizacion de programas de fidelizacion: usar la probabilidad de `predict_proba` como score continuo para ordenar clientes y asignar beneficios exclusivos a los de mayor probabilidad, optimizando el coste del programa.
- Filtrado previo en campanas promocionales: descartar del envio masivo a los clientes con baja probabilidad de alto valor, reduciendo el gasto en promociones poco eficientes tal y como propone el autor.
- Analisis exploratorio de cohortes: cruzar la prediccion con la categoria de cesta (Low/Medium) para entender que perfiles de tamano de cesta concentran el valor y disenar acciones de cross-selling.
- Prototipo docente de pipeline tabular completo: sirve como ejemplo reproducible de carga de artefactos joblib, estandarizacion y prediccion para asignaturas de ciencia de datos de negocio.
- Baseline interno para modelos mas complejos: al ser un Random Forest de 50 arboles y profundidad 5, su coste de inferencia es minimo y puede usarse como referencia contra la que medir modelos de gradient boosting o redes tabulares.
- Monitorizacion de deriva (con reservas): recalcular la distribucion de predicciones periodicamente para detectar cambios en el comportamiento de cesta que invaliden el modelo entrenado con datos de 2019.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas internas reportadas por el autor sobre el conjunto de test de 2.775 filas. No se han publicado comparaciones con otros modelos en la informacion disponible.

| Metrica | Antes del tuning (default) | Despues del tuning (seleccionado) |
|---|---|---|
| Accuracy | 99,9279% | 99,9279% |
| Precision (clase 1) | 100,0000% | 100,0000% |
| Recall (clase 1) | 99,5643% | 99,5643% |
| F1-score (clase 1) | 99,7817% | 99,7817% |
| Max depth | sin limite (None) | 5 |
| N estimators | 100 | 50 |

No se reportan resultados de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar, ya que no son aplicables a un clasificador tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El tamano del repositorio es de 0.0 GB y los tres ficheros joblib son de pocos kilobytes.
- GPU recomendadas: ninguna; no se requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluidos entornos sin GPU y contenedores de bajos recursos.
- Opciones de despliegue: script Python con `scikit-learn` (v1.6.1), `pandas` (v2.2.3) y `joblib` (v1.4.2); servicio REST ligero con FastAPI o Flask envolviendo el `predict`; tareas batch con pandas; integracion en notebooks o pipelines de Airflow.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del modelo (50 arboles de profundidad 5) la inferencia es del orden de microsegundos a milisegundos por fila en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, cualquier clasificador tabular alternativo (regresion logistica, gradient boosting tipo XGBoost o LightGBM, o una red MLP tabular) resolveria la misma tarea sobre las mismas seis caracteristicas, pero no hay datos publicados que permitan comparar parametros, contexto, rendimiento ni licencia con este modelo concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| High-Value Customer Prediction | 50 arboles, profundidad 5 | no aplica | accuracy 99,9279% (test interno) | MIT | Hugging Face (0 descargas) |
| Alternativas tabulares (XGBoost, LightGBM, regresion logistica) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Asociacion, no causalidad: la relacion entre numero de productos unicos y estatus high-value es una correlacion historica, no una relacion causal demostrada.
- Dependencia extrema de caracteristicas de transaccion: el modelo ignora margen de producto, demografia geografica y dinamica de precios, por lo que la segmentacion es puramente volumetrica.
- Deriva de concepto (concept drift): el modelo asume estabilidad respecto a los patrones de cesta de mayo-junio de 2019; campanas estacionales nuevas o cambios en el sistema de carrito pueden degradar la fiabilidad sin reentrenamiento.
- Metricas sospechosamente altas: un accuracy del 99,9279% con precision del 100% sugiere posible fuga de informacion o un problema muy desbalanceado; no se documenta validacion cruzada ni analisis de la matriz de confusion, por lo que las cifras deben tomarse con cautela.
- Sin soporte de texto ni de lenguaje natural: el etiquetado `language: id` se refiere al idioma de la documentacion, no a una capacidad del modelo.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte.
- Repositorio sin traccion: 0 descargas y 0 likes implican ausencia de validacion externa por parte de la comunidad.
- Entorno de ejecucion fijado: requiere versiones concretas de scikit-learn, pandas y joblib para garantizar compatibilidad de deserializacion; versiones distintas pueden romper la carga del `.joblib`.
- Trazabilidad limitada: no se publican semillas, hiperparametros exactos de la busqueda ni el codigo de entrenamiento, lo que dificulta la reproduccion completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fino8888/high-value-customer-prediction
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/berkayalan/ecommerce-sales-dataset
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
