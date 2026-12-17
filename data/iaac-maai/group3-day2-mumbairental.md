# iaac-maai/group3-day2-mumbairental

## Resumen

`group3-day2-mumbairental` es un modelo de regresion tabular publicado por el usuario `iaac-maai` en Hugging Face, desarrollado como trabajo academico del curso AI Methods I del programa MaAI del IAAC (Institute for Advanced Architecture of Catalonia) en el curso 2026/27. El objetivo es estimar el alquiler mensual anunciado de viviendas en Mumbai (India) a partir de ocho atributos de la propiedad, mediante un pipeline de scikit-learn que encadena imputacion, codificacion one-hot y un `RandomForestRegressor`.

El artefacto publicado es un unico fichero `model.joblib` que contiene el pipeline completo ya ajustado, con 200 arboles, profundidad maxima 10 y `min_samples_leaf=5`. No es un modelo de lenguaje ni una red neuronal: es un regresor clasico de bosque aleatorio sobre datos tabulares, orientado a docencia e investigacion en aprendizaje supervisado. Su relevancia es limitada fuera del ambito educativo, ya que no ofrece estimaciones de incertidumbre calibradas ni validacion de mercado actual, y solo se ha entrenado con listados de una unica ciudad.

El modelo se distribuye bajo licencia MIT y el dataset de entrenamiento procede de Kaggle con licencia CC BY 4.0, lo que facilita su reutilizacion en experimentos docentes y proyectos de analisis del entorno construido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bosque aleatorio (`RandomForestRegressor` de scikit-learn) dentro de un `Pipeline` con `ColumnTransformer` |
| Parametros totales | No aplica en el sentido de redes neuronales; 200 arboles con profundidad maxima 10 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular sin contexto secuencial) |
| Tipos de cuantizacion | No aplica; el artefacto es `model.joblib` sin cuantizacion |
| Idiomas soportados | Ingles (`en`) en etiquetas y documentacion |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (serializacion de scikit-learn con joblib) |
| Tarea | Regresion de salida unica; objetivo `Price_num` |
| Libreria | scikit-learn |
| Tamano del repositorio | 0.0 GB (artefacto pequeno) |
| SHA-256 del artefacto | `b4193b09cc1316008936387fd28f65b07960447feab5d1eaa279ed8745791262` |

## Arquitectura y entrenamiento

El modelo es un `Pipeline` de scikit-learn con dos pasos: `preprocess` (un `ColumnTransformer`) y `model` (un `RandomForestRegressor`). El preprocesado aplica imputacion por mediana a las variables numericas (`Area_num`, `BHK_num`, `Bathrooms_num`, `Balconies_num`) sin escalado, e imputacion por moda seguida de `OneHotEncoder(handle_unknown="ignore")` a las categoricas (`Furnished_clean`, `Facing`, `Location`, `Property Type`). El bosque usa `n_estimators=200`, `max_depth=10`, `min_samples_leaf=5`, `criterion="squared_error"`, `max_features=1.0`, `bootstrap=True`, `random_state=42` y `n_jobs=1`.

Los datos de entrenamiento proceden del Property Rental Listings Dataset de Kaggle (autor `harshalhonde`), supuestamente extraido de Magicbricks, con licencia CC BY 4.0. El snapshot de entrenamiento es `data/mumbai_cleaned.csv` del repositorio del grupo. Las variables de entrada son ocho columnas: area (en ft² segun la fuente, con posibles anomalias de unidades mixtas detectadas en el dia 1 del curso), numero de habitaciones (BHK), banos, balcones, estado de amueblado, orientacion, ubicacion (solo `Mumbai` aparece en el conjunto de entrenamiento) y tipo de propiedad. Los rangos observados son: area 250-14.500 ft², BHK 1-5, banos 1-6, balcones 1-5. El objetivo `Price_num` no se transforma logaritmicamente y oscila entre 1.800 y 3.800.000 INR mensuales en el conjunto de entrenamiento. No se documenta ningun proceso de validacion cruzada, ajuste de hiperparametros ni tecnica de regularizacion adicional.

## Capacidades

- Regresion tabular de salida unica: predice el alquiler mensual anunciado en INR a partir de ocho atributos de la propiedad.
- Preprocesado integrado: imputacion de valores ausentes (mediana para numericas, moda para categoricas) y codificacion one-hot de categoricas con manejo de categorias desconocidas.
- Entrada mediante `pandas.DataFrame` con nombres de columna exactos; los valores numericos deben estar ya parseados y los ausentes representados como `numpy.nan`.
- Salida como array unidimensional de NumPy con una estimacion de alquiler mensual por fila.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No dispone de modo de pensamiento ni de estimaciones de incertidumbre calibradas.

## Casos de uso

