# dronefreak/visdrone-rfdetr-small

## Resumen

visdrone-rfdetr-small es un modelo de deteccion de objetos basado en RF-DETR (Real-Time Detection Transformer) afinado sobre el conjunto de datos VisDrone-DET para imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak en Hugging Face y parte del checkpoint Roboflow/rf-detr-small, un detector transformer en tiempo real de 32,1 millones de parametros.

El modelo resuelve la deteccion de objetos pequenos y densos en imagenes aereas, un escenario especialmente dificil: VisDrone contiene de media unas 53 cajas anotadas por imagen y cerca del 69 % de ellas ocupan menos del 0,1 % del area de la imagen. Se entrenó con el recetario DetectionBench durante 100 epocas (detenido en la 54) a 640 px, con batch 12, optimizador AdamW, learning rate 0,0001 y semilla 42.

Es relevante para desarrolladores e investigadores que necesitan un detector aereo listo para usar con licencia Apache 2.0 en el codigo del modelo, aunque el dataset subyacente tenga restricciones no comerciales. El repositorio ocupa 0,4 GB y se distribuye en formato PyTorch (.pth) para la libreria rfdetr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), basado en DINOv2 como backbone |
| Parametros totales | 32,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 (modelo); el dataset VisDrone es CC BY-NC-SA 3.0 |
| Formato de pesos | PyTorch (.pth); el repo tambien incluye safetensors segun los tags |
| Resolucion de entrenamiento | 640 px |
| FLOPs | no disponible |
| Libreria | rfdetr |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

RF-DETR es un detector transformer en tiempo real desarrollado por Roboflow, presentado en ICLR 2026 (arXiv:2511.09554). Combina un backbone DINOv2 (arXiv:2304.07193) con un decoder de deteccion tipo DETR, lo que permite deteccion end-to-end sin anclas ni supresion de no maximos (NMS) tradicional. La variante Small tiene 32,1 millones de parametros.

El afinado se realizo sobre VisDrone2019-DET (Voxel51/VisDrone2019-DET) con el recetario DetectionBench: 100 epocas planificadas, parada temprana en la epoca 54 con paciencia 20, batch 12, resolucion 640 px, AdamW con learning rate 0,0001 y semilla 42. La evaluacion se hizo en el split de test a 640 px con la metrica mAP de Supervision; precision y recall se calculan en el umbral de confianza que maximiza F1 con IoU 0,5.

## Capacidades

- Deteccion de objetos en imagenes aereas y capturadas desde dron.
- 11 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Inferencia end-to-end con la libreria rfdetr mediante `model.predict("image.jpg", threshold=0.25)`.
- Deteccion de objetos pequenos y densos (hasta decenas de instancias por imagen).
- Salida de cajas delimitadoras con puntuacion de confianza por clase.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Vigilancia con drones: el modelo detecta peatones, vehiculos y motocicletas en imagenes aereas de gran altitud, donde los objetos ocupan menos del 0,1 % del area. Es adecuado por su entrenamiento especifico en VisDrone y su densidad de deteccion.
- Analisis de trafico urbano: cuenta y clasifica vehiculos (car, van, truck, bus) en imagenes aereas; la clase car alcanza 75,39 de mAP@50, lo que lo hace fiable para conteo de coches.
- Gestion de aparcamiento y ocupacion: deteccion de vehiculos estacionados en imagenes de satelite o dron para estimar ocupacion, aprovechando la precision de 64,38 % del modelo.
- Seguridad y respuesta ante emergencias: localizacion de personas (pedestrian, people) en escenarios de desastre o busqueda, aunque con la cautela de su mAP@50 de 30,6 para pedestrian.
- Investigacion en vision aerea: linea base reproducible para comparar detectores en VisDrone-DET dentro del zoo de DetectionBench, con recetario y evaluacion compartidos.
- Integracion en pipelines de analisis de video aereo: el formato PyTorch y la API de rfdetr permiten procesar fotogramas en lotes con umbral de confianza ajustable.
- Prototipado de sistemas de inspeccion de infraestructuras con dron: deteccion de vehiculos y personas en entornos exteriores como primer filtro antes de modelos mas especializados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET (640 px, metrica mAP de Supervision). Los valores estan marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 39,13 |
| mAP@50-95 (%) | 21,68 |
| Precision (%) | 64,38 |
| Recall (%) | 49,47 |
| Parametros | 32,1 M |
| FLOPs | no disponible |

