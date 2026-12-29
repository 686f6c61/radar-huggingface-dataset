# dronefreak/bdd100k-yolo26s

## Resumen

YOLO26s es un detector de objetos de la familia YOLO26 de Ultralytics, en su variante small (10,0 M de parametros). Este repositorio contiene un ajuste fino (fine-tuning) realizado por el usuario dronefreak sobre el conjunto de datos BDD100K, orientado a la deteccion de objetos en escenas de conduccion: peatones, ciclistas, vehiculos, senales de trafico y semaforos. El problema que resuelve es la deteccion 2D en tiempo real de los elementos relevantes para la percepcion de un vehiculo autonomo o de un sistema ADAS.

El modelo se publica dentro de DetectionBench, un banco de evaluacion que aplica una receta de entrenamiento y evaluacion homogenea a varios detectores (YOLOv8, YOLOv10, YOLO11, YOLO26 y RF-DETR). Su relevancia practica reside en el equilibrio entre precision y coste computacional: alcanza 58,76 de mAP@50 y 33,86 de mAP@50-95 en el split de test a 960 px, con 51,3 GFLOPs y 1,73 ms de latencia por imagen en TensorRT bf16 sobre una RTX 4070 SUPER.

Se distribuye en formato safetensors y PyTorch (best.pt) con licencia AGPL-3.0, y su uso esta condicionado tanto por esa licencia como por las restricciones no comerciales del propio dataset BDD100K. El repositorio ocupa 0,1 GB y cuenta con 532 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos de una etapa (familia Ultralytics YOLO26); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 9.993.588 (aproximadamente 10,0 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrenamiento 960 px |
| Tipos de cuantizacion | no disponible de forma explicita; se menciona ejecucion con TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 (con restricciones adicionales del dataset BDD100K para uso comercial) |
| Formato de pesos | safetensors y PyTorch (best.pt); libreria ultralytics |
| Tarea | object-detection |
| Clases | 10: person, rider, car, truck, bus, train, motor, bike, traffic light, traffic sign |
| Coste computacional | 51,3 GFLOPs a 960 px |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Ultralytics/YOLO26 en su variante small, una red de deteccion de objetos de una etapa basada en convoluciones. La informacion proporcionada no detalla la composicion interna de la arquitectura (bloques, cabeza de deteccion o mecanismos de asignacion de etiquetas), por lo que esos detalles quedan como no disponibles. El modelo opera sobre imagenes a 960 px y predice cajas delimitadoras con etiqueta de clase para las 10 categorias de BDD100K.

El ajuste fino se realizo con el framework DetectionBench sobre el dataset dronefreak/BDD100K: 50 epocas, paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. El split de test empleado es la validacion oficial de BDD100K (10.000 imagenes), ya que el test oficial no tiene etiquetas publicas, y se reservo un 15% del train oficial (muestreado con semilla) como validacion. La evaluacion se hizo con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7) en PyTorch, y la latencia se midio con un motor TensorRT bf16 que no incluye NMS. No se menciona el uso de tecnicas como RLHF, DPO o decodificacion especulativa, que en cualquier caso no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos 2D en escenas de conduccion para 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Localizacion de objetos pequenos relevantes para conduccion, como semaforos (mediana de unos 16 px a resolucion nativa) y senales de trafico (mediana de unos 21 px).
- Inferencia en tiempo real: 1,73 ms por imagen (578 FPS) con TensorRT bf16 en batch 1 sobre una RTX 4070 SUPER, excluyendo NMS.
- Integracion sencilla con la libreria `ultralytics` mediante `YOLO.predict` y descarga directa desde Hugging Face Hub.
- Despliegue con exportacion a TensorRT en precision bf16, segun la metodologia de medida del autor.
- No se documentan capacidades de segmentacion, deteccion de carriles, area transitable, clasificacion de escena ni procesamiento de lenguaje; el autor indica explicitamente que el modelo cubre solo la tarea de deteccion 2D de objetos.

## Casos de uso

