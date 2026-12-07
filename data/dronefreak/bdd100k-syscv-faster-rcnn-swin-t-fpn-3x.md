# dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-3x` es un detector de objetos de dos etapas (Faster R-CNN) con backbone Swin Transformer Tiny y cuello FPN, entrenado sobre el conjunto de datos BDD100K para deteccion de 10 clases de escenas de conduccion (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). No es un modelo de lenguaje: es un checkpoint de vision por computador empaquetado para la libreria MMDetection 2.x, publicado por el usuario dronefreak como espejo del zoo de modelos de SysCV (ETH Zurich), cuyo host original `dl.cv.ethz.ch` esta fuera de servicio.

La relevancia actual del modelo es fundamentalmente de reproducibilidad: el autor recupera los pesos desde una captura de Wayback Machine (2025-02-19), los convierte a safetensors y verifica que las cajas y puntuaciones coinciden con las predicciones originales de SysCV sobre el split de validacion. Es, por tanto, una pieza util para investigadores que necesiten una linea base solida de deteccion en BDD100K sin depender de infraestructura caida.

El checkpoint contiene 44.821.384 parametros, ocupa unos 0.5 GB en el repositorio y reporta un Box AP de 34.12 en validacion (AP50 60.6, AP75 32.7). La licencia es la de BDD100K, restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone Swin Transformer Tiny (patch 4, ventana 7) y FPN |
| Parametros totales | 44.821.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (vision; etiquetas de clase en ingles) |
| Licencia | bdd100k (educativa, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalentes a los `.pth` originales; `config.json` y `original_config.py` |
| Tarea | object-detection (pipeline de Hugging Face) |
| Libreria | mmdetection 2.28.2 (mmcv-full 1.7.2, torch 2.0.1, Python 3.10) |
| Dataset de entrenamiento | BDD100K train (70k imagenes), 10 clases |
| Resolucion de entrada | 1280 x 720 nativa, RGB, media y desviacion de ImageNet |
| Numero de clases | 10 |
| Tamano del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de Faster R-CNN: una red troncal convolucional sustituida aqui por un Swin Transformer Tiny (arquitectura jerarquica con atencion de ventanas desplazadas, paper arXiv:2103.14030, ICCV 2021), un cuello Feature Pyramid Network que fusiona caracteristicas multi-escala, una region proposal network y una cabeza de clasificacion y regresion de cajas por ROI. El backbone se inicializa con pesos de ImageNet (`swin_tiny_patch4_window7_224.pth`).

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW, learning rate 0.0001, weight decay 0.05, decaimiento de la tasa en las epocas 27 y 33, batch de 32 (8 GPUs x 2 segun el README de SysCV) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En inferencia se aplica un umbral de puntuacion de 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, logicas por otra parte en un detector de objetos.

La innovacion practica del repositorio es la verificacion: el autor comprueba sobre 20 imagenes aleatorias de validacion que se obtienen las mismas 705 cajas y puntuaciones que las predicciones de SysCV en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) y 703 de 705 identicas en CPU, con coincidencia total a IoU >= 0.5. Ademas, el MD5 de los pesos (`b62c51a48408b97611a785c984ab12c6`) coincide con el archivo MD5 de SysCV y la carga estricta en la configuracion original funciona.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion.
- Procesamiento de imagenes sueltas, carpetas de imagenes, archivos de video y flujo de webcam mediante el script `infer.py`.
- Salida en formato BDD100K con la opcion `--json out.json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU CUDA 11.8 y en CPU (entornos de dependencias separados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Linea base de investigacion en deteccion sobre BDD100K: util para comparar nuevos detectores contra un resultado reproducible (AP 34.1 en val) sin depender del host caido de SysCV.
- Reproducibilidad de experimentos publicados: el espejo con pesos verificados por MD5 permite reejecutar evaluaciones de trabajos que citan el zoo de SysCV.
- Preetiquetado de datasets de conduccion: generar cajas candidatas sobre imagenes propias y revisarlas manualmente, aprovechando las 10 clases nativas de BDD100K.
- Analisis de escenas diurnas y nocturnas: el modelo se ha validado en clips de dia y de noche (b98eabcc-573dccd2 y c4cc2bbd-a4913bdf), por lo que sirve para estudios de robustez ante cambios de iluminacion.
- Prototipos de ADAS y percepcion: deteccion de vehiculos, peatones y senales en video a 0.08 s/imagen en una RTX 4070 SUPER, adecuado para pruebas de concepto en tiempo casi real.
- Auditoria de privacidad en video: el autor comprobo fotograma a fotograma que las detecciones no revelan matriculas legibles ni rostros identificables, lo que lo hace apto para demos publicas.
- Docencia en vision por computador: ejemplo completo de pipeline MMDetection 2.x con entorno fijado y script de inferencia listo para usar.

## Benchmarks y rendimiento

Resultados de deteccion reportados por SysCV (Box AP en %):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34.1 | 60.6 | 32.7 | 16.5 | 39.9 | 55.3 |
| test | 33.5 | 58.7 | 32.9 | 16.9 | 39.9 | 51.5 |

AP por clase en validacion (%):

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 36.4 | 28.3 | 52.2 | 48.0 | 50.7 | 3.4 | 28.6 | 28.2 | 25.4 | 40.0 |

Rendimiento de inferencia medido por el autor: 0.08 s/imagen en una RTX 4070 SUPER y 1.8 s/imagen en 8 hilos de CPU. No se han publicado en la informacion disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 44.8 M de parametros y entrada de 1280 x 720, el checkpoint en fp32 ocupa unos 180 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 4070 SUPER (medida por el autor), cualquier RTX 30/40, A100 o H100 para lotes grandes; no requiere aceleradores de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con CUDA.
- Despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (Python 3.10); entornos `requirements-cu118.txt` y `requirements-cpu.txt` incluidos; script `infer.py` para imagen, carpeta, video o webcam.
- Latencia y throughput: 0.08 s/imagen en RTX 4070 SUPER (unas 12.5 imagenes/s) y 1.8 s/imagen en CPU con 8 hilos.
- Almacenamiento: repositorio de 0.5 GB (se puede excluir `original/*` en la descarga).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN Swin-T-FPN 3x) | 44.8 M | imagen 1280 x 720 | 34.1 | bdd100k (no comercial) | Hugging Face, verificado |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caido |
| Detectores genericos COCO (p. ej. Faster R-CNN ResNet-50) | no disponible | no disponible | no evaluado en BDD100K | variable | amplia |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el propio zoo de SysCV incluye otros detectores, pero sus cifras no se detallan en esta ficha.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial esta restringido y requiere revisar `LICENSE.txt`.
- Clase `train` practicamente inutil: AP de 3.4, muy por debajo del resto; no es fiable para esa categoria.
- Rendimiento modesto en objetos pequenos (APs 16.5) y en clases minoritarias como semaforos (25.4) y senales (40.0).
- Dependencia de un stack antiguo: MMDetection 2.x con torch 2.0.1 y mmcv-full 1.7.2, sin soporte de versiones modernas de PyTorch; la integracion en pipelines actuales requiere contenedores o entornos aislados.
- Riesgo de falsos negativos y positivos fuera del dominio de BDD100K (escenas de conduccion); no se ha evaluado en otros datasets.
- El modelo no procesa texto ni lenguaje natural; no admite prompts ni instrucciones.
- La inferencia en CPU es lenta (1.8 s/imagen), poco adecuada para video en tiempo real sin GPU.
- El origen de los pesos es un espejo de Wayback Machine; aunque verificado por MD5, conviene conservar la comprobacion de integridad en produccion.
- No se dispone de informacion sobre sesgos demograficos o geograficos mas alla de los inherentes al dataset BDD100K (escenas principalmente de Estados Unidos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-3x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-3x/blob/main/LICENSE.txt
- Zoo de modelos SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Configuracion original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_swin-t_fpn_3x_det_bdd100k.py
- Paper de Swin Transformer: https://arxiv.org/abs/2103.14030
- Pesos de inicializacion ImageNet del backbone: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_tiny_patch4_window7_224.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
