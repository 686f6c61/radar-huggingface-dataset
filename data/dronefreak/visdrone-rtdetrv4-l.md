# dronefreak/visdrone-rtdetrv4-l

## Resumen

visdrone-rtdetrv4-l es un detector de objetos basado en RT-DETRv4 en su variante L, ajustado por el usuario dronefreak sobre el conjunto de datos VisDrone2019-DET para deteccion de objetos pequenos en imagen aerea captada desde dron. El modelo parte de los pesos de RT-DETRv4-L preentrenados en COCO y se reentrena durante 58 epocas a resolucion 960x960 con un maestro DINOv3 ViT-B/16 congelado que actua como destilador del codificador ligero; ese maestro no es necesario en inferencia.

Con 30,9 millones de parametros (31.514.883 segun los metadatos del Hub) y un coste de 197,5 GFLOPs, el modelo obtiene un mAP@50 de 48,32 y un mAP@50-95 de 28,89 en el split de test de VisDrone, con precision del 56,37 y recall del 50,71. Es relevante porque aborda una tarea especialmente dificil (densidad media de unas 53 cajas anotadas por imagen, con cerca del 69 % de las cajas cubriendo menos del 0,1 % del area) y porque el autor publica una comparativa homogenea frente a la familia YOLO y RF-DETR en el mismo conjunto.

