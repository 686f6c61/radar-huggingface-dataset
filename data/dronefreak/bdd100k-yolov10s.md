# dronefreak/bdd100k-yolov10s

## Resumen

El modelo `dronefreak/bdd100k-yolov10s` es un detector de objetos YOLOv10s afinado sobre el conjunto de datos BDD100K (Berkeley DeepDrive), un benchmark de conduccion autonoma con escenas de trafico reales. Lo desarrolla el autor independiente dronefreak en el marco de DetectionBench, un framework para reproducir y comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas. El modelo parte de los pesos preentrenados de Ultralytics YOLOv10s y se especializa en clases de conduccion: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta y semaforo.

Con 8.116.396 parametros y 25,1 GFLOPs a 640 px, es un detector compacto orientado a inferencia en tiempo real. Su relevancia radica en que forma parte de un zoo de modelos comparables sobre el mismo dataset, lo que permite evaluar de forma justa alternativas como YOLOv8s, YOLO11s, YOLO26s o RF-DETR Nano con la misma receta. Alcanza un mAP@50 del 57,64 % y un mAP@50-95 del 33,34 % en el split de test de BDD100K, con una precision del 75,02 % y un recall del 52,12 %.

La licencia AGPL-3.0 es un factor determinante para su adopcion: permite uso comercial solo si se cumple la clausula copyleft de la AGPL, lo que condiciona su integracion en productos propietarios. El modelo se publica en formato de pesos Ultralytics (`best.pt`) y safetensors, y se carga mediante la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (CNN de deteccion de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 8.116.396 (8,1 M) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card) |
| Idiomas soportados | no disponible (modelo de vision; no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) y safetensors |
| Framework | Ultralytics YOLO |
| FLOPs | 25,1 B a 640 px |
| Tarea | Object detection |
| Dataset de entrenamiento/evaluacion | BDD100K (`dronefreak/BDD100K`) |
| Modelo base | Ultralytics/YOLOv10 |

## Arquitectura y entrenamiento

YOLOv10s es un detector de objetos de una etapa basado en una red neuronal convolucional con backbone y neck de agregacion de caracteristicas multiescala, y una cabeza de deteccion. La variante "s" (small) de la familia YOLOv10 introduce el entrenamiento sin NMS (non-maximum suppression) mediante asignacion dual consistente, lo que reduce la latencia de postprocesado en inferencia. El modelo aqui publicado es un ajuste fino de los pesos oficiales de Ultralytics YOLOv10 sobre BDD100K.

El entrenamiento se realizo en el marco de DetectionBench, que impone una receta comun (misma resolucion, aumentos de datos, hiperparametros y pipeline de evaluacion `detectionbench-evaluate`) para que las comparaciones entre detectores sean reproducibles. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de destilacion o RLHF (no aplicables a deteccion). La evaluacion se realiza sobre el split de test de BDD100K con las metricas mAP@50, mAP@50-95, precision y recall.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: persona, rider, coche, camion, autobus, tren, motocicleta, bicicleta y semaforo.
- Inferencia en tiempo real gracias a su tamano reducido (8,1 M de parametros, 25,1 GFLOPs a 640 px).
- Deteccion sin NMS (caracteristica de la familia YOLOv10), lo que simplifica el postprocesado.
- Integracion con la API de Ultralytics: `model.predict(source=..., conf=...)`.
- Soporte de carga desde Hugging Face mediante `hf_hub_download`.
- Capacidades multilingues: no aplicable (modelo de vision).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Razonamiento multi-paso o agentes: no disponible.

## Casos de uso

- **Deteccion de trafico en tiempo real para vehiculos autonomos o ADAS**: el modelo detecta coches, peatones, ciclistas y semaforos en imagenes de camara frontal con un coste computacional bajo (25,1 GFLOPs), adecuado para sistemas embebidos o GPUs de consumo en el vehiculo.
- **Analisis de video de trafico urbano**: procesar grabaciones de camaras de vigilancia para contar vehiculos, peatones y estimar flujos, gracias a la velocidad de inferencia de YOLOv10s.
- **Sistemas de alerta de peatones y ciclistas**: usar la clase `person` (mAP@50 de 68,54 %) y `bike`/`motor` para generar avisos en aplicaciones de seguridad vial o sistemas de frenado de emergencia.
- **Deteccion de semaforos para planificacion de rutas**: la clase `traffic light` alcanza un mAP@50 de 69,46 %, util para modulos de percepcion que necesitan reconocer el estado del semaforo en intersecciones.
- **Anotacion asistida y pre-etiquetado de datasets**: usar el modelo para generar cajas candidatas sobre nuevas imagenes de conduccion y reducir el trabajo manual de anotacion, con revision humana posterior.
- **Benchmarking y seleccion de detectores**: al formar parte del zoo de DetectionBench, sirve como referencia reproducible para comparar YOLOv8s, YOLO11s, YOLO26s o RF-DETR Nano antes de elegir un detector para produccion.
- **Prototipado rapido en investigación**: cargar el checkpoint con `ultralytics` y ejecutar `predict` sobre imagenes de BDD100K para validar hipotesis sobre percepcion en escenas de conduccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K (no verificados, `verified: false`):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 57,64 |
| mAP@50-95 | 33,34 |
| Precision | 75,02 |
| Recall | 52,12 |
| F1 Score | 61,51 |
| Parametros | 8,1 M |
| FLOPs | 25,1 B (a 640 px) |

