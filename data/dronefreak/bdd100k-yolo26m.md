# dronefreak/bdd100k-yolo26m

## Resumen

YOLO26m finetuneado sobre BDD100K es un detector de objetos de la familia Ultralytics YOLO26, ajustado por el usuario dronefreak para la tarea de deteccion de objetos en escenas de conduccion autonoma. El modelo parte del checkpoint base Ultralytics/YOLO26 en su variante media (21,9 millones de parametros) y se entrena sobre el dataset BDD100K, que cubre diez clases de trafico: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

El modelo resuelve la deteccion 2D de objetos en imagenes de carretera a resolucion de entrada de 960 px, con un coste computacional de 169,7 GFLOPs. Su relevancia actual radica en que forma parte de un zoo comparativo reproducible (DetectionBench) que evalua de forma homogenea varias familias YOLO (v8, v9, v10, v11 y 26) sobre el mismo split de BDD100K, lo que permite comparar variantes sin sesgos de receta de entrenamiento.

La licencia del modelo es AGPL-3.0, mientras que los datos de BDD100K tienen su propia licencia que restringe la redistribucion a fines educativos, de investigacion y sin animo de lucro, lo que condiciona el uso comercial del modelo resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics, detector de objetos de una etapa) |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors / best.pt para Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors y best.pt (Ultralytics) |
| Resolucion de entrada | 960 px (entrenamiento y evaluacion) |
| FLOPs | 169,7 GFLOPs @ 960 px |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLO26 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26, en su variante media (sufijo "m"). La arquitectura sigue el esquema habitual de Ultralytics: backbone convolucional con extraccion de caracteristicas multiescala, cuello de agregacion de caracteristicas y cabeza de deteccion densa que predice cajas y clases en una sola pasada. No se dispone de detalles adicionales de la arquitectura interna en la informacion proporcionada.

El entrenamiento se realizo mediante finetune desde Ultralytics/YOLO26 con la receta de DetectionBench: 50 epocas planificadas (detenido en la 47 por early stopping con paciencia 10), batch de 16, resolucion de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. La evaluacion se realiza con el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7; precision y recall se reportan en la confianza de mejor F1.

