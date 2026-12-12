# itstheryguy/aq-utah-models

## Resumen

`aq-utah-models` no es un modelo de lenguaje: es una coleccion de tres modelos de prediccion de series temporales para la calidad del aire en Utah. El autor, itstheryguy, publica en un unico repositorio de Hugging Face los "campeones" actuales de un pipeline de reentrenamiento semanal con puerta de promocion, que generan pronosticos horarios de PM2.5 (µg/m³) a 24, 48 y 72 horas vista para las estaciones de monitorizacion regulatoria del estado.

Los tres modelos cubren enfoques distintos sobre el mismo problema: LightGBM con objetivo Tweedie (un modelo por horizonte), una GRU entrenada desde cero en PyTorch que consume las ultimas 72 horas como secuencia junto con el pronostico meteorologico, y una regresion Ridge por horizonte con solo cinco entradas. Cada carpeta es un modelo pyfunc de MLflow, lo que permite cargarlo y predecir directamente con `mlflow.pyfunc.load_model`.

La relevancia practica esta en el caso de uso: pronostico operativo de contaminacion por particulas con datos abiertos (OpenAQ, EPA AirData, Open-Meteo) y una evaluacion honesta contra la persistencia como linea base. El repositorio pesa 0,0 GB y no contiene pesos en formato safetensors ni GGUF, sino artefactos de MLflow y joblib.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos independientes: LightGBM (gradient boosting, objetivo Tweedie), GRU en PyTorch y Ridge regression |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 72 horas en la GRU y features tabulares por estacion-hora |
| Tipos de cuantizacion | no disponible (no procede para estos modelos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | artefactos MLflow pyfunc (MLmodel + `artifacts/` + `code/`), con modelos LightGBM y joblib; no hay safetensors ni GGUF |
| Horizontes de prediccion | 24, 48 y 72 horas |
| Variable objetivo | PM2.5 horario en µg/m³ |
| Cobertura geografica | 26 estaciones de Utah |
| Volumen de entrenamiento | ~635.000 estacion-hora desde 2024-01-22 |
| Pipeline | time-series-forecasting |

## Arquitectura y entrenamiento

El repositorio agrupa tres aproximaciones con sesgos inductivos muy distintos. LightGBM entrena un modelo gradient-boosted por horizonte con objetivo Tweedie, adecuado para una variable no negativa con masa en cero y cola larga como el PM2.5. La GRU se entrena desde cero en PyTorch tomando las ultimas 72 horas como secuencia, concatenando el pronostico meteorologico y emitiendo tres salidas simultaneas (24, 48 y 72 horas). La regresion Ridge usa solo cinco entradas por horizonte: PM2.5 actual, media de PM2.5 de 24 horas, inversion termica prevista, viento y precipitacion.

Las features provienen de la tabla `gold_features` del proyecto, una fila por estacion-hora: PM2.5 y NO₂ recientes, estadisticos moviles, una media regional, variables de calendario y pronosticos meteorologicos tal como se emitieron 1-3 dias antes (Open-Meteo, modelo `gfs_seamless`), incluido un proxy de inversion termica valle-menos-cordillera. Los datos de entrenamiento arrancan el 2024-01-22 con historico de AirNow via OpenAQ (excluyendo las horas retiradas por la revision de calidad de la EPA en AirData), seguido del feed en vivo de Utah DAQ y de los pronosticos de Open-Meteo recuperados con la API de ejecuciones previas. No hay RLHF ni ajuste por preferencias: el ciclo de vida es un reentrenamiento semanal con una puerta de promocion basada en error absoluto medio sobre los 28 dias mas recientes con etiquetas, un conjunto que ni la version nueva ni el campeon anterior han visto.

## Capacidades

- Pronostico horario de PM2.5 a 24, 48 y 72 horas para 26 estaciones de Utah.
- Prediccion por lotes: los modelos se ejecutan en batch cada pocas horas y publican resultados en el dataset `itstheryguy/aq-utah-forecasts`.
- Carga estandarizada via MLflow pyfunc, con firma de entrada `station_id`, `hour_utc` y salidas `pred_t24`, `pred_t48`, `pred_t72`.
- Aprovechamiento de pronosticos meteorologicos tal como se emitieron, evitando fuga de informacion futura.
- Modelado explicito de inversion termica como proxy de estancamiento atmosferico.
- Tres alternativas con distinto coste y robustez: LightGBM para rendimiento tabular, GRU para dependencia temporal, Ridge como linea base interpretable.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Pronostico operativo de calidad del aire: ejecutar el lote cada pocas horas sobre la tabla `gold_features` y publicar las predicciones a 24-72 horas para avisos publicos y gestores de salud ambiental.
- Sistemas de alerta temprana para poblaciones sensibles: con MAE de 2-2,5 µg/m³ en el gate de promocion, el modelo permite anticipar episodios moderados de particulas con un dia o dos de antelacion, aunque no picos extremos.
- Planificacion de actividad al aire libre: integrar las predicciones en una app o panel que recomiende ventanas horarias de menor exposicion en funcion del pronostico por estacion.
- Investigacion en series temporales ambientales: usar los tres modelos como baselines comparables (boosting, recurrente y lineal) sobre el mismo conjunto de features y el mismo esquema de evaluacion.
- Docencia y prototipado de MLOps: el repositorio ilustra un ciclo completo de reentrenamiento semanal, puerta de promocion y publicacion de campeones con MLflow pyfunc.
- Analisis de sensibilidad meteorologica: la version Ridge con cinco entradas permite cuantificar de forma interpretable el peso de la inversion termica, el viento y la precipitacion en el PM2.5 previsto.
- Validacion de pipelines de datos abiertos: servir como prueba de humo para verificar la integridad de las ingestas de OpenAQ, EPA AirData y Open-Meteo antes de desplegar modelos mas costosos.

## Benchmarks y rendimiento

Puerta de promocion de las versiones actuales (MAE en µg/m³ sobre los 28 dias mas recientes con etiquetas):

| Modelo | Version | Entrenado hasta | 24 h | 48 h | 72 h | Persistencia 24 h | 48 h | 72 h |
|---|---|---|---|---|---|---|---|---|
| lightgbm | v8 | 2026-10-27 | 2,16 | 2,32 | 2,52 | 3,12 | 3,65 | 4,06 |
| gru | v6 | 2026-10-13 | 1,98 | 2,07 | 2,29 | 2,74 | 3,20 | 3,48 |
| linear | v9 | 2026-11-03 | 2,77 | 3,00 | 3,29 | 3,26 | 3,91 | 4,29 |

Backtest (entrenado hasta octubre de 2025, evaluado de noviembre de 2025 a octubre de 2026), MAE en µg/m³, todas las estaciones:

| Modelo | 24 h | 48 h | 72 h | Invierno 72 h | Verano 72 h |
|---|---|---|---|---|---|
| Persistencia | 3,30 | 3,80 | 4,07 | 5,20 | 4,89 |
| LightGBM | 2,50 | 2,66 | 2,80 | 3,19 | 3,74 |
| GRU | 2,57 | 2,67 | 2,78 | 3,05 | 3,70 |
| Ridge, 5 entradas | 2,78 | 3,02 | 3,11 | 4,00 | 3,84 |

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; los tres modelos son ligeros y caben en CPU. La GRU es la unica que usa PyTorch y puede ejecutarse en GPU o CPU sin requisitos relevantes.
- GPU recomendadas: ninguna imprescindible. Cualquier GPU consumer moderna acelera la inferencia de la GRU, pero el cuello de botella real es la preparacion de features.
- GPU consumer: si, cabe en cualquier GPU consumer e incluso en un portatil sin GPU dedicada.
- Despliegue: MLflow pyfunc como via nativa (`mlflow.pyfunc.load_model`); los artefactos LightGBM y Ridge pueden exportarse a otros entornos. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica ejecucion en batch cada pocas horas, no inferencia interactiva.

## Comparativa con modelos similares

| Modelo | Tipo | Horizontes | MAE 72 h (backtest) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRU (este repo) | Red recurrente | 24/48/72 h | 2,78 | MIT | Hugging Face |
| LightGBM (este repo) | Gradient boosting | 24/48/72 h | 2,80 | MIT | Hugging Face |
| Ridge (este repo) | Regresion lineal | 24/48/72 h | 3,11 | MIT | Hugging Face |
| Persistencia | Linea base naive | 24/48/72 h | 4,07 | no aplica | no aplica |

No se dispone de comparacion con otros modelos publicos de pronostico de PM2.5 en la informacion proporcionada; los unicos terminos de comparacion son internos y la linea base de persistencia.

## Limitaciones y advertencias

- Los picos no se predicen: en horas con PM2.5 ≥ 35,5 µg/m³ todos los modelos, incluida la persistencia, se desvian unos 30-35 µg/m³, casi siempre por defecto. El humo de incendios y fuegos artificiales de fuera de la region no aparece en las features.
- Las etiquetas de los ultimos meses son provisionales: la revision de calidad de la EPA llega con unos seis meses de retraso, lo que introduce ruido en la evaluacion reciente.
- Entrenado exclusivamente con monitores de Utah; no es un pronostico oficial ni extrapolable a otras regiones sin reentrenamiento.
- Cobertura limitada a 26 estaciones y a PM2.5 horario; no predice otros contaminantes ni escalas subhorarias.
- Dependencia de la disponibilidad y calidad de OpenAQ, Utah DAQ y Open-Meteo; una interrupcion del feed degrada las predicciones.
- Licencia MIT, permisiva para uso comercial, pero sin garantias implicitas sobre la exactitud de las predicciones.
- El repositorio no contiene pesos en formatos estandar de inferencia (safetensors, GGUF); requiere el entorno MLflow y las dependencias del proyecto para cargar los modelos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/itstheryguy/aq-utah-models
- Dataset de pronosticos publicados: https://huggingface.co/datasets/itstheryguy/aq-utah-forecasts
- Space de pronostico Utah PM2.5: https://huggingface.co/spaces/itstheryguy/aq-utah
- Codigo y diseno del proyecto: https://github.com/itstheryguy/aq_utah_project
