# dronefreak/OpenSTL-human_predrnnv2_cos_ep50

## Resumen

OpenSTL-human_predrnnv2_cos_ep50 es un checkpoint de prediccion espacio-temporal de video basado en PredRNN.V2, entrenado sobre el conjunto de datos Human3.6M para la tarea de forecasting de 4 a 4 fotogramas. Lo publica el usuario dronefreak como espejo no oficial de los pesos liberados por el proyecto OpenSTL (CAIRI AI Lab, Westlake University), con una copia bit a bit idéntica en formato safetensors. No es un modelo de lenguaje: es una red recurrente convolucional espacio-temporal que predice la continuidad de secuencias de vídeo de 4 fotogramas de entrada a 4 de salida, con resolucion 256x256 y 3 canales RGB.

El modelo resuelve el problema de la prediccion de fotogramas futuros y la modelizacion de dinamicas espacio-temporales en secuencias de movimiento humano. Con 24,58 millones de parametros y 708 GFLOPs por inferencia, se situa en el rango de modelos ligeros que pueden ejecutarse en GPU de consumo. Su relevancia actual es doble: por un lado, sirve como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track); por otro, es un punto de partida practico para tareas de prevision de movimiento, vigilancia, robotica o animacion asistida.

La arquitectura subyacente es PredRNN.V2, una red recurrente espacio-temporal con celdas ST-LSTM que incorpora una memoria espacial adicional (spatial memory) para modelar dependencias de largo alcance entre fotogramas. El checkpoint se entreno durante 50 epocas con un schedule de learning rate coseno. El modelo se distribuye bajo licencia Apache-2.0, aunque los datos de entrenamiento (Human3.6M) tienen sus propios terminos academicos que pueden restringir ciertos usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal con celdas ST-LSTM y memoria espacial) |
| Parametros totales | 24.576.000 (24,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 4 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |

## Arquitectura y entrenamiento

PredRNN.V2 es una red neuronal recurrente espacio-temporal disenada para prediccion de video. Cada celda ST-LSTM combina una LSTM temporal con una LSTM espacial que propaga informacion a traves de las dimensiones espaciales de la representacion, y anade una memoria espacial (spatial memory) que se actualiza entre capas y pasos temporales para capturar dependencias de largo alcance. La entrada y la salida son tensores de forma 4 x 3 x 256 x 256 (4 fotogramas, 3 canales RGB, 256x256 pixeles). El modelo consume 4 fotogramas observados y genera 4 fotogramas futuros.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014), un conjunto de captura de movimiento humano con secuencias de video. El checkpoint corresponde a 50 epocas con schedule de learning rate coseno, segun el log incluido en el repositorio. El autor del espejo indica que las metricas no se han re-evaluado: los valores de la tabla de resultados proceden de la documentacion de OpenSTL. El checkpoint original es `human_predrnnv2_cos_ep50.pth` de la release `human-weights` de OpenSTL; el espejo anade `model.safetensors` (con el prefijo DDP `module.` eliminado), `config.json`, un loader (`openstl_hub.py`) y verifica carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas observados, con resolucion 256x256 y 3 canales RGB.
- Modelizacion de dinamicas espacio-temporales: captura movimiento y continuidad temporal en secuencias de video.
- Forecasting de movimiento humano: entrenado especificamente sobre Human3.6M, adecuado para secuencias de accion y pose humana.
- Inferencia reproducible: carga estricta verificada y forward en CPU validado con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision, no un LLM.
- No tiene capacidades multilingues ni modo thinking: no procesa texto.
- No dispone de vision general (captioning, VQA): su tarea es exclusivamente la prediccion de fotogramas.

## Casos de uso

- Prediccion de movimiento en vigilancia: el modelo puede anticipar los siguientes 4 fotogramas de una secuencia de camara, util para deteccion temprana de trayectorias anomalas en entornos controlados con secuencias de accion humana.
- Robotica y planificacion de movimiento: integrado en un bucle de control, predice la evolucion inmediata de la escena a partir de 4 fotogramas observados, permitiendo al planificador anticipar colisiones o ajustar trayectorias.
- Animacion asistida e interpolacion temporal: dado un fragmento de video de movimiento humano, genera continuaciones coherentes de 4 fotogramas para tareas de previsualizacion o relleno de huecos.
- Analisis deportivo: prediccion de la continuidad de secuencias de movimiento para estudiar dinamicas de accion y postura en clips de 4 fotogramas.
- Benchmark y validacion de metodos: sirve como referencia reproducible del benchmark OpenSTL para comparar nuevas arquitecturas de prediccion espacio-temporal bajo las mismas condiciones (4 a 4 fotogramas, 256x256).
- Investigacion en modelos recurrentes: base para experimentos de ablation sobre celdas ST-LSTM, memoria espacial y schedules de entrenamiento, gracias a la disponibilidad del log y la configuracion.
- Prototipado en GPU de consumo: con 24,58 M de parametros y 708 GFLOPs, permite iterar rapidamente en estaciones de trabajo sin hardware de datacenter.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 24,6 M | 708,0 | 24 | 114,9 | 1484,7 | 0,9827 | 33,84 | 0,03334 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24,58 M de parametros en fp32 (unos 98 MB de pesos) y entradas de 4 x 3 x 256 x 256, la huella es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes. No se documentan requisitos minimos oficiales.
- Cabe en GPU de consumo: si, por el tamano del modelo y de las entradas.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), carga via `openstl_hub.py` y `safetensors`; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 24 FPS segun la tabla de resultados de OpenSTL; no se dispone de mediciones propias del espejo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos sobre el mismo benchmark (Human3.6M, 4 a 4 fotogramas) que permitan una comparacion cuantitativa fiable. El propio proyecto OpenSTL incluye otros metodos (por ejemplo, variantes de ConvLSTM, SimVP y otros) bajo el mismo protocolo, pero sus metricas concretas para este setting no se detallan en la informacion disponible.

| Modelo | Parametros | Contexto/ventana | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_predrnnv2_cos_ep50 | 24,58 M | 4 a 4 fotogramas | 114,9 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (mismo benchmark) | no disponible | 4 a 4 fotogramas | no disponible | Apache-2.0 | OpenSTL / Hugging Face |

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el credito corresponde a CAIRI AI Lab (Westlake University) y a los autores originales de PredRNN.V2.
- Las metricas no se han re-evaluado; proceden de la documentacion de OpenSTL y podrian no coincidir con una evaluacion independiente.
- Los datos de entrenamiento (Human3.6M) se distribuyen bajo su propia licencia academica tras registro; sus terminos pueden restringir como se usan los modelos entrenados con ellos. Verificarlos antes de cualquier uso.
- El modelo esta especializado en movimiento humano sobre Human3.6M; su generalizacion a otras escenas, dominios o resoluciones no esta documentada.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite contextos mas largos sin cambios en la arquitectura.
- Riesgo de degradacion en predicciones a medio plazo: la prediccion de video recurrente tiende a difuminar o acumular error en horizontes largos, aunque este checkpoint solo genera 4 fotogramas.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes ni razonamiento simbolico.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset de captura de movimiento humano puede heredar sesgos de composicion del mismo (acciones, sujetos y condiciones de captura representadas).
- Requiere la version concreta de OpenSTL (v0.3.0) y `timm<=0.6.11` para la carga estricta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_predrnnv2_cos_ep50
- Repositorio benchmark Human3.6M (espejo): https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
