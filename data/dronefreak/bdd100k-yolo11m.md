# dronefreak/bdd100k-yolo11m

## Resumen

dronefreak/bdd100k-yolo11m es un modelo de deteccion de objetos YOLO11 en su variante mediana (20,1 millones de parametros) afinado sobre el conjunto de datos BDD100K, centrado en escenas de conduccion. Lo publica el usuario dronefreak en Hugging Face el 5 de octubre de 2026, con actualizacion el 28 de diciembre de 2026, y se apoya en el modelo base Ultralytics/YOLO11. El pipeline declarado es object-detection y la libreria empleada es ultralytics.

El modelo resuelve la deteccion 2D de diez clases propias de conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Es relevante porque forma parte de un zoo comparativo (el "BDD100K model zoo") con una receta y una evaluacion comunes mediante DetectionBench, lo que permite contrastar familias YOLO y RF-DETR bajo las mismas condiciones.

Los resultados declarados por el autor son mAP@50 de 61,1 y mAP@50-95 de 35,57 sobre el split de test a 960 px, con 154,1 GFLOPs y una latencia de red de 3,61 ms (277 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (familia Ultralytics, detector convolutional de una etapa) |
| Parametros totales | 20.106.670 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt, segun el quick start) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11 en variante mediana, un detector de objetos de una etapa propio de la familia Ultralytics, sobre el modelo base Ultralytics/YOLO11. Se ha afinado (finetune) sobre el dataset dronefreak/BDD100K con la herramienta DetectionBench, compartiendo receta y evaluacion con el resto de modelos del zoo. El coste computacional declarado es de 154,1 GFLOPs a 960 px y el numero de parametros es de 20,1 millones.

El entrenamiento se realizo durante 50 epocas con paciencia de early stopping de 10, tamano de batch 16, resolucion de entrada de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. No se documentan en la informacion disponible el numero total de tokens o imagenes recorridas, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO, algo logico en un modelo de vision. Los resultados se midieron en PyTorch, no sobre el motor bf16 de TensorRT.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia de alta velocidad: 3,61 ms por imagen de red en TensorRT bf16 en una RTX 4070 SUPER (277 FPS), sin NMS.
- Uso directo como modelo de deteccion en el pipeline object-detection de Hugging Face y en la libreria ultralytics.
- Compatible con la API predict de Ultralytics, incluido el umbral de confianza configurable (por ejemplo conf=0,25).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni soporte de tool calling o agentes, al ser un modelo puramente visual.
- Capacidades multilingues no aplicables; no es un modelo de lenguaje.

## Casos de uso

- Deteccion de vehiculos y peatones en tiempo real para sistemas de asistencia a la conduccion: el modelo procesa imagenes a 960 px con 3,61 ms por inferencia en una RTX 4070 SUPER, lo que permite alimentar bucles de percepcion a alta frecuencia en prototipos de ADAS.
- Analisis de trafico en grabaciones de camaras urbanas: al detectar coches, camiones, autobuses y personas, se pueden contar flujos de trafico y peajes por tramo sobre el material de BDD100K.
- Prototipos de conduccion autonoma en entornos simulados o de investigacion: el modelo cubre las diez clases relevantes de BDD100K y sirve de baseline rapido frente a otras familias del zoo.
- Deteccion de senales y semaforos como etapa previa a su clasificacion: el modelo localiza traffic sign (mAP@50 de 76,64) y traffic light (mAP@50 de 72,23) para que un segundo modulo clasifique su contenido.
- Evaluacion comparativa de modelos de deteccion: al compartir receta y evaluacion con DetectionBench, se usa como referencia para medir YOLO26m, YOLOv10m, YOLOv8m, RF-DETR Nano y otras variantes en un mismo test split.
- Sistemas de seguridad para flotas o vehiculos de reparto: la deteccion de personas, ciclistas y motos permite registrar incidentes o peatones en la via con datos de camaras en vehiculo.
- Generacion de etiquetas automaticas o pseudolabels para datasets propios de escenas de trafico de carretera, aprovechando la velocidad de inferencia para filtraje previo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 (test split) | 61,1 |
| mAP@50-95 (test split) | 35,57 |
| Precision (test split) | 66,78 |
| Recall (test split) | 55,61 |

