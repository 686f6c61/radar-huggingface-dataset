# dronefreak/uavdt-rfdetr-nano

## Resumen

RF-DETR Nano finetuneado sobre UAVDT es un detector de objetos de la familia RF-DETR (Roboflow Detection Transformer), especializado en imagenes aereas capturadas por drones. Lo publica el usuario dronefreak como parte de DetectionBench, un marco de evaluacion reproducible que entrena y evalua distintos detectores con recetas identicas para permitir comparaciones justas. El checkpoint parte de Roboflow/rf-detr-nano y se ajusta sobre el dataset UAVDT, orientado a deteccion de vehiculos en escenas de trafico vistas desde el aire.

El modelo resuelve un problema concreto: la deteccion de objetos pequenos en imagenes aereas, donde los vehiculos ocupan pocos pixeles y los detectores genericos pierden recall. Con 30,5 millones de parametros, es un modelo compacto pensado para despliegue en entornos con recursos limitados, incluidos sistemas embarcados o estaciones de vigilancia en el borde. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante ahora porque forma parte de un zoo de modelos UAVDT comparados bajo la misma metodologia, lo que permite elegir un detector con datos homogeneos de mAP, precision y recall. El checkpoint se distribuye en formato PyTorch (.pth) y se carga mediante la libreria rfdetr, con un flujo de inferencia sencillo basado en `model.predict`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (Detection Transformer, familia DETR con backbone ligero) |
| Parametros totales | 30.547.488 (30,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase dependen del dataset UAVDT) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth, `checkpoint_best_total.pth`); el repo incluye tambien safetensors como tag |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en la familia DETR (Detection Transformer), que combina un backbone de extraccion de caracteristicas con un decoder transformer que predice conjuntos de cajas y clases sin necesidad de anchors ni de supresion no maxima (NMS) posterior en el pipeline clasico. La variante Nano es la mas pequena de la familia y esta disenada para minimizar el coste computacional manteniendo un rendimiento competitivo en deteccion de objetos pequenos. El checkpoint parte de los pesos preentrenados de Roboflow/rf-detr-nano y se ajusta sobre el dataset UAVDT.

El entrenamiento se realizo dentro del marco DetectionBench, que aplica una receta de entrenamiento y un pipeline de evaluacion estandarizados (`detectionbench-evaluate`) para que los resultados sean comparables entre detectores. El dataset UAVDT contiene imagenes aereas de trafico urbano con anotaciones de vehiculos, un escenario caracterizado por objetos de pequeno tamano y variaciones de escala, iluminacion y angulo de camara. No se documentan en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de vision). Tampoco se publican los FLOPs del modelo, que el autor indica como no disponibles upstream.

## Capacidades

- Deteccion de objetos en imagenes aereas, con enfasis en vehiculos y objetos de pequeno tamano.
- Prediccion de cajas delimitadoras y clases en una sola pasada (arquitectura DETR, sin NMS clasico).
- Inferencia sobre imagenes individuales mediante `model.predict("imagen.jpg", threshold=0.25)`.
- Ajuste fino adicional sobre datasets propios usando la libreria rfdetr y el checkpoint como punto de partida.
- Integracion en pipelines de vision por computador basados en PyTorch.
- Capacidad de procesar secuencias de video cuadro a cuadro para vigilancia de trafico (la model card incluye una demo con clips de test de UAVDT).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en imagenes capturadas por UAV y permite contar y localizar unidades en tiempo real, aprovechando su bajo coste computacional para procesar flujos de video en el borde.
- Monitorizacion de aparcamientos y vias urbanas: con 30,5 M de parametros puede desplegarse en estaciones de camara fijas o embarcadas para estimar ocupacion y flujo vehicular sin infraestructura de GPU dedicada.
- Analisis post-hoc de grabaciones aereas: procesamiento por lotes de clips UAVDT o similares para extraer trayectorias y estadisticas de trafico, usando el checkpoint como detector base en un pipeline de tracking.
- Punto de partida para finetuning en dominios aereos especificos: al estar entrenado sobre UAVDT y licenciado Apache 2.0, sirve como inicializacion para detectar otros tipos de objetos (personas, embarcaciones, infraestructura) con pocos datos anotados.
- Benchmarking reproducible de detectores: el checkpoint y su receta forman parte de DetectionBench, por lo que se puede usar como referencia para comparar nuevos detectores bajo las mismas metricas y split de evaluacion.
- Sistemas de alerta en carretera desde dron: deteccion de congestiones o vehiculos detenidos en autopistas mediante umbrales de confianza ajustables (`threshold=0.25` por defecto) y post-procesado de cajas.
- Investigacion en deteccion de objetos pequenos: su rendimiento en UAVDT (mAP@50 de 32,78 %) lo convierte en una linea base ligera para experimentos de aumento de resolucion, attention o tecnicas especificas para small objects.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, usando el pipeline estandar de DetectionBench. No estan verificados de forma independiente (`verified: false`).

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 32,78 |
| mAP@50-95 | 20,31 |
| Precision | 73,60 |
| Recall | 66,98 |
| F1 | 70,13 |
| Parametros | 30,5 M |
| FLOPs | no disponible |