Comparativa del zoo VisDrone-DET publicado por el autor (mismo recetario DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 |
| RF-DETR Small (este modelo) | 39,13 | 21,68 | 64,38 | 49,47 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 30,6 | 12,26 |
| people | 24,43 | 8,76 |
| bicycle | 18,09 | 7,29 |
| car | 75,39 | 46,12 |
| van | 42,47 | 26,51 |
| truck | 50,76 | 32,62 |
| tricycle | 26,06 | 12,98 |
| awning-tricycle | 22,85 | 12,62 |
| bus | 63,38 | 43,41 |
| motor | 37,26 | 14,25 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 32,1 M de parametros y pesos en precision completa, la huella de pesos ronda los 130 MB; el pico de memoria depende del tamano de imagen y del batch.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPU consumer; el autor no publica recomendaciones concretas.
- Cabe en GPU consumer: si, por su tamano de 32,1 M de parametros, aunque no se especifican modelos concretos.
- Opciones de despliegue: libreria rfdetr en Python (`rfdetr.RFDETRSmall(pretrain_weights=weights)`), con pesos descargados via `hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision | Recall | Licencia |
|---|---:|---:|---:|---:|---:|---|
| RF-DETR Small (este modelo) | 32,1 M | 39,13 | 21,68 | 64,38 | 49,47 | apache-2.0 (dataset CC BY-NC-SA 3.0) |
| RF-DETR Medium | no disponible | 39,62 | 21,99 | 70,62 | 46,76 | no disponible |
| RF-DETR Nano | no disponible | 37,92 | 20,88 | 69,02 | 46,21 | no disponible |
| YOLOv8s | no disponible | 43,47 | 25,77 | 56,09 | 44,51 | no disponible |
| YOLO11s | no disponible | 43,64 | 25,88 | 54,48 | 45,01 | no disponible |
| YOLO26s | no disponible | 44,87 | 26,43 | 56,44 | 45,41 | no disponible |

En el zoo publicado, RF-DETR Small queda por debajo de las variantes YOLO de tamano s en mAP, pero destaca en precision (64,38 %) y recall (49,47 %) frente a YOLOv8s y YOLO11s, lo que indica un punto de operacion mas conservador en falsos positivos. Los parametros de los modelos YOLO comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: car (42,21 %) y pedestrian (23,12 %) suman dos tercios de las cajas del conjunto de entrenamiento, mientras awning-tricycle (0,95 %) y tricycle (1,40 %) son raras.
- La clase others tiene cero instancias anotadas en el entrenamiento y siempre obtiene 0 AP; es inutilizable.
- Riesgo de alucinacion en deteccion: al ser un detector, el riesgo se traduce en falsos positivos, especialmente en clases raras y objetos muy pequenos.
- Objetos extremadamente pequenos: cerca del 69 % de las cajas ocupan menos del 0,1 % del area de la imagen, lo que limita el rendimiento en escenarios de gran altitud.
- Restriccion de licencia: aunque el modelo se publica con Apache 2.0, el dataset VisDrone original es CC BY-NC-SA 3.0 (uso no comercial solo para investigacion), y el autor advierte que esta restriccion aplica a cualquier modelo entrenado con el, no solo a las imagenes.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false`.
- Sin datos de cuantizacion, latencia ni despliegue en runtimes optimizados; el uso en produccion requiere validar el rendimiento en el hardware objetivo.
- El modelo solo detecta las 11 clases de VisDrone; no generaliza a otras categorias sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-small
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper VisDrone (Vision meets drones): https://arxiv.org/abs/1804.07437
