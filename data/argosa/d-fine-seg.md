# ArgoSA/D-FINE-seg

## Resumen

D-FINE-seg es una familia de modelos de visión por computador desarrollada por ArgoSA que unifica en una sola base de código cuatro tareas: detección de objetos, estimación de puntos clave (pose), segmentación de instancias y segmentación semántica. Se ofrece en cinco tamaños (N, S, M, L y X) con arquitectura de detection transformer (D-FINE), pensada para inferencia en tiempo real y para despliegue en producción mediante grafos fusionados de extremo a extremo en ONNX, TensorRT, OpenVINO y CoreML.

El modelo se presenta como una alternativa con código Apache-2.0 a Ultralytics YOLO, con la particularidad de que los pesos entrenados sobre Cityscapes heredan restricciones no comerciales, mientras que los subconjuntos entrenados sobre COCO y obj2coco (segmentación de instancias y pose) se distribuyen únicamente bajo Apache-2.0. La tarea se selecciona con un único flag de configuración (`detect`, `segment`, `sem_seg`, `kpts`).

Su relevancia actual radica en el equilibrio entre precisión y latencia: el checkpoint X de segmentación semántica alcanza 84,84 mIoU a resolución nativa 1024x2048 con 14,64 ms de extremo a extremo en una RTX 5070 Ti, superando a Mask2Former Swin-L con una cuarta parte de los parámetros y 6,4 veces menos latencia. El repositorio de Hugging Face ocupa 2,6 GB y acumula 1.211 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer D-FINE (end-to-end, sin NMS) |
| Parametros totales | 3,36 M (N) / 7,99 M (S) / 15,95 M (M) / 24,97 M (L) / 56,3 M (X) en segmentación semántica; 4,60 M (N) a 34,77 M (L) en pose |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución nativa de entrada 1024x2048 en Cityscapes y 640x640 en COCO pose) |
| Tipos de cuantizacion | FP16 en TensorRT (protocolo de benchmark); no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `apache-2.0-code--cityscapes-non-commercial-weights`: código Apache-2.0, pesos de Cityscapes no comerciales; subconjuntos de instancia y pose solo Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con exportación a ONNX, TensorRT, OpenVINO y CoreML |

## Arquitectura y entrenamiento

D-FINE-seg parte de la arquitectura D-FINE, un detection transformer de extremo a extremo que elimina la necesidad de supresión de no máximos (NMS) y de anclas. Sobre esa base, el proyecto añade cabezas específicas para segmentación de instancias, segmentación semántica y estimación de puntos clave, de modo que las cuatro tareas comparten columna vertebral y pipeline de exportación. Los grafos de despliegue se exportan fusionados de extremo a extremo para ONNX, TensorRT, OpenVINO y CoreML.

Los datos de entrenamiento dependen de la variante: los checkpoints de segmentación semántica se entrenaron sobre Cityscapes a resolución nativa 1024x2048, con inicialización desde COCO en los tamaños N y desde obj2coco en S, M, L y X; los checkpoints de pose se entrenaron sobre los puntos clave de persona de COCO (17 puntos). El proyecto enlaza tres artículos de arXiv: 2410.13842 (D-FINE), 2602.23043 (artículo del propio D-FINE-seg) y 2206.02777. No se detalla en la información disponible el número de tokens, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Detección de objetos en tiempo real con arquitectura transformer de extremo a extremo.
- Segmentación semántica con resolución nativa 1024x2048 (orientada a conducción autónoma y escenas de exterior).
- Segmentación de instancias.
- Estimación de puntos clave de persona (pose) con 17 puntos sobre COCO.
- Cuatro tareas seleccionables mediante un único flag de configuración: `detect`, `segment`, `sem_seg` y `kpts`.
- Exportación de grafos fusionados de extremo a extremo a ONNX, TensorRT, OpenVINO y CoreML para despliegue en producción.
- Inicialización para fine-tuning en datos propios de conducción o exterior, con re-inicialización automática de las cabezas de clase al cambiar `label_to_name`.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes: es un modelo exclusivamente de visión por computador.

## Casos de uso

