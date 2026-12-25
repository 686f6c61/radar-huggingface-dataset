# dronefreak/bdd100k-rfdetr-nano

## Resumen

El modelo `dronefreak/bdd100k-rfdetr-nano` es un detector de objetos de la familia RF-DETR (Real-time Detection Transformer) afinado por el autor dronefreak sobre el conjunto de datos BDD100K (Berkeley DeepDrive), un corpus de escenas de conduccion en carretera. Parte del checkpoint base `Roboflow/rf-detr-nano`, desarrollado por Roboflow, y ha sido ajustado con el framework DetectionBench para la tarea de deteccion de objetos en 2D con diez clases propias del dominio de conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.

El modelo combina la arquitectura DETR, que elimina la necesidad de supresion de no maximos (NMS) y permite una inferencia de una sola etapa, con un tamano compacto de 30,5 millones de parametros y una latencia de 2,10 ms por imagen (476 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER. En el split de evaluacion del autor obtiene 56,9 % de mAP@50, 31,58 % de mAP@50-95, 80,68 % de precision y 64,78 % de recall.

Su relevancia actual radica en que ofrece un detector de objetos voltrado en el dominio de conduccion autonoma con licencia Apache 2.0 (aunque los datos subyacentes tienen restricciones), publicacion abierta en Hugging Face y una receta de entrenamiento reproducible, lo que facilita tanto la investigacion en escenas viales como la integracion en prototipos de vehiculos autonomos y sistemas de asistencia a la conduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (DETR-based, transformer de deteccion de objetos) |
| Parametros totales | 30,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoints PyTorch (`checkpoint_best_total.pth`); el repositorio esta etiquetado como `safetensors` |
| Tamano del repositorio | 0,3 GB |
| Libreria | rfdetr |

## Arquitectura y entrenamiento

RF-DETR Nano sigue la arquitectura de los modelos DETR (Detection Transformer), que sustituyen la deteccion clasica basada en anclas y NMS por un mecanismo de attention sobre un conjunto de queries de objeto. La version "Nano" de Roboflow esta disenada para inferencia en tiempo real: el autor indica que no requiere NMS y que la latencia medida con TensorRT bf16 a batch 1 sobre una RTX 4070 SUPER es de 2,10 ms por imagen (476 FPS), lo que confirma su orientacion a entornos con requisitos estrictos de tiempo real. El modelo se evalua a resolucion de entrada de 576 px sobre el split de test.

El ajuste fino se realizo con el framework DetectionBench del mismo autor, bajo una receta uniforme aplicada a toda una familia de modelos de la zoo de BDD100K. El entrenamiento duro 30 epochs (detenido en el 29), con paciencia de 8, batch de 16, resolucion de 576 px, optimizador AdamW con lr 0,0001 y semilla 42. El conjunto de datos es BDD100K con etiquetas de 2018 (no las de la publicacion del paper en 2020), procedentes de un espejo de Kaggle de dos saltos; solo se utilice la tarea de deteccion de objetos 2D, descartando anotaciones de marcas de carril y area transitable. La evaluacion se realiza con metricas de Supervision y precision/recall al umbral de confianza que maximiza F1 (IoU 0,5).

## Capacidades

- Deteccion de objetos en 2D en escenas de conduccion en carretera con diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia en tiempo real sin NMS, con una latencia de 2,10 ms por imagen medido en TensorRT bf16 a batch 1 en RTX 4070 SUPER (476 FPS).
- Predicciones con umbral de confianza configurable (el ejemplo de la model card usa `threshold=0.25`).
- Integracion con la libreria `rfdetr` de Python y descarga via `huggingface_hub`.
- Capacidad especifica para objetos pequenos del dominio vial, como semaforos y senales de trafico (medianas de aproximadamente 16 px y 21 px en resolucion nativa 1280x720).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, capacidades multilingues ni funciones de agente: es un modelo puramente de vision por computador.

## Casos de uso

- Asistencia a la conduccion en tiempo real: el modelo detecta vehiculos,peatones y ciclistas a 476 FPS, lo que permite alimentar modulos de planificacion o alerta en vehiculos con hardware modesto. Su arquitectura sin NMS reduce la latencia de postprocesado.
- Vigilancia de trafico y analitica vial: procesando grabaciones de camaras de trafico o drones, se cuentan coches, camiones, motos y autobuses por fotograma sin necesidad de reentrenar.
- Deteccion de senales y semaforos para sistemas de aviso: las clases traffic light (mAP@50 de 64,87 %) y traffic sign (70,08 %) permiten construir alertas de velocidad o de estado de semaforo, siempre ajustando la resolucion de entrada porque estos objetos son muy pequenos.
- Prototipado academico y benchmarking: al publicar la receta completa (30 epochs, batch 16, 576 px, adamw lr 0,0001), el modelo sirve como linea base reproducible para comparar nuevas tecnicas de deteccion sobre BDD100K.
- Integracion en pipelines de `rfdetr`: la API `RFDETRNano(pretrain_weights=...)` y `model.predict()` facilitan su inclusion en scripts de investigacion sin infraestructura adicional.
- Analisis de seguridad vial en carretera: al ser un detector de dominio especifico (escenas de conduccion de EE. UU. en BDD100K), se puede usar para agregar estadisticas de densidad de trafico y tipos de vehiculo en mapas de siniestralidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en su model-index (split de test de BDD100K, 10.000 imagenes correspondientes al split oficial de validacion, 576 px, Supervision mAP):

| Metrica | Valor |
|---|---:|
| mAP@50 | 56,9 % |
| mAP@50-95 | 31,58 % |
| Precision (IoU 0,5, confianza de mejor F1) | 80,68 % |
| Recall (IoU 0,5, confianza de mejor F1) | 64,78 % |
| Parametros | 30,5M |
| FLOPs | no disponible |
| Latencia | 2,10 ms (476 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER) |

Resultados por clase del split de test (mAP@50 / mAP@50-95):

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

Comparativa declarada por el autor en la zoo de BDD100K (misma receta DetectionBench, split de test; latencia TensorRT bf16 a batch 1 en RTX 4070 SUPER; YOLO a 960 px, RF-DETR a 576 px; NMS de YOLOv8, YOLOv9 y YOLO11 no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| **RF-DETR Nano** | **56,9** | **31,58** | **80,68** | **64,78** | **2,10** |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo ocupa 0,3 GB en disco y el modelo tiene 30,5M de parametros, lo que en bf16 equivale aproximadamente a 61 MB solo de pesos; el autor no publica cifras de VRAM.
- GPU de referencia del autor: RTX 4070 SUPER, donde se midio la latencia de 2,10 ms con TensorRT bf16 a batch 1.
- El modelo cabe con holgura en GPU de consumo; no hay datos publicados para GPUs de datacenter (A100, H100) ni para otras consumer (RTX 4090, etc.).
- Opciones de despliegue: la libreria oficial es `rfdetr` (PyTorch). El autor reporta inferencia via TensorRT en bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a deteccion de objetos).
- Latencia y throughput: 2,10 ms por imagen / 476 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS). Precision/recall se midieron en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 (BDD100K test) | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| RF-DETR Nano (este) | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 | Apache 2.0 (datos BDD100K con restricciones) | Hugging Face, `rfdetr` |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 | no disponible en esta ficha | zoo BDD100K del autor |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 | no disponible en esta ficha | zoo BDD100K del autor |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 | no disponible en esta ficha | zoo BDD100K del autor |

