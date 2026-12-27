# LibreYOLO/LibreYOLO26m

## Resumen

LibreYOLO26m es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO y publicado bajo licencia Apache 2.0. Es el tamano medio de la serie y esta especializado en la tarea de deteccion de las 80 clases del conjunto COCO, con entrada de 640 x 640 pixeles. Su modelo base es LibreYOLO/LibreYOLO26m-obj365, sobre el que se ha hecho un ajuste fino (finetune) orientado a COCO.

El modelo destaca por su relacion precision-latencia: con 12,37 millones de parametros y 38,7 GFLOPs alcanza un Box mAP 50:95 de 52,38 en COCO val2017, con una latencia de 4,70 ms en una GPU T4. Ademas, en el benchmark de ajuste fino RF100-VL obtiene 60,2 mAP, por encima de otros YOLO populares de tamano comparable segun el autor.

Es relevante ahora porque la familia LibreYOLO26 se publica completa (deteccion, segmentacion, pose, orientacion, clasificacion y variantes Objects365) en una coleccion abierta con pesos descargables y libreria propia (`libreyolo`, desde la version 1.10.0), lo que facilita evaluar y desplegar detectores ligeros sin depender de frameworks cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo YOLO con backbone HGNetv2 (familia LibreYOLO26) |
| Parametros totales | 12,37 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 640 x 640) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision; etiquetas de las 80 clases COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos `.pt` (libreria `libreyolo`); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

LibreYOLO26m es un detector de objetos de una etapa basado en un backbone HGNetv2. Segun la model card, el backbone parte del checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez deriva de pesos ImageNet de PaddleClas. Sobre esa base se entreno el detector completo con Objects365 v2, dando lugar al modelo `LibreYOLO26m-obj365`, y posteriormente se realizo un ajuste fino sobre COCO (relacion `finetune` declarada en la model card) para obtener LibreYOLO26m.

La model card no detalla la composicion exacta del dataset de ajuste fino ni si se emplearon tecnicas como RLHF o DPO (no aplicables en deteccion de objetos). Si se documentan las metricas de precision, computo y latencia, asi como las variantes de tarea de la familia (deteccion, segmentacion, pose, orientacion, clasificacion), y la metodologia completa remite al repositorio del paper (`github.com/LibreYOLO/libreyolo26`). No se mencionan innovaciones tecnicas especificas como decodificacion especulativa ni attention lineal.

## Capacidades

- Deteccion de objetos en tiempo real de las 80 clases de COCO en imagenes de 640 x 640 pixeles.
- Salida de cajas delimitadoras con puntuaciones de confianza (tarea `object-detection`, metrica Box mAP).
- Inferencia de baja latencia: 4,70 ms en GPU T4.
- Integracion directa con la libreria `libreyolo` mediante la API `LibreYOLO("LibreYOLO26m.pt")` y el metodo `model("image.jpg", save=True)`.
- Buen comportamiento de ajuste fino con datos propios, medido en RF100-VL (100 datasets reales, 60,2 mAP).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues (es un modelo puramente de vision).
- No se declaran capacidades de vision mas alla de la deteccion de cajas (la variante `-seg` cubre segmentacion).

## Casos de uso

- Videovigilancia y analisis de trafico en tiempo real: el modelo procesa fotogramas de 640 x 640 en 4,70 ms en T4, lo que permite multiples flujos simultaneos por GPU para detectar personas, vehiculos y senales de trafico.
- Sistemas de conteo y aforo en retail: deteccion de personas y objetos en camaras fijas para estimar ocupacion o trafico de clientes, aprovechando su precision de 52,38 mAP en clases COCO como `person` o `backpack`.
- Automatizacion de inspeccion visual en produccion: el detector identifica objetos o componentes en imagenes de linea; su ajuste fino con datos propios (60,2 mAP en RF100-VL) permite reentrenarlo para defectos o piezas especificas.
- Robótica y vehiculos autonomos de bajo coste: la latencia de milisegundos y los 12,37 M de parametros lo hacen apto para percepcion embebida donde otros detectores grandes no cumplen el presupuesto de tiempo.
- Aplicaciones moviles y de borde con cuantizacion: el reducido tamano del repo (0,1 GB) facilita el despliegue en dispositivos con recursos limitados tras convertir o cuantizar los pesos (los formatos de cuantizacion no estan documentados).
- Etiquetado asistido y preprocesado de datasets: uso como detector previo para generar cajas candidatas antes de etiquetado manual en pipelines de datos de vision.
- Modulo de deteccion en asistentes de accesibilidad: localizacion de obstaculos y objetos comunes en la escena a partir de imagenes capturadas por camara.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, `verified: false`):