- Docencia de aprendizaje supervisado: el pipeline permite ilustrar de forma completa el flujo de preprocesado, entrenamiento y evaluacion de un bosque aleatorio sobre datos reales, con un artefacto reproducible y ligero.
- Analisis exploratorio del mercado de alquiler de Mumbai: investigadores pueden usar el modelo para estudiar que atributos (area, BHK, ubicacion, amueblado) influyen mas en el precio anunciado, siempre con fines descriptivos y no de valoracion.
- Experimentos de comparacion de modelos tabulares: sirve como linea base frente a regresion lineal, arboles de decision o gradient boosting en el mismo conjunto de datos, ya que el repositorio incluye tambien un pipeline de `LinearRegression` y un arbol de profundidad 5.
- Prototipos de interfaces de consulta de precios: en un cuaderno o demo local, el modelo puede alimentar un formulario que estime el alquiler a partir de los ocho campos, con la advertencia de que la prediccion es un precio anunciado y no un valor de mercado.
- Estudio de sesgos y calidad de datos: el hecho de que solo exista la categoria `Mumbai` en `Location` y de que haya inconsistencias de unidades en `Area_num` lo convierte en un caso practico para discutir limitaciones de datasets raspados.
- Ejercicios de despliegue de modelos tabulares: al ser un `joblib` pequeno, puede empaquetarse en una API minima con FastAPI o Flask para practicar inferencia en produccion con datos tabulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el pipeline de `LinearRegression` y un arbol de decision de profundidad 5 (con R² de 0,611) fueron experimentos adicionales del cuaderno, pero no se proporcionan metricas finales del bosque aleatorio documentado. Las metricas declaradas en los metadatos son `r2`, `mae` y `rmse`, sin valores numericos asociados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un bosque aleatorio de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: no aplica, no usa GPU.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en APIs con FastAPI o Flask, o ejecucion dentro de cuadernos Jupyter. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del bosque (200 arboles, profundidad 10) se espera una inferencia de milisegundos por fila en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iaac-maai/group3-day2-mumbairental` | Random Forest tabular | 200 arboles, profundidad 10 | No aplica | MIT | Hugging Face (0 descargas, 1 like) |
| `mumbai_rental_pipeline.joblib` (mismo repo, revision anterior) | Linear Regression tabular | No disponible | No aplica | MIT | Hugging Face (revision original) |
| Arbol de decision de profundidad 5 (experimento del cuaderno) | Decision Tree tabular | Profundidad 5, R² reportado 0,611 | No aplica | MIT | Solo en el cuaderno del curso |

No se dispone de informacion sobre otros modelos comparables publicados en la misma categoria (regresion tabular de alquileres en Mumbai) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto de entrenamiento solo contiene la categoria `Mumbai` en `Location`, por lo que el modelo no puede generalizar a otras ciudades; ademas, los datos provienen de anuncios de Magicbricks, lo que introduce sesgo de plataforma y de precios anunciados frente a precios reales de transaccion.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero el modelo puede producir predicciones poco fiables fuera de los rangos observados (area 250-14.500 ft², BHK 1-5, banos 1-6, balcones 1-5) sin advertirlo.
- Limitaciones de contexto o idioma: no hay contexto secuencial; las etiquetas y la documentacion estan en ingles. Las categorias desconocidas se codifican como vectores de ceros, lo que evita errores pero no garantiza predicciones fiables.
- Restricciones de licencia: el modelo es MIT, pero el dataset de entrenamiento es CC BY 4.0, por lo que su reutilizacion debe respetar la atribucion al autor del dataset (Harshal H, Kaggle).
- Caveats para produccion: el modelo no ofrece estimaciones de incertidumbre calibradas, no es un servicio de valoracion, no debe usarse para decisiones de elegibilidad de vivienda o concesion de prestamos, ni para valoraciones vinculantes. La unidad de `Area_num` (ft² declarados) presenta posibles anomalias de unidades mixtas no verificadas. El modelo predice precio anunciado, no valor de mercado ni precio de contrato. No se ha validado con datos frescos, por lo que su uso con precios actuales no esta respaldado.

## Enlaces

- Hugging Face: https://huggingface.co/iaac-maai/group3-day2-mumbairental
- Repositorio de entrenamiento (Group 3 Day 2): https://github.com/iaac-maai/2627-t1-aim1-g03-supervised-learning/tree/6b2a6d17af8c4d8950f12e60dc97f8b9a8d4dbc1
- Repositorio de limpieza y EDA (Day 1): https://github.com/iaac-maai/2627-t1-aim1-g03-data-cleaning-eda
- Instrucciones de la asignatura (seccion 6, model card): https://github.com/iaac-maai/ai-methods-1-2026/blob/main/Day_2/submissions/README.md#6-the-model-card
- Dataset en Kaggle: https://www.kaggle.com/datasets/harshalhonde/property-rental-listings-dataset
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