Es importante senalar que el split denominado "test" en esta evaluacion corresponde en realidad al conjunto de validacion oficial de BDD100K (10.000 imagenes), ya que el test oficial no tiene etiquetas publicas; ademas, se reservo un 15% del train oficial (con semilla fija) como validacion. Por tanto, los resultados no son comparables con el leaderboard oficial de BDD100K.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion, con diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia sobre imagenes individuales y, por extension de Ultralytics, sobre video y flujos de camara mediante `model.predict`.
- Deteccion multiescala, con rendimiento especialmente bueno en clases grandes (car, truck, bus) y limitado en objetos pequenos (semaforos y senales).
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a formatos como ONNX, TensorRT o TFLite, aunque no se detalla en la ficha).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente de vision.
- No cubre tareas de segmentacion, lane marking ni drivable area: las etiquetas de BDD100K correspondientes se descartaron.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS: el modelo puede procesar fotogramas de camara a 960 px para localizar coches, camiones, autobuses, peatones y ciclistas, con mAP@50 de 84,51 en coche y 73,33 en persona, adecuado para alertas de colision o conteo de trafico.
- Analisis de video de trafico urbano: integrado en un pipeline de Ultralytics sobre secuencias de video, permite contar vehiculos por carril, estimar densidad de trafico y detectar infracciones basicas en grabaciones de camaras fijas.
- Deteccion de semaforos y senales para navegacion: con mAP@50 de 73,19 en semaforos y 77,77 en senales, puede alimentar modulos de reconocimiento de senalizacion, aunque la resolucion de entrada debe mantenerse alta porque estos objetos son pequenos (medianas de 16 y 21 px a resolucion nativa).
- Benchmarking y seleccion de detectores: al formar parte del zoo DetectionBench con receta y evaluacion homogeneas, sirve como referencia para comparar familias YOLO y RF-DETR antes de elegir un detector para produccion.
- Prototipado de conduccion autonoma en investigacion: util como baseline rapido para experimentos academicos sobre BDD100K, con la ventaja de que el codigo de entrenamiento y evaluacion es reproducible (semilla 0, receta documentada).
- Sistemas de vigilancia y analisis de escenas viales no comerciales: en entornos educativos o de investigacion sin animo de lucro, puede desplegarse para monitorizacion de accesos, conteo de bicicletas y motos o analisis de ocupacion de vias.
- Generacion de pseudoetiquetas: el modelo puede usarse para preanotar imagenes de carretera y acelerar el etiquetado manual en nuevos datasets de conduccion, siempre que se respete la licencia de los datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (validacion oficial de BDD100K, 10.000 imagenes, 960 px, conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 61,55 |
| mAP@50-95 | 35,88 |
| Precision | 77,04 |
| Recall | 56,05 |

Comparativa del zoo BDD100K publicado por el autor (misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m (este modelo) | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 73,33 | 39,11 |
| rider | 54,43 | 29,24 |
| car | 84,51 | 53,05 |
| truck | 70,88 | 52,35 |
| bus | 70,14 | 54,70 |
| train | 1,57 | 0,98 |
| motor | 53,35 | 27,45 |
| bike | 56,29 | 29,72 |
| traffic light | 73,19 | 29,53 |
| traffic sign | 77,77 | 42,69 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 21,9 M de parametros y pesos en precision completa el modelo ocupa aproximadamente 87 MB, por lo que en FP16 o INT8 cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el modelo es lo bastante pequeno para ejecutarse en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como en GPUs de datacenter (A100, H100) para procesamiento por lotes a gran escala. No hay datos especificos de latencia o throughput publicados.
- Cabe en GPU consumer: si, con margen amplio, incluso en GPUs de gama media; el cuello de botella es la resolucion de entrada (960 px) y el numero de imagenes por lote, no el tamano del modelo.
- Opciones de despliegue: inferencia nativa con Ultralytics (`YOLO(...).predict`), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics (no se detalla en la ficha pero es el flujo habitual de la libreria). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K) | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26m (este modelo) | 21,9 M | 61,55 | 35,88 | AGPL-3.0 (modelo) + licencia BDD100K | Hugging Face (dronefreak/bdd100k-yolo26m) |
| YOLOv10m | no disponible | 61,13 | 35,63 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO11m | no disponible | 61,10 | 35,57 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLOv8m | no disponible | 60,89 | 35,47 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| RF-DETR Nano | no disponible | 56,90 | 31,58 | no disponible | Zoo DetectionBench |

El modelo supera ligeramente a YOLOv10m, YOLO11m y YOLOv8m en mAP@50 y mAP@50-95 dentro de la misma receta, con una precision notablemente superior (77,04 frente a 66-76). RF-DETR Nano obtiene menor mAP pero mayor precision y recall, lo que refleja una convencion de evaluacion distinta.

## Limitaciones y advertencias

- Sesgo de clases: `car` (55,4% de las cajas), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan el dataset, mientras que `rider` (0,4%), `motor` (0,2%) y `train` (unas 150 cajas en todo el dataset) son muy raras. El rendimiento en `train` (mAP@50 de 1,57) es practicamente ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma de 1280x720; semaforos y senales tienen medianas de unos 16 y 21 px a resolucion nativa, por lo que su deteccion depende criticamente de la resolucion de entrada.
- Evaluacion no comparable con el leaderboard oficial: el split "test" usado es la validacion oficial de BDD100K, no el test con etiquetas ocultas, y parte del train se reservo para validacion.
- Condiciones no desglosadas: los resultados se agregan sobre clima, hora del dia y escenas sin analisis por subconjunto; la generalizacion fuera de escenas viales de EE. UU. no esta probada.
- Solo deteccion 2D: no se incluyen lane marking ni drivable area, por lo que no sirve para tareas de segmentacion o comprension de calzada.
- Licencia AGPL-3.0 en el modelo: impone obligaciones de copyleft si se distribuye o se ofrece como servicio en red; para uso comercial cerrado puede requerir licencia alternativa de Ultralytics.
- Licencia de datos BDD100K: permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de UC Berkeley, por lo que el modelo entrenado con estos datos hereda esa restriccion practica.
- Etiquetas de 2018: las anotaciones provienen de la release original de 2018 de BDD100K (via un mirror de Kaggle), no de una version posterior; puede haber diferencias con anotaciones mas recientes.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos en condiciones de baja visibilidad o clases poco representadas; no se han publicado estudios de calibracion ni de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26m
- Dataset BDD100K (mirror del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper BDD100K (arXiv): https://arxiv.org/abs/1805.04687
- Referencia arXiv citada en tags: https://arxiv.org/abs/2606.03748
