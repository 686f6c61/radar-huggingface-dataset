# Hazuk1/Neu-Regression

## Resumen

Neu-Regression (NeuRegressor) es un modelo tabular de código abierto desarrollado por Chi-SquareLab (publicado en Hugging Face bajo el usuario Hazuk1) para regresión tabular con estimación de cuantiles condicionales. Con 4,40 millones de parámetros, emplea un transformer con bucles (looped transformer) compartido entre pasadas y aprendizaje en contexto (in-context learning) para predecir la media condicional y cuantiles arbitrarios de un objetivo numérico a partir de filas etiquetadas.

El modelo resuelve el problema de regresión tabular sin reentrenamiento: `fit` prepara las filas etiquetadas y los pesos preentrenados permanecen fijos; en inferencia, las filas de consulta atienden a las filas etiquetadas mediante atención. Fue entrenado durante 500.000 pasos y se distribuye como un único fichero de pesos PyTorch (`neu-regression.pt`, 17,71 MB) con licencia BSD 3-Clause.

Su relevancia práctica reside en la predicción de intervalos (por ejemplo, mediana y percentil 90 para ventanas de entrega), el bajo coste de cómputo (funciona en CPU) y su posición en rankings no oficiales de regresión tabular: puesto 14/44 en BeyondArena core2k (Elo 1270,5) y puesto 22/111 en TabArena v0.1 (Elo 1947,7).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con tres bloques Transformer compartidos y mecanismo EvokeAttention entre pasadas |
| Parámetros totales | 4,40 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del número de filas etiquetadas en la tabla, sin cifra publicada) |
| Tipos de cuantización | No disponible; el lanzamiento incluye un checkpoint de 500K en `neu-regression.pt` (17,71 MB) |
| Idiomas soportados | No disponible (modelo tabular, sin capacidades de lenguaje natural) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Neu es un transformer en bucle (looped transformer). La tabla se codifica una vez y, en cada pasada por los tres bloques Transformer compartidos, las filas de consulta atienden a las filas etiquetadas. Entre pasadas, EvokeAttention combina la representación inicial de cada fila con seis salidas de las capas de atención y feed-forward (siete estados en total). La pasada final envía el estado H3 a la cabeza de regresión, que produce 999 cuantiles entre 0,001 y 0,999 en pasos de 0,001. `predict` aproxima la media condicional promediando esos 999 cuantiles y `predict_quantiles` devuelve una columna por probabilidad solicitada, en unidades del objetivo original.

El modo de cómputo se controla con `thinking`: `"instant"` ejecuta una sola pasada por los bloques compartidos; `"max"` (por defecto) ejecuta ocho pasadas. El número de estimadores (`n_estimators`) también es configurable: el ejemplo usa 1 vista y el valor por defecto de la evaluación es un ensamble de 8 vistas. Chi-SquareLab entrenó el modelo durante 500.000 pasos. No se han publicado en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Regresión tabular: estimación de la media condicional de un objetivo numérico a partir de filas etiquetadas.
- Regresión cuantílica: predicción de 999 cuantiles (0,001 a 0,999) en una sola pasada final, lo que permite construir intervalos de predicción y estimar medianas y percentiles.
- Aprendizaje en contexto: `fit` fija las filas etiquetadas sin modificar los pesos preentrenados.
- Soporte de valores faltantes en las características (tanto en entrenamiento como en inferencia).
- Manejo de columnas categóricas mediante `categorical_features` (códigos enteros en DataFrame o índices de columna en arrays).
- Modos de razonamiento configurables: `thinking="instant"` (una pasada) frente a `thinking="max"` (ocho pasadas).
- Ensamblado configurable con `n_estimators` (por defecto 8 vistas).
- Ejecución en CPU o GPU (`device="auto"` selecciona CUDA si está disponible).
- No dispone de soporte de tool calling, función calling, agentes ni capacidades de lenguaje natural o visión.

## Casos de uso

- Predicción de ventanas de entrega: a partir de un histórico de entregas etiquetadas, `predict_quantiles` con cuantiles [0,1; 0,5; 0,9] permite estimar la mediana del tiempo de tránsito y el percentil 90 para planificar una ventana de entrega con cobertura nominal del 80 %.
- Estimación de precios o costes con bandas de incertidumbre: usar los cuantiles 0,1 y 0,9 como intervalo de confianza en presupuestos de proyectos o valoraciones inmobiliarias, sin reentrenar ante cambios de datos.
- Predicción de demanda o consumo con intervalos: en series agregadas en tablas (por ejemplo, consumo por región y mes), estimar la media condicional y el percentil 90 para dimensionar stock o capacidad con margen de seguridad.
- Modelado de riesgo numérico: estimar la pérdida esperada (media) y escenarios adversos (cuantil 0,95) en tablas internas de clientes u operaciones, con datos faltantes tolerados.
- Prototipado rápido en ciencia de datos: sustituir un baseline de árboles por una regresión cuantílica directamente desde el fichero `.pt` sin ciclo de entrenamiento, útil para explorar el comportamiento de un conjunto de datos en CPU.
- Predicción en entornos con restricciones de cómputo: 4,40 M de parámetros y 17,71 MB de pesos permiten desplegar en contenedores sin GPU, por ejemplo en pipelines de ETL donde se estima un objetivo numérico por lote de filas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a rankings no oficiales de regresión, reproducidos por el autor en una instantánea congelada del leaderboard de TabArena y con Elo calculado de forma independiente por benchmark. La comparación se realizó con RMSE, ponderando los conjuntos de datos por igual. En BeyondArena la referencia de 1000 puntos es XGBoost; en TabArena, RandomForest. Se usaron 8 miembros de ensamble, 8 pasadas y semilla 0.

