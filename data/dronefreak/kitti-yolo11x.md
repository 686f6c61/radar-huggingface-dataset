# dronefreak/kitti-yolo11x

## Resumen

kitti-yolo11x es un detector de objetos YOLO11x afinado sobre el conjunto de datos KITTI, orientado a la deteccion de vehiculos y peatones en escenas de calle para conduccion autonoma y sistemas de asistencia al conductor (ADAS). Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo que busca comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, de modo que los resultados entre modelos sean directamente comparables. El checkpoint parte de Ultralytics/YOLO11 y se distribuye con licencia AGPL-3.0.

Tecnicamente es una red convolucional de deteccion en una sola etapa con 56.976.520 parametros (57,0 M) y 196,0 GFLOPs a 640 px, exportada en formato safetensors y pesos nativos de Ultralytics. No es un modelo de lenguaje: no procesa texto ni mantiene contexto conversacional, sino que devuelve cajas delimitadoras y clases sobre imagenes. Su relevancia actual radica en que forma parte de un zoo de modelos KITTI publico y transparente (YOLO26, YOLO11, YOLOv8, YOLOv9) que permite elegir arquitectura con criterios empiricos homogeneos.

El rendimiento absoluto es modesto: mAP@50 de 39,18 % y mAP@50-95 de 23,6 % en el split de validacion de KITTI, por debajo de variantes mas pequenas como YOLO11s (42,0 %) o YOLO26n (42,54 %) dentro del mismo banco de pruebas. Su interes es, por tanto, metodologico y de referencia, no el de un detector de maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector convolucional de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 56.976.520 (57,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, 640 px en la configuracion de referencia) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos completos en best.pt; no se documentan variantes INT8/FP16) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repositorio; pesos nativos .pt (best.pt) para Ultralytics |

Datos adicionales declarados: 196,0 GFLOPs a 640 px, tamano del repositorio 0,2 GB, libreria ultralytics, pipeline object-detection, dataset de entrenamiento dronefreak/KITTI.

## Arquitectura y entrenamiento

La arquitectura es YOLO11x, la variante de mayor capacidad de la familia YOLO11 de Ultralytics: un detector de una etapa con backbone convolucional, cuello de agregacion multi-escala y cabecera de prediccion densa con asignacion dinamica de etiquetas. El modelo parte de los pesos preentrenados de Ultralytics/YOLO11 y se afina sobre KITTI, el benchmark clasico de vision para conduccion autonoma, con ocho clases: Car, Van, Truck, Pedestrian, Person_sitting, Cyclist, Tram y Misc. La evaluacion se realiza con el pipeline estandar de DetectionBench (herramienta detectionbench-evaluate) sobre el split de validacion.

No se documentan en la informacion disponible el numero de tokens equivalentes (imagenes) de entrenamiento, la composicion exacta del dataset, el numero de epocas, el esquema de aumentacion ni si hubo etapas de ajuste fino adicionales. Tampoco se detallan innovaciones tecnicas propias mas alla de las del backbone YOLO11 original. La contribucion declarada del proyecto es la reproducibilidad: receta de entrenamiento y metricas identicas aplicadas a todos los detectores del zoo KITTI, lo que permite comparaciones justas entre familias.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle: devuelve cajas delimitadoras, clase y confianza para las ocho clases de KITTI.
- Localizacion de vehiculos (coche, furgoneta, camion, tranvia) y actores vulnerables (peaton, persona sentada, ciclista).
- Inferencia sobre imagen individual o por lotes mediante la API de Ultralytics (`model.predict`), con umbral de confianza configurable.
- Salida visualizable directamente (`results[0].show()`) y acceso programatico a cajas, scores y clases.
- Procesamiento en tiempo real en GPU de gama media-alta, condicionado por los 196 GFLOPs a 640 px.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, texto, audio ni modo thinking: es exclusivamente un modelo de vision por computador.
- Capacidades multilingues: no aplica.

## Casos de uso