Comparativa del zoo de BDD100K de DetectionBench (mismo pipeline de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| **YOLOv10s (este modelo)** | **57,64** | **33,34** | **75,02** | **52,12** |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 68,54 | 35,76 |
| rider | 50,32 | 26,53 |
| car | 82,49 | 51,66 |
| truck | 67,45 | 49,63 |
| bus | 66,24 | 51,65 |
| train | 0,00 | 0,00 |
| motor | 47,39 | 24,12 |
| bike | 51,03 | 26,61 |
| traffic light | 69,46 | no disponible en la informacion proporcionada |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita en la model card. Con 8,1 M de parametros, el peso en FP32 ronda los 32 MB y en FP16 los 16 MB; el consumo real depende del tamano de lote y de la resolucion de entrada (640 px por defecto).
- **GPU recomendadas**: por su bajo coste computacional (25,1 GFLOPs), es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, asi como para GPUs de datacenter (A100, H100) en escenarios de alto throughput por lotes.
- **Cabe en GPU de consumo**: si, con margen amplio; incluso en GPUs de gama media y en hardware embebido tipo Jetson.
- **Opciones de despliegue**: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplicables a deteccion de objetos).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | mAP@50-95 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv10s (este modelo) | 8,1 M | no aplicable | 57,64 | 33,34 | AGPL-3.0 | Hugging Face (`dronefreak/bdd100k-yolov10s`) |
| YOLOv8s | no disponible | no aplicable | 57,93 | 33,25 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLO11s | no disponible | no aplicable | 57,63 | 33,10 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLO26s | no disponible | no aplicable | 58,76 | 33,86 | no disponible | DetectionBench |
| RF-DETR Nano | no disponible | no aplicable | 56,90 | 31,58 | no disponible | DetectionBench |

En la misma categoria de detectores "small" sobre BDD100K, YOLOv10s queda practicamente empatado con YOLOv8s y YOLO11s, ligeramente por debajo de YOLO26s y por encima de RF-DETR Nano en mAP@50, aunque RF-DETR Nano obtiene mayor precision (80,68 %) y recall (64,78 %).

## Limitaciones y advertencias

- **Clase `train` con rendimiento nulo**: mAP@50 y mAP@50-95 de 0,00, probablemente por escasez de ejemplos en el split de evaluacion; no es fiable para detectar trenes.
- **Recall moderado (52,12 %)**: implica que una fraccion significativa de objetos reales no se detecta, lo que puede ser critico en aplicaciones de seguridad (peatones, ciclistas).
- **Sesgos del dataset**: BDD100K esta dominado por escenas de conduccion en Estados Unidos y otras regiones concretas; el rendimiento puede degradarse en condiciones de iluminacion, clima o geografia no representadas.
- **Riesgo de alucinacion**: no aplicable en el sentido de modelos de lenguaje, pero si existen falsos positivos; la precision del 75,02 % indica que una de cada cuatro detecciones puede ser incorrecta.
- **Licencia AGPL-3.0**: el uso comercial exige cumplir las obligaciones copyleft de la AGPL, lo que puede ser incompatible con productos propietarios que no liberen el codigo fuente.
- **Sin datos de cuantizacion ni latencia**: no se documentan variantes cuantizadas ni mediciones de latencia/throughput, lo que obliga a validar el rendimiento en el hardware objetivo.
- **Metricas no verificadas**: los resultados del model-index tienen `verified: false`; conviene reproducirlos con el pipeline de DetectionBench antes de usarlos como referencia.
- **Sin soporte de lenguaje**: no procesa texto ni audio; su uso esta limitado a vision por computador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo (video de detecciones): https://huggingface.co/dronefreak/bdd100k-yolov10s/resolve/main/assets/demo_banner.mp4
