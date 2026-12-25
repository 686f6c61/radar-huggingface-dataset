# dronefreak/bdd100k-yolo26s

## Resumen

`bdd100k-yolo26s` es un detector de objetos YOLO26 en su variante "s" (small), publicado por el usuario dronefreak y afinado sobre el conjunto de datos BDD100K de escenas de conduccion. Parte del checkpoint preentrenado `Ultralytics/YOLO26` y aplica una receta de entrenamiento reproducible (DetectionBench) de 50 epocas a 960 px. Con aproximadamente 10,0 M de parametros, cubre la deteccion 2D de 10 clases de trafico: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

El modelo resulta relevante porque ofrece un punto de comparacion homogeneo entre familias de detectores (YOLO26, YOLO11, YOLOv10, YOLOv8, YOLOv9 y RF-DETR) evaluados con la misma receta y en el mismo split, con una latencia declarada de 1,73 ms por imagen (578 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, y sin necesidad de NMS. Los pesos ocupan 0,1 GB en el repositorio.

Su uso principal es la investigacion y el prototipado de percepcion para conduccion autonoma en escenas estadounidenses; la licencia del modelo es AGPL-3.0 y, ademas, la del dataset restringe la redistribucion a fines no comerciales sin permiso de UC Berkeley.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26 (Ultralytics), familia YOLO de una etapa, con asignacion sin NMS segun la model card |
| Parametros totales | 9.993.588 (aproximadamente 10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de inferencia declarada de 960 px) |
| Tipos de cuantizacion | No disponible en la model card; se menciona ejecucion en bf16 con TensorRT |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje; las clases son etiquetas en ingles) |
| Licencia | AGPL-3.0 (el dataset BDD100K anade restricciones no comerciales) |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics); el repo incluye tambien artefactos en safetensors y una matriz de confusion normalizada |
| Pipeline | object-detection |
| Libreria | Ultralytics |
| Dataset de ajuste | `dronefreak/BDD100K` |
| Coste computacional | 51,3 GFLOPs a 960 px |
| Latencia declarada | 1,73 ms (578 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

## Arquitectura y entrenamiento

Arquitectura YOLO26 en variante small: un detector de una sola etapa con backbone y neck convolucionales y cabeza de prediccion densa. La model card indica que la inferencia no requiere NMS, lo que reduce la latencia de postprocesado frente a las familias YOLOv8, YOLOv9 y YOLO11, para las que la comparativa excluye explicitamente el coste de NMS. No se detallan en la informacion disponible el numero de capas, el tipo de bloque convolucional ni si se emplea attention lineal u otro mecanismo especifico de YOLO26.

El ajuste se realizo con la receta de DetectionBench sobre BDD100K: 50 epocas, paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion emplea el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7, y la precision y la exhaustividad se miden en el umbral de mejor F1. Es importante senalar que el split denominado `test` es en realidad el conjunto de validacion oficial de BDD100K (10.000 imagenes), ya que el test oficial no tiene etiquetas publicas, y que el 15 % de entrenamiento retenido para validacion se selecciono con semilla fija.

## Capacidades

- Deteccion de objetos 2D en 10 clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia de una etapa sin NMS, con latencia muy baja en GPU (1,73 ms por imagen a 960 px en TensorRT bf16).
- Salida de cajas delimitadoras con puntuaciones de confianza por clase, directamente consumible con la API `predict` de Ultralytics.
- Integracion con el ecosistema Ultralytics: entrenamiento, validacion, exportacion a TensorRT y despliegue mediante el mismo flujo de trabajo.
- Funciona como imagen completa a resolucion configurable; la model card advierte que el rendimiento en clases pequenas depende fuertemente de la resolucion de entrada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No incluye deteccion de lineas de carril ni de area transitable: solo se conservaron las etiquetas de deteccion de objetos de BDD100K.

## Casos de uso

- Percepcion para vehiculos autonomos en prototipado: el modelo detecta coches, peatones, ciclistas, semaforos y senales en imagenes de carretera a 960 px, y su baja latencia (1,73 ms por fotograma en bf16 sobre una GPU de consumo) permite alimentar bucles de planificacion a alta frecuencia en bancos de pruebas.
- Sistemas de asistencia a la conduccion (ADAS) en investigacion: la deteccion conjunta de `person`, `bike`, `motor` y `car` con cajas y confianza permite construir alertas de colision frontal o avisos de angulo muerto dentro de un simulador o en un vehiculo instrumentado.
- Analisis de video de trafico urbano: aplicado cuadro a cuadro sobre grabaciones de camaras fijas o de drones, sirve para contar vehiculos, clasificar tipos de trafico y generar estadisticas de ocupacion por carril, apoyandose en la precision declarada de 75,49 % y el recall de 53,07 % en el split de evaluacion.
- Deteccion y catalogo de senalizacion vial: las clases `traffic sign` y `traffic light` alcanzan 75,08 y 71,46 de mAP@50 en el modelo, lo que permite inventariar senales y semaforos en recorridos capturados con camara embarcada para mantener mapas de infraestructura.
- Linea base de evaluacion comparativa: dado que la model card publica resultados de 14 modelos de seis familias con la misma receta y split, este checkpoint sirve como referencia reproducible al evaluar un detector nuevo o una receta de ajuste distinta sobre BDD100K.
- Filtrado previo en pipelines de anotacion: con un coste de 51,3 GFLOPs por imagen, el modelo puede preetiquetar automaticamente fotogramas de carretera antes de una revision humana, reduciendo el trabajo manual en la construccion de un dataset propio de conduccion.
- Despliegue en dispositivo embarcado con requisitos estrictos de latencia: al no necesitar NMS y pesar 0,1 GB en el repositorio, es candidato para exportacion a TensorRT u ONNX en plataformas con GPU integrada, siempre que se valide la precision tras cuantizar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub) sobre el split de evaluacion de `dronefreak/BDD100K` a 960 px:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 58,76 |
| mAP@50-95 (%) | 33,86 |
| Precision (%) | 75,49 |
| Recall (%) | 53,07 |
| Parametros | 10,0 M |
| FLOPs | 51,3 B @ 960 px |
| Latencia | 1,73 ms (578 FPS) |