- Percepcion para vehiculos autonomos o ADAS en entornos urbanos y de autopista: el modelo detecta vehiculos, peatones, ciclistas, senales y semaforos en imagenes de camara a 960 px con 1,73 ms de latencia de red, adecuado para pipelines que necesitan procesar video a alta frecuencia.
- Monitorizacion de trafico en camaras fijas: el detector identifica coches, autobuses, camiones y motos en flujos de video, y su bajo coste computacional (51,3 GFLOPs) permite desplegarlo en varios nodos de borde sin GPU de gama alta.
- Analisis de seguridad vial y auditoria de infraestructura: la deteccion de senales de trafico (mAP@50 de 75,08) y semaforos (71,46) permite inventariar y revisar el estado de la senalizacion a partir de imagenes capturadas por vehiculos.
- Sistemas de alerta para conductores: el modelo puede integrare en un pipeline embebido que detecte peatones y vehiculos en el campo de vision de la camara y dispare avisos, siempre que la latencia total incluya NMS y el resto del procesamiento.
- Generacion de etiquetas previas (pre-anotacion) para nuevos datasets de conduccion: con 58,76 de mAP@50, las detecciones pueden servir como propuesta inicial que un anotador humano revisa, acelerando la creacion de datos propios.
- Investigacion comparativa en deteccion vial: al formar parte del banco DetectionBench, el modelo permite reproducir experimentos y comparar familias YOLO y RF-DETR bajo una receta y una evaluacion comunes.
- Prototipado en robotica movil o vehiculos de reparto de baja velocidad: la combinacion de 10 M de parametros y capacidad de ejecucion en GPU de consumo facilita la validacion en plataformas con presupuesto energetico limitado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test a 960 px, evaluacion `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 58,76 |
| mAP@50-95 (%) | 33,86 |
| Precision (%) | 75,49 |
| Recall (%) | 53,07 |
| Parametros | 10,0 M |
| FLOPs | 51,3 B a 960 px |
| Latencia | 1,73 ms (578 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

Comparativa del zoo BDD100K de DetectionBench (mismos datos, receta y evaluacion; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS; YOLO a 960 px y RF-DETR a 576 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| **YOLO26s (este modelo)** | **58,76** | **33,86** | **75,49** | **53,07** | **1,73** |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 69,20 | 36,18 |
| rider | 50,54 | 25,90 |
| car | 82,84 | 51,82 |
| truck | 67,60 | 49,95 |
| bus | 66,94 | 52,46 |
| train | 0,36 | 0,14 |
| motor | 50,44 | 26,06 |
| bike | 53,12 | 27,11 |
| traffic light | 71,46 | 28,23 |
| traffic sign | 75,08 | 40,76 |

## Requisitos de hardware

- El modelo tiene 10,0 M de parametros y el repositorio pesa 0,1 GB, por lo que en precision completa (aproximadamente 40 MB en fp32) cabe con holgura en cualquier GPU de consumo, integrada de gama media o incluso en modulo de borde.
- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion. Con 10 M de parametros y un unico fotograma, el uso esperado es inferior a 1 GB, aunque el autor no publica cifras de memoria; la latencia declarada se midio en una RTX 4070 SUPER.
- GPU de referencia del autor: RTX 4070 SUPER con TensorRT bf16 (1,73 ms por imagen, 578 FPS, solo red, sin NMS). No se han publicado medidas en A100, H100 ni en GPUs de portatil.
- Opciones de despliegue: la libreria ultralytics (PyTorch) y TensorRT bf16, que es la configuracion empleada para medir latencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos; tampoco se detalla la exportacion a ONNX, OpenVINO u otros runtimes.
- Throughput estimado: 578 FPS por GPU en las condiciones declaradas. La latencia end-to-end real sera mayor al incluir NMS y postprocesado, cuyo coste no se ha publicado.
- A mayor resolucion de entrada, el coste aumenta respecto a los 960 px de entrenamiento; los objetos pequenos (semaforos y senales) son especialmente sensibles a la resolucion elegida.

## Comparativa con modelos similares

Modelos del mismo zoo DetectionBench evaluados con identica receta y metrica en BDD100K:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLO26s (este modelo) | 10,0 M | 58,76 | 33,86 | 1,73 | AGPL-3.0 | Hugging Face (dronefreak/bdd100k-yolo26s) |
| YOLOv8s | no disponible | 57,93 | 33,25 | 1,62 | no disponible | zoo DetectionBench |
| YOLOv10s | no disponible | 57,64 | 33,34 | no medido | no disponible | zoo DetectionBench |
| YOLO11s | no disponible | 57,63 | 33,10 | 1,61 | no disponible | zoo DetectionBench |
| RF-DETR Nano | no disponible | 56,90 | 31,58 | 2,10 | no disponible | zoo DetectionBench |
| YOLO26m | no disponible | 61,55 | 35,88 | 3,71 | AGPL-3.0 (al ser base Ultralytics) | zoo DetectionBench |

Frente a YOLOv8s, YOLOv10s y YOLO11s, el modelo gana entre 0,8 y 1,1 puntos de mAP@50 y entre 0,5 y 0,8 de mAP@50-95, con una latencia similar (1,73 ms frente a 1,61-1,62 ms en los modelos medidos). RF-DETR Nano logra mayor precision y recall (80,68 y 64,78) con menor mAP y mayor latencia, y se evalua a 576 px. Si se necesita mas precision, YOLO26m suma 2,8 puntos de mAP@50 a cambio de casi el doble de latencia; YOLO26n baja a 52,25 de mAP@50 con 0,91 ms. Para comparativas con detectores externos al zoo, no se han publicado datos en la informacion disponible.

## Limitaciones y advertencias

- Etiquetas desequilibradas: `car` (55,4% de las cajas), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan el dataset, mientras `rider` (0,4%), `motor` (0,2%) y sobre todo `train` (unos 150 cajas en todo el conjunto) son muy raras; el rendimiento en `train` (0,36 de mAP@50) es practicamente ruido. La precision en clases raras se mide sobre muy pocos ejemplos.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma de 1280x720, y semaforos y senales son las clases mas dificiles y dependientes de la resolucion de entrada.
- El split de test no es el test oficial de BDD100K: se usa la validacion oficial (10.000 imagenes) porque el test oficial no tiene etiquetas liberadas, por lo que los resultados no son comparables con la tabla de liderazgo oficial.
- Condiciones no desglosadas: las metricas se agregan sobre clima, hora del dia y escenas distintas, sin analisis por condicion. La generalizacion fuera de escenas viales de EE. UU. (unico ambito cubierto por BDD100K) no esta probada, por lo que puede degradarse con senalizacion europea.
- Solo deteccion 2D: las anotaciones de marcado de carriles y area transitable de BDD100K se han descartado; el modelo no cubre esas tareas.
- Las metricas son declaradas por el autor y aparecen como no verificadas en el model-index; la precision se midio en PyTorch y la latencia en un motor bf16 diferente, de modo que ambos numeros no proceden del mismo binario.
- Licencia de datos: BDD100K permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro, con aviso; el uso comercial requiere permiso expreso de la Office of Technology Licensing de UC Berkeley. La licencia del codigo del modelo es AGPL-3.0, que impone obligaciones de copyleft sobre el software que lo incorpora.
- Vintage de las etiquetas: corresponden a la publicacion de 2018 de BDD100K, no a la fecha del articulo de 2020; se obtuvieron a traves de un espejo de Kaggle. Conviene verificar discrepancias con versiones mas recientes.
- Riesgo de alucinacion en el sentido de detecciones espurias o cajas con baja confianza, especialmente en clases raras y objetos pequenos; se recomienda ajustar el umbral de confianza por caso de uso.
- No se publican sesgos especificos por geografia, iluminacion o clima mas alla de la advertencia general de generalizacion no probada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26s
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K
- Framework DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Articulo BDD100K: https://arxiv.org/abs/1805.04687
- Referencia arXiv incluida en los tags del modelo (2606.03748): https://arxiv.org/abs/2606.03748
- Demo del autor en el repositorio: https://huggingface.co/dronefreak/bdd100k-yolo26s/resolve/main/assets/demo_banner.mp4
