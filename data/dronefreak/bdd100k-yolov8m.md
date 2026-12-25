# dronefreak/bdd100k-yolov8m

## Resumen

`dronefreak/bdd100k-yolov8m` es un modelo de deteccion de objetos YOLOv8m (variante media de Ultralytics) afinado sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo publica el usuario dronefreak en Hugging Face y se distribuye como pesos PyTorch/safetensors compatibles con la libreria Ultralytics. Detecta diez clases relevantes para vehiculos y entorno vial: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.

El modelo resuelve el problema de deteccion 2D de objetos en imagenes de trafico con una ventana de resolucion de entrenamiento de 960 px y un coste computacional moderado: 25,9 millones de parametros, 177,5 GFLOPs a 960 px y 3,87 ms de latencia por imagen en TensorRT bf16 sobre una RTX 4070 SUPER. Frente a los YOLO de la misma familia afinados con la misma receta (YOLOv10m, YOLO11m, YOLO26m), obtiene 60,89 de mAP@50 y 35,47 de mAP@50-95, cifras ligeramente por debajo de sus sucesores pero dentro de un margen estrecho.

Su relevancia practica reside en que ofrece un punto de partida afinado y reproducible (entrenamiento de 50 epocas con SGD, batch 16, 960 px, semilla 0) para tareas de deteccion vial, acompanado de una evaluacion completa por clase y de una comparativa del zoo de modelos BDD100K del mismo autor. Conviene tener presente que el modelo se evalua sobre el split de validacion oficial de BDD100K (10.000 imagenes), no sobre el test-server, y que la licencia del modelo es AGPL-3.0 mientras la del dataset restringe la redistribucion a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, backbone CSPDarknet y cabeza desacoplada de Ultralytics) |
| Parametros totales | 25.895.230 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de entrenamiento 960 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch/safetensors; el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors; repositorio de 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un YOLOv8m estandar de Ultralytics, un detector de objetos de una etapa con backbone CSPDarknet, cuello PAN-FPN y cabeza desacoplada de clasificacion y regresion. El modelo parte de los pesos preentrenados `Ultralytics/YOLOv8` y se afina sobre el conjunto BDD100K (ID `dronefreak/BDD100K`) mediante el framework DetectionBench del mismo autor. No hay componente multimodal ni de lenguaje: la salida son cajas delimitadoras con clase y confianza para las diez clases definidas en el dataset.

