# LibreYOLO/LibreYOLO26xl

## Resumen

LibreYOLO26xl es el modelo extra large de la familia LibreYOLO26, una coleccion de detectores de objetos en tiempo real desarrollada por LibreYOLO y publicada bajo licencia Apache 2.0. Es un detector de caja delimitadora (bounding box) para las 80 clases de COCO, con entrada de 640 x 640 pixeles, pensado para aplicaciones de vision por computador donde se busca maxima precision dentro del paradigma YOLO.

El modelo deriva por fine-tuning de LibreYOLO/LibreYOLO26xl-obj365, que a su vez se entreno sobre Objects365 v2 partiendo de un backbone HGNetv2 inicializado con los pesos de D-FINE (`dfine_x_obj365.pth`), originalmente preentrenados en ImageNet via PaddleClas. Con 55,18 millones de parametros y 173,8 GFLOPs, alcanza 57,71 de box mAP 50:95 en COCO val2017 y 61,3 de mAP medio en el benchmark de fine-tuning RF100-VL.

Su relevancia actual reside en que ofrece un detector de gran tamano con licencia permisiva y pesos abiertos en un ecosistema (Ultralytics) dominado historicamente por licencias AGPL, lo que facilita su integracion en productos comerciales cerrados. Se distribuye como peso `.pt` para la libreria `libreyolo` (a partir de la version 1.10.0) y el repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo YOLO con backbone HGNetv2 |
| Parametros totales | 55,18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision por computador) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (libreria `libreyolo`) |

## Arquitectura y entrenamiento

LibreYOLO26xl es un detector de objetos de una etapa en la tradicion YOLO. El backbone es HGNetv2, inicializado con el checkpoint `dfine_x_obj365.pth` de D-FINE, que a su vez partio de pesos de PaddleClas entrenados en ImageNet. Sobre ese backbone, el detector se entreno completamente sobre Objects365 v2, dando lugar a `LibreYOLO26xl-obj365` (40,6 mAP en Objects365), y posteriormente se realizo un fine-tuning sobre COCO para obtener el modelo publicado, que detecta las 80 clases de COCO con 57,71 de box mAP 50:95 y 173,8 GFLOPs por imagen de 640 x 640.

El autor no detalla en la model card el coste computacional del entrenamiento, la composicion exacta de las etapas, ni si se emplearon tecnicas de asignacion de etiquetas, losses especificos o aumento de datos concretos; esos detalles remiten al repositorio del paper. La model card si documenta que el modelo fue seleccionado como referencia para fine-tuning sobre el benchmark RF100-VL (100 datasets reales), donde obtiene 61,3 mAP de media, superior a otros YOLO populares de tamano equivalente segun la grafica del autor.

## Capacidades

- Deteccion de objetos en tiempo real con cajas delimitadoras para las 80 clases de COCO.
- Resolucion de entrada fija de 640 x 640 pixeles.
- Variantes de la misma familia (no este peso, pero del mismo proyecto) cubren segmentacion de instancias, pose (keypoints), deteccion orientada (OBB) y clasificacion de imagen.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No capacidades multilingues: no procesa texto ni audio.

## Casos de uso