Comparativa dentro del zoo UAVDT de DetectionBench (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano (este) | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (30,5 M de parametros, aproximadamente 122 MB de pesos) mas el coste de activaciones, que depende de la resolucion de entrada; en la practica cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para alto throughput, A100, H100, L4 o RTX 4090. Para despliegue en el borde, Jetson Orin o GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente (RTX 3060, 4060, 4090, etc.) e incluso en CPU para inferencia por lotes de baja frecuencia.
- Opciones de despliegue: la libreria oficial `rfdetr` (PyTorch) es la via documentada; no se documentan en la informacion disponible exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision). El checkpoint se descarga con `hf_hub_download` y se carga con `rfdetr.RFDETRNano(pretrain_weights=weights)`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | no aplica | 32,78 | Apache 2.0 | Hugging Face (rfdetr) |
| RF-DETR Small | no disponible | no aplica | 32,62 | Apache 2.0 (familia RF-DETR) | Hugging Face (Roboflow) |
| RF-DETR Medium | no disponible | no aplica | 33,28 | Apache 2.0 (familia RF-DETR) | Hugging Face (Roboflow) |
| YOLO26n | no disponible | no aplica | 28,88 | no disponible en la informacion | Ultralytics |
| YOLO26s | no disponible | no aplica | 32,98 | no disponible en la informacion | Ultralytics |

La comparativa se limita al zoo UAVDT de DetectionBench, que es la unica fuente con resultados homogeneos. Los modelos YOLO de Ultralytics tienen licencias propias (AGPL-3.0 o comercial) que conviene verificar antes de uso en produccion; la informacion proporcionada no detalla sus terminos.

## Limitaciones y advertencias

- Modelo especializado en imagenes aereas de UAVDT: el rendimiento puede degradarse fuera de ese dominio (camaras terrestres, interiores, otras altitudes o sensores).
- Deteccion de objetos pequenos: aunque es su punto fuerte relativo, el mAP@50-95 de 20,31 % indica que la localizacion precisa sigue siendo limitada, especialmente en objetos muy pequenos o parcialmente ocluidos.
- Riesgo de falsos positivos y negativos: la precision (73,6 %) y el recall (66,98 %) implican que aproximadamente una cuarta parte de las detecciones pueden ser incorrectas y un tercio de los objetos pueden no detectarse; en aplicaciones criticas se requiere validacion humana o post-procesado.
- Resultados no verificados: las metricas son declaradas por el autor (`verified: false`) y no han sido replicadas de forma independiente.
- Sin datos de sesgo documentados: no se publica informacion sobre sesgos por condiciones meteorologicas, iluminacion nocturna, tipo de vehiculo o geografia.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo base Roboflow/rf-detr-nano debe verificarse por si tuviera terminos adicionales; la informacion disponible no detalla condiciones extra.
- Sin soporte de lenguaje ni tool calling: no es un modelo de proposito general; su integracion requiere un pipeline de vision externo para tracking, conteo o alertas.
- No se documentan cuantizaciones oficiales ni exportaciones a formatos de despliegue edge (ONNX, TensorRT); quien las necesite debera generarlas y validar la perdida de precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-nano
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arxiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper RF-DETR (arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arxiv:2304.07193): https://arxiv.org/abs/2304.07193