El entrenamiento se realizo durante 50 epocas con paciencia de 10, batch de 16, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se hizo con la utilidad `val` de Ultralytics a 960 px con confianza 0,001 e IoU 0,7; la precision y el recall se reportan en la confianza de mejor F1. La latencia de 3,87 ms (258 FPS) corresponde a TensorRT bf16, batch 1, sobre una RTX 4070 SUPER y solo a la red, sin NMS; la exactitud se midio en PyTorch, no en el motor bf16. El autor advierte de que los resultados no son comparables con la tabla oficial del test-server de BDD100K, porque el split `test` usado es en realidad el split de validacion oficial (10.000 imagenes) y se reservo un 15% sembrado del split de entrenamiento oficial para validacion.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion para diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Localizacion con cajas delimitadoras y puntuacion de confianza por objeto, con umbral de confianza configurable en inferencia.
- Funcionamiento a resolucion de entrada configurable (entrenado a 960 px), lo que afecta de forma notable al rendimiento en objetos pequenos como semaforos y senales.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`) y carga desde el Hub mediante `huggingface_hub`.
- Despliegue en formatos de exportacion de Ultralytics (PyTorch, TensorRT y otros soportados por la libreria; el autor reporta latencia en TensorRT bf16).
- No incluye capacidades de segmentacion, marcado de carriles ni area transitable: solo deteccion de objetos 2D.

## Casos de uso

- Deteccion de vehiculos y peatones en imagenes de trafico: el modelo reconoce car, truck, bus, person, bike y motor con resolucion de 960 px y 25,9 M de parametros, adecuado para procesar lotes de imagenes de camara a bordo o de vigilancia vial en un servidor con GPU de gama media.
- Analisis de videos de conduccion autonomo para anotacion asistida: con 3,87 ms por imagen en TensorRT bf16 (258 FPS sin NMS) puede preetiquetar fotogramas de forma masiva antes de la revision humana, reduciendo el coste de anotacion.
- Monitorizacion de trafico en tiempo real en dispositivos de borde: la variante es lo bastante ligera para desplegarse en GPU consumer y en plataformas embebidas con TensorRT, detectando congestion (densidad de coches y camiones) y presencia de peatones.
- Investigacion academica sobre deteccion en escenas viales: la receta reproducible (50 epocas, SGD lr 0,01, semilla 0) y la evaluacion por clase permiten usarlo como linea base al comparar detectores YOLO o RF-DETR sobre BDD100K.
- Auditoria de senalizacion y semaforos: detecta traffic sign y traffic light, aunque su tamano mediano en la imagen (aproximadamente 16 px y 21 px a resolucion nativa) obliga a trabajar a 960 px o mayor para obtener buenas puntuaciones.
- Formacion y demostraciones de vision por computador: el repositorio incluye un video de detecciones sobre dos clips de test de BDD100K, util como material didactico para mostrar el funcionamiento de un detector de una etapa.
- Sistemas de conteo y clasificacion de flota en imagenes aereas o de dron: aunque el dataset es de escenas de carretera, la deteccion de car, truck, bus y motor es reutilizable en aplicaciones de conteo, siempre que se valide la generalizacion fuera del dominio estadounidense.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index y tabla del zoo), evaluados con Ultralytics `val` a 960 px, confianza 0,001, IoU 0,7, sobre el split de test del dataset `dronefreak/BDD100K` (validacion oficial de 10.000 imagenes):

| Metrica | Valor (YOLOv8m en BDD100K) |
|---|---|
| mAP@50 | 60,89 |
| mAP@50-95 | 35,47 |
| Precision | 66,52 |
| Recall | 55,42 |
| Parametros | 25,9 M |
| FLOPs | 177,5 G a 960 px |
| Latencia | 3,87 ms (258 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo BDD100K del mismo autor (misma receta de DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| **YOLOv8m (este modelo)** | **60,89** | **35,47** | **66,52** | **55,42** | **3,87** |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,1 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase de YOLOv8m:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 72,57 | 38,71 |
| rider | 54,62 | 29,58 |
| car | 84,22 | 52,79 |
| truck | 70,4 | 51,88 |
| bus | 68,88 | 53,84 |
| train | 0,39 | 0,14 |
| motor | 52,6 | 27,01 |
| bike | 57,26 | 30,08 |
| traffic light | 71,82 | 28,89 |
| traffic sign | 76,16 | 41,77 |

## Requisitos de hardware

- VRAM estimada para inferencia: no proporcionada por el autor. Con 25,9 M de parametros, en fp32 los pesos ocupan aproximadamente 100 MB y en fp16/bf16 unos 52 MB; la memoria total depende del motor de ejecucion, del batch y de la resolucion (960 px), pero no se ha publicado una cifra de VRAM.
- GPU recomendadas: la latencia reportada se midio en una RTX 4070 SUPER con TensorRT bf16; no se especifican pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, dado el tamano de pesos (0,1 GB el repositorio) y las cifras de latencia en una RTX 4070 SUPER; el resto de modelos consumer no se han medido en la informacion disponible.
- Opciones de despliegue: inferencia nativa con Ultralytics en PyTorch (`best.pt`), exportacion a TensorRT (el autor reporta bf16) y otros formatos de exportacion de Ultralytics; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: 3,87 ms por imagen (258 FPS) en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red y sin NMS; la precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion evaluacion | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8m BDD100K (este modelo) | 25,9 M | 960 px | 60,89 | 35,47 | AGPL-3.0 | Hugging Face, con receta de entrenamiento documentada |
| YOLO11m BDD100K (mismo zoo) | no disponible | 960 px | 61,1 | 35,57 | AGPL-3.0 | Hugging Face, mismo autor |
| YOLOv10m BDD100K (mismo zoo) | no disponible | 960 px | 61,13 | 35,63 | AGPL-3.0 | Hugging Face, mismo autor |
| YOLO26m BDD100K (mismo zoo) | no disponible | 960 px | 61,55 | 35,88 | AGPL-3.0 | Hugging Face, mismo autor |
| RF-DETR Nano BDD100K (mismo zoo) | no disponible | 576 px | 56,9 | 31,58 | no disponible en la informacion | Hugging Face, mismo autor |

La comparativa directa del zoo muestra que YOLOv8m queda entre 0,2 y 0,7 puntos de mAP@50 por debajo de YOLO11m, YOLOv10m y YOLO26m, con una latencia de 3,87 ms frente a 3,71 ms (YOLO26m) y 3,61 ms (YOLO11m). El autor no proporciona parametros ni FLOPs de los modelos comparables, solo mAP, precision, recall y latencia.

## Limitaciones y advertencias

- Desequilibrio severo de clases: car (55,4% de las cajas), traffic sign (18,6%) y traffic light (14,5%) dominan el conjunto, mientras rider (0,4%), motor (0,2%) y sobre todo train (unas 150 cajas en todo el dataset) son muy raros; el rendimiento en train (mAP@50 de 0,39) esta practicamente en el nivel de ruido.
- Objetos pequenos: la caja mediana ocupa solo el 0,09% de un fotograma de 1280x720, y semaforos y senales son las clases mas pequenas (medianas de aproximadamente 16 px y 21 px a resolucion nativa), por lo que su rendimiento depende mucho de la resolucion de entrada.
- Evaluacion no oficial: no es comparable con la tabla del test-server de BDD100K; el split `test` usado es la validacion oficial (10.000 imagenes) y se reservo un 15% sembrado del entrenamiento oficial para validacion.
- Solo etiquetas de deteccion: se descartan las anotaciones de carriles y area transitable de BDD100K, asi que el modelo no cubre segmentacion ni tareas de conduccion de nivel superior.
- Condiciones no desagregadas: la precision se agrega sobre clima, hora del dia y tipo de escena, y no se ha probado la generalizacion fuera de las escenas de carretera estadounidenses que cubre BDD100K.
- Antiguedad de las etiquetas: corresponden a la publicacion original de 2018, no a la fecha del articulo de 2020, segun aclara el autor.
- Licencia del modelo AGPL-3.0, que impone obligaciones copyleft en caso de distribucion de obras derivadas; la licencia de los datos BDD100K solo permite redistribucion con fines educativos, de investigacion y sin animo de lucro, y exige permiso separado de la UC Berkeley Office of Technology Licensing para uso comercial.
- Riesgo de alucinacion: como cualquier detector, puede producir falsos positivos con alta confianza en las clases raras o en objetos pequenos, y no debe usarse como unico sistema de seguridad en conduccion.
- Precision y recall reportados en la confianza de mejor F1; ninguna metrica del model-index figura como verificada (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Demo (video y poster): https://huggingface.co/dronefreak/bdd100k-yolov8m/resolve/main/assets/demo_banner.mp4
