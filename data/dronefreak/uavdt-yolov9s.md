# dronefreak/uavdt-yolov9s

## Resumen

uavdt-yolov9s es un detector de objetos YOLOv9s afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark), orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. El modelo parte de Ultralytics/YOLOv9 y se entrena mediante el pipeline DetectionBench, que unifica receta de entrenamiento y evaluacion para comparar familias de detectores sobre el mismo split de test.

Con 7,3 millones de parametros y un coste de 70,7 GFLOPs a 1024 px, es un modelo compacto pensado para inferencia sobre imagenes de alta resolucion con objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen). Su relevancia practica radica en que sirve como referencia reproducible dentro de un zoo de modelos (YOLO26, RF-DETR, YOLOv8, YOLOv9, YOLOv10, YOLO11) evaluados bajo condiciones identicas, lo que permite comparar arquitecturas con rigor aunque los valores absolutos de mAP sean bajos.

La licencia AGPL-3.0 y el origen de los datos (UAVDT se distribuye solo para investigacion) condicionan su uso: es adecuado para experimentacion y benchmarking, no como detector listo para produccion sin un reentrenamiento y una revision legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (detector de objetos de una etapa, familia Ultralytics YOLOv9) |
| Parametros totales | 7.319.353 (7,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrenamiento y evaluacion: 1024 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt de Ultralytics; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

YOLOv9s es un detector de objetos de una etapa basado en redes convolucionales con el modulo PGI (Programmable Gradient Information) y el bloque GELAN introducidos en YOLOv9, que mejoran el flujo de gradientes durante el entrenamiento sin incrementar el coste de inferencia. El modelo se ha afinado sobre UAVDT, un benchmark de deteccion y seguimiento en video aereo con tres clases: car, truck y bus.

El entrenamiento se realizo con 30 epocas planificadas, detenidas en la 15 por paciencia 8, con batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto etiquetado ronda las 40,7k imagenes extraidas de 50 secuencias de video; las 50 secuencias de solo seguimiento de UAVDT se excluyeron por carecer de etiquetas de deteccion. La validacion se separo por secuencia (no por fotograma) para evitar fuga de informacion entre fotogramas casi duplicados.

## Capacidades

- Deteccion de objetos en imagenes aereas de alta resolucion (1024 px) con objetos de tamano muy reducido.
- Clasificacion en tres clases: car, truck y bus.
- Inferencia con la libreria Ultralytics (`YOLO.predict`) y carga directa de `best.pt` desde Hugging Face.
- Evaluacion integrada con `val` de Ultralytics (conf 0.001, IoU 0.7) y calculo de precision/recall en el umbral de mejor F1.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo thinking, vision multimodal, audio ni otras capacidades especiales.

## Casos de uso

- Monitorizacion de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de 1024 px captados por UAV, adecuado para conteo aproximado de coches en carreteras y aparcamientos siempre que se acepte su precision limitada.
- Benchmarking de detectores en regimen de objetos pequenos: sirve como referencia reproducible (misma receta DetectionBench, mismo split de test) para comparar YOLOv9s con YOLO26, RF-DETR, YOLOv8, YOLOv10 y YOLO11.
- Investigacion academica sobre deteccion en imagenes aereas: punto de partida para estudiar el efecto del desequilibrio de clases (car 94,6 %, truck 3,1 %, bus 2,3 %) y de la correlacion entre fotogramas de video.
- Prototipado de vigilancia de infraestructuras: con 7,3 M de parametros y 70,7 GFLOPs a 1024 px, cabe en GPUs de consumo para pruebas de concepto de deteccion de vehiculos en imagenes de dron.
- Generacion de pseudoetiquetas para preentrenamiento: las detecciones de la clase car (mAP@50 de 72,93) pueden usarse como etiquetas debiles en pipelines de aumento de datos, con revision manual obligatoria.
- Estudio de tecnicas de mitigacion de desequilibrio: el modelo y su matriz de confusion normalizada sirven de base para experimentar con reweighting, oversampling o focal loss en las clases minoritarias truck y bus.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0.001, IoU 0.7; precision y recall en el umbral de mejor F1). Todos los valores estan marcados como no verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 31,82 % |
| mAP@50-95 | 18,71 % |
| Precision | 39,83 % |
| Recall | 38,12 % |
| Parametros | 7,3 M |
| FLOPs | 70,7 B a 1024 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,93 | 40,38 |
| truck | 9,73 | 6,34 |
| bus | 12,80 | 9,42 |

Comparativa dentro del zoo UAVDT del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| **YOLOv9s** | **31,82** | **18,71** | **39,83** | **38,12** |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 7,3 M de parametros y 70,7 GFLOPs por imagen a 1024 px, el modelo es muy ligero y cabe con holgura en GPUs de consumo; la memoria real dependera del tamano de batch y de la resolucion de entrada.
- GPU recomendadas: no se especifican en la model card. Por tamano y coste computacional, es ejecutable en GPUs de consumo tipo RTX 3060/4060/4090, asi como en A100, H100 o L4 para lotes grandes.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (7,3 M); no se aportan mediciones concretas de VRAM.
- Opciones de despliegue: Ultralytics (libreria oficial, `YOLO.predict`), exportacion a formatos soportados por Ultralytics (no documentados en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo UAVDT (mismos datos, misma receta DetectionBench, mismo split de test). Los datos de parametros y FLOPs solo estan disponibles para YOLOv9s (7,3 M y 70,7 B a 1024 px); para el resto no se indican.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv9s (este modelo) | 31,82 | 18,71 | 39,83 | 38,12 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov9s) |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | no disponible | zoo UAVDT del autor |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | no disponible | zoo UAVDT del autor |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | no disponible | zoo UAVDT del autor |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | no disponible | zoo UAVDT del autor |

En mAP@50, YOLOv9s queda por detras de YOLO26s, RF-DETR Small y YOLOv8m, y por delante de YOLOv9m, YOLO11m y YOLOv10m. En mAP@50-95, RF-DETR Small y YOLO26s tambien lo superan. La precision y el recall de RF-DETR son notablemente superiores (73-74 % frente a 39,8 %), aunque el autor advierte que cada framework usa su propia convencion de mejor F1 y que los valores no son directamente comparables entre familias.

## Limitaciones y advertencias

- Desequilibrio severo de clases: car representa el 94,6 % de las cajas anotadas, truck el 3,1 % y bus el 2,3 %. El rendimiento en truck (mAP@50 de 9,73) y bus (12,80) es muy bajo y se mide sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %). Los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparacion relativa, no como calidad de produccion.
- Fotogramas correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, por lo que hay fotogramas casi duplicados y la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y puede resultar incompatible con despliegues comerciales cerrados; revisar antes de uso en produccion.
- Riesgo de alucinacion: como detector, puede producir falsos positivos en texturas o estructuras que se parezcan a vehiculos; la precision del 39,83 % implica que mas de la mitad de las detecciones positivas a ese umbral son incorrectas.
- No verificado: los resultados de benchmark estan marcados como `verified: false`; no han sido reproducidos de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9s
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv9
- Articulo YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Articulo UAVDT (ECCV 2018): Du et al., "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking"
- Demo (video): https://huggingface.co/dronefreak/uavdt-yolov9s/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolov9s/resolve/main/assets/demo_banner_poster.jpg
