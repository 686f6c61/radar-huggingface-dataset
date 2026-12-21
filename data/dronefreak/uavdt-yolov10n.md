# dronefreak/uavdt-yolov10n

## Resumen

uavdt-yolov10n es un detector de objetos basado en YOLOv10n (Ultralytics) afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark), orientado a la deteccion de vehiculos en imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, un banco de pruebas que evalua de forma homogenea distintas familias de detectores (YOLO, RF-DETR) sobre el mismo split de UAVDT.

El modelo parte de los pesos preentrenados Ultralytics/YOLOv10 y se reentrena durante 30 epocas (con parada temprana en la 12) a resolucion de 1024 px con AdamW y learning rate 0.0005. Con 2,8 millones de parametros y 22,3 GFLOPs a 1024 px, es la variante mas ligera de la comparativa publicada por el autor, pensada para escenarios con recursos muy limitados.

Su relevancia radica en que sirve como referencia cuantitativa para el regimen de objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) y para clases fuertemente desbalanceadas (el 94,6 % de las anotaciones son coches). Sus resultados absolutos son bajos (mAP@50 de 27,17 %), por lo que debe interpretarse como una linea base de investigacion mas que como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (familia YOLOv10 de Ultralytics, red convolucional de deteccion en una etapa) |
| Parametros totales | 2.728.338 (2,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento y evaluacion de 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el Hub; el ejemplo de uso descarga best.pt (formato PyTorch de Ultralytics) |
| Coste computacional | 22,3 GFLOPs a 1024 px |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv10n es un detector de objetos en una sola etapa de la familia YOLOv10, que introduce la asignacion de etiquetas sin NMS (consistent dual assignments) para eliminar la supresion no maxima en la inferencia. La variante "n" (nano) es la de menor profundidad y anchura de la familia, con 2,8 M de parametros y 22,3 GFLOPs a 1024 px.

El afinado se realizo con el recetario de DetectionBench sobre UAVDT: 30 epocas con parada temprana en la 12 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0.0005 y semilla 0. La evaluacion se hace con el `val` de Ultralytics a 1024 px, confianza 0.001 e IoU 0.7; la precision y el recall se reportan en la confianza de mejor F1. El conjunto etiquetado ronda las 40,7k imagenes derivadas de 50 secuencias de video; las 50 secuencias de solo seguimiento de UAVDT, sin etiquetas de deteccion, quedan excluidas. El split de validacion se separa por secuencia (no por fotograma) para evitar fuga de informacion.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron en una sola etapa, sin NMS.
- Deteccion de vehiculos con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos (caja mediana de 0,14 % del area de la imagen).
- Inferencia a 1024 px, pensada para escenas aereas de gran campo de vision.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Linea base de investigacion en deteccion aerea: el modelo sirve para comparar arquitecturas (YOLO, RF-DETR) bajo el mismo recetario y split de UAVDT, tal como hace el zoo de DetectionBench; su valor es la comparabilidad, no el rendimiento absoluto.
- Prototipado de conteo de trafico desde dron: con 2,8 M de parametros puede ejecutarse en hardware de borde a bordo de un UAV para estimar densidad de coches en carretera, aunque con las reservas de precision indicadas en limitaciones.
- Filtrado previo en pipelines de videovigilancia aerea: usar el detector como primera etapa barata que descarta fotogramas sin vehiculos antes de pasar a un modelo mas pesado.
- Experimentos de aumento de datos y desbalance de clases: la fuerte asimetria entre `car` (94,6 %) y `truck`/`bus` (3,1 %/2,3 %) lo convierte en un banco de pruebas para tecnicas de reequilibrado o focal loss.
- Benchmarking de cuantizacion y despliegue en borde: al ser la variante nano, es adecuado para medir latencia y consumo en Jetson, Raspberry Pi con acelerador o NPU embebidas antes de escalar a variantes mayores.
- Analisis de deteccion de objetos pequenos: sirve para estudiar el efecto de la resolucion de entrada (1024 px frente a resoluciones menores) en objetos cuya caja mediana ocupa el 0,14 % de la imagen.
- Docencia y aprendizaje sobre Ultralytics: su recetario de entrenamiento esta documentado (epocas, AdamW, lr 0.0005, semilla 0) y el codigo de carga cabe en cinco lineas de Python.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (1024 px, `val` de Ultralytics con confianza 0.001 e IoU 0.7; precision y recall en la confianza de mejor F1). No verificados.

| Metrica | Valor |
|---|---:|
| mAP@50 | 27,17 % |
| mAP@50-95 | 15,16 % |
| Precision | 33,3 % |
| Recall | 31,21 % |
| Parametros | 2,8 M |
| FLOPs | 22,3 GFLOPs a 1024 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,89 % | 37,69 % |
| truck | 3,86 % | 2,40 % |
| bus | 7,76 % | 5,38 % |

Comparativa dentro del zoo de UAVDT publicado por el autor (mismo recetario y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n (este modelo) | 27,17 | 15,16 | 33,30 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,8 M de parametros (unos 11 MB en fp32) el peso del modelo es despreciable y el consumo lo domina el coste de activaciones a 1024 px.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se publican mediciones especificas para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en aceleradores de borde tipo Jetson.
- Opciones de despliegue: la libreria Ultralytics (PyTorch) es la via documentada; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (estas ultimas no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Todos los modelos de la tabla se evaluan con el mismo recetario de DetectionBench y el mismo split de test de UAVDT, por lo que la comparacion es homogenea. La precision y el recall siguen la convencion de mejor F1 de cada framework, de modo que no son estrictamente comparables entre familias.

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YOLOv10n (este modelo) | 2,8 M | 27,17 | 15,16 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov10n) |
| YOLOv8n | no disponible | 27,80 | 15,34 | AGPL-3.0 (Ultralytics) | zoo de UAVDT del autor |
| YOLO11n | no disponible | 28,56 | 16,30 | AGPL-3.0 (Ultralytics) | zoo de UAVDT del autor |
| YOLO26n | no disponible | 28,88 | 16,79 | no disponible | zoo de UAVDT del autor |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | no disponible | zoo de UAVDT del autor |

## Limitaciones y advertencias

- Desbalance de clases severo: `car` representa el 94,6 % de las cajas anotadas, frente al 3,1 % de `truck` y el 2,3 % de `bus`; el rendimiento en las clases minoritarias es muy bajo (mAP@50 de 3,86 % y 7,76 % respectivamente) y se mide sobre muy pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %), lo que situa la tarea en un regimen dificil y explica los valores absolutos bajos de mAP de todas las arquitecturas evaluadas.
- Fotogramas derivados de video y altamente correlacionados: las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad desigual entre splits: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas; las metricas de validacion no son directamente predictivas de las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red que pueden resultar incompatibles con productos propietarios; conviene revisar el cumplimiento antes de un uso comercial.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" y sin permiso de redistribucion, por lo que el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- Riesgo de alucinacion en el sentido de detecciones espurias: con una precision del 33,3 % y un recall del 31,21 %, cabe esperar tanto falsos positivos como falsos negativos en escenas reales.
- Los resultados del model-index estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- No es un modelo de produccion segun el propio autor: los numeros deben leerse como comparacion relativa entre arquitecturas, no como calidad de detector listo para desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10n
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Paper original de UAVDT (ECCV 2018): https://arxiv.org/abs/1804.07437 (referencia de la cita incluida en la model card)
- Ultralytics (libreria y modelo base): https://github.com/ultralytics/ultralytics