Notas de comparacion: el RF-DETR Nano destaca en precision y recall (80,68 % y 64,78 %) frente a los YOLO de su rango, mientras que modelos mas grandes como YOLO26m o YOLOv10m le superan en mAP@50 y mAP@50-95 a costa de mayor latencia y, segun el autor, sin NMS incluido en las cifras de YOLO. Las latencias de YOLO se midieron a 960 px y RF-DETR a 576 px, por lo que no son directamente comparables en coste de entrada.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial del test server de BDD100K: el split de test utilizado es el split oficial de validacion (10.000 imagenes), ya que las etiquetas del test oficial no estan publicadas; ademas se reservo una porcion sembrada del 15 % del train oficial para validacion.
- Desequilibrio severo de clases: `car` (55,4 %), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan las cajas, mientras que `rider` (0,4 %), `motor` (0,2 %) y especialmente `train` (aproximadamente 150 cajas en todo el dataset) son muy raras; la metrica de `train` (mAP@50 de 5,43) esta cerca del ruido.
- Objetos pequenos: la caja mediana ocupa solo el 0,09 % del fotograma 1280x720, y semaforos y senales tienen medianas de ~16 px y ~21 px en resolucion nativa, por lo que sus resultados dependen fuertemente de la resolucion de entrada.
- Solo deteccion 2D: no se incluyen anotaciones de marcas de carril ni de area transitable de BDD100K.
- Condiciones no desglosadas: las imagenes abarcan diferentes condiciones meteorologicas, horas del dia y escenas, pero las metricas se agregan sobre todas ellas; la generalizacion fuera de escenas viales de EE. UU. (las que cubre BDD100K) no ha sido evaluada.
- Restriccion de licencia sobre los datos: la licencia de BDD100K permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro, con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de la Universidad de California en Berkeley. No es una licencia de no redistribucion en bloque.
- Etiquetas de 2018 (frente a la publicacion del paper en 2020), obtenidas de un espejo de Kaggle de dos saltos, lo que puede introducir discrepancias respecto a anotaciones mas recientes.
- Riesgo de alucinacion: como todo detector, puede generar falsos positivos y cajas imprecisas, especialmente en clases raras y objetos pequenos; no hay datos de calibracion publicados.
- Sesgos conocidos: no se publican analisis de sesgo por demografia, clima o geografia; solo se advierte de la no generalizacion fuera de EE. UU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano
- Conjunto de datos BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper BDD100K (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Paper referenciado en los tags (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Demo (video y poster): https://huggingface.co/dronefreak/bdd100k-rfdetr-nano/resolve/main/assets/demo_banner.mp4