- Percepción para conducción autónoma: el checkpoint X de segmentación semántica procesa imágenes Cityscapes a 1024x2048 con 84,84 mIoU a 14,64 ms de extremo a extremo, lo que lo hace apto para segmentación de escenas viales en bucle de percepción con requisitos de tiempo real.
- Sistemas de asistencia a la conducción (ADAS) en vehículos: la variante N (3,36 M de parámetros, 4,21 ms) permite ejecutar segmentación y detección con un presupuesto de cómputo muy reducido en plataformas empotradas con OpenVINO o CoreML.
- Análisis de vídeo de seguridad y tráfico: la detección y el conteo de personas con puntos clave (AP 66,68 en el tamaño S) permiten monitorizar flujos peatonales o analizar posturas en grabaciones multicámara.
- Higiene postural y ergonomía: la estimación de 17 puntos clave de persona a 1,97 ms en el tamaño S posibilita análisis de postura en tiempo real sobre secuencias de vídeo con una GPU de gama media.
- Etiquetado y anotación asistida de datasets: las salidas de segmentación semántica, de instancias y de puntos clave permiten generar preanotaciones automáticas que un equipo de datos revisa, reduciendo el coste de etiquetado en proyectos de conducción y exterior.
- Aplicaciones móviles y en el borde: la exportación a CoreML y OpenVINO y los tamaños N y S, por debajo de 8 M de parámetros en segmentación semántica, permiten desplegar segmentación y detección en dispositivos sin GPU dedicada.
- Vigilancia de espacios interiores y robótica: la combinación de detección y segmentación de instancias en una sola base de código con pesos Apache-2.0 (variantes COCO) permite integrar detección de objetos en robots móviles o sistemas de inspección con licencia permisiva para uso comercial.
- Arranque de fine-tuning en datos propios: apuntando `train.pretrained_model_path` a un checkpoint con un `label_to_name` distinto se re-inicializan las cabezas de clase y se conserva el entrenamiento previo, útil para adaptar el modelo a clases específicas de un dominio (por ejemplo, maquinaria de obra o vehículos especiales).

## Benchmarks y rendimiento

Los datos proceden del `model-index` y de las tablas de la model card (resultados declarados por el autor, no verificados). La segmentación semántica se evaluó en 500 imágenes de validación de Cityscapes a 1024x2048, con TensorRT FP16, batch 1 y GPU RTX 5070 Ti; la pose se evaluó sobre las 5.000 imágenes de val2017 de COCO a 640x640.

### Segmentación semántica (Cityscapes, val, 1024x2048)

| Modelo | Params (M) | mIoU | Pixel acc | Motor (ms) | E2E (ms) |
|---|---:|---:|---:|---:|---:|
| D-FINE-seg-N | 3,36 | 77,99 | 96,03 | 3,02 | 4,21 |
| D-FINE-seg-S | 7,99 | 81,12 | 96,47 | 5,38 | 6,37 |
| D-FINE-seg-M | 15,95 | 81,41 | 96,55 | 7,42 | 8,26 |
| D-FINE-seg-L | 24,97 | 83,80 | 96,93 | 8,98 | 9,77 |
| D-FINE-seg-X | 56,3 | 84,84 | 97,10 | 14,18 | 14,64 |
| YOLO26x-sem | 40,13 | 83,58 | 96,79 | 10,37 | 13,58 |
| EfficientViT-L2 | 52,61 | 83,20 | 96,87 | 9,56 | 19,87 |
| Mask2Former-Swin-L | 215,46 | 83,33 | 96,91 | 64,51 | 94,07 |
| SegFormer-B5 | 84,61 | 81,41 | 96,62 | 38,81 | 42,12 |

### Puntos clave de persona (COCO val2017, 640x640)

