# dronefreak/OpenSTL-weather_r_tau_cos_ep50

## Resumen

OpenSTL-weather_r_tau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo TAU (Temporal Attention Unit) dentro del framework OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por video orientado a forecasting meteorologico, concretamente a predecir 12 horas de humedad relativa a partir de las 12 horas anteriores sobre la reticula de 5.625 grados de WeatherBench.

El repositorio es un espejo no oficial del peso original `weather_r_tau_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un `config.json` con los hiperparametros y un cargador (`openstl_hub.py`). El modelo tiene 12,22 millones de parametros, opera sobre tensores de forma 12 x 1 x 32 x 64 (entrada) y 12 x 1 x 32 x 64 (salida), y fue entrenado durante 50 epocas con schedule coseno.

Su relevancia es la de un baseline reproducible y ligero para experimentos de prediccion climatica a corto plazo: cabe en cualquier GPU consumer, se ejecuta a cientos de FPS y sirve como referencia cuantitativa (MSE 31.831, MAE 3.818, RMSE 5.642) frente a metodos mas costosos. La licencia Apache-2.0 del codigo OpenSTL facilita su reutilizacion, aunque los datos de entrenamiento (ERA5) tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional espacio-temporal con atencion temporal |
| Parametros totales | 12.228.257 (12,22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-exacta) y .pth original de PyTorch |
| Framework | PyTorch, OpenSTL v0.3.0, timm <= 0.6.11 |
| Forma de entrada | 12 x 1 x 32 x 64 (T x C x H x W) |
| Forma de salida | 12 x 1 x 32 x 64 |
| Resolucion espacial | 5.625 grados (reticula 32 x 64) |
| FLOPs | 6,70 G |
| FPS | 511 |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

TAU combina capas convolucionales para modelar la estructura espacial de cada fotograma con una unidad de atencion temporal que agrega informacion a lo largo del eje de tiempo. El modelo recibe una secuencia de 12 mapas de humedad relativa (un canal, reticula 32 x 64) y produce los 12 mapas siguientes, es decir, un horizonte de 12 horas con paso horario. El checkpoint se entreno durante 50 epocas con un schedule de learning rate coseno, segun los hiperparametros registrados en el `config.json` reconstruido a partir del log de entrenamiento.

Los datos proceden de WeatherBench (Rasp et al., JAMES 2020), una version regrillada del reanalysis ERA5 del Copernicus Climate Change Service, en su variante de 5.625 grados. No se documenta en la informacion disponible el numero exacto de muestras de entrenamiento ni si se aplicaron tecnicas de regularizacion adicionales mas alla del schedule coseno. El checkpoint es una copia bit-exacta del peso oficial: el autor del espejo verifico la carga estricta con OpenSTL v0.3.0 y un forward en CPU, pero no reevaluo las metricas.

## Capacidades

- Prediccion espacio-temporal de campos de humedad relativa a 12 horas vista, con resolucion de 5.625 grados.
- Generacion de secuencias de 12 fotogramas de salida a partir de 12 de entrada, con un solo canal fisico.
- Inferencia rapida: 511 FPS y 6,70 GFLOPs por muestra, adecuada para barridos de hiperparametros y experimentos a gran escala.
- Carga estricta y reproducible mediante `openstl_hub.load_openstl`, que reconstruye el objeto de metodo y los argumentos desde el log.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente numerico de vision.
- No dispone de modo thinking, vision generica, audio ni ninguna capacidad de proposito general.

## Casos de uso

- Baseline en investigacion de prediccion climatica: sirve como referencia ligera contra la que comparar metodos mas costosos (Transformers espacio-temporales, modelos fisicos hibridos) sobre el mismo split de WeatherBench 5.625 grados.
- Prototipado rapido de pipelines de forecasting: al ejecutarse a 511 FPS en una sola GPU, permite iterar sobre preprocesado, normalizacion y metricas sin cuellos de botella de computo.
- Educacion y divulgacion: el par entrada/salida de 12 x 1 x 32 x 64 y el GIF comparativo facilitan explicar visualmente que hace un modelo de prediccion espacio-temporal.
- Validacion de infraestructura de despliegue: su tamano (0,1 GB) y su forward en CPU permiten probar integraciones con OpenSTL, safetensors y servicios de inferencia antes de escalar a modelos mayores.
- Generacion de datos sinteticos de humedad para pruebas de sistemas de asimilacion o de downscaling, siempre que se validen contra ERA5 antes de usarlos en produccion.
- Reproducibilidad de resultados publicados: al ser una copia bit-exacta del peso oficial, permite replicar las metricas del paper de OpenSTL sin depender de la disponibilidad del release original.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no reevaluados por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,22 M | 6,70 G | 511 | 31.831 | 3.818 | 5.642 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split, ni desglose por horizonte de prediccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precision de entrenamiento; el modelo completo ocupa unos 49 MB en float32 (12,22 M parametros x 4 bytes).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU para inferencia por lotes pequenos.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 511 FPS segun la documentacion de OpenSTL; el autor verifico un forward en CPU, pero no publica latencias medidas en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos (PredRNN, SimVP, ConvLSTM, SwinLSTM, etc.) sobre el mismo split de WeatherBench 5.625 grados para humedad relativa, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa, TAU pertenece a la misma familia de metodos de OpenSTL que SimVP, ambos del mismo grupo de investigacion, y comparte con ellos el enfoque de bajo coste computacional frente a arquitecturas basadas en Transformers.

| Modelo | Parametros | Contexto | MSE (WeatherBench 5.625, humedad) | Licencia |
|---|---|---|---|---|
| OpenSTL TAU (este) | 12,22 M | 12 -> 12 pasos | 31.831 | Apache-2.0 |
| Otros metodos OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de un solo canal y una sola variable (humedad relativa); no predice temperatura, presion, viento ni otras variables de ERA5.
- Resolucion espacial gruesa (5.625 grados, reticula 32 x 64): no apta para prediccion regional o local sin downscaling posterior.
- Horizonte fijo de 12 horas; no admite ventanas de contexto variables ni prediccion autoregresiva mas alla de ese horizonte sin reencadenar salidas y acumular error.
- Es un espejo no oficial: el autor declara no estar afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido reevaluadas.
- Los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service), cuyas condiciones de uso pueden restringir determinados usos comerciales aunque el codigo sea Apache-2.0.
- Riesgo de deriva y sesgo fisico: como todo modelo puramente estadistico, puede producir campos suavizados o fisicamente inconsistentes en regimenes extremos; requiere validacion contra reanalysis antes de cualquier uso operativo.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Dependencia de versiones concretas (OpenSTL v0.3.0, timm <= 0.6.11); versiones posteriores pueden romper la carga estricta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_tau_cos_ep50
- Repositorio agregado WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper de WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper de TAU (Tan et al., CVPR 2023): no disponible en la informacion proporcionada
