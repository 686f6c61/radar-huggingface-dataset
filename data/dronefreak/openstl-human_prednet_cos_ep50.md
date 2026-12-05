# dronefreak/OpenSTL-human_prednet_cos_ep50

## Resumen

OpenSTL-human_prednet_cos_ep50 es un checkpoint de prediccion de video espacio-temporal entrenado sobre el conjunto de datos Human3.6M con el metodo PredNet, dentro del benchmark OpenSTL publicado en NeurIPS 2023 (Datasets and Benchmarks Track). No es un modelo de lenguaje: es un modelo de vision que, dadas 4 fotogramas consecutivos de una secuencia de movimiento humano a resolucion 256x256, predice los 4 fotogramas siguientes. Lo desarrolla el CAIRI AI Lab de la Westlake University, y este repositorio de Hugging Face es un espejo no oficial creado por el usuario dronefreak que convierte los pesos originales a safetensors.

El modelo es pequeno: 12,52 millones de parametros y 13,7 GFLOPs por inferencia, lo que lo situa en la categoria de modelos ligeros de investigacion. Su relevancia es fundamentalmente academica y de referencia: sirve como baseline reproducible de PredNet sobre Human3.6M y como pieza dentro del ecosistema OpenSTL para comparar metodos de aprendizaje predictivo espacio-temporal (prediccion de video, forecasting meteorologico, trafico, etc.).

La tarea concreta es forecasting de 4 a 4 fotogramas con entrada y salida de forma 4 x 3 x 256 x 256. El checkpoint se entreno durante 50 epocas con un schedule de learning rate coseno. La licencia del codigo y los pesos es Apache-2.0, pero los datos de entrenamiento (Human3.6M) tienen su propia licencia academica que puede restringir usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredNet (red neuronal predictiva con capas de prediccion de error, reimplementada en OpenSTL) |
| Parametros totales | 12.515.244 (12,52 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (secuencia fija de 4 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos y codigo); datos Human3.6M con licencia academica propia |
| Formato de pesos | safetensors y PyTorch .pth (checkpoint original) |

## Arquitectura y entrenamiento

PredNet es una red neuronal predictiva inspirada en el cortex visual: descompone la prediccion en capas jerarquicas donde cada capa predice la actividad de la capa inferior y propaga solo el error de prediccion residual hacia arriba. En OpenSTL se reimplementa esta idea con convoluciones y conexiones recurrentes para modelar la dinamica temporal de la secuencia. El modelo opera sobre tensor de entrada (batch, 4, 3, 256, 256) y produce (batch, 4, 3, 256, 256), es decir, 4 fotogramas observados y 4 fotogramas futuros.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014), un dataset de captura de movimiento humano con secuencias de video, durante 50 epocas con schedule coseno. No se documentan en la informacion disponible el numero exacto de tokens o muestras de entrenamiento, la composicion detallada del dataset ni si hubo tecnicas de refinamiento tipo RLHF (no aplicable en este dominio). El checkpoint es una copia bit-identica del .pth publicado en el release human-weights de OpenSTL, con el prefijo DDP module. eliminado y verificacion estricta de carga en OpenSTL v0.3.0.

## Capacidades

- Prediccion de video espacio-temporal: dado un clip de 4 fotogramas RGB de 256x256, genera los 4 fotogramas siguientes de la secuencia.
- Forecasting de movimiento humano: especializado en secuencias de Human3.6M, con personas en escenas controladas de captura de movimiento.
- Modelado de dinamica temporal a corto plazo: horizonte de prediccion de 4 pasos, adecuado para tareas de interpolacion y extrapolacion de secuencias.
- Inferencia en CPU y GPU: el forward pass se ha verificado en CPU con OpenSTL v0.3.0.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido LLM.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking ni capacidades de vision general (clasificacion, VQA, etc.); su unica tarea es la prediccion de fotogramas.

## Casos de uso

