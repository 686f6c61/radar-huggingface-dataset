# dronefreak/bdd100k-yolov10n

## Resumen
El modelo `dronefreak/bdd100k-yolov10n` es un detector de objetos YOLOv10n afinado sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo desarrolla el autor independiente dronefreak dentro del proyecto DetectionBench, un marco que busca reproducir con recetas de entrenamiento y metricas de evaluacion identicas el rendimiento de distintos detectores modernos sobre varios conjuntos de datos del mundo real. El checkpoint parte de Ultralytics/YOLOv10 y se distribuye a traves de la libreria Ultralytics.

El modelo resuelve la deteccion de objetos en imagenes de trafico (vehiculos, personas, senales y semaforos) con un presupuesto computacional muy reducido: 2.731.068 parametros y 8,7 GFLOPs a 640 px. Su relevancia radica en que ofrece un punto de referencia reproducible y ligero para tareas de percepcion en vehiculos, con resultados publicados de forma transparente frente a otros detectores de la misma familia y tamano.

Se trata de un modelo puramente de vision por computador, no de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso. Su utilidad esta acotada a la inferencia de deteccion sobre imagenes o video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de una sola etapa, CNN, sin NMS en inferencia segun el diseno de YOLOv10) |
| Parametros totales | 2.731.068 (2,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, tipicamente 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors y best.pt; cuantizacion a FP16/INT8 posible via Ultralytics, no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch); libreria Ultralytics |

## Arquitectura y entrenamiento
El modelo es un YOLOv10n, la variante nano de la familia YOLOv10, un detector de objetos de una sola etapa basado en redes convolucionales. YOLOv10 introduce un diseno de entrenamiento consistente con asignacion dual y elimina la necesidad de supresion no maxima (NMS) en la inferencia, lo que reduce la latencia. El checkpoint se ha afinado sobre BDD100K, un conjunto de datos de escenas de conduccion con anotaciones de clases como persona, rider, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

El entrenamiento y la evaluacion se realizaron dentro del marco DetectionBench, que aplica recetas identicas y un pipeline de evaluacion comun (`detectionbench-evaluate`) para permitir comparaciones justas entre detectores. La informacion proporcionada no detalla el numero de tokens (no aplica), la composicion exacta del dataset ni si hubo tecnicas de aumento o regularizacion especificas mas alla de las del framework. No se documentan innovaciones adicionales mas alla de las propias de YOLOv10 y del enfoque de benchmarking reproducible.

## Capacidades
- Deteccion de objetos en imagenes de escenas de conduccion: personas, riders, coches, camiones, autobuses, trenes, motos, bicicletas, semaforos y senales de trafico.
- Inferencia en tiempo real gracias a su tamano reducido (2,8 M de parametros, 8,7 GFLOPs a 640 px).
- Salida de cajas delimitadoras con puntuaciones de confianza y clases, integrable en pipelines de vision.
- Compatibilidad con la API de Ultralytics (`YOLO(weights).predict(...)`) para entrenamiento, validacion y despliegue.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de texto, vision-lenguaje, audio ni modo thinking.

## Casos de uso
- Percepcion en vehiculos autonomos y ADAS: el modelo detecta vehiculos, peatones y senales en imagenes de camara a bordo, adecuado por su baja latencia y su entrenamiento especifico en BDD100K.
- Analisis de trafico urbano: procesar grabaciones de camaras de trafico para contar vehiculos y peatones por clase, usando la salida de cajas y confianzas.
- Deteccion de senales y semaforos: identificar senales de trafico y semaforos en imagenes de calle para sistemas de asistencia a la conduccion.
- Prototipado rapido en vision por computador: servir como linea base ligera y reproducible para comparar detectores en proyectos de investigacion, gracias al pipeline de DetectionBench.
- Despliegue en dispositivos de borde: su tamano (2,8 M de parametros) permite ejecucion en hardware embebido o GPU de consumo para tareas de deteccion en tiempo real.
- Monitorizacion de flotas o videovigilancia: detectar presencia de vehiculos y personas en secuencias de video con un coste computacional bajo.
- Evaluacion comparativa de detectores: usar el checkpoint como referencia en estudios que comparen YOLOv10n con otras variantes sobre BDD100K.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test de BDD100K (no verificados, `verified: false`), con el pipeline de evaluacion de DetectionBench:

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 51,95 |
| mAP@50-95 | 29,31 |
| Precision | 71,58 |
| Recall | 46,62 |
| F1 | 56,46 |

