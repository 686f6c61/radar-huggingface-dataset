# dronefreak/bdd100k-rfdetr-nano

## Resumen

bdd100k-rfdetr-nano es un detector de objetos de la familia RF-DETR (Real-time Detection Transformer) afinado sobre el conjunto de datos de conduccion BDD100K. Lo publica el usuario dronefreak y parte del modelo base Roboflow/rf-detr-nano, un detector en tiempo real de 30,5 millones de parametros. La tarea es deteccion 2D de objetos en escenas de trafico: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.

El modelo resuelve un problema concreto: disponer de un detector ligero y de codigo abierto (licencia Apache 2.0) afinado especificamente para las diez clases de trafico de BDD100K, con un recetario de entrenamiento reproducible mediante la herramienta DetectionBench del propio autor. Su relevancia actual radica en que sirve como referencia reproducible y como alternativa ligera a las familias YOLO en tareas de conduccion autonoma, con metricas publicadas de forma transparente (mAP@50 de 56,9 y mAP@50-95 de 31,58 sobre el split de test).

La arquitectura es un transformer de deteccion (DETR) con backbone y decodificador de RF-DETR, ajustado durante 30 epocas a resolucion 576 px. El repositorio ocupa 0,3 GB y se distribuye en formato de pesos PyTorch (.pth) y safetensors. No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto, por lo que las filas de idiomas y contexto de la tabla se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion (RF-DETR, familia DETR) |
| Parametros totales | 30,5 M (segun la model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 (el modelo); el dataset BDD100K tiene licencia propia no comercial) |
| Formato de pesos | PyTorch (.pth, checkpoint_best_total.pth) y safetensors |
| Tarea | Deteccion de objetos 2D (pipeline: object-detection) |
| Libreria | rfdetr |
| Resolucion de entrenamiento | 576 px |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Roboflow/rf-detr-nano |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Nano, un detector de objetos basado en transformer (familia DETR) que combina un backbone de extraccion de caracteristicas con un decodificador de queries de objetos. El autor lo ha afinado desde el checkpoint Roboflow/rf-detr-nano sobre el conjunto BDD100K (etiquetas de deteccion 2D, diez clases de trafico). El entrenamiento se realizo con la receta de DetectionBench: 30 epocas (detenido en la 29), paciencia de 8, batch de 16, resolucion de 576 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42.

No se documentan datos sobre el numero de tokens de entrenamiento (no aplica), composicion detallada del dataset ni tecnicas de RLHF/DPO (no aplica a vision). La innovacion practica destacable es la reproducibilidad: todos los modelos del zoo de BDD100K del autor comparten la misma receta y evaluacion, lo que permite comparar familias (RF-DETR frente a YOLOv8/v9/v10/v11/26) bajo condiciones homogeneas. La evaluacion se realiza con la metrica mAP de la libreria Supervision; precision y recall se calculan en el umbral de confianza que maximiza F1 con IoU 0,5.

## Capacidades

- Deteccion de objetos 2D en escenas de trafico con diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia en tiempo real gracias a su tamano reducido (30,5 M de parametros) y a la arquitectura RF-DETR.
- Prediccion con umbral de confianza configurable (por ejemplo, threshold=0.25 en el ejemplo de la model card).
- Integracion directa con la libreria rfdetr y con huggingface_hub para descarga de pesos.
- Soporte de evaluacion estandarizada mediante DetectionBench y Supervision.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues (es un modelo puramente visual).

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas de asistencia a la conduccion: el modelo identifica coches, camiones, autobuses, personas y ciclistas sobre imagenes de trafico, con mAP@50 de 78,84 en coche y 61,5 en persona, adecuado para prototipos de ADAS.
- Reconocimiento de senales y semaforos: las clases traffic sign (mAP@50 70,08) y traffic light (64,87) permiten construir modulos de lectura de senalizacion, aunque su precision depende de la resolucion de entrada por el pequeno tamano de estos objetos.
- Analisis de video de trafico para aforo y conteo: al ser un detector ligero (30,5 M de parametros), puede ejecutarse cuadro a cuadro en pipelines de conteo de vehiculos y peatones en grabaciones de camara fija.
- Prototipado rapido en investigacion de conduccion autonoma: el recetario DetectionBench y las metricas publicadas permiten reproducir y comparar resultados con familias YOLO en el mismo split.
- Filtrado y etiquetado asistido de datasets: el modelo puede preanotar imagenes de escenas de trafico para acelerar la creacion de nuevos conjuntos etiquetados.
- Despliegue en dispositivos con recursos limitados: su tamano reducido y su entrenamiento a 576 px lo hacen candidato para inferencia en GPUs de consumo o en el borde, siempre que se respete la licencia no comercial del dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) sobre el split de test de BDD100K a 576 px:

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 56,9 |
| mAP@50-95 (test split) | 31,58 |
| Precision (test split) | 80,68 |
| Recall (test split) | 64,78 |

