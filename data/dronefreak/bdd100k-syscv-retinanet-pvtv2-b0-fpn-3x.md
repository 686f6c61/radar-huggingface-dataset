# dronefreak/bdd100k-syscv-retinanet-pvtv2-b0-fpn-3x

## Resumen

RetinaNet con backbone Pyramid Vision Transformer v2 (PVTv2-B0) y cuello FPN, entrenado para deteccion de objetos en escenas de conduccion sobre el dataset BDD100K. No es un modelo de lenguaje: es un detector de objetos de una sola etapa (single-stage) con 11,49 millones de parametros, publicado como espejo del zoo de modelos de SysCV (ETH Zurich) ante la caida del host original `dl.cv.ethz.ch`. El autor del espejo, `dronefreak`, recupera los pesos desde la Wayback Machine (captura del 19 de febrero de 2025) y los empaqueta con un entorno fijado y un script de inferencia.

El modelo detecta 10 clases propias del benchmark BDD100K: peatón, ciclista (rider), coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Alcanza 31,89 de Box AP en validacion segun los ficheros de puntuaciones de SysCV, con entrada nativa de 1280x720 sin reescalado. Es relevante para quien necesite un detector de referencia reproducible sobre BDD100K con pesos verificados por MD5 y resultados comprobados contra las predicciones originales.

La arquitectura combina un transformer jerarquico (PVTv2) como extractor de caracteristicas con la cabeza de deteccion densa de RetinaNet. Su tamano reducido y su velocidad (0,05 s/imagen en una RTX 4070 SUPER) lo hacen util como linea base en investigacion de conduccion autonoma y como componente ligero en pipelines de vision embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (single-stage, anchor-based) con backbone PVTv2-B0 y FPN |
| Parametros totales | 11.494.878 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original); config en `.py` y `config.json` |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa que resuelve el desbalance entre clases mediante la perdida focal, sobre un cuello Feature Pyramid Network (FPN) que combina mapas de caracteristicas a varias escalas. El backbone es PVTv2-B0, un transformer con atencion por ventanas y reduccion de complejidad lineal descrito en "PVTv2: Improved Baselines with Pyramid Vision Transformer" (CVMJ 2022), inicializado con pesos de ImageNet (`pvt_v2_b0.pth`). La entrada es de 1280x720, el tamano nativo de BDD100K, sin reescalado, con normalizacion media y desviacion estandar de ImageNet.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), optimizador AdamW con learning rate 0,0001 y weight decay 0,0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPU x 2, segun el README de SysCV) y multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En test se aplica umbral de puntuacion 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. El espejo verifica que los pesos cargan de forma estricta en la config de SysCV y que el MD5 (`9b5315601da8726e01ab18216b58feb6`) coincide con el original.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video y webcam (el script `infer.py` soporta `0 --show`).
- Salida en formato BDD100K mediante `--json out.json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3 en el script de inferencia).
- Funcionamiento en GPU (CUDA 11.8) y en CPU con resultados identicos.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Linea base en investigacion de deteccion sobre BDD100K: sirve para comparar nuevas propuestas contra un punto de referencia reproducible, con pesos verificados y resultados de validacion y test publicados.
- Percepcion en prototipos de conduccion autonoma: detecta vehiculos, peatones y senalizacion en imagenes de camara a bordo, adecuado para validar pipelines de percepcion antes de pasar a modelos mayores.
- Analisis de trafico a partir de video: procesando un fichero de video con `infer.py`, se obtienen detecciones por fotograma para contar vehiculos o estudiar flujos en escenas diurnas y nocturnas.
- Deteccion en tiempo real con hardware de consumo: a 0,05 s/imagen en una RTX 4070 SUPER permite procesar video a mas de 20 FPS, util para demos interactivas o webcam.
- Despliegue en entornos sin GPU: con 1,1 s/imagen en 8 hilos de CPU, sirve para procesamiento por lotes offline donde la latencia no es critica.
- Extraccion de regiones de interes para etapas posteriores: las cajas de peatones, vehiculos o senales pueden alimentar modulos de reconocimiento o seguimiento en un pipeline mayor.
- Docencia y reproduccion de resultados: el espejo incluye entorno fijado, config original y predicciones archivadas, lo que facilita replicar exactamente el experimento en un curso o taller.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuaciones de SysCV), Box AP en BDD100K:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,9 | 57,6 | 30,1 | 13,8 | 37,5 | 53,6 |
| test | 31,1 | 55,4 | 30,1 | 14,8 | 38,0 | 48,0 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 34,2 | 25,8 | 50,6 | 45,1 | 48,0 | 0,2 | 25,1 | 25,9 | 24,9 | 39,1 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 11,49 M de parametros y entrada de 1280x720, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,05 s/imagen, TF32 desactivado); cualquier GPU con CUDA 11.8 o compatible deberia funcionar.
- Cabe en GPU consumer: si, con margen amplio; tambien funciona en CPU (1,1 s/imagen con 8 hilos).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 sobre Python 3.10; el repo incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (unas 20 imagenes/s); 1,1 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet PVTv2-B0-FPN 3x (este) | 11,49 M | 1280x720 | 31,89 (val) | bdd100k | espejo en Hugging Face |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caido |
| Alternativas genericas de deteccion (p. ej. YOLO, Faster R-CNN) | no disponible | no disponible | no disponible | varian | varian |

No se dispone en la informacion proporcionada de resultados de modelos comparables sobre BDD100K para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del modelo.
- AP muy bajo en la clase train (0,2), lo que refleja tanto el desbalance del dataset como la dificultad de esa clase; no es fiable para detectar trenes.
- Rendimiento moderado en objetos pequenos (APs de 13,8 en validacion), lo que limita su uso en escenarios con objetos lejanos o de baja resolucion.
- Es un modelo de vision: no procesa texto, no soporta tool calling ni razonamiento; no debe presentarse como un modelo generativo.
- Riesgo de falsos positivos y negativos inherente a un detector single-stage con umbral bajo (0,05 en evaluacion); en produccion conviene ajustar el umbral y validar por clase.
- El espejo depende de la Wayback Machine para los pesos originales; la verificacion MD5 mitiga el riesgo, pero la trazabilidad completa recae en el autor del espejo.
- No se documentan sesgos especificos mas alla de los propios del dataset BDD100K (sesgo geografico y de condiciones de captura).
- El script de inferencia fija versiones antiguas (mmdetection 2.x, PyTorch 2.0.1), lo que puede complicar la integracion en stacks modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b0-fpn-3x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b0-fpn-3x/blob/main/LICENSE.txt
- Zoo de modelos SysCV BDD100K: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvtv2-b0_fpn_3x_det_bdd100k.py
- Paper de PVTv2: https://arxiv.org/abs/2106.13797
- Pesos de inicializacion PVTv2-B0 (ImageNet): https://github.com/whai362/PVT/releases/download/v2/pvt_v2_b0.pth