Comparativa dentro del model zoo de BDD100K del mismo proyecto (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n (este modelo) | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Rendimiento por clase (mAP@50 / mAP@50-95): person 60,9 / 30,39; rider 42,03 / 21,44; car 79,34 / 49,14; truck 61,53 / 44,66; bus 60,44 / 46,56; train 0,0 / 0,0; motor 40,0 / 18,88; bike 43,25 / 21,6; traffic light 64,58 / 2 (dato truncado en la informacion proporcionada).

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (2,8 M de parametros); el consumo real depende del tamano de lote y de la resolucion de entrada (640 px).
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060/4060, RTX 4090, A100 o H100 pueden ejecutar el modelo con holgura y lotes grandes.
- Cabe en GPU de consumo y en muchos dispositivos de borde; tambien puede ejecutarse en CPU para inferencia no critica en latencia.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT o formatos de borde mediante las utilidades de Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama (no aplicables a vision).
- Latencia y throughput: no se publican mediciones concretas en la informacion disponible; por el reducido numero de FLOPs (8,7 G a 640 px) se espera una latencia baja en GPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares
Comparacion con alternativas de la misma categoria (detectores nano sobre BDD100K, segun el model zoo del proyecto):

| Modelo | Parametros | Contexto/entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv10n (este modelo) | 2,8 M | imagen 640 px | 51,95 | 29,31 | AGPL-3.0 | Hugging Face |
| YOLO11n | no disponible | imagen | 51,63 | 29,06 | AGPL-3.0 (Ultralytics) | Ultralytics/HF |
| YOLOv8n | no disponible | imagen | 51,67 | 29,09 | AGPL-3.0 (Ultralytics) | Ultralytics/HF |
| YOLO26n | no disponible | imagen | 52,25 | 29,23 | no disponible | Ultralytics |
| RF-DETR Nano | no disponible | imagen | 56,90 | 31,58 | no disponible | Roboflow |

El modelo se situa en la parte media-baja del grupo nano, con un rendimiento similar a YOLOv8n y YOLO11n, ligeramente por debajo de YOLO26n y claramente por debajo de RF-DETR Nano en mAP@50, aunque este ultimo tiene mayor precision y recall.

## Limitaciones y advertencias
- Modelo de vision sin capacidades de lenguaje: no admite prompts, tool calling ni razonamiento; no debe evaluarse como un LLM.
- Rendimiento limitado en clases poco representadas: `train` obtiene 0,0 de mAP y clases como `motor` o `bike` rondan 18-21 de mAP@50-95, lo que refleja desequilibrios del dataset.
- Riesgo de falsos negativos y positivos en escenas complejas; el recall es moderado (46,62 %), por lo que puede omitir objetos en condiciones dificiles.
- Metricas no verificadas (`verified: false`): los resultados proceden del autor y no han sido validados de forma independiente.
- Sesgos potenciales derivados de BDD100K (escenas de conduccion de determinadas regiones y condiciones), que pueden reducir la generalizacion a otros dominios.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede exigir la publicacion del codigo fuente; revisar las obligaciones antes de desplegar en produccion.
- No se documentan datos sobre cuantizacion, latencia ni limites de contexto (no aplicables), por lo que las estimaciones de despliegue deben validarse en el hardware objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLOv10 (arxiv:2405.14458): https://arxiv.org/abs/2405.14458
- Modelo base Ultralytics/YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