Comparativa del zoo BDD100K del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase de RF-DETR Nano (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,5 | 29,93 |
| rider | 49,23 | 25,13 |
| car | 78,84 | 46,87 |
| truck | 66,7 | 47,33 |
| bus | 67,21 | 50,21 |
| train | 5,43 | 3,79 |
| motor | 52,81 | 26,78 |
| bike | 52,34 | 25,74 |
| traffic light | 64,87 | 23,88 |
| traffic sign | 70,08 | 36,18 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 30,5 M de parametros y pesos en precision FP32, el modelo ocupa aproximadamente 120 MB, por lo que la huella de memoria es reducida, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles. El modelo cabe con holgura en GPUs de consumo (RTX 3060, RTX 4090), aunque el autor no especifica hardware de referencia.
- Cabe en GPU de consumo: si, por su tamano de 30,5 M de parametros; no se detalla el modelo concreto.
- Opciones de despliegue: libreria rfdetr (Python) y descarga via huggingface_hub. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | 56,9 | 31,58 | Apache 2.0 | Hugging Face (dronefreak) |
| YOLOv8n | No disponible | 51,67 | 29,09 | No disponible | Zoo del autor |
| YOLO11n | No disponible | 51,63 | 29,06 | No disponible | Zoo del autor |
| YOLO26s | No disponible | 58,76 | 33,86 | No disponible | Zoo del autor |
| YOLOv8s | No disponible | 57,93 | 33,25 | No disponible | Zoo del autor |

RF-DETR Nano supera a los modelos YOLO de la clase "n" (YOLOv8n, YOLO11n, YOLO26n, YOLOv9t, YOLOv10n) en mAP@50 y mAP@50-95, y queda por debajo de los modelos "s" y "m" en mAP, aunque obtiene el mejor recall (64,78) y la mejor precision (80,68) de todo el zoo. No se dispone de datos de parametros ni de licencia de los modelos YOLO comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial del test-server de BDD100K: el split de test usado es la validacion oficial (10.000 imagenes) mas un 15% reservado del train oficial.
- Fuerte desequilibrio de clases: car (55,4%), traffic sign (18,6%) y traffic light (14,5%) dominan las cajas; rider (0,4%), motor (0,2%) y train (unas 150 cajas en todo el dataset) son raros, y la metrica de train (mAP@50 de 5,43) esta cerca del ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma de 1280x720; semaforos y senales son las clases mas pequenas (medianas de unos 16 px y 21 px a resolucion nativa), por lo que su rendimiento depende mucho de la resolucion de entrada.
- Solo etiquetas de deteccion: se descartan las anotaciones de marcas viales y area transitable de BDD100K; el modelo cubre unicamente deteccion 2D.
- Condiciones no desglosadas: las imagenes abarcan clima, hora del dia y escenas diversas, pero las metricas estan agregadas y la generalizacion fuera de escenas de carretera de EE. UU. no se ha probado.
- Licencia del dataset: la redistribucion de BDD100K solo se permite con fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de UC Berkeley, por lo que el modelo afinado sobre estos datos debe tratarse con cautela en produccion comercial.
- Etiquetas de 2018: las etiquetas de deteccion corresponden a la publicacion original de 2018, no a la fecha del paper (2020), y provienen de un espejo de Kaggle de dos saltos.
- Metricas no verificadas: el model-index marca los resultados como no verificados.
- Riesgo de alucinacion: no aplica como tal (modelo de vision), pero si existe riesgo de falsos positivos y falsos negativos en clases raras y objetos pequenos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper BDD100K (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Paper de referencia adicional (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
