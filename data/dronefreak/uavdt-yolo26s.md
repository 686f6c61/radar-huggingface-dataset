# dronefreak/uavdt-yolo26s

## Resumen

`dronefreak/uavdt-yolo26s` es un detector de objetos YOLO26s afinado sobre el conjunto de datos UAVDT para deteccion de vehiculos en imagenes aereas capturadas por drones. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que reentrena y evalua con una receta comun un zoo de detectores (familias YOLO y RF-DETR) sobre el mismo split de UAVDT para permitir comparaciones homogeneas.

El modelo parte de los pesos Ultralytics/YOLO26 y realiza un ajuste fino de 30 epocas (detenido en la 13, con paciencia 8) a resolucion de 1024 px con AdamW y learning rate 0.0005. Cuenta con 9.988.170 parametros, 58,4 GFLOPs a 1024 px y una latencia de red de 1,79 ms (unos 557 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER.

Su relevancia es practica: en un dominio dificil de objetos muy pequenos (la caja mediana cubre solo el 0,14 % del area de la imagen) y con fuerte desequilibrio de clases, alcanza 32,98 mAP@50 y 19,61 mAP@50-95 en el split de test, lo que lo situa como una de las mejores variantes YOLO del zoo y permite compararlo con alternativas como RF-DETR o YOLO26m en las mismas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (familia Ultralytics, red convolutional de una etapa) |
| Parametros totales | 9.988.170 (~10,0 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Bf16 (engine TensorRT usado en la medicion de latencia); otros formatos no disponibles |
| Idiomas soportados | No aplica (deteccion visual sin etiquetas de texto multilingue) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub) y `best.pt` de PyTorch/Ultralytics (ejemplo de inferencia) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa basado en YOLO26 en su variante `s` (small), con backbone y cuello convolucionales y cabecera de deteccion densa propia de la familia Ultralytics. El modelo base es `Ultralytics/YOLO26`, y el ajuste se realiza sobre el conjunto UAVDT que contiene anotaciones de tres clases: `car`, `truck` y `bus`.

El entrenamiento uso 30 epocas con parada temprana en la 13 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0.0005 y semilla 0. Los datos provienen de aproximadamente 40,7k imagenes etiquetadas derivadas de 50 secuencias de video; el split de validacion se separa por secuencia (no por fotograma) para evitar fugas, aunque la diversidad efectiva es menor de lo que sugiere el numero de imagenes. Se excluyen las 50 secuencias de solo seguimiento de UAVDT, que carecen de etiquetas de deteccion.

El regimen de objetos es extremadamente pequeno: la caja mediana cubre el 0,14 % del area de la imagen (media 0,26 %), y el conjunto presenta un fuerte desequilibrio de clases, con coches representando el 94,6 % de las cajas anotadas frente a camiones (3,1 %) y autobuses (2,3 %). La densidad tambien varia por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test.

## Capacidades

- Deteccion de objetos en imagen aerea/dron: coches, camiones y autobuses.
- Deteccion de objetos pequenos a resolucion de 1024 px, apta para escenas de trafico y vigilancia aerea.
- Salida de cajas delimitadoras con puntuaciones de confianza, compatible con las utilidades de Ultralytics (`predict`, visualizacion y NMS).
- Integracion directa con el ecosistema Ultralytics (`ultralytics.YOLO`) y exportacion a motores TensorRT (medicion en bf16).
- No dispone de capacidades de lenguaje, vision-lenguaje, generacion de texto, tool calling ni razonamiento multi-paso: es un detector puro.
- No se documentan capacidades multilingues ni atributos adicionales aparte de las tres clases anotadas.

## Casos de uso

- Vigilancia de trafico aereo: analisis de flujos vehiculares en secuencias grabadas por drones, aprovechando su velocidad de ~557 FPS en TensorRT para procesar video en tiempo real o en batch.
- Deteccion embarcada en drones: su tamano de ~10 M de parametros y baja latencia permiten ejecutarlo en hardware de borde con GPU o en plataformas Jetson para seguimiento de vehiculos en vuelo.
- Monitorizacion de aparcamientos y zonas urbanas: identificar ocupacion y densidad de vehiculos en imagenes aereas de alta resolucion (1024 px) donde los objetos son pequenos.
- Conteo y clasificacion de trafico por clase: separar coches, camiones y autobuses en aeropuertos, autopistas u obras, siempre teniendo en cuenta las diferencias de precision entre clases.
- Base para seguimiento multiobjeto (MOT): las detecciones por fotograma sirven como entrada a trackers (SORT, ByteTrack) en pipelines de analisis de secuencias UAVDT.
- Referencia comparativa de investigacion: usar los resultados del zoo DetectionBench para validar cambios de arquitectura o recetas de entrenamiento en deteccion aerea de objetos pequenos.
- Prototipado en sistemas de respuesta a emergencias: deteccion rapida de congestion o acumulacion de vehiculos en imagenes de dron para planificacion de rutas y alertas.

## Benchmarks y rendimiento

Resultados declarados por el autor (test split de UAVDT, 1024 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall al mejor F1, no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 32,98 |
| mAP@50-95 (%) | 19,61 |
| Precision (%) | 43,86 |
| Recall (%) | 40,38 |
| Parametros | 10,0 M |
| FLOPs | 58,4 B @ 1024 px |
| Latencia | 1,79 ms (557 FPS) |

Comparacion con el zoo UAVDT del autor (misma receta y mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| **YOLO26s (este)** | **32,98** | **19,61** | **43,86** | **40,38** | **1,79** |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |

Resultados por clase (este modelo):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 70,62 | 39,21 |
| truck | 9,52 | 6,47 |
| bus | 18,78 | 13,16 |

## Requisitos de hardware

- VRAM estimada: con ~10 M de parametros, el modelo en bf16 o fp16 necesita del orden de 20-40 MB de pesos; sumando buffers de activacion a 1024 px, la inferencia cabe con holgura en 1-2 GB de VRAM.
- GPU recomendadas: la latencia reportada (1,79 ms, 557 FPS) se midio en una NVIDIA RTX 4070 SUPER con TensorRT bf16, batch 1, sin contar NMS.
- Cabe en GPU de consumo: si, practicamente cualquier GPU NVIDIA reciente (RTX 3060 o superior) puede ejecutarlo; tambien en GPUs integradas o Apple Silicon con conversiones adecuadas, aunque sin datos medidos.
- Despliegue: `ultralytics` (PyTorch, `best.pt`), exportacion a TensorRT (motor bf16 medido por el autor); otros backends como llama.cpp, vLLM, Ollama o TGI no aplican por ser un modelo de deteccion visual, no un LLM.
- Latencia y throughput: 1,79 ms por imagen y ~557 FPS por red neuronal a 1024 px en RTX 4070 SUPER con TensorRT bf16; sin mediciones publicadas para CPU ni otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | mAP@50 UAVDT | mAP@50-95 UAVDT | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLO26s (este) | 10,0 M | 1024 px | 32,98 | 19,61 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO26m | No disponible | 1024 px | 33,43 | 19,56 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| RF-DETR Medium | No disponible | 640 px | 33,28 | 20,54 | No disponible (ver repo RF-DETR) | Zoo DetectionBench |
| RF-DETR Nano | No disponible | 640 px | 32,78 | 20,31 | No disponible (ver repo RF-DETR) | Zoo DetectionBench |
| YOLOv9s | No disponible | 1024 px | 31,82 | 18,71 | No disponible | Zoo DetectionBench |

Nota: RF-DETR obtiene precision y recall mucho mayores (73-74 % y 67-72 %) que las variantes YOLO, aunque con latencias similares; YOLO26s destaca por su baja latencia (1,79 ms) y por su tamano reducido (10 M de parametros).

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` concentra el 94,6 % de las cajas; el rendimiento en `truck` (9,52 mAP@50) y `bus` (18,78 mAP@50) es muy bajo y se mide sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen, lo que deprime los mAP absolutos; los autores recomiendan leer los numeros como comparacion relativa, no como detector de calidad de produccion.
- Frames correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video con fotogramas casi duplicados; la diversidad efectiva es inferior al conteo de imagenes.
- Densidad distinta por split: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente el test.
- Datos de solo investigacion: UAVDT se distribuye "for research purpose only" y sin permiso de redistribucion, por lo que no se replica en el Hub y debe obtenerse de la fuente oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que use el modelo en red; para uso comercial propietario debe revisarse con detalle la compatibilidad con la licencia.
- Metrica de precision/recall: se reporta al mejor F1 y la evaluacion procede de `val` de Ultralytics sin NMS en la medicion de latencia; conviene reproducir la evaluacion en el flujo real de produccion.
- No verificado: los resultados del model-index aparecen con `verified: false`, es decir, son declarados por el autor y no han pasado verificacion independiente del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26s
- Conjunto de datos UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Proyecto DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo arXiv citado en los tags: https://arxiv.org/abs/2606.03748