| Modelo | Box mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| **LibreYOLO26m** | **52,38** | **12,37** | **38,7** | **4,70** |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Datos adicionales declarados: 60,2 mAP en RF100-VL (ajuste fino, promedio de 100 datasets) y 32,9 mAP en Objects365 para la variante `LibreYOLO26m-obj365`. La model card no publica comparativas numericas con modelos de otros autores en COCO; solo afirma que en RF100-VL supera a otros YOLO populares del mismo tamano.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 12,37 M de parametros y 0,1 GB de pesos, la huella es muy reducida (del orden de cientos de MB segun resolucion de inferencia y batch).
- GPU recomendadas: la model card aporta latencia en NVIDIA T4 (4,70 ms); por tamano, cabe tambien en GTX/RTX de gama media, RTX 4090, A100 y H100 con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos unos pocos GB de VRAM, y previsiblemente en CPU modernas (latencia no documentada).
- Opciones de despliegue: libreria oficial `libreyolo` (>= 1.10.0); no se documentan en la model card exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: 4,70 ms por imagen en T4 (dato del autor); throughput no disponible. Tambien existe un notebook de inicio rapido en Colab para probar en T4.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Entrada | Contexto / uso | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| LibreYOLO26m | 12,37 | 640 x 640 | Deteccion | 52,38 Box mAP COCO; 60,2 mAP RF100-VL | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26s | 9,18 | 640 x 640 | Deteccion | 50,7 Box mAP COCO | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26l | 31,39 | 640 x 640 | Deteccion | 56,0 Box mAP COCO | Apache 2.0 | Hugging Face + `libreyolo` |
| Otros YOLO de tamano similar | no disponible | no disponible | Deteccion | Solo referencia cualitativa en RF100-VL (60,2 mAP, superior segun el autor) | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras de comparacion con otros detectores (D-FINE, YOLOv8/v11, RT-DETR, etc.); el autor solo afirma superioridad en RF100-VL frente a YOLO populares del mismo tamano.

## Limitaciones y advertencias

- Modelo limitado a las 80 clases de COCO; fuera de esas categorias la deteccion de objetos no esta garantizada y requiere ajuste fino.
- El mAP de 52,38 esta marcado como `verified: false`: es un dato declarado por el autor, no verificado de forma independiente.
- No hay documentacion sobre sesgos de genero, raza u otros sesgos visuales, ni sobre robustez ante condiciones de baja luz, oclusion o dominios distintos a COCO/Objects365.
- Entrada fija de 640 x 640; objetos muy pequenos o imagenes de resolucion muy alta pueden degradar la precision (no cuantificado).
- La model card no documenta los datos de ajuste fino a COCO ni si hubo incremento de datos; la reproducibilidad del entrenamiento no esta garantizada por la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales por licencia, aunque conviene revisar los terminos de los pesos base de D-FINE y PaddleClas citados en el entrenamiento.
- No se documentan cuantizaciones soportadas ni formatos de despliegue alternativos (ONNX, TensorRT, etc.), lo que puede complicar entornos de borde sin `libreyolo`.
- No hay metricas publicadas de latencia fuera de la T4 (CPU, Jetson, movil), por lo que las estimaciones de produccion en esos entornos son una incognita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Coleccion LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Otros tamanos: https://huggingface.co/LibreYOLO/LibreYOLO26n , https://huggingface.co/LibreYOLO/LibreYOLO26s , https://huggingface.co/LibreYOLO/LibreYOLO26l , https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Variantes de tarea (m): https://huggingface.co/LibreYOLO/LibreYOLO26m-seg , https://huggingface.co/LibreYOLO/LibreYOLO26m-pose , https://huggingface.co/LibreYOLO/LibreYOLO26m-obb , https://huggingface.co/LibreYOLO/LibreYOLO26m-cls
- Repositorio GitHub de la libreria: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
- Checkpoint base de D-FINE (Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- RF100-VL: https://rf100-vl.org
