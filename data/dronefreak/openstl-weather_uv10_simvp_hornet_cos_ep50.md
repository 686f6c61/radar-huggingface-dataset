# dronefreak/OpenSTL-weather_uv10_simvp_hornet_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_hornet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con la metodologia SimVP + HorNet dentro del benchmark OpenSTL, desarrollado originalmente por el CAIRI AI Lab de la Westlake University y publicado como espejo no oficial en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronostico meteorologico a corto plazo, que predice las componentes u y v del viento a 10 metros sobre la superficie a partir de 12 horas de observaciones previas.

El modelo opera sobre la version regrillada a 5.625 grados del benchmark WeatherBench, derivado de reanalisis ERA5 del Copernicus Climate Change Service. Cada muestra tiene forma 12 x 2 x 32 x 64 (12 pasos temporales, 2 canales de viento, rejilla de 32 x 64 celdas) tanto a la entrada como a la salida, es decir, un horizonte de prediccion de 12 horas con paso horario.

Con 12,42 millones de parametros, 6,85 GFLOPs por inferencia y 513 FPS declarados, es un modelo muy ligero pensado para experimentacion academica y comparacion de metodos de prediccion espacio-temporal, no para operacion meteorologica real. Su relevancia actual es como pieza reproducible del ecosistema OpenSTL: permite cargar el checkpoint original en safetensors con una verificacion bit a bit y ejecutarlo en CPU sin infraestructura especial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con bloques HorNet (convoluciones recursivas tipo gnConv) |
| Parametros totales | 12.416.418 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales (12 horas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de prediccion numerica, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-identica) y .pth original |
| Entrada / salida | 12 x 2 x 32 x 64 -> 12 x 2 x 32 x 64 |
| FLOPs | 6,85 G |
| FPS declarados | 513 |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion espacio-temporal puramente convolucional que sustituye el uso de RNN o de atencion por un encoder que comprime la secuencia de entrada en el espacio, un traductor que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante, los bloques del traductor se implementan con HorNet, que introduce convoluciones recursivas tipo gnConv para capturar interacciones de orden superior con coste cuadratico en lugar del coste cuadratico de la atencion global.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el dataset WeatherBench a 5.625 grados, derivado de ERA5. No se documenta en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni si hubo tecnicas de refinamiento posteriores como RLHF o DPO (no aplicables en este dominio). El checkpoint del espejo es una copia bit a bit del .pth oficial de la release weather-5-625-weights de OpenSTL, verificada con carga estricta y forward en CPU con OpenSTL v0.3.0; las metricas no se han reevaluado.

## Capacidades

- Prediccion espacio-temporal de campos de viento: genera 12 horas futuras de las componentes u y v del viento a 10 metros sobre una rejilla global de 32 x 64 celdas.
- Pronostico determinista de un solo paso de horizonte fijo (12 horas); no es autoregresivo mas alla de esa ventana.
- Entrada y salida normalizadas en el rango [0, 1] segun el preprocesado del benchmark.
- Inferencia en CPU funcional (forward verificado) y en GPU para lotes mayores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision general, audio ni thinking mode.
- No es un modelo de proposito general: solo predice el campo fisico para el que fue entrenado.

## Casos de uso

- Reproduccion de resultados academicos: cargar el checkpoint con openstl_hub.py y verificar las metricas publicadas (MSE 1.5539, MAE 0.8254, RMSE 1.2466) para comparar contra nuevas propuestas de arquitecturas espacio-temporales.
- Baseline en investigacion de prediccion climatica: servir como referencia ligera (12,42 M de parametros) frente a modelos mas pesados como FourCastNet o Pangu-Weather en experimentos a baja resolucion.
- Docencia y prototipado: el forward en CPU y la ventana de 12 horas permiten montar un cuaderno interactivo que muestre la evolucion del viento predicha frente a la real sin GPU.
- Pruebas de integracion en pipelines de evaluacion: al ser un checkpoint safetensors bit-identico, se puede usar para validar herramientas de carga, conversion y versionado de pesos en entornos MLOps.
- Comparacion de metodos dentro de OpenSTL: el mismo formato de entrada y salida que otros checkpoints del benchmark (SimVP, PredRNN, ConvLSTM, etc.) permite intercambiarlo en scripts de evaluacion sin cambios de codigo.
- Visualizacion y divulgacion: generar GIFs comparativos de verdad frente a prediccion (como el incluido en el repo) para articulos o presentaciones sobre prediccion meteorologica con deep learning.
- Experimentos de downscaling o transferencia: partir de estos pesos como inicializacion en tareas de prediccion de viento con mayor resolucion o con otras variables atmosfericas.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12,42 M | 6,85 G | 513 | 1,5539 | 0,8254 | 1,2466 |

Los valores provienen de la documentacion de OpenSTL y no se han vuelto a medir en este espejo. No se dispone de comparaciones con otros metodos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de una muestra (12,42 M de parametros, ~50 MB de pesos); con lotes grandes o en FP16 el consumo se mantiene muy bajo.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo esta pensado para ejecutarse incluso en CPU. Para lotes grandes, una RTX 4090, A100 o H100 ofrecen margen sobrado.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050 o superiores; tambien en CPU con tiempos de inferencia del orden de decenas a cientos de milisegundos por muestra.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), timm <= 0.6.11, huggingface_hub y safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 513 FPS declarados en la documentacion de OpenSTL (hardware no especificado); 6,85 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia |
|---|---|---|---|---|
| OpenSTL SimVP + HorNet (este) | 12,42 M | 12 -> 12 horas, 32 x 64 | Viento u/v a 10 m, WeatherBench 5.625 grados | Apache-2.0 |
| Otros checkpoints OpenSTL (SimVP, ConvLSTM, PredRNN, etc.) | variable, mismo orden | misma ventana y rejilla | misma tarea | Apache-2.0 |
| FourCastNet | cientos de millones | global, mayor resolucion | prediccion meteorologica global | no disponible en esta ficha |
| Pangu-Weather | cientos de millones a miles de millones | global, mayor resolucion | prediccion meteorologica global | no disponible en esta ficha |

La comparacion con FourCastNet y Pangu-Weather es solo orientativa por categoria de tarea; no se dispone de sus metricas en la informacion proporcionada. Frente a otros checkpoints de OpenSTL, la comparacion directa requiere consultar la tabla publicada en el repositorio del benchmark.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones.
- Horizonte fijo de 12 horas y resolucion muy baja (5.625 grados, rejilla 32 x 64): no es apto para pronostico operativo ni para prediccion local.
- Solo predice las componentes u y v del viento a 10 metros; no cubre temperatura, presion, precipitacion ni otras variables.
- Riesgo de deriva y suavizado excesivo en predicciones a partir de las primeras horas, comun en modelos deterministas de este tipo; no se documenta evaluacion de incertidumbre.
- Sesgos inhererentes a ERA5 y WeatherBench: la distribucion de entrenamiento condiciona el comportamiento fuera de ese regimen.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento derivados de ERA5 tienen sus propias condiciones de Copernicus que pueden restringir ciertos usos.
- Es un espejo no oficial: el autor original no lo respalda y las metricas no se han reevaluado en este repositorio.
- Sin soporte de cuantizacion publicada ni de runtimes de inferencia alternativos; el despliegue esta atado a PyTorch y OpenSTL v0.3.0 con timm <= 0.6.11.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_hornet_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo espejo del benchmark: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