- Videovigilancia y conteo de personas: el modelo detecta la clase "person" y las 79 restantes en imagenes de 640 x 640; con 14 ms por imagen en GPU T4 es apto para streams de camara con procesamiento por lotes.
- Analitica de retail: conteo y localizacion de productos, carros y personas en pasillos. La precision de 57,7 mAP en COCO es adecuada cuando las clases a detectar se solapan con las 80 de COCO o tras un fine-tuning ligero con RF100-VL.
- Deteccion en imagenes aereas o de trafico rodado: vehiculos, senales y peatones. El modelo soporta imagenes de alta resolucion si se reescalan o trocean en parches de 640.
- Preetiquetado automatico en pipelines de etiquetado: el modelo puede generar cajas candidatas para que un anotador humano corrija, reduciendo el coste de anotacion en nuevos dominios.
- Inspeccion industrial de bajo nivel: deteccion de componentes, defectos visibles o presencia/ausencia de piezas, siempre que el dominio se adapte mediante fine-tuning con el modelo preentrenado en Objects365.
- Punto de partida de fine-tuning: al ser Apache 2.0 y entrenado en Objects365, el modelo es un backbone detector solido para dominios personalizados; la model card lo recomienda explicitamente como base para RF100-VL y dominios propios.
- Integracion en producto comercial cerrado: la licencia Apache 2.0 permite redistribucion y modificacion sin obligaciones copyleft, frente a las licencias AGPL de algunas alternativas YOLO.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`):

| Modelo | Box mAP 50:95 (COCO val2017) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---|---|---|---|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,71 | 55,18 | 173,8 | 14,00 |

Dato adicional de fine-tuning: 61,3 mAP medio en RF100-VL (benchmark de 100 datasets reales segun el autor). No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, en dominios especificos, velocidad en GPUs distintas de la T4, o comparativas directas con YOLOv8x, YOLO11x, D-FINE-X, RT-DETR-L, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 55,18 M de parametros en FP32 el peso ocupa del orden de 220 MB, y con las activaciones a 640 x 640 se puede ejecutar en GPUs de consumo de 8 GB o superiores.
- GPU recomendadas: T4 (14,00 ms por imagen segun el autor), A100, H100, L4, L40S, RTX 4090 y RTX A-series para despliegue de produccion.
- Cabe en GPUs de consumo: si, en tarjetas con al menos 8 GB de VRAM, aunque el rendimiento real depende del batch y del runtime.
- Opciones de despliegue: la libreria `libreyolo` (a partir de 1.10.0), que descarga los pesos en primer uso; el autor no documenta exportacion a ONNX, TensorRT, TFLite, OpenVINO, GGUF ni soporte en vLLM/llama.cpp/Ollama (no tienen sentido en un detector). El `.pt` require el runtime `libreyolo`.
- Latencia y throughput: 14,00 ms por imagen en una T4 (unos 71 FPS por defecto en el modelo xl), segun la tabla del autor.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto / entrada | COCO box mAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl | 55,18 | 640 x 640 | 57,71 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26l | 31,39 | 640 x 640 | 56,0 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-obj365 | 55,18 | 640 x 640 | 40,6 (Objects365) | Apache 2.0 | Hugging Face |
| D-FINE-X (origen del backbone) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (Peterande/D-FINE) |
| Otros YOLO de tamano xl (YOLOv8x, YOLO11x, etc.) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

Las cifras de D-FINE-X y de otros YOLO no se han publicado de forma oficial en la informacion suministrada; el autor afirma en la model card que LibreYOLO26xl supera a otros YOLO del mismo tamano en el benchmark RF100-VL, pero no incluye los numeros concretos de esas alternativas.

## Limitaciones y advertencias

- El resultado de COCO (57,71 mAP) esta marcado como no verificado (`verified: false`) en el model-index; se trata de un dato declarado por el autor, no auditado.
- El modelo solo detecta las 80 clases de COCO; para otras clases requiere fine-tuning con datos propios.
- No es una arquitectura generativa: no soporta razonamiento, texto, agentes ni tool calling. No debe usarse fuera de tareas de vision.
- La resolucion de entrada esta fija en 640 x 640; objetos muy pequenos o escenas de muy alta resolucion pueden requerir troceado (tiling) o fine-tuning.
- La licencia Apache 2.0 permite uso comercial sin obligaciones copyleft, pero el codigo de terceros con los que pueda interactuar (backbone HGNetv2 derivado de PaddleClas/D-FINE, librerias de preprocesado) deben revisarse de forma independiente por el usuario.
- No se documenta comportamiento en dominios fuera de la distribucion de entrenamiento (imagenes medicas, satelitite, IR, rayos X) ni sesgos por demografia o escena; estas evaluaciones deben hacerse por parte del usuario.
- El repo tiene 1 descarga y 0 likes en la fecha de consulta: el ecosistema es muy reciente y el soporte de la comunidad es escaso, por lo que conviene fijar la version del paquete `libreyolo` en produccion.
- La model card no describe los sesgos conocidos ni los fallos especificos del modelo; la evaluacion en produccion es responsabilidad del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (Objects365): https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Checkpoint precursor del backbone (D-FINE): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
- Benchmark RF100-VL: https://rf100-vl.org
