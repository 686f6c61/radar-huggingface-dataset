# dronefreak/uavdt-yolov10l

## Resumen

`dronefreak/uavdt-yolov10l` es un ajuste fino del detector YOLOv10l de Ultralytics sobre el conjunto de datos UAVDT (UAV Detection and Tracking), especializado en deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` como parte de la familia de modelos "UAVDT model zoo" del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que compara arquitecturas YOLO y RF-DETR bajo las mismas condiciones.

El modelo tiene 25.867.874 parametros (unos 25,9 M) y un coste computacional de 327,4 GFLOPs a 1024 px segun la model card. Su interes practico esta en dos frentes: por un lado, es un ejemplo reproducible de deteccion de objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) en escenarios de trafico aereo; por otro, la tabla comparativa del zoo permite situar YOLOv10l frente a YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR con la misma receta y el mismo split de test.

En el split de test de UAVDT a 1024 px obtiene 29,16 % de mAP@50 y 16,54 % de mAP@50-95, con 36,9 % de precision y 35,6 % de recall. Son cifras bajas en terminos absolutos, y el propio autor advierte de que deben leerse como comparacion relativa entre arquitecturas y no como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de una sola etapa, transformer, sin NMS), variante "l" (large) |
| Parametros totales | 25.867.874 (~25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrenamiento y evaluacion de 1024 px, con calculo declarado de 327,4 GFLOPs a 1024 px |
| Tipos de cuantizacion | no disponible; los pesos se publican en `best.pt` (PyTorch) y el repo usa la libreria ultralytics, que permite exportacion a otros formatos no documentados en la ficha |
| Idiomas soportados | no aplica (modelo de vision; el campo `languages` del Hub esta vacio) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), tamano del repo 0,1 GB, tag `safetensors` en el Hub |

## Arquitectura y entrenamiento

YOLOv10l es un detector de objetos de una sola etapa, enraizado en la familia YOLO de Ultralytics, que introduce el entrenamiento consistente con doble asignacion y la prediccion dual para eliminar la supresion no maxima (NMS) en la fase de inferencia. El modelo base es `Ultralytics/YOLOv10` y esta especializado mediante ajuste fino sobre UAVDT.

El ajuste fino se realizo con la receta de DetectionBench: 30 epocas planificadas con parada temprana y `patience` 8 (finalizo en la epoca 11), batch 16, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. Los datos proceden del conjunto UAVDT, unas 40,7 k imagenes etiquetadas derivadas de 50 secuencias de video; las 50 secuencias de solo seguimiento del dataset original no tienen etiquetas de deteccion y quedaron excluidas. El split de validacion se separo por secuencia y no por fotograma para evitar fuga de informacion entre fotogramas casi identicos, aunque la diversidad efectiva es mucho menor que el recuento bruto de imagenes.

La evaluacion se realizo con la funcion `val` de Ultralytics a 1024 px, con `conf` 0,001 e IoU 0,7, calculando precision y recall en el punto de mejor F1.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV): tres clases anotadas, `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la caja mediana del dataset ocupa solo el 0,14 % del area de la imagen.
- Razonamiento espacial a alta resolucion (1024 px) para extraccion de cajas delimitadoras y confianzas.
- Inferencia sin NMS gracias al diseno de YOLOv10, lo que simplifica el postprocesado.
- Integracion directa con la API de Ultralytics (`YOLO(...)`), con `predict()`, `show()`, `val()` y exportacion a otros formatos de la libreria.
- No soporta texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo de razonamiento ni de capacidades de vision-lenguaje.

## Casos de uso

- Vigilancia de trafico aereo: procesar fotogramas de un dron sobre una carretera y contar vehiculos por clase; el modelo esta entrenado sobre 50 secuencias de video de trafico y trabaja a 1024 px, adecuado para deteccion de vehiculos pequenos desde altura.
- Analisis de aparcamiento y ocupacion: deteccion de `car` con 39,54 % de mAP@50-95 en esa clase, util para estimar densidad de plazas en lotes vistos desde el aire con postprocesado de agregacion temporal.
- Linea base de investigacion en deteccion aerea: comparar nuevas arquitecturas contra un YOLOv10l entrenado con una receta publicada y reproducible (misma resolucion, epocas, semilla y regla de split).
- Seguimiento multiobjeto aguas abajo: usar las detecciones por fotograma como entrada de un tracker (SORT, ByteTrack) para reconstruir trayectorias en secuencias de dron; la inferencia sin NMS reduce el coste del paso previo.
- Monitorizacion de flotas y vias en estudios de movilidad: contabilizar `truck` y `bus` aunque con precision baja (6,32 % y 8,17 % de mAP@50 respectivamente), por lo que solo es viable con umbrales conservadores y revision humana.
- Pruebas de concepto de despliegue en borde: el tamaño de 25,9 M de parametros y el repo de 0,1 GB permiten correrlo en GPU de consumo o en hardware embebido con exportacion de Ultralytics, antes de decidir un detector definitivo.
- Evaluacion de sesgos de conjunto de datos: usar la matriz de confusion normalizada y los resultados por clase para analizar como el desbalance de clases (94,6 % `car`, 3,1 % `truck`, 2,3 % `bus`) degrada el rendimiento en clases minoritarias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall en el punto de mejor F1). Todos los valores estan marcados como `verified: false`.

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 29,16 % |
| mAP@50-95 (test split) | 16,54 % |
| Precision (test split) | 36,9 % |
| Recall (test split) | 35,6 % |
| Parametros | 25,9 M |
| FLOPs | 327,4 G @ 1024 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,99 | 39,54 |
| truck | 6,32 | 4,24 |
| bus | 8,17 | 5,84 |