La licencia es Apache 2.0 y los pesos se distribuyen en formato PyTorch (`model.pth`, solo EMA) junto a la configuracion resuelta (`config.yaml`), sin paquete pip: la inferencia se ejecuta desde el repositorio RT-DETRv4 del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv4 (detector transformer end-to-end tipo DETR) con codificador ligero destilado de DINOv3 ViT-B/16 |
| Parametros totales | 30,9 M (31.514.883 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 960x960 en evaluacion) |
| Tipos de cuantizacion | No disponible (se documenta exportacion a ONNX; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de vision; las clases son las 10 categorias de VisDrone) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pth`, pesos EMA) y `config.yaml`; exportacion a ONNX disponible mediante script |

Otros datos tecnicos: 197,5 GFLOPs, tamano del repositorio 0,3 GB, tarea `object-detection`, 86 descargas y 0 likes en el Hub en el momento de la consulta (creado el 21 de septiembre de 2026, actualizado el 28 de diciembre de 2026).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RT-DETRv4, un detector de objetos end-to-end basado en transformer que evita la supresion no maxima (NMS) en el paradigma DETR. La variante L incorpora un codificador ligero que se destila de un maestro DINOv3 (fichero `dinov3_vitb16_pretrain_lvd1689m.pth`) congelado durante el entrenamiento; el maestro solo interviene en la fase de entrenamiento y no se requiere en inferencia. La inicializacion parte de RT-DETRv4-L entrenado en COCO.

El ajuste fino se realizo sobre Voxel51/VisDrone2019-DET durante 58 epocas, con batch de 6, resolucion de entrada 960x960, optimizador AdamW con tasa de aprendizaje 0,0001, weight decay 0,000125, planificador flatcosine y semilla 0. El checkpoint publicado (`best_stg2.pth`) corresponde a los pesos EMA guardados en la epoca 58. Segun el autor, el entrenamiento se hizo con el codigo de RT-DETRv4 y no con la receta DetectionBench, por lo que no es directamente comparable con el zoo de modelos que el propio autor publica.

La evaluacion se realiza en el split de test a 960x960 con protocolo de evaluacion estilo COCO y un maximo de 100 detecciones por imagen; precision y recall se calculan con la confianza que maximiza la F1 promediada entre clases.

## Capacidades

- Deteccion de objetos en imagen aerea y capturas de dron, entrenado sobre las 10 categorias de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos pequenos en escenas densas (media de ~53 cajas por imagen; ~69 % de las cajas por debajo del 0,1 % del area de la imagen).
- Deteccion end-to-end sin NMS, lo que simplifica el postprocesado frente a detectores tipo YOLO.
- Entrada de imagen individual o video (el script de inferencia `torch_inf.py` acepta imagen o fichero de video).
- Exportacion a ONNX con verificacion (`tools/deployment/export_onnx.py --check`).
- Inferencia con pesos EMA unicamente, sin necesidad de acceso al maestro DINOv3.
- No soporta tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Vigilancia con drones: deteccion de peatones, vehiculos y ciclistas en capturas aerea; el modelo esta entrenado especificamente para objetos vistos desde altitud y maneja la densidad de ~53 cajas por imagen.
- Conteo y analisis de trafico: las clases car, bus, truck, van y motor permiten estimar ocupacion viaria; la clase car alcanza 83,54 de mAP@50 en test, la mas fiable del modelo.
- Monitorizacion de mercados y zonas peatonales: conteo de personas y peatones en imagen cenital, teniendo en cuenta que `people` (33,74 mAP@50) es menos fiable que `pedestrian` (45,85).
- Procesado de video aereo: el script de inferencia acepta un fichero de video, lo que permite analisis de secuencias de dron sin modificar el flujo.
- Integracion en pipelines sobre dispositivos de borde: el coste de 197,5 GFLOPs y 30,9 M de parametros permite ejecucion en GPU de gama media; la exportacion a ONNX abre la puerta a runtime especializados.
- Investigacion en deteccion de objetos pequenos: sirve como referencia base con resultados de mAP@50 y mAP@50-95 desglosados por clase, util para comparar tecnicas de superresolucion o tileado en el mismo benchmark.
- Deteccion de ciclistas y vehiculos de tres ruedas en zonas urbanas: clases tricycle, awning-tricycle y bicycle disponibles, aunque con mAP mas bajo (26,16, 29,10 y 34,12 en mAP@50 respectivamente).

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) en el split de test de VisDrone a 960x960, evaluacion estilo COCO con maximo 100 detecciones por imagen:

| Metrica | Valor |
|---|---|
| mAP@50 | 48,32 |
| mAP@50-95 | 28,89 |
| Precision | 56,37 |
| Recall | 50,71 |

Comparativa del zoo VisDrone publicado por el autor (receta DetectionBench sobre el split de test; YOLO a 1280 px, RF-DETR a 640 px; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; NMS no incluida para YOLO; el modelo de esta ficha no forma parte de este zoo por usar otra receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| RT-DETRv4-L VisDrone (esta ficha) | 48,32 | 28,89 | 56,37 | 50,71 | no disponible |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 45,85 | 20,27 |
| people | 33,74 | 13,37 |
| bicycle | 26,16 | 13,0 |
| car | 83,54 | 54,13 |
| van | 51,39 | 35,89 |
| truck | 58,11 | 39,75 |
| tricycle | 34,12 | 20,17 |
| awning-tricycle | 29,1 | 18,16 |
| bus | 71,92 | 52,02 |
| motor | 49,26 | 22,11 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia de orden de magnitud, un modelo de 30,9 M de parametros en FP32 ocupa aproximadamente 124 MB en pesos; el cuello de botella real en inferencia a 960x960 es la activacion del codificador y del decoder, no los pesos.
- GPU del fabricante de la comparativa: el autor mide latencias del zoo con TensorRT bf16 sobre RTX 4070 SUPER, pero no publica la latencia de este modelo concreto.
- Capacidad en GPU de consumo: por tamano y coste (197,5 GFLOPs), es razonable esperar que quepa en GPU de consumo (RTX 4070 SUPER o superior y, probablemente, gamas medias de 8 GB en adelante), aunque no hay mediciones publicadas que lo confirmen.
- Despliegue: inferencia PyTorch via `tools/inference/torch_inf.py` con dispositivo `cuda:0`; exportacion a ONNX con `tools/deployment/export_onnx.py --check` e inferencia ONNX con `tools/inference/onnx_inf.py`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles para este checkpoint. Solo hay latencias del zoo de YOLO y RF-DETR (entre 1,18 y 7,75 ms en RTX 4070 SUPER con TensorRT bf16 y batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (VisDrone) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RT-DETRv4-L VisDrone (esta ficha) | 30,9 M | 960x960 | 48,32 | 28,89 | Apache 2.0 | Hugging Face + repo RT-DETRv4 |
| YOLO26m | no disponible | 1280 px | 49,11 | 29,24 | no disponible en la informacion | zoo del autor |
| YOLO11m | no disponible | 1280 px | 48,03 | 28,56 | no disponible en la informacion | zoo del autor |
| RF-DETR Medium | no disponible | 640 px | 39,62 | 21,99 | no disponible en la informacion | zoo del autor |

Precision y recall no son directamente comparables entre familias porque cada framework aplica su propia convencion de mejor F1. El autor advierte ademas que el modelo publicado no se entreno con la receta DetectionBench, por lo que la comparacion anterior debe tomarse con cautela.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) suman dos tercios de las cajas anotadas en entrenamiento; `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras. La clase `others` no tiene instancias en entrenamiento y su AP es 0,0 en todas las metricas: es inutilizable.
- Objetos extremadamente pequenos: ~53 cajas anotadas por imagen de media y ~69 % de las cajas por debajo del 0,1 % del area. El redimensionado a resolucion cuadrada fija encoge aun mas esos objetos.
- La metrica por clase mas debil es `bicycle` (26,16 mAP@50) y `people` (33,74); solo `car` (83,54) y `bus` (71,92) son claramente robustas.
- Los resultados no estan verificados por un tercero (`verified: false` en el model-index) y el checkpoint procede de un unico ejecucion con semilla 0, sin intervalos de confianza.
- No hay paquete pip: la carga exige clonar el repositorio RT-DETRv4 e instalar sus requisitos, con lo que el Dockerizado y la reproducibilidad dependen del estado de ese codigo.
- La licencia Apache 2.0 cubre los pesos del modelo, pero el dataset original de VisDrone tiene una licencia propia (el autor indica que los autores originales lo publican bajo CC BY, sin detallar la version completa); deben revisarse las condiciones del dataset si el modelo se usa comercialmente.
- Al ser un detector de vision, no existe capacidad linguistica, de razonamiento ni de agentes; no debe esperarse comportamiento fuera de las 10 clases VisDrone.
- El maestro DINOv3 usado en entrenamiento no se redistribuye ni se necesita en inferencia, pero su influencia en la calidad del codificador no es estrictamente separable en los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rtdetrv4-l
- Repositorio RT-DETRv4 del autor: https://github.com/dronefreak/RT-DETRv4
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper referenciado arXiv:2510.25257: https://arxiv.org/abs/2510.25257
- Paper referenciado arXiv:2508.10104: https://arxiv.org/abs/2508.10104
