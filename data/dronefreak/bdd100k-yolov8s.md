# dronefreak/bdd100k-yolov8s

## Resumen

El modelo `dronefreak/bdd100k-yolov8s` es un detector de objetos de la familia YOLOv8 en su variante small (YOLOv8s), afinado por el usuario dronefreak sobre el conjunto de datos BDD100K para deteccion de objetos en escenas de conduccion. Parte de los pesos preentrenados de Ultralytics/YOLOv8 y se entrena mediante el framework DetectionBench, que unifica la receta de entrenamiento y evaluacion para todos los modelos del zoo publicado por el autor.

Con 11,16 millones de parametros y 64,4 GFLOPs a 960 px, el modelo cubre la deteccion de 10 clases habituales en conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Su relevancia practica reside en que ofrece un punto de equilibrio entre precision (75,38% de precision y 57,93 de mAP@50 en el split de test) y latencia muy baja (1,62 ms, 617 FPS en TensorRT bf16 sobre una RTX 4070 SUPER), lo que lo hace apto para inferencia en tiempo real en vehiculos o sistemas embebidos.

La ficha tecnica es completa a nivel de especificaciones y resultados declarados por el autor, pero conviene senalar de entrada que la licencia AGPL-3.0 del modelo y la licencia no comercial de los datos BDD100K condicionan fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector one-stage, red convolucional con cabeza de deteccion ancla-libre) |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen, evaluado a 960 px) |
| Tipos de cuantizacion | No disponibles en la model card; pesos en safetensors y `best.pt` (PyTorch) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (modelo) |
| Formato de pesos | safetensors y `best.pt` (Ultralytics/PyTorch) |
| Libreria | ultralytics |
| Tarea | object-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset | dronefreak/BDD100K |
| FLOPs | 64,4 B @ 960 px |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8s, la variante small de la familia YOLOv8 de Ultralytics. Se trata de un detector one-stage puramente convolucional con una columna vertebral CSPDarknet y una cabeza de deteccion sin anclas (anchor-free) que predice cajas directamente. El modelo se afinó sobre los pesos preentrenados de Ultralytics/YOLOv8 con el framework DetectionBench del autor, que aplica una receta unica de entrenamiento y evaluacion a todos los modelos del zoo BDD100K.

El entrenamiento se realizo durante 50 epochs con paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se ha hecho con la utilidad `val` de Ultralytics a 960 px (confianza 0,001, IoU 0,7), con precision y recall medidos en la confianza de mejor F1. El split de test utilizado corresponde al conjunto de validacion oficial de BDD100K (10.000 imagenes), ya que el test oficial no tiene etiquetas publicadas; ademas se reservo un 15% de la particion de entrenamiento oficial como validacion. No hay variantes MoE, SSM ni mecanismos de decodificacion especulativa; toda la innovacion tecnica se limita a la receta de afinado y al protocolo de evaluacion unificada.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion: 10 clases (persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico).
- Deteccion de objetos pequenos en imagenes de 1280x720, con evaluacion a 960 px.
- Inferencia en tiempo real: 1,62 ms de latencia de red (617 FPS) en TensorRT bf16 sobre RTX 4070 SUPER.
- Uso mediante la API de Ultralytics (`model.predict`), con soporte de `conf`, `iou`, visualizacion con `show` y exportacion a TensorRT.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Percepcion en vehiculos autonomos en tiempo real: el modelo procesa fotogramas a 617 FPS en red (sin NMS) y detecta coches, peatones, ciclistas y senales a 960 px, lo que permite alimentar el modulo de planificacion de ruta con bounding boxes en un ciclo de control tipico de 10-100 ms.
- Sistemas ADAS de deteccion de peatones y ciclistas: con mAP@50 de 68,66 en persona y 51,68 en bicicleta, puede integrarse en alertas de colision frontal y frenado de emergencia en vehiculos o en bancos de pruebas de conduccion.
- Deteccion de senales y semaforos para asistencia al conductor: las clases `traffic sign` (mAP@50 73,59) y `traffic light` (69,54) permiten funciones de reconocimiento de senalizacion y avisos de semaforo, siempre que se controle la resolucion de entrada para no perder objetos pequenos.
- Analisis de video de trafico y auditoria de infraestructura: procesado offline de grabaciones de trafico para contar vehiculos por clase (`car`, `truck`, `bus`, `motor`, `bike`) y generar estadisticas de ocupacion y flujo.
- Prototipado academico y benchmarking de deteccion: junto con DetectionBench, el modelo sirve como referencia reproducible en investigacion sobre deteccion en escenas de conduccion, con resultados publicados por clase y comparativa contra otros detectors del zoo.
- Despliegue embebido en vehiculos o drones con recursos limitados: 11,2 M de parametros y 64,4 GFLOPs a 960 px permiten ejecutarlo en Jetson o GPUs consumer mediante exportacion a TensorRT, con cuantizacion bf16.
- Evaluacion de datos y curvas de calidad de etiquetado: la matriz de confusion normalizada y los resultados por clase publicados facilitan diagnosticar problemas de desbalance de clases (por ejemplo, `train` con mAP@50 de 0,21).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test, evaluados con Ultralytics `val` a 960 px (conf 0,001, IoU 0,7; precision y recall en la confianza de mejor F1). La latencia corresponde a TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 57,93 |
| mAP@50-95 (%) | 33,25 |
| Precision (%) | 75,38 |
| Recall (%) | 51,63 |
| Parametros | 11,2 M |
| FLOPs | 64,4 B @ 960 px |
| Latencia | 1,62 ms (617 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,66 | 35,81 |
| rider | 49,98 | 25,82 |
| car | 82,76 | 51,63 |
| truck | 67,84 | 49,79 |
| bus | 65,96 | 51,43 |
| train | 0,21 | 0,13 |
| motor | 49,06 | 23,65 |
| bike | 51,68 | 26,90 |
| traffic light | 69,54 | 27,44 |
| traffic sign | 73,59 | 39,89 |

Comparativa dentro del zoo BDD100K del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| **YOLOv8s (este modelo)** | **57,93** | **33,25** | **75,38** | **51,63** | **1,62** |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Nota: la latencia de TensorRT bf16 no incluye NMS para YOLOv8, YOLOv9, YOLO11 y YOLO26; RF-DETR se evaluo a 576 px. Los resultados no son comparables con el leaderboard oficial de BDD100K, ya que el test oficial no tiene etiquetas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32/bf16: en el orden de 1-2 GB para el modelo (11,2 M de parametros, 0,1 GB de repositorio) mas el coste de los tensores de activacion a 960 px y batch variables; no se publican cifras exactas de VRAM en la informacion disponible.
- GPU recomendadas: RTX 4070 SUPER es la referencia medida por el autor (1,62 ms por imagen en TensorRT bf16). Una A100 o H100 ofrece margen sobrado y permite mayor throughput por lote.
- Cabe en GPU consumer: si, con holgura; el modelo es pequeno (11,2 M de parametros) y puede ejecutarse en RTX 3060 o superiores mediante TensorRT; tambien en dispositivos Jetson para despliegue embebido.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (formato evaluado por el autor), y cualquier runtime que soporte el formato `best.pt` exportado por Ultralytics (ONNX, OpenVINO, TensorFlow Lite); el repositorio proporciona safetensors y `best.pt`.
- Latencia y throughput: 1,62 ms por imagen (617 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red sin NMS. La medicion de precision se hizo en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K, test) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este modelo) | 11,2 M | 57,93 | 33,25 | 1,62 | AGPL-3.0 | Hugging Face |
| YOLO11s | No disponible | 57,63 | 33,10 | 1,61 | No disponible (zoo del autor) | Hugging Face |
| YOLOv10s | No disponible | 57,64 | 33,34 | No disponible | No disponible | Hugging Face |
| RF-DETR Nano | No disponible | 56,90 | 31,58 | 2,10 | No disponible | Hugging Face |
| YOLOv8m | No disponible | 60,89 | 35,47 | 3,87 | No disponible | Hugging Face |