Comparativa dentro del zoo UAVDT del mismo autor (todos con la receta de DetectionBench; latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no medido |
| YOLOv10l (este modelo) | 29,16 | 16,54 | 36,9 | 35,6 | no medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de escala, el modelo tiene 25,9 M de parametros y los pesos ocuparian del orden de 100 MB en FP32, aunque este calculo no esta en la ficha.
- GPU recomendadas: no disponible. La unica referencia del autor es una RTX 4070 SUPER para medir latencias con TensorRT bf16, aunque la latencia concreta de YOLOv10l no se midio (aparece como "no medido").
- Cabe en GPU de consumo: previsiblemente si, por tamano de parametros, pero no hay medicion publicada que lo confirme.
- Opciones de despliegue: la libreria oficial es Ultralytics (`ultralytics` + `huggingface_hub` para descargar `best.pt`); en la tabla del zoo se menciona exportacion y ejecucion con TensorRT en bf16. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles para este modelo en concreto; las latencias de la tabla del zoo corresponden a otros modelos del mismo conjunto de datos.
- Resolucion de trabajo: 1024 px, que condiciona el pico de memoria en inferencia, ya que el coste computacional declarado (327,4 GFLOPs) es a esa resolucion.

## Comparativa con modelos similares

Modelos del mismo zoo UAVDT, con la misma receta y el mismo split de test:

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLOv10l (este modelo) | 25,9 M | 1024 px | 29,16 | 16,54 | no medido | AGPL-3.0 | Hugging Face, 182 descargas |
| YOLOv10m | no disponible | 1024 px | 30,12 | 17,33 | no medido | AGPL-3.0 | mismo zoo del autor |
| YOLOv10x | no disponible | 1024 px | 29,38 | 17,15 | no medido | AGPL-3.0 | mismo zoo del autor |
| YOLO26m | no disponible | 1024 px | 33,43 | 19,56 | 4,03 | no disponible | mismo zoo del autor |
| RF-DETR Medium | no disponible | 640 px | 33,28 | 20,54 | 2,43 | no disponible | mismo zoo del autor |

Lectura rapida: dentro de la propia familia YOLOv10, la variante `m` supera a la `l` en ambas metricas de mAP, y las arquitecturas mas recientes del zoo (YOLO26 y RF-DETR) aventajan a YOLOv10l en mAP@50 entre 3 y 4 puntos y en precision entre 2 y 37 puntos, con latencias de 2,4 a 4 ms frente a una latencia no medida para este modelo.

## Limitaciones y advertencias

- Desbalance severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. El rendimiento en clases minoritarias es muy bajo (6,32 y 8,17 de mAP@50) y se mide sobre muy pocos ejemplos.
- Objetos muy pequenos: la caja mediana ocupa 0,14 % del area de la imagen (media 0,26 %), un regimen dificil que deprime el mAP absoluto de todas las arquitecturas del zoo. Los numeros sirven para comparar modelos, no como garantia de calidad de produccion.
- Fotogramas altamente correlacionados: las ~40,7 k imagenes provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el recuento. El split de validacion se separo por secuencia, pero el conjunto sigue siendo limitado.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque cada split contiene secuencias distintas; las metricas de validacion no predicen directamente las de test.
- Licencia del modelo AGPL-3.0: impone obligaciones de copyleft en red para obras derivadas. Para uso comercial en producto cerrado conviene revisar las implicaciones con asesoria legal.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el autor no replica el dataset en el Hub, hay que obtenerlo de la fuente oficial y comprobar sus terminos antes de cualquier uso que exceda la investigacion.
- Riesgo de alucinacion en deteccion: con precision del 36,9 % y recall del 35,6 %, hay una proporcion alta de falsos positivos y falsos negativos; no es adecuado para decisiones automatizadas sin revision humana.
- Sin verificacion externa: el autor marca los resultados de benchmarks como no verificados y corresponde a una evaluacion propia con el script `val` de Ultralytics.
- Latencia no medida para YOLOv10l, por lo que no se puede estimar su idoneidad en tiempo real sin medirla en el hardware objetivo.
- El campo de idiomas del Hub esta vacio y el modelo no procesa texto: cualquier capa de descripcion o dialogo debe aportarla otro sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10l
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv10 (https://huggingface.co/Ultralytics/YOLOv10)
- Paper de YOLOv10 (arxiv:2405.14458): https://arxiv.org/abs/2405.14458
- Demo en video del autor: https://huggingface.co/dronefreak/uavdt-yolov10l/resolve/main/assets/demo_banner.mp4
- Imagen de portada de la demo: https://huggingface.co/dronefreak/uavdt-yolov10l/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion normalizada: https://huggingface.co/dronefreak/uavdt-yolov10l/blob/main/confusion_matrix_normalized.png
