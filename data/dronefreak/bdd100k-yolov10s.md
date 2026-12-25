# dronefreak/bdd100k-yolov10s

## Resumen

`dronefreak/bdd100k-yolov10s` es un modelo de deteccion de objetos YOLOv10s afinado sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo publica el usuario `dronefreak` en Hugging Face como parte de un zoo de modelos de deteccion (DetectionBench) que comparte receta de entrenamiento y evaluacion entre familias (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR).

El modelo parte de la arquitectura Ultralytics/YOLOv10, con 8,1 millones de parametros y una unica pasada sin NMS (la innovacion principal de YOLOv10 es la prediccion consistente dual para eliminar la supresion no maxima). Resuelve la tarea de deteccion 2D de 10 clases de trafico (persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico) sobre imagenes de carretera de 1280x720.

Su relevancia practica es doble: por un lado ofrece una linea base ligera y reproducible para deteccion en conduccion autonoma; por otro, sirve como referencia comparativa dentro del zoo BDD100K del autor, donde se evaluan modelos de distintos tamanos bajo la misma receta. La licencia AGPL-3.0 del codigo y la licencia no comercial de los datos BDD100K condicionan fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (Ultralytics), detector de una etapa sin NMS |
| Parametros totales | 8.116.396 (8,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 960 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `best.pt`; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (modelo); datos BDD100K con licencia no comercial para redistribucion |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | `dronefreak/BDD100K` |
| Entrada | imagen (entrenado y evaluado a 960 px) |
| Clases | 10 (person, rider, car, truck, bus, train, motor, bike, traffic light, traffic sign) |
| Coste computacional | 56,5 GFLOPs a 960 px |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv10s es un detector de una etapa basado en una red troncal y cuello de tipo CSP/C2f, con cabeza de deteccion desacoplada. La innovacion de YOLOv10 frente a YOLOv8 es el emparejamiento consistente dual (dual label assignment) que permite la prediccion sin NMS, reduciendo la latencia de inferencia. El modelo tiene 8,1 millones de parametros y un coste de 56,5 GFLOPs con entrada de 960 px.

El afinado se realizo con DetectionBench sobre BDD100K: 50 epocas, paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La particion empleada es el split de validacion oficial de BDD100K (10.000 imagenes) usado como test, y un 15% del conjunto oficial de entrenamiento reservado para validacion. No se reporta uso de RLHF/DPO ni tecnicas de aprendizaje por refuerzo (no aplica en un detector).

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de trafico para 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia de una pasada sin NMS en YOLOv10, lo que simplifica el postprocesado.
- Generacion de cajas delimitadoras con clase y puntuacion de confianza; umbral ajustable (por ejemplo `conf=0.25`).
- Ajedrez de resolucion de entrada: fue entrenado y evaluado a 960 px, con especial sensibilidad a la resolucion para objetos pequenos (semforos y senales).
- No soporta tool calling, agentes, razonamiento multilingue ni capacidades de vision-lenguaje: es exclusivamente un detector.
- No cubre segmentacion de carril ni area transitable de BDD100K (solo etiquetas de deteccion).

## Casos de uso

- Prototipado de deteccion en vehiculo autonomo: usar como linea base de deteccion 2D a 960 px para validar pipelines de percepcion antes de pasar a modelos mayores (YOLOv10m, YOLO26m) del mismo zoo.
- Investigacion comparativa reproducible: al compartir receta con el resto del zoo BDD100K, permite comparar familias (YOLOv8/v9/v10/v11, RF-DETR) bajo las mismas condiciones de datos y evaluacion.
- Deteccion de senales y semaforos en imagenes de carretera: el modelo obtiene 73,45 mAP@50 en `traffic sign` y 69,46 en `traffic light`; util en prototipos de asistencia a la conduccion para avisos de senalizacion.
- Analisis offline de flotas o grabaciones: procesar lotes de imagenes de camaras de trafico para inventariar objetos (vehiculos, peatones, ciclistas) y construir estadisticas de escena.
- Pruebas de sistemas de vision a bordo en edge: con 8,1 M de parametros y 56,5 GFLOPs es viable ejecutar en GPUs de consumo o plataformas embebidas para demos y validacion tecnica.
- Benchmark interno de calidad de datos: usar las metricas por clase (especialmente las clases raras como `train`, `motor` y `rider`) para diagnosticar desbalance y guiar procesos de anotacion o aumento de datos.
- Referencia para evaluacion de falsos positivos/negativos en tareas de deteccion de trafico (precision 75,02% y recall 52,12% en el test split del zoo).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `test` de `dronefreak/BDD100K` a 960 px, evaluacion Ultralytics `val` con conf 0,001 e IoU 0,7; precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 57,64 |
| mAP@50-95 (%) | 33,34 |
| Precision (%) | 75,02 |
| Recall (%) | 52,12 |
| Parametros | 8,1 M |
| FLOPs | 56,5 B @ 960 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,54 | 35,76 |
| rider | 50,32 | 26,53 |
| car | 82,49 | 51,66 |
| truck | 67,45 | 49,63 |
| bus | 66,24 | 51,65 |
| train | 0,0 | 0,0 |
| motor | 47,39 | 24,12 |
| bike | 51,03 | 26,61 |
| traffic light | 69,46 | 27,47 |
| traffic sign | 73,45 | 40,02 |

Nota del autor: los resultados no son comparables con la leaderboard oficial de BDD100K porque el split de test oficial no tiene etiquetas publicas; aqui se emplea la validacion oficial (10.000 imagenes) como test y un 15% del train para validacion.

## Requisitos de hardware

- Inferencia de muy bajo coste: 8,1 M de parametros y 56,5 GFLOPs a 960 px; debe caber en cualquier GPU de consumo con varios GB de VRAM (estimacion no publicada, pero el modelo es una fraccion de los detectores de media escala).
- GPU recomendadas: para inferencia de produccion, RTX 4070 SUPER o superior; para entrenamiento o lotes grandes, A100/H100 o GPU de 24 GB o mas.
- Compatibilidad con GPU de consumo: si, el modelo es lo bastante pequeno para GPUs de gama media/alta (por ejemplo RTX 3060 en adelante); no se reportan cifras de VRAM especificas.
- Latencia de referencia en el zoo (red, batch 1, TensorRT bf16, RTX 4070 SUPER): YOLOv8s 1,62 ms, YOLO11s 1,61 ms, YOLO26s 1,73 ms, RF-DETR Nano 2,10 ms; la latencia de YOLOv10s aparece como no medida.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (metodo usado en la medicion del zoo); no se documentan despliegues con vLLM, llama.cpp u Ollama (no aplican a un detector).
- No se proporcionan cifras de throughput ni cuantizaciones optimizadas para edge (INT8/FP16) en la informacion disponible.

## Comparativa con modelos similares

Comparativa dentro del zoo BDD100K del mismo autor (misma receta y evaluacion sobre el split test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 576 px; la latencia de YOLOv8/v9/v11 no incluye NMS. Un guion significa no medido.

## Limitaciones y advertencias

- No es comparable con la leaderboard oficial de BDD100K: el test usado es la validacion oficial (10.000 imagenes) y el modelo no ha visto el test real sin etiquetas.
- Clases extremadamente raras: `train` tiene unas 150 cajas en todo el dataset y obtiene 0,0 mAP; `motor` (0,2% de cajas) y `rider` (0,4%) tambien tienen metricas poco fiables.
- Objetos pequenos: la caja mediana ocupa solo el 0,09% del fotograma 1280x720; semaforos (mediana ~16 px) y senales (~21 px) dependen mucho de la resolucion de entrada.
- Solo etiquetas de deteccion: no cubre marcas de carril ni area transitable de BDD100K.
- Condiciones no desglosadas: las metricas se agregan sobre clima, hora del dia y escena; la generalizacion fuera de escenas viales de EE. UU. no esta probada.
- Licencia: AGPL-3.0 para el modelo y restricciones no comerciales para la redistribucion de BDD100K (permite uso educativo, investigacion y sin animo de lucro con aviso; uso comercial requiere permiso de UC Berkeley Office of Technology Licensing).
- Las etiquetas BDD100K son de la version de 2018 (no de la publicacion de 2020) segun el autor, obtenidas a traves de un espejo de Kaggle.
- Metricas declaradas por el autor y marcadas como no verificadas (`verified: false`).
- Riesgo de alucinacion en el sentido de falsos positivos/negativos propio de un detector: precision 75,02% y recall 52,12% implican una tasa apreciable de omisiones, especialmente en clases raras y objetos pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10s
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv10 (arXiv 2405.14458): https://arxiv.org/abs/2405.14458
- Marco Ultralytics: https://github.com/ultralytics/ultralytics
- Demo (video): https://huggingface.co/dronefreak/bdd100k-yolov10s/resolve/main/assets/demo_banner.mp4