| Benchmark | Conjuntos de datos | Splits oficiales | Puesto | Elo |
|---|---:|---:|---:|---:|
| BeyondArena core2k | 44 | 554 | 14 / 44 | 1270,5 |
| TabArena v0.1 | 13 | 222 | 22 / 111 | 1947,7 |

No se han publicado en la información disponible resultados individuales por tarea (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo tabular).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 4,40 M de parámetros y 17,71 MB de pesos, el modelo es viable en CPU (el ejemplo de la model card se ejecutó en CPU).
- GPU recomendadas: no hay recomendaciones específicas publicadas; por tamaño, cualquier GPU consumer con CUDA es suficiente (la configuración por defecto `device="auto"` usa CUDA si está disponible).
- Cabe en GPU consumer: sí, con margen amplio; el único requisito práctico es tener CUDA disponible para acelerar.
- Opciones de despliegue: la librería propia Neu (PyTorch ≥ 2.5, NumPy, pandas, scikit-learn ≥ 1.6 y huggingface_hub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular de este tipo.
- Latencia y throughput estimados: no disponibles; el único dato publicado es una ejecución en CPU del ejemplo con 256 filas de entrenamiento que devolvió, para la última fila, media 13,72, mediana 13,78 e intervalo nominal del 80 % [12,14; 15,21].

## Comparativa con modelos similares

No hay comparativas detalladas con modelos concretos en la información disponible más allá de las referencias de los leaderboards. La tabla siguiente resume los datos publicados y marca como no disponible el resto.

| Modelo | Parámetros | Contexto | Rendimiento en regresión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu-Regression (Hazuk1) | 4,40 M | No disponible | BeyondArena core2k: puesto 14/44 (Elo 1270,5); TabArena v0.1: puesto 22/111 (Elo 1947,7) | BSD 3-Clause | Hugging Face + GitHub |
| XGBoost (referencia BeyondArena) | No disponible | No aplica | Referencia de 1000 puntos en BeyondArena | No disponible | No disponible |
| RandomForest (referencia TabArena) | No disponible | No aplica | Referencia de 1000 puntos en TabArena | No disponible | No disponible |
| Neu-Classification (Hazuk1) | No disponible | No disponible | No disponible (modelo de clasificación, no de regresión) | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo hace regresión tabular: no genera texto, código ni respuestas conversacionales, y no dispone de soporte de tool calling.
- Requiere objetivos numéricos finitos por fila etiquetada; las características admiten valores faltantes, pero el objetivo no.
- Las columnas de inferencia deben mantener el mismo orden que en `fit`; los cambios de esquema invalidan la predicción.
- Las columnas categóricas codificadas como enteros deben declararse explícitamente en `categorical_features`; si se omiten, el modelo las tratará como numéricas.
- Los resultados de BeyondArena y TabArena son rankings no oficiales y estimaciones propias del autor; las tablas del leaderboard excluyen entradas imputadas y las puntuaciones solo son comparables dentro de un mismo leaderboard.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento, idiomas ni comportamiento fuera de distribución.
- `predict` aproxima la media condicional promediando 999 cuantiles, no mediante una cabeza específica de media; la precisión de la media depende de esa aproximación.
- La licencia BSD 3-Clause permite uso comercial con atribución y sin endoso del nombre del titular; el código de terceros adaptado conserva sus términos originales.
- El ejemplo de la model card verifica el SHA-256 del checkpoint (`504a53fb66f62006dc4b2934e75f1e69f43a740de30f28cec10c32c575df3607`); usar otro fichero o versión puede provocar fallos de carga.

## Enlaces

- Hugging Face: https://huggingface.co/Hazuk1/Neu-Regression
- Neu-Classification: https://huggingface.co/Hazuk1/Neu-Classification
- Fichero de pesos: https://huggingface.co/Hazuk1/Neu-Regression/resolve/main/neu-regression.pt?download=true
- Chi-SquareLab: https://chi-squarelab.github.io/
- Código fuente (commit 3f158955e80c94269cee918bc91b851aaf1a51e0): https://github.com/MiyagiHazuki/Neu/tree/3f158955e80c94269cee918bc91b851aaf1a51e0
- EvokeAttention (attention.py): https://github.com/MiyagiHazuki/Neu/blob/3f158955e80c94269cee918bc91b851aaf1a51e0/src/model/attention.py#L260
- Leaderboard de TabArena (instantánea congelada): https://huggingface.co/spaces/TabArena/leaderboard/tree/97c2070a61f36fdd1ab0dfbabefd9784554904fa