- Investigacion en aprendizaje predictivo: sirve como baseline reproducible de PredNet sobre Human3.6M para comparar con otros metodos del benchmark OpenSTL (SimVP, ConvLSTM, SwinLSTM, etc.) en experimentos academicos.
- Prediccion de movimiento humano en entornos controlados: util para estudiar como los modelos capturan la dinamica corporal a corto plazo en secuencias de captura de movimiento, por ejemplo en analisis biomecanico o de animacion.
- Reproducibilidad de resultados: al ser un espejo bit-identico con safetensors y config.json, permite reproducir las metricas publicadas del paper de OpenSTL sin depender del .pth original.
- Prototipado de pipelines de forecasting espacio-temporal: sirve como componente ligero (12,5 M de parametros) para validar infraestructura de inferencia antes de escalar a modelos mayores del mismo benchmark.
- Educacion y divulgacion: ejemplo didactico de red predictiva jerarquica y de prediccion de video con horizonte corto, facil de ejecutar en hardware modesto.
- Benchmarking de hardware: con 13,7 GFLOPs y 176 FPS reportados, se puede usar para medir throughput de GPUs y CPUs en cargas de vision ligeras.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el setting de 50 epocas (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epocas | 12,5 M | 13,7 | 176 | 261,9 | 1625,3 | 0,9786 | 31,76 | 0,03264 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos del benchmark para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,5 M de parametros en fp32 el modelo ocupa aproximadamente 50 MB, y la activacion para un batch de 1 con 4 fotogramas de 256x256 es del orden de decenas de MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problema. En la practica el cuello de botella es el preprocesado de video, no el modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, e incluso en CPU (verificado el forward pass en CPU con OpenSTL v0.3.0).
- Opciones de despliegue: el loader oficial es openstl_hub.py con OpenSTL v0.3.0 y timm<=0.6.11; tambien se puede cargar el .pth directamente con PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 176 FPS reportados en la documentacion de OpenSTL para este setting; la latencia dependera del hardware y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredNet (este) | 12,5 M | 4 -> 4 fotogramas, 256x256 | Prediccion de video en Human3.6M | Apache-2.0 (datos con licencia academica) | Hugging Face (espejo no oficial) |
| OpenSTL SimVP | no disponible en la informacion | 4 -> 4 fotogramas (mismo benchmark) | Prediccion de video en Human3.6M | Apache-2.0 | Repo OpenSTL / Hugging Face OpenSTL-Human3.6M |
| OpenSTL ConvLSTM | no disponible en la informacion | 4 -> 4 fotogramas (mismo benchmark) | Prediccion de video en Human3.6M | Apache-2.0 | Repo OpenSTL / Hugging Face OpenSTL-Human3.6M |
| OpenSTL SwinLSTM | no disponible en la informacion | 4 -> 4 fotogramas (mismo benchmark) | Prediccion de video en Human3.6M | Apache-2.0 | Repo OpenSTL / Hugging Face OpenSTL-Human3.6M |

Los metodos alternativos del benchmark OpenSTL estan disponibles en el repositorio OpenSTL-Human3.6M del mismo autor del espejo, pero no se dispone de sus metricas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con Human3.6M, un dataset de captura de movimiento en entornos controlados con actores; generalizara mal a escenas naturales, iluminacion variable u otras distribuciones de video.
- Riesgo de alucinacion: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos; el error de prediccion crece con el horizonte (4 pasos) y no hay garantia de consistencia fisica.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje ni multilingue; su entrada esta fijada a 4 fotogramas de 256x256 y su salida a 4 fotogramas, sin flexibilidad de horizonte sin reentrenamiento.
- Restricciones de licencia para uso comercial: los pesos y el codigo son Apache-2.0, pero Human3.6M se distribuye bajo licencia academica tras registro y sus terminos pueden restringir el uso comercial de modelos entrenados con el. Es necesario revisarlos antes de cualquier despliegue productivo.
- Caveat de produccion: es un espejo no oficial, no afiliado a los autores de OpenSTL; las metricas no se han re-evaluado en este repositorio, solo se ha verificado la carga estricta y el forward pass. PredNet es una reimplementacion de un metodo de otro grupo, por lo que conviene citar tambien el paper original de PredNet.
- El modelo no es un LLM: no soporta generacion de texto, tool calling ni agentes; cualquier uso fuera de la prediccion de video requiere adaptacion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_prednet_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos human-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
