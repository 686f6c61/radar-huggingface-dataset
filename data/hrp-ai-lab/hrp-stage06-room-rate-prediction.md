# HRP-AI-Lab/HRP-Stage06-Room-Rate-Prediction

## Resumen

HRP Stage06 Room Rate Prediction es un modelo de regresión tabular publicado por HRP-AI-Lab que predice el precio sugerido por noche (`suggested_price_per_night`) para una fecha concreta a partir de 37 variables de entrada. No es una red neuronal ni un transformer: es un pipeline de scikit-learn (versión 1.8.0) basado en regresión polinómica de grado 2 entrenado sobre datos sintéticos de tarifas hoteleras, serializado en formato joblib (`models/final_model.joblib`).

El modelo se enmarca en un proyecto de soporte a la decisión para pricing hotelero (HRP) y corresponde a la etapa 06 del pipeline. Su relevancia es acotada: sirve como referencia reproducible de un experimento de regresión sobre datos sintéticos, no como componente listo para producción. El propio autor lo etiqueta como SYNTHETIC / DEMO_ONLY y advierte de que no modifica tarifas reales de forma automática.

La salida se expresa en USD, moneda que describe el modelo sintético de entrenamiento y no la moneda del proyecto operativo HRP. El repositorio ocupa 0.0 GB, no tiene descargas registradas y cuenta con 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion polinomica de grado 2 (pipeline `polynomial_regression_degree_2` de scikit-learn, ajustado con todas las features) |
| Parametros totales | No disponible (modelo clasico de scikit-learn; no aplica el concepto de parametros de red neuronal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada tabular de 37 columnas; no hay ventana de contexto) |
| Tipos de cuantizacion | No disponible (serializacion joblib; no hay cuantizacion GGUF/AWQ/GPTQ) |
| Idiomas soportados | Arabe (ar) e ingles (en), segun los metadatos |
| Licencia | No disponible |
| Formato de pesos | joblib (`models/final_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn con expansion polinomica de grado 2 seguida de regresion, ajustado sobre las 37 columnas de features del dataset. No hay arquitectura de red neuronal, mecanismos de atencion ni capas recurrentes; la inferencia se ejecuta con la logica original en `src/predict.py`. Los metadatos de features se documentan en `models/model_metadata.json`.

El entrenamiento se realizo sobre el dataset sintetico `AL-mozahem/HRP-Stage06-Synthetic-Room-Rates`, con particion cronologica de 12.600 muestras de entrenamiento, 2.700 de validacion y 2.700 de test. La version publica elimina identificadores de seguimiento no usados como features y conserva las 37 columnas de features, la fecha y la variable objetivo. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo de regresion tabular.

## Capacidades

- Prediccion de tarifa por noche (`suggested_price_per_night`) en USD para una fecha dada, a partir de 37 variables tabulares.
- Regresion tabular con tratamiento de fecha como entrada; el rendimiento se reporta sobre una particion cronologica.
- Soporte de escenarios what-if cambiando las features de entrada y reevaluando el pipeline.
- Etiquetado multilingue en metadatos (ar, en) referido a la documentacion y al dataset, no a procesamiento de lenguaje natural.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, function calling ni razonamiento multi-paso: es exclusivamente un regresor numerico.
- Uso como componente de soporte a la decision, no como automatizacion de cambios de precio.

## Casos de uso

- Prototipo de motor de tarifas para un PMS hotelero: el modelo recibe las 37 features de una fecha y devuelve un precio sugerido en USD que un revenue manager revisa antes de aplicarlo, gracias a su salida numerica unica y a la reproducibilidad del pipeline joblib.
- Evaluacion comparativa de modelos tabulares: sirve como linea base de regresion polinomica de grado 2 frente a gradient boosting o redes tabulares, con metricas MAE, RMSE, MAPE y R² ya documentadas.
- Docencia y formacion en pipelines de scikit-learn: el repositorio incluye `requirements_inference.txt`, `example_inference.py` y `src/predict.py`, lo que permite reproducir de principio a fin un pipeline completo de entrenamiento e inferencia.
- Simulacion de escenarios de ocupacion y temporada: variando features de calendario y ocupacion se obtienen curvas de tarifa sugerida que ayudan a discutir politicas de precio sin tocar datos reales.
- Integracion en notebooks de analisis: la carga del joblib en entornos compatibles con scikit-learn 1.8.0 permite tabular predicciones sobre lotes de fechas para estudios de sensibilidad.
- Demostracion interactiva via cuaderno de Colab con Gradio, tal como indica el autor, para presentar el comportamiento del modelo a perfiles no tecnicos con controles sobre las variables de entrada.

## Benchmarks y rendimiento

Metricas registradas por el autor sobre la particion de test del dataset sintetico original:

| Metrica | Valor |
|---|---|
| MAE | 8,6243 USD |
| RMSE | 10,7890 USD |
| MAPE | 5,37 % |
| R² | 0,8785 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las metricas proceden del experimento sintetico original y no han sido validadas de forma independiente sobre precios hoteleros reales.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline de scikit-learn serializado en joblib, de tamano inferior a 1 GB; no requiere GPU.
- VRAM estimada: 0 GB para ejecucion en CPU; si se fuerza GPU, la gestion depende de la libreria de scikit-learn, no del modelo.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para inferencia por lotes de cientos o miles de filas.
- Cabe en cualquier equipo consumer, incluidos portatiles modestos.
- Opciones de despliegue: script de Python con `joblib.load` y la logica de `src/predict.py`, servicio HTTP envolviendo el pipeline, o cuaderno de Colab con Gradio para demostraciones. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias: entorno Python compatible con scikit-learn 1.8.0, instalable mediante `requirements_inference.txt`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada, por lo que no se puede construir una tabla comparativa fiable con alternativas de la misma categoria (regresion tabular para pricing hotelero).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HRP-Stage06-Room-Rate-Prediction | No aplica (scikit-learn) | No aplica (37 features) | MAE 8,6243 USD; R² 0,8785 en test sintetico | No disponible | Hugging Face |
| Alternativas de regresion tabular | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Datos sinteticos: el entrenamiento usa tarifas hoteleras simuladas y el propio autor lo marca como SYNTHETIC / DEMO_ONLY; no hay validacion sobre precios reales.
- La salida en USD corresponde al modelo sintetico de entrenamiento, no a la moneda del proyecto operativo HRP.
- No modifica tarifas de hotel automaticamente: es soporte a la decision y requiere revision humana.
- Riesgo de fuga temporal: no se deben introducir como entrada datos futuros en una instantanea de pricing pasada, segun la advertencia del autor.
- Licencia no disponible; antes de cualquier uso comercial es necesario contactar con el autor para conocer las condiciones.
- La model page no asume widget de inferencia directo; la demostracion interactiva se plantea mediante un cuaderno de Colab con Gradio.
- Seguridad en la carga: solo se deben cargar ficheros joblib de fuentes de confianza, dado que la deserializacion puede ejecutar codigo arbitrario.
- Compatibilidad de version: el pipeline requiere scikit-learn 1.8.0; cambios de version mayor pueden romper la serializacion.
- Sin validacion independiente: MAE, RMSE, MAPE y R² proceden del experimento original y no han sido replicados por terceros.
- Sin sesgos documentados en la informacion disponible; al tratarse de datos sinteticos, el comportamiento fuera de la distribucion de entrenamiento es impredecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HRP-AI-Lab/HRP-Stage06-Room-Rate-Prediction
- Dataset de entrenamiento: https://huggingface.co/datasets/AL-mozahem/HRP-Stage06-Synthetic-Room-Rates
- Ficheros relevantes dentro del repositorio: `models/final_model.joblib`, `models/model_metadata.json`, `src/predict.py`, `example_inference.py`, `requirements_inference.txt`
- Paper, blog, repositorio adicional o demo publica: no disponibles en la informacion proporcionada