Comparativa declarada por el autor en el mismo split y receta (familia small y modelos de referencia):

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

Notas del autor sobre la comparativa: latencia medida con TensorRT bf16, batch 1, sobre RTX 4070 SUPER y solo red; los YOLO a 960 px y RF-DETR a 576 px; el NMS de YOLOv8, YOLOv9 y YOLO11 no esta incluido; la exactitud se midio en PyTorch, no en el motor bf16.

Resultados por clase declarados por el autor:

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

- VRAM estimada: no disponible en la model card. Con aproximadamente 10 M de parametros en `best.pt`, la huella del modelo en fp32 ronda los 40 MB de pesos y la del repositorio completo es de 0,1 GB, por lo que el consumo de memoria vendra dominado por las activaciones a 960 px y por el motor de inferencia.
- GPU de referencia del autor: RTX 4070 SUPER, con 1,73 ms por imagen en TensorRT bf16 (batch 1, solo red, sin NMS).
- Cabe en GPU de consumo: si, segun la medicion publicada; el modelo es de 10,0 M de parametros y 51,3 GFLOPs a 960 px, por lo que cualquier GPU moderna con soporte de TensorRT o PyTorch deberia poder ejecutarlo, incluidas integradas con aceleracion.
- GPU de datacenter compatibles por formato: A100, H100 y similares mediante exportacion a TensorRT u ONNX; no se publican mediciones en esas tarjetas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT, ONNX u otros formatos que soporte el framework; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: 1,73 ms y 578 FPS declarados en TensorRT bf16 a 960 px con batch 1 sobre RTX 4070 SUPER; el resto de GPU y configuraciones no estan medidas.
- Requisito de software: `ultralytics` y `huggingface_hub` para cargar `best.pt`; los autores indican que la exactitud se midio en PyTorch y no en el motor bf16, por lo que conviene revalidar tras exportar.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K) | Latencia (ms, RTX 4070 SUPER, bf16) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **bdd100k-yolo26s** (este) | 10,0 M | 58,76 | 1,73 | AGPL-3.0 (modelo) + no comercial (datos) | Hub, `dronefreak/bdd100k-yolo26s` |
| YOLOv8s | no disponible | 57,93 | 1,62 | no disponible en la informacion | checkpoint de la zoo del autor |
| YOLO11s | no disponible | 57,63 | 1,61 | no disponible en la informacion | checkpoint de la zoo del autor |
| YOLOv10s | no disponible | 57,64 | no medido | no disponible en la informacion | checkpoint de la zoo del autor |
| RF-DETR Nano | no disponible | 56,90 | 2,10 (a 576 px) | no disponible en la informacion | checkpoint de la zoo del autor |