Los modelos de la comparativa pertenecen al mismo zoo DetectionBench y se evaluaron con la misma receta. YOLOv8s se situa en la zona media de las variantes small, con mAP@50 muy proximo a YOLO11s y YOLOv10s, y por debajo de las variantes medium (YOLOv8m, YOLO11m, YOLOv10m, YOLO26m), que a cambio duplican aproximadamente la latencia.

## Limitaciones y advertencias

- Desbalance severo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas, mientras que `rider` (0,4%), `motor` (0,2%) y especialmente `train` (unas 150 cajas en todo el dataset) son raras; el mAP@50 de `train` es 0,21, practicamente ruido.
- Objetos pequenos: la mediana de las cajas ocupa solo el 0,09% del fotograma 1280x720; los semaforos y senales tienen medianas de aproximadamente 16 px y 21 px a resolucion nativa, por lo que su rendimiento depende mucho de la resolucion de entrada.
- Solo etiquetas de deteccion: BDD100K incluye anotaciones de marcas viales y areas transitables que no se utilizan; el modelo cubre exclusivamente deteccion de objetos 2D.
- Sin desglose por condiciones: las imagenes abarcan clima, hora del dia y tipo de escena variados, pero los puntajes se agregan sin distinguir condiciones. La generalizacion fuera de las escenas viales estadounidenses de BDD100K no esta probada.
- Evaluacion no oficial: el split de test empleado es la particion de validacion oficial de BDD100K (10.000 imagenes) y un 15% retenido del entrenamiento oficial; los resultados no son comparables con el leaderboard oficial del dataset.
- Licencia AGPL-3.0 en el modelo: impone obligaciones de copyleft al distribuir software derivado, lo que puede resultar inadmisible en productos propietarios cerrados.
- Licencia de datos no comercial: los datos BDD100K permiten redistribucion solo para fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de la Oficina de Licencia Tecnologica de UC Berkeley.
- Etiquetas de 2018: los datos provienen de la publicacion original de anotaciones de 2018 via un espejo de Kaggle, no de la publicacion del paper de 2020.
- Riesgo de alucinacion en deteccion: al ser un detector, el riesgo se manifiesta como falsos positivos (precision 75,38%) y falsos negativos (recall 51,63%), especialmente en clases raras y objetos pequenos; no debe usarse como unico sistema de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8s
- Dataset BDD100K (mirror): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Demo en video del modelo: https://huggingface.co/dronefreak/bdd100k-yolov8s/blob/main/assets/demo_banner.mp4