Comparativa dentro del mismo zoo BDD100K (DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no disponible |
| YOLO11m (este modelo) | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no disponible |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no disponible |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 576 px. El NMS de YOLOv8, YOLOv9, YOLO11 y YOLO26 no esta incluido. Un guion en los datos originales indica valor no medido.

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 73,08 | 39,0 |
| rider | 54,52 | 28,76 |
| car | 84,39 | 53,02 |
| truck | 70,07 | 51,77 |
| bus | 69,52 | 54,52 |
| train | 0,7 | 0,42 |
| motor | 53,13 | 26,66 |
| bike | 56,68 | 30,06 |
| traffic light | 72,23 | 29,3 |
| traffic sign | 76,64 | 42,21 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20,1 millones de parametros en precision fp32 (unos 80 MB de pesos) y activaciones a 960 px, el modelo cabe con holgura en cualquier GPU con 4-8 GB, aunque la cifra concreta no la publica el autor.
- GPU recomendadas para reproduccion de la latencia declarada: RTX 4070 SUPER (3,61 ms en TensorRT bf16, batch 1, solo red). Modelos de gama superior como RTX 4090, A100 o H100 deberian reducir aun mas la latencia, aunque no hay cifras publicadas para ellos.
- Cabe en GPU de consumo: si, con los datos declarados cabe en RTX 4070 SUPER y previsiblemente en gamas inferiores, pero no se aportan medidas concretas para estas.
- Opciones de despliegue: Ultralytics (libreria nativa con la que se publica), exportacion a TensorRT bf16 (usada para medir la latencia), y en general cualquier runtime que soporte el formato PyTorch o safetensors generado por Ultralytics. No se confirma soporte directo declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3,61 ms por imagen (277 FPS) en red sin NMS a 960 px en RTX 4070 SUPER con TensorRT bf16, batch 1. El coste de 154,1 GFLOPs a 960 px da una referencia del trabajo por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| YOLO11m (este modelo) | 20,1M | no aplica | 61,1 | 3,61 | AGPL-3.0 | Hugging Face (dronefreak/bdd100k-yolo11m) |
| YOLO26m | no disponible | no aplica | 61,55 | 3,71 | no disponible | mismo zoo DetectionBench |
| YOLOv10m | no disponible | no aplica | 61,13 | no disponible | no disponible | mismo zoo DetectionBench |
| YOLOv8m | no disponible | no aplica | 60,89 | 3,87 | no disponible | mismo zoo DetectionBench |
| RF-DETR Nano | no disponible | no aplica | 56,9 | 2,10 (a 576 px) | no disponible | mismo zoo DetectionBench |

Los datos de licencia y disponibilidad de los modelos comparados no se detallan en la informacion proporcionada; pertenecen al mismo repositorio comparativo (DetectionBench) y comparten receta y split de evaluacion, por lo que la comparacion de mAP es consistente entre filas.

## Limitaciones y advertencias

- No es comparable al leaderboard oficial del test-server de BDD100K: el split de test oficial no tiene etiquetas publicadas, asi que el "test" usado es la validacion oficial de BDD100K (10.000 imagenes) y se reservo un 15% con semilla del train oficial como validacion adicional.
- Fuerte desequilibrio de clases: car (55,4%), traffic sign (18,6%) y traffic light (14,5%) dominan las cajas, mientras rider (0,4%), motor (0,2%) y sobre todo train (unas 150 cajas en todo el dataset) son raros; el rendimiento en train (mAP@50 de 0,7) es practicamente ruido.
- Objetos pequenos: la caja mediana ocupa solo el 0,09% del fotograma de 1280x720, y semaforos y senales son las clases mas pequenas y dificiles (medianas de unos 16 px y 21 px en resolucion nativa), de modo que sus puntuaciones dependen mucho de la resolucion de entrada.
- Solo etiquetas de deteccion: se han descartado las anotaciones de marcas viales y area transitable de BDD100K, por lo que el modelo cubre solo la deteccion 2D de objetos.
- Condiciones no desglosadas: las imagenes abarcan distintas meteorologias, horas del dia y escenas, pero las metricas estan agregadas y no se ha probado la generalizacion fuera de las escenas de carretera de EE. UU. que cubre BDD100K.
- Licencia de los datos: BDD100K permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- La licencia del modelo es AGPL-3.0, lo que impone obligaciones de copyleft en la distribucion y en el uso en red; conviene revisarla antes de integrar el modelo en productos comerciales.
- Antiguedad de las etiquetas: las anotaciones de deteccion reflejadas corresponden a la version original de 2018 (no a la fecha de publicacion del articulo en 2020), a traves de un espejo de Kaggle en dos saltos.
- Las precisiones y el recall se midieron con la convencion de mejor F1 de cada framework, por lo que no son directamente comparables entre familias (por ejemplo frente a RF-DETR Nano).
- Riesgo de alucinacion en deteccion: en clases raras y objetos pequenos hay mayor probabilidad de falsos negativos y de confundir clases, especialmente con condiciones de iluminacion adversas no evaluadas por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11m
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- arXiv referenciado en los tags: arXiv:2410.17725 (https://arxiv.org/abs/2410.17725)
- Demo banner (video): https://huggingface.co/dronefreak/bdd100k-yolo11m/resolve/main/assets/demo_banner.mp4
- Articulo original de BDD100K y licencia de datos: no disponible en la informacion proporcionada como enlace especifico.