- Deteccion de vehiculos en imagenes de trafico: el modelo localiza coches, furgonetas y camiones con mAP@50 de 91,27 % en la clase Car, adecuado para tareas de conteo y analitica de trafico sobre fotogramas de camara fija.
- Preetiquetado de datasets de conduccion: sirve como generador de anotaciones iniciales para nuevas imagenes KITTI-like, que luego se revisan manualmente, reduciendo el coste de etiquetado.
- Prototipado de ADAS en laboratorio: integrado en un pipeline de Ultralytics, permite validar rapidamente detecciones de peatones y ciclistas antes de pasar a un detector con mayor recall.
- Referencia y linea base en investigacion: al compartir receta y metricas con el resto del zoo DetectionBench, se usa como baseline reproducible frente a YOLO26, YOLOv8 y YOLOv9.
- Analisis de escenas urbanas con clases minoritarias: la clase Tram y Van tienen mAP@50 de 14,92 % y 39,06 %, utiles para experimentos de desbalanceo de clases y estudio de errores por categoria.
- Educacion y docencia en vision artificial: el checkpoint, con 57 M de parametros y 0,2 GB de repositorio, cabe en una GPU de consumo y permite demostrar fine-tuning de detectores sobre un benchmark conocido.
- Integracion en sistemas de monitorizacion de flotas o aparcamientos: con inferencia por lotes en GPU, se pueden procesar flujos de imagenes para detectar presencia de vehiculos, aceptando el limite de precision en clases pequenas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 39,18 |
| mAP@50-95 | 23,6 |
| Precision | 46,28 |
| Recall | 41,69 |
| F1 | 43,87 |
| Parametros | 57,0 M |
| FLOPs (640 px) | 196,0 G |

Rendimiento por clase (mAP@50 / mAP@50-95, %):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 91,27 | 69,04 |
| Pedestrian | 63,97 | 28,97 |
| Cyclist | 55,4 | 31,46 |
| Van | 39,06 | 24,75 |
| Truck | 32,02 | 20,85 |
| Tram | 14,92 | 7,48 |
| Person_sitting | 10,11 | 3,49 |
| Misc | 6,71 | 2,79 |

Comparativa dentro del zoo KITTI de DetectionBench (mAP@50 / mAP@50-95, %):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x (este modelo) | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 57 M de parametros en FP32, los pesos ocupan unos 228 MB; en FP16, unos 114 MB. Sumando activaciones a 640 px, una estimacion razonable es de 1-2 GB de VRAM en inferencia, aunque no esta confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para inferencia a 640 px; para entrenamiento o fine-tuning, se recomienda una GPU de 12 GB o mas (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamano de pesos.
- Opciones de despliegue: Ultralytics (Python, `YOLO(weights).predict`), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics; no se documenta soporte de vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los 196 GFLOPs a 640 px dan una referencia de coste computacional, pero no se publican mediciones de FPS ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 (KITTI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitti-yolo11x | 57,0 M | imagen 640 px | 39,18 | AGPL-3.0 | Hugging Face |
| YOLO11s (KITTI) | no disponible | imagen 640 px | 42,0 | AGPL-3.0 | Hugging Face |
| YOLO26x (KITTI) | no disponible | imagen 640 px | 43,73 | no disponible | Hugging Face |
| YOLOv8s (KITTI) | no disponible | imagen 640 px | 41,99 | AGPL-3.0 | Hugging Face |

La comparacion relevante es interna al zoo DetectionBench: variantes mas ligeras como YOLO11s y YOLO26n superan a este YOLO11x en mAP@50 sobre KITTI con un coste computacional menor, lo que sugiere sobreajuste o una receta de entrenamiento poco favorable para la variante extra-large en este dataset. No se dispone de datos de parametros de los otros checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al de variantes mas pequenas del mismo zoo: YOLO11s y YOLO26n obtienen mayor mAP@50 con menos capacidad, lo que indica que este checkpoint no es la mejor opcion por precision en KITTI.
- Clases muy debiles: Person_sitting (10,11 % mAP@50), Misc (6,71 %) y Tram (14,92 %) tienen rendimiento bajo, con riesgo alto de falsos negativos en esas categorias.
- Desbalanceo de clases evidente: Car domina con 91,27 % de mAP@50, mientras el resto queda muy por debajo; el modelo no es fiable para clases minoritarias sin reentrenamiento o ajuste de umbrales.
- Sesgo de dominio: entrenado exclusivamente sobre KITTI (escenas de calle alemanas, condiciones de camara y clima concretos); el rendimiento puede degradarse en otros dominios, sensores o paises.
- Riesgo de alucinacion: como todo detector, puede producir detecciones espurias con confianza alta en escenas fuera de distribucion; se recomienda calibracion de umbrales y validacion en el dominio objetivo.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige liberar el codigo fuente derivado bajo la misma licencia; conviene revisar las obligaciones antes de integrarlo en productos propietarios.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`; no hay validacion independiente.
- Sin informacion sobre cuantizacion ni despliegue en edge: no se documentan variantes INT8 ni latencias, por lo que el rendimiento en dispositivos embebidos es desconocido.
- Sin soporte de texto ni razonamiento: no debe emplearse en tareas de lenguaje, agentes o analisis multimodal mas alla de la deteccion visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11x
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Modelo base YOLO11 de Ultralytics: https://huggingface.co/Ultralytics/YOLO11
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Paper de referencia (arxiv:2410.17725): https://arxiv.org/abs/2410.17725
