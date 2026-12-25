# dronefreak/visdrone-yolov10m

## Resumen

`dronefreak/visdrone-yolov10m` es un modelo de deteccion de objetos ajustado (fine-tuning) de YOLOv10m sobre el conjunto de datos VisDrone-DET, orientado a imagen aerea capturada desde dron. Lo publica el usuario dronefreak en Hugging Face como parte de un zoo de modelos de deteccion entrenados con una receta comun llamada DetectionBench, con el objetivo de disponer de referencias comparables entre familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26, RF-DETR) sobre el mismo conjunto de datos y el mismo protocolo de evaluacion.

El modelo resuelve la deteccion de objetos pequenos y muy densos en escenas aereas: segun la model card, el conjunto de entrenamiento tiene de media unos 53 cuadros anotados por imagen, y alrededor del 69 % de las cajas ocupan menos del 0,1 % del area de la imagen. Sobre el split de test a 1280 px obtiene 46,73 % de mAP@50 y 27,72 % de mAP@50-95, con 16,6 M de parametros y 258,0 GFLOPs a 1280 px.

Su relevancia actual es practica: proporciona pesos listos para usar con la libreria `ultralytics`, una evaluacion publicada y comparable con otras variantes, y un aviso claro sobre las limitaciones del conjunto de datos (desbalanceo severo de clases y una clase `others` sin instancias de entrenamiento). La licencia del modelo es AGPL-3.0, pero el conjunto de datos de origen es CC BY-NC-SA 3.0, lo que restringe el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector CNN de una etapa, extremo a extremo, sin NMS en inferencia), variante m |
| Parametros totales | 16.564.354 (16,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrenado y evaluado a 1280 px) |
| Tipos de cuantizacion | no disponible (pesos publicado en `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 (el dataset VisDrone-DET de origen es CC BY-NC-SA 3.0, solo investigacion no comercial) |
| Formato de pesos | `best.pt` (PyTorch); el repositorio declara el tag `safetensors` y un tamano aproximado de 0,1 GB |

Otros datos: tarea `object-detection`, libreria `ultralytics`, modelo base `Ultralytics/YOLOv10`, computo de 258,0 GFLOPs a 1280 px, 278 descargas y 0 likes en el Hub en la fecha de consulta.

## Arquitectura y entrenamiento

El modelo parte de YOLOv10m, un detector de una etapa presentado en el articulo "YOLOv10: Real-Time End-to-End Object Detection" (Wang et al., 2024), que propone un entrenamiento con asignacion dual y una prediccion sin NMS por diseno. El backbone y la cabeza corresponden a la implementacion de Ultralytics; el ajuste se ha realizado sobre las 11 clases de VisDrone-DET (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others).

Segun la model card, el entrenamiento uso 100 epocas (detenido en la 77 por paciencia 25), batch de 12, resolucion de 1280 px, optimizador SGD con learning rate 0.01 y semilla 0. La evaluacion se hizo con `val` de Ultralytics sobre el split de test a 1280 px, con confianza 0.001 e IoU 0.7; las cifras de precision y recall corresponden a la confianza de mejor F1. No se documenta en la informacion disponible el numero total de tokens ni el uso de RLHF, DPO u otras tecnicas de alineacion (no aplican a un detector).

## Capacidades

- Deteccion de objetos en imagen aerea con 11 categorias de VisDrone-DET.
- Deteccion de objetos pequenos y escenas de alta densidad (media de ~53 cajas por imagen en entrenamiento).
- Inferencia extremo a extremo sin NMS (por la arquitectura YOLOv10).
- Integracion directa con la API de `ultralytics` para entrenamiento, validacion y prediccion.
- Exportacion a formatos de despliegue que soporta Ultralytics (no se documentan en la model card que se hayan verificado para este modelo concreto).
- No incluye vision-lenguaje, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision por computador.

## Casos de uso

- Vigilancia de trafico urbano desde dron: el modelo detecta coches, autobuses, furgonetas y motos con mAP@50 por clase de 83,33 % en `car`, 64,78 % en `bus` y 56,55 % en `truck`, lo que permite conteo y estimacion de densidad de vehiculos en imagenes aereas.
- Analisis de aglomeraciones de personas: las clases `pedestrian` (mAP@50 48,38 %) y `people` (30,18 %) permiten estimar ocupacion en plazas, eventos o accesos con imagenes de dron a 1280 px.
- Inspeccion de infraestructura y entornos urbanos: deteccion de vehiculos y peatones en imagenes de alta resolucion para inventariado y monitorizacion periodica.
- Linea base de investigacion en deteccion aerea: el modelo forma parte de un zoo con una receta y evaluacion comunes, por lo que sirve como referencia reproducible frente a YOLOv8m, YOLO11m o RF-DETR.
- Prototipado rapido con Ultralytics: el codigo de inicio descarga `best.pt` con `hf_hub_download` y ejecuta `YOLO(...).predict()`, lo que permite integrar el modelo en un pipeline de vision en pocas lineas.
- Evaluacion comparativa de arquitecturas de deteccion: al compartir split, resolucion y protocolo de validacion, el modelo sirve para medir el efecto de cambiar de familia (por ejemplo, YOLOv10m frente a YOLO11m o YOLO26m) sobre el mismo problema.
- Filtrado previo en sistemas de analitica aerea: como detector rapido de una etapa, puede actuar como primera etapa de localizacion antes de un modelo mas costoso de clasificacion o seguimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por terceros) sobre el split de test de VisDrone-DET a 1280 px, con `val` de Ultralytics (conf 0.001, IoU 0.7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 46,73 % |
| mAP@50-95 | 27,72 % |
| Precision (mejor F1) | 59,23 % |
| Recall (mejor F1) | 47,35 % |
| Parametros | 16,6 M |
| FLOPs | 258,0 B a 1280 px |

Resultados por clase del mismo modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 48,38 | 20,91 |
| people | 30,18 | 11,48 |
| bicycle | 24,70 | 11,47 |
| car | 83,33 | 55,16 |
| van | 49,95 | 35,04 |
| truck | 56,55 | 37,50 |
| tricycle | 32,98 | 18,50 |
| awning-tricycle | 27,20 | 17,21 |
| bus | 64,78 | 47,79 |
| motor | 49,21 | 22,18 |
| others | 0,00 | 0,00 |

Latencia declarada en la model card para el zoo: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px, sin incluir NMS en YOLOv8, YOLOv9 y YOLO11. Para YOLOv10m la latencia figura como no medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 16,6 M de parametros en `best.pt`, el peso del modelo es de decenas de MB; el consumo dominante sera el de las activaciones a 1280 px, no documentado.
- GPU recomendadas: no se especifican. La model card mide latencias en una RTX 4070 SUPER con TensorRT bf16, lo que indica que el modelo se ha probado en GPU de consumo.
- Cabe en GPU de consumo: si, segun la evidencia de la model card (RTX 4070 SUPER); no se detallan otras tarjetas.
- Opciones de despliegue: la via documentada es `ultralytics` con PyTorch (`YOLO("best.pt")`), mas `huggingface_hub` para la descarga. La model card menciona TensorRT bf16 para las mediciones de latencia del zoo. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles para YOLOv10m en concreto (aparece como "–" en la tabla del zoo). En el mismo zoo, YOLO11m marca 6,14 ms y YOLO26m 6,31 ms en RTX 4070 SUPER con TensorRT bf16.

## Comparativa con modelos similares

Comparativa con otras variantes del mismo zoo de VisDrone-DET, todas con la receta DetectionBench y evaluadas en el split de test (datos declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 | no disponible | zoo VisDrone-DET |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 | no disponible | zoo VisDrone-DET |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 | no disponible | zoo VisDrone-DET |
| **YOLOv10m (este modelo)** | **46,73** | **27,72** | **59,23** | **47,35** | **no medida** | AGPL-3.0 | Hugging Face |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 | no disponible | zoo VisDrone-DET |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medida | no disponible | zoo VisDrone-DET |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 | no disponible | zoo VisDrone-DET |

Lectura rapida: YOLOv10m queda por detras de YOLO26m, YOLO11m y YOLOv9m en mAP, por delante de YOLOv8m y muy por delante de RF-DETR Medium en mAP@50 (aunque RF-DETR Medium obtiene mayor precision, 70,62 %, con menor recall). En modelos pequenos, el mismo zoo sitúa a YOLOv10s por encima de YOLO11s, YOLOv8s y YOLO9t en mAP@50, lo que sugiere que la variante `m` de YOLOv10 no es la mas competitiva de su familia en este dataset. No hay datos de parametros ni de licencia de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- Restriccion de licencia relevante: el modelo se distribuye como AGPL-3.0, pero VisDrone se publica bajo CC BY-NC-SA 3.0 (uso no comercial, solo investigacion). La propia model card advierte de que esta restriccion aplica a cualquier modelo entrenado con el conjunto de datos, no solo a las imagenes. Para uso comercial hay que revisar ambas licencias.
- Desbalanceo severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas de entrenamiento, mientras `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras. El rendimiento en clases minoritarias es bajo (awning-tricycle 27,20 % mAP@50; bicycle 24,70 %).
- La clase `others` no tiene ninguna instancia anotada en entrenamiento y su AP es siempre 0,00: es efectivamente inutilizable.
- Objetos pequenos: alrededor del 69 % de las cajas ocupan menos de 0,1 % del area de la imagen. El rendimiento cae de forma marcada en clases pequenas y numerosas (`people` 11,48 % mAP@50-95 frente a `car` 55,16 %).
- Evaluacion no verificada: las cifras del model-index tienen `verified: false` y proceden del propio autor, con el protocolo `val` de Ultralytics a conf 0.001, que no es directamente comparable con otros protocolos de evaluacion de VisDrone.
- La latencia de YOLOv10m no se ha medido en el zoo; no hay dato de throughput.
- Sesgos sobre el dominio: el modelo esta ajustado a imagenes aereas de VisDrone; no hay evidencia en la informacion disponible de su comportamiento en imagenes terrestres, con otras camaras o con resoluciones distintas de 1280 px.
- No se documentan cuantizaciones ni exportaciones verificadas; el uso en produccion requeriria validar el formato de despliegue elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10m
- Repositorio de evaluacion (DetectionBench): https://github.com/dronefreak/DetectionBench
- Dataset VisDrone-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Articulo VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Articulo YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Demo en video incluida en la model card: https://huggingface.co/dronefreak/visdrone-yolov10m/resolve/main/assets/demo_banner.mp4
