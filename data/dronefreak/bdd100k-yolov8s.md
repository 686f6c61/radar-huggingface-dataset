# dronefreak/bdd100k-yolov8s

## Resumen

`dronefreak/bdd100k-yolov8s` es un modelo de deteccion de objetos en imagenes de conduccion, obtenido por ajuste fino (fine-tuning) de YOLOv8s de Ultralytics sobre el conjunto de datos BDD100K (Berkeley DeepDrive). Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, un banco de pruebas que aplica una receta de entrenamiento y evaluacion comun a distintas familias de detectores para poder compararlas en igualdad de condiciones.

El modelo resuelve la deteccion 2D de diez clases relevantes para conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Con 11,2 millones de parametros y 64,4 GFLOPs a 960 px, es un detector de gama pequena pensado para escenarios con restricciones de computo, como sistemas embebidos en vehiculo o analisis masivo de video.

Su interes actual radica en que ofrece una referencia reproducible y comparable frente a otros detectores de la misma familia (YOLOv10, YOLO11, YOLO26, RF-DETR) bajo una unica receta, con metricas publicadas por clase y advertencias explicitas sobre el desbalanceo del dataset y la licencia de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, red troncal CSPDarknet con cuello PAN-FPN y cabeza desacoplada) |
| Parametros totales | 11.159.502 (~11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada evaluada a 960 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 (codigo y pesos); los datos BDD100K tienen licencia propia no comercial |
| Formato de pesos | safetensors en el repositorio; `best.pt` (PyTorch) para uso con Ultralytics |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 195 / 0 |
| Coste computacional | 64,4 GFLOPs a 960 px |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una sola etapa basado en una red troncal convolucional con bloques C2f y modulos de agregacion de caracteristicas, seguido de un cuello de tipo PAN-FPN y una cabeza de deteccion desacoplada (clasificacion y regresion de caja en ramas separadas) con asignacion de etiquetas sin anclas. La variante "s" (small) escala la profundidad y anchura del modelo para situarse en torno a 11 M de parametros.

El ajuste fino se realizo con la receta comun de DetectionBench: 50 epocas, paciencia de 10 epocas, batch automatico, resolucion de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. El conjunto de datos es BDD100K, con etiquetas de deteccion 2D de 2018 (las anotaciones originales, no la version posterior de 2020). El autor advierte que el "test split" empleado corresponde en realidad al split de validacion oficial de BDD100K (10.000 imagenes) mas un 15 % reservado del split de entrenamiento oficial, porque las etiquetas del test oficial no son publicas. No se documenta uso de tecnicas de aumento adicionales, destilacion ni entrenamiento con datos sinteticos.

## Capacidades

- Deteccion 2D de objetos en imagenes de escenas de conduccion en las diez clases de BDD100K: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia por imagen o por lote mediante la API de Ultralytics (`YOLO(...).predict(...)`), con umbrales de confianza e IoU configurables.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Integracion con Hugging Face Hub mediante `hf_hub_download` para descargar el archivo `best.pt`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue, por tratarse de un modelo puramente visual de deteccion.
- No incluye modo de razonamiento ni etiquetas think.
- No cubre tareas de segmentacion, marcado de carriles ni area transitable: BDD100K tiene esas anotaciones, pero el modelo solo se entreno y evalua para deteccion 2D.

## Casos de uso

- Analisis de video de trafico para investigacion: procesar grabaciones de camaras de carretera o flotas de vehiculos y contar vehiculos, peatones y ciclistas por fotograma. El modelo es adecuado por su coste bajo (64,4 GFLOPs) y su rendimiento especifico en `car` (mAP@50 de 82,76).
- Prototipado de asistencia a la conduccion: detectar semaforos y senales de trafico en flujos de camara para sistemas de aviso al conductor. Su mAP@50 en `traffic sign` (73,59) y `traffic light` (69,54) lo hace util como primera etapa, aunque la resolucion de entrada debe mantenerse alta por el tamano reducido de estos objetos.
- Despliegue en hardware embebido o vehicular: con 11,2 M de parametros y un repositorio de 0,1 GB, cabe en plataformas con recursos limitados (Jetson, NPU de bajo consumo) siempre que se exporte a un formato optimizado.
- Etiquetado asistido (pre-anotacion): usar las detecciones como propuesta inicial para acelerar la anotacion manual de nuevos conjuntos de imagenes de conduccion, filtrando por confianza.
- Deteccion de peatones y ciclistas en estudios de seguridad vial: las clases `person` (mAP@50 de 68,66) y `bike` (51,68) permiten cuantificar la exposicion de usuarios vulnerables en escenas urbanas.
- Referencia de comparacion en proyectos de investigacion: al compartir receta con el resto del zoo de BDD100K de DetectionBench, sirve como linea base para medir mejoras de otros detectores o de tecnicas de entrenamiento.
- Filtrado de conjuntos de datos: descartar o clasificar imagenes con presencia de vehiculos pesados (`truck`, `bus`) en pipelines de curacion de datos, aunque con cautela por la precision limitada en clases raras.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (validacion oficial de BDD100K mas 15 % del entrenamiento), a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en el umbral de mejor F1. Ninguna metrica esta verificada de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 57,93 % |
| mAP@50-95 | 33,25 % |
| Precision | 75,38 % |
| Recall | 51,63 % |

Comparativa dentro del zoo de BDD100K de DetectionBench (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| **YOLOv8s (este modelo)** | **57,93** | **33,25** | **75,38** | **51,63** |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase de este modelo:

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

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Por tamano (11,2 M de parametros, unos 45 MB en FP32 y unos 22 MB en FP16), el modelo es muy ligero y cabe con holgura en cualquier GPU consumer; la memoria real depende sobre todo de la resolucion de entrada (960 px en evaluacion) y del tamano de lote.
- GPU recomendadas: no se especifican. Por su coste de 64,4 GFLOPs a 960 px, es adecuado para GPUs consumer (RTX 3060 o superiores), GPUs de datacenter (A100, H100) y aceleradores embebidos tipo Jetson.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM a resolucion de evaluacion, aunque el dato exacto no esta publicado.
- Opciones de despliegue: Ultralytics (PyTorch) es la via documentada (`best.pt`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni soporte en vLLM, llama.cpp u Ollama, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8s (este modelo) | 11,2 M | 960 px en evaluacion | 57,93 | AGPL-3.0 (pesos); datos BDD100K no comerciales | Hugging Face |
| YOLOv10s | no disponible | 960 px en evaluacion | 57,64 | no disponible en la informacion | zoo DetectionBench |
| YOLO11s | no disponible | 960 px en evaluacion | 57,63 | no disponible en la informacion | zoo DetectionBench |
| YOLO26s | no disponible | 960 px en evaluacion | 58,76 | no disponible en la informacion | zoo DetectionBench |
| RF-DETR Nano | no disponible | 960 px en evaluacion | 56,90 | no disponible en la informacion | zoo DetectionBench |
| YOLOv8n | no disponible | 960 px en evaluacion | 51,67 | no disponible en la informacion | zoo DetectionBench |

Dentro de la gama "s", YOLOv8s queda por detras de YOLO26s (58,76) y por delante de YOLOv10s (57,64) y YOLO11s (57,63), con diferencias de menos de un punto de mAP@50. Frente a RF-DETR Nano, YOLOv8s obtiene mayor mAP@50 y mAP@50-95, pero RF-DETR Nano presenta precision (80,68) y recall (64,78) notablemente superiores, lo que sugiere un umbral de confianza mas conservador en su convencion de mejor F1.

## Limitaciones y advertencias

- Desbalanceo severo de clases: `car` (55,4 % de las cajas), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan el dataset, mientras que `rider` (0,4 %), `motor` (0,2 %) y sobre todo `train` (unos 150 cajas en todo el conjunto) son muy raras. El resultado en `train` (mAP@50 de 0,21) es practicamente ruido y no debe interpretarse como capacidad real de deteccion.
- Objetos pequenos: la caja mediana cubre solo el 0,09 % del fotograma de 1280x720; los semaforos y senales tienen medianas de unos 16 px y 21 px a resolucion nativa, por lo que su rendimiento depende criticamente de la resolucion de entrada.
- Las metricas no son comparables con el leaderboard oficial de BDD100K: el "test" usado es la validacion oficial mas un 15 % del entrenamiento, no el test oficial.
- Las condiciones meteorologicas, de hora del dia y de escena no se desglosan; la generalizacion fuera de las escenas de carretera de EE. UU. que cubre BDD100K no se ha probado.
- Solo deteccion 2D: no se entrenan las anotaciones de marcado de carriles ni de area transitable de BDD100K.
- Licencia de datos no comercial: la licencia de BDD100K permite redistribucion con fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley. La licencia AGPL-3.0 del modelo impone ademas obligaciones de copyleft en servicios en red si se distribuye o se ofrece el modelo modificado.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: con confianza 0,001 en evaluacion el recall es de 51,63 %, de modo que en produccion conviene calibrar el umbral de confianza segun la aplicacion.
- Etiquetas de 2018: las anotaciones proceden de la publicacion original de 2018, obtenidas a traves de un espejo de Kaggle, no de una version posterior verificada.
- El modelo tiene 195 descargas y 0 likes, sin verificacion independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8s
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLOv8 de Ultralytics: https://huggingface.co/Ultralytics/YOLOv8
- Demo en video (poster y clip): https://huggingface.co/dronefreak/bdd100k-yolov8s/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/bdd100k-yolov8s/blob/main/confusion_matrix_normalized.png