| Modelo | Params (M) | Kpt AP | AP50 | AP75 | APm | APl | Person box AP | E2E (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D-FINE-seg-N | 4,60 | 55,87 | 81,91 | 60,22 | 48,67 | 67,19 | 51,08 | 1,40 |
| YOLO26n-pose | 2,93 | 56,16 | 81,27 | 61,01 | 48,84 | 68,34 | 43,34 | 1,84 |
| D-FINE-seg-S | 13,46 | 66,68 | 88,27 | 72,58 | 60,92 | 76,54 | 61,17 | 1,97 |
| YOLO26s-pose | 10,36 | 62,23 | 85,05 | 68,29 | 55,40 | 73,26 | 47,55 | 2,13 |
| D-FINE-seg-M | 22,85 | 68,77 | 88,86 | 75,45 | 63,58 | 78,05 | 63,14 | 2,48 |
| YOLO26m-pose | 21,54 | 68,16 | 88,75 | 75,15 | 62,87 | 77,30 | 49,42 | 2,68 |
| D-FINE-seg-L | 34,77 | 70,25 | 90,34 | 76,97 | 64,84 | 79,73 | 65,06 | 2,95 |
| YOLO26l-pose | 25,93 | 69,45 | 89,50 | 76,25 | 64,6 | (truncado en la información disponible) | (truncado) | (truncado) |

Según el autor, D-FINE-seg-X es el modelo con mayor mIoU de los 28 comparados (+1,26 sobre YOLO26-x y +1,5 sobre Mask2Former Swin-L con 6,4 veces menos latencia), y D-FINE-seg-L iguala o supera a YOLO26-x en todos los ejes.

## Requisitos de hardware

- Los benchmarks del autor se obtuvieron en una NVIDIA RTX 5070 Ti con TensorRT FP16, batch 1, lo que indica que toda la familia cabe en GPU de consumo.
- En segmentación semántica, la familia abarca de 3,36 M a 56,3 M de parámetros, con latencias de extremo a extremo entre 4,21 ms (N) y 14,64 ms (X) a 1024x2048.
- En pose, de 4,60 M a 34,77 M de parámetros, con latencias entre 1,40 ms (N) y 2,95 ms (L) a 640x640.
- VRAM estimada: no disponible en la información proporcionada. Por tamaño de pesos, los checkpoints van de decenas a cientos de MB en FP16, pero el repositorio completo ocupa 2,6 GB.
- Opciones de despliegue: PyTorch nativo, ONNX, TensorRT (FP16), OpenVINO y CoreML, con grafos fusionados de extremo a extremo.
- GPU recomendadas: la documentación cita RTX 5070 Ti como referencia; no se indican requisitos para A100, H100 ni otras GPU.
- Al no requerir NMS ni postprocesado de anclas, la latencia de motor y de extremo a extremo son muy próximas (por ejemplo, 14,18 ms frente a 14,64 ms en el tamaño X).

## Comparativa con modelos similares

| Criterio | D-FINE-seg-X | YOLO26x-sem | Mask2Former-Swin-L |
|---|---|---|---|
| Params (M) | 56,3 | 40,13 | 215,46 |
| mIoU Cityscapes | 84,84 | 83,58 | 83,33 |
| E2E (ms) | 14,64 | 13,58 | 94,07 |
| Licencia | Apache-2.0 en código; pesos Cityscapes no comerciales | No disponible en la información | No disponible en la información |
| Disponibilidad | Hugging Face y GitHub | No disponible | No disponible |

En pose, D-FINE-seg-L obtiene 70,25 de kpt AP y 65,06 de person box AP frente a 69,45 y 64,6 (este último truncado) de YOLO26l-pose, con 34,77 M frente a 25,93 M de parámetros y 2,95 ms de extremo a extremo. En el tamaño N, YOLO26n-pose obtiene una kpt AP ligeramente superior (56,16 frente a 55,87) con 2,93 M de parámetros y 1,84 ms, aunque D-FINE-seg-N logra un person box AP notablemente mejor (51,08 frente a 43,34). No se dispone de datos de RF-DETR en la información proporcionada más allá de su resolución de evaluación (576x576).

## Limitaciones y advertencias

- Restricción de licencia crítica: los pesos entrenados sobre Cityscapes son no comerciales. Cualquier modelo ajustado a partir de ellos hereda esas condiciones, incluidos los fine-tunings sobre datos propios. Para uso comercial debe partirse de los pesos COCO u obj2coco.
- El código es Apache-2.0, pero la licencia de los pesos depende del subconjunto: instancia y pose se distribuyen solo bajo Apache-2.0; segmentación semántica, bajo términos no comerciales.
- Los resultados de benchmark están declarados por el autor y no han sido verificados (`verified: false`). Se obtuvieron con TensorRT FP16 en una única GPU (RTX 5070 Ti) y un protocolo propio; no son directamente comparables con cifras publicadas por terceros en otro hardware o precisión.
- Las métricas de pose se miden a 640x640 y las de segmentación semántica a 1024x2048; no hay datos de comportamiento fuera de esas resoluciones.
- El modelo solo soporta inglés como idioma declarado y está orientado a visión; no procesa texto ni lenguaje natural.
- Al depender de TensorRT, OpenVINO o CoreML para el rendimiento anunciado, la latencia real variará según el backend, la GPU y la versión del runtime.
- La model card no documenta sesgos de los datasets de entrenamiento, límites de generalización fuera de los dominios de Cityscapes y COCO, ni tasas de fallo en condiciones adversas (noche, lluvia, oclusiones).
- La información disponible sobre cuantizaciones se limita a FP16; no hay datos sobre INT8 o despliegue en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArgoSA/D-FINE-seg
- Subconjunto de segmentación de instancias: https://huggingface.co/ArgoSA/D-FINE-seg-instance-segmentation
- Subconjunto de pose: https://huggingface.co/ArgoSA/D-FINE-seg-pose
- Repositorio de código: https://github.com/ArgoHA/D-FINE-seg
- Benchmark de Cityscapes: https://github.com/ArgoHA/cityscapes-benchmark
- Demo del proyecto: https://dfine-seg.argoai.space
- Artículo principal: https://arxiv.org/abs/2602.23043
- Artículo D-FINE: https://arxiv.org/abs/2410.13842
- Artículo citado adicional: https://arxiv.org/abs/2206.02777
- Tutorial en vídeo: https://youtu.be/_uEyRRw4miY
- Cuaderno de Colab: https://colab.research.google.com/drive/1ZV12qnUQMpC0g3j-0G-tYhmmdM98a41X
