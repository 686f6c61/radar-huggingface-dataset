# dronefreak/OpenSTL-weather_uv10_mau_cos_ep50

## Resumen

OpenSTL-weather_uv10_mau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MAU (Motion-Aware Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por video que pronostica las componentes u y v del viento a 10 metros sobre la superficie, a partir de 12 horas de observaciones y generando las 12 horas siguientes. El repositorio es un espejo no oficial del peso original `weather_uv10_mau_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo opera sobre la rejilla de WeatherBench a 5.625 grados, con una resolucion espacial de 32 x 64 celdas y 2 canales (viento zonal y meridional). Con solo 5,46 millones de parametros y 39,6 GFLOPs por inferencia, es un modelo muy ligero pensado para experimentacion y benchmarking de metodos de prediccion espacio-temporal, no para produccion meteorologica operativa.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para comparar tecnicas de forecasting espacio-temporal (SimVP, PredRNN, PhyDNet, MAU, etc.) sobre un dataset estandar de ciencias del clima. La licencia Apache-2.0 facilita su reutilizacion, aunque los datos de entrenamiento derivados de ERA5 tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), red convolucional espacio-temporal para prediccion de video |
| Parametros totales | 5.458.444 (5,46 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales (12 horas) y salida de 12 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors y PyTorch .pth, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

Otros datos tecnicos: forma de entrada 12 x 2 x 32 x 64, forma de salida 12 x 2 x 32 x 64, 39,6 GFLOPs, 233 FPS segun la documentacion de OpenSTL.

## Arquitectura y entrenamiento

MAU (Motion-Aware Unit) es una arquitectura convolucional para prediccion de video que modela explicitamente el movimiento entre fotogramas consecutivos mediante unidades de atencion al movimiento, en lugar de tratar la dimension temporal como una pila de convoluciones 3D genericas. OpenSTL incluye una reimplementacion propia de este metodo, originalmente propuesto por otro grupo de investigacion, por lo que la atribucion academica debe hacerse tambien a sus autores originales.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate de tipo coseno sobre WeatherBench a 5.625 grados, un dataset de reanalisis ERA5 del Servicio de Cambio Climatico de Copernicus (Rasp et al., JAMES 2020) remuestreado a esa rejilla. La tarea es forecasting determinista de 12 a 12 horas de las componentes u/v del viento a 10 m. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5, ni si hubo tecnicas de refinamiento posteriores como RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Prediccion espacio-temporal determinista de campos de viento a 10 m (componentes u y v) sobre rejilla 32 x 64.
- Forecasting a horizonte fijo de 12 horas a partir de 12 horas de observaciones.
- Modelado de movimiento entre fotogramas mediante unidades de atencion al movimiento (MAU).
- Inferencia rapida: 233 FPS y 39,6 GFLOPs, adecuada para barridos de hiperparametros y experimentacion.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision general; su unica modalidad es la prediccion de video meteorologico.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Benchmarking de metodos espacio-temporales: usar este checkpoint como referencia MAU sobre WeatherBench 5.625 grados para comparar MSE, MAE y RMSE frente a SimVP, PredRNN, PhyDNet u otros metodos de OpenSTL en las mismas condiciones.
- Reproduccion de resultados academicos: cargar el peso con `openstl_hub.load_openstl` y verificar las metricas publicadas (MSE 1.9001, MAE 0.9194, RMSE 1.3784) para validar pipelines de evaluacion propios.
- Prototipado de downscaling y post-proceso meteorologico: emplear las predicciones de viento a 10 m como entrada de modelos de correccion de sesgo o de interpolacion espacial antes de alimentar modelos de mayor resolucion.
- Educacion e investigacion en ciencias del clima: estudiar el comportamiento de unidades de atencion al movimiento en series temporales geofisicas con un modelo de solo 5,46 M de parametros que cabe en cualquier GPU.
- Generacion de baselines en competiciones o retos de forecasting: servir como suelo de rendimiento rapido y barato antes de probar arquitecturas mas pesadas.
- Experimentacion con tecnicas de compresion y cuantizacion: al ser un modelo pequeno, es un banco de pruebas ideal para medir el impacto de cuantizaciones en tareas de regresion espacio-temporal.
- Integracion en pipelines de investigacion sobre ERA5: alimentar el modelo con recortes de reanalisis para estudiar la sensibilidad del pronostico a distintas ventanas de entrada.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 5,46 M | 39,6 G | 233 | 1.9001 | 0.9194 | 1.3784 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeno, dado el tamano de 5,46 M de parametros y entradas de 12 x 2 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 2080 o incluso una GTX 1650 pueden ejecutar el modelo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), carga mediante `openstl_hub.py` y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: 233 FPS segun la documentacion de OpenSTL, lo que equivale a unos 4,3 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos de OpenSTL (SimVP, PredRNN, PhyDNet, ConvLSTM) sobre esta misma configuracion, por lo que no es posible construir una comparativa numerica fiable. Como referencia cualitativa:

| Modelo | Parametros | Contexto temporal | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 5,46 M | 12 -> 12 h | Viento u/v 10 m, WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otros metodos OpenSTL | no disponible | 12 -> 12 h | misma tarea | Apache-2.0 | GitHub OpenSTL |
| Modelos operativos tipo GraphCast o Pangu | orden de millones a miles de millones | multiples horizontes | forecasting global multi-variable | varía | publicaciones y repos propios |

La comparacion con modelos operativos de gran escala no es directa: este checkpoint es una pieza de benchmark a rejilla gruesa, no un sistema de pronostico operativo.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso operativo ni para toma de decisiones meteorologicas reales.
- Resolucion espacial muy gruesa (5.625 grados), inadecuada para pronostico local o regional.
- Horizonte fijo de 12 horas y ventana de entrada fija de 12 horas; no admite contextos variables sin reentrenamiento.
- Dominio limitado a las componentes u/v del viento a 10 m; no predice temperatura, precipitacion ni otras variables.
- Riesgo de deriva y acumulacion de error en horizontes largos, comun en modelos autoregresivos o de forecasting determinista.
- Sesgos inhererentes a ERA5 y a WeatherBench: la rejilla gruesa y el reanalisis introducen sesgos sistematicos que el modelo reproduce.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos ERA5 derivados de Copernicus tienen sus propias condiciones que pueden restringir ciertos usos.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y no garantiza soporte ni actualizaciones.
- No se han re-evaluado las metricas tras la conversion a safetensors; solo se verifico la equivalencia bit-exacta y la carga estricta.
- No dispone de cuantizaciones publicadas ni de formatos optimizados para despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_mau_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