Frente a YOLOv8s, YOLO11s y YOLOv10s, este modelo gana entre 0,83 y 1,13 puntos de mAP@50 y entre 0,61 y 0,76 de mAP@50-95, con una latencia de red comparable y sin NMS, aunque 0,11 ms por encima de YOLOv8s. Frente a RF-DETR Nano obtiene mejor mAP@50 y mAP@50-95, una latencia ligeramente menor, pero un recall notablemente inferior (53,07 frente a 64,78) y menor precision (75,49 frente a 80,68). Los modelos de la familia `m` (YOLO26m, YOLOv10m, YOLO11m, YOLOv8m) superan a este modelo en exactitud entre 2,13 y 2,79 puntos de mAP@50, a cambio de aproximadamente el doble de latencia.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de BDD100K: el split denominado `test` es la validacion oficial (10.000 imagenes) y el 15 % de entrenamiento retenido se separo con semilla fija, por lo que las cifras no son comparables con resultados del servidor de test.
- Desequilibrio severo de clases: `car` (55,4 %), `traffic sign` (18,6 %) y `traffic light` (14,5 %) concentran las cajas, mientras que `rider` (0,4 %), `motor` (0,2 %) y sobre todo `train` (unas 150 cajas en todo el dataset) son muy raras. La metrica de `train` es practicamente ruido (mAP@50 de 0,36) y no debe usarse para tomar decisiones.
- Objetos pequenos: la caja mediana cubre solo el 0,09 % del fotograma de 1280x720 y los semaforos y senales tienen medianas de aproximadamente 16 px y 21 px en resolucion nativa; el rendimiento en esas clases depende criticamente de la resolucion de entrada.
- Solo deteccion de objetos: se descartaron las anotaciones de marcas de carril y area transitable de BDD100K, por lo que el modelo no cubre segmentacion de carril ni de calzada.
- Sin desglose por condiciones: las imagenes incluyen distintas meteorologias, horas del dia y escenas, pero las metricas estan agregadas y la generalizacion fuera de las escenas de carretera de EE. UU. no se ha probado.
- Licencia: el modelo se publica bajo AGPL-3.0, con las obligaciones de copyleft que implica para servicios en red; ademas, la licencia de BDD100K permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro, y el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- Revalidacion tras exportar: la exactitud se midio en PyTorch y la latencia en un motor TensorRT bf16, por lo que no se garantiza que la precision se mantenga en el motor exportado.
- Antiguedad de etiquetas: las etiquetas proceden de la publicacion de anotaciones de 2018, no de la fecha de la publicacion del articulo (2020), y se obtuvieron a traves de un espejo intermedio de Kaggle.
- No se han encontrado sesgos estudiados ni analisis demograficos en la informacion disponible; los sesgos derivados de escenas de conduccion de EE. UU. son, no obstante, esperables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26s
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLO26 (referenciado en los metadatos como `Ultralytics/YOLO26`)
- Articulo asociado: arxiv:2606.03748 (segun los tags del Hub)
- Demo del modelo: https://huggingface.co/dronefreak/bdd100k-yolo26s/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/bdd100k-yolo26s/resolve/main/confusion_matrix_normalized.png
