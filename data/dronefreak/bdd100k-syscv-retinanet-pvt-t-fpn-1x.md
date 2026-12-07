# dronefreak/bdd100k-syscv-retinanet-pvt-t-fpn-1x

## Resumen

RetinaNet con backbone Pyramid Vision Transformer (PVT-T) y cuello FPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo de lenguaje: es un detector de objetos de vision por computador, publicado por el autor `dronefreak` como espejo del zoo de modelos de SysCV (ETH Zurich). El checkpoint original alojado en `dl.cv.ethz.ch` ya no esta disponible, por lo que los pesos se recuperaron de una captura de Wayback Machine del 19 de febrero de 2025 y se reempaquetaron en `safetensors` con un entorno fijado y un script de inferencia propio.

El modelo resuelve la deteccion de 10 clases de interes vial (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) sobre imagenes de 1280 x 720, el tamano nativo de BDD100K. Con 21,5 millones de parametros, es un detector muy ligero que cabe en GPU de consumo y corre a 0,06 s/imagen en una RTX 4070 SUPER.

Su relevancia actual es doble: por un lado, preserva un artefacto de investigacion que estaba a punto de perderse (pesos verificados por MD5 contra el original de SysCV); por otro, ofrece una linea base reproducible y de bajo coste para tareas de deteccion en conduccion autonoma con la pila clasica de mmdetection 2.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector one-stage, FPN) con backbone Pyramid Vision Transformer Tiny (PVT-T) |
| Parametros totales | 21.512.062 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720 px) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors de precision completa) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

RetinaNet es un detector one-stage con dos componentes: una red troncal que extrae caracteristicas y una cabeza de clasificacion y regresion de cajas ancladas con la funcion de perdida focal (focal loss) para mitigar el desbalance entre primer plano y fondo. En este caso el backbone no es una CNN sino PVT-T, un transformer jerarquico con atencion espacial reducida (SRA) que produce mapas de caracteristicas a varias resoluciones, sobre el que se monta un FPN. La entrada se procesa a 1280 x 720 sin redimensionado, con normalizacion ImageNet (media y desviacion tipicas de RGB).

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes), 12 epocas (protocolo 1x), optimizador AdamW con learning rate 0,0001 y weight decay 0,0001, decaimiento de la tasa en las epocas 8 y 11, y batch de 32 (8 GPUs x 2). El backbone se inicializa con pesos de ImageNet (`pvt_tiny.pth` del repositorio oficial de PVT). En test se aplica umbral de puntuacion 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No se menciona RLHF, DPO ni tecnicas de alineacion, logicamente por tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion, con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagenes sueltas, carpetas de imagenes, ficheros de video y webcam en directo mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`, lo que facilita la evaluacion con las herramientas oficiales del dataset.
- Umbral de puntuacion configurable (por defecto 0,3) para ajustar el compromiso entre recall y precision.
- Ejecucion en CPU y en GPU (entornos CUDA 11.8 y CPU separados).
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es exclusivamente un detector.

## Casos de uso

- Linea base para investigacion en deteccion sobre BDD100K: permite reproducir los resultados de SysCV (AP de 28,5 en validacion) sin depender del host caido de ETH Zurich, usando los pesos verificados por MD5.
- Prototipado rapido de sistemas ADAS: con 0,06 s/imagen en una RTX 4070 SUPER, el detector puede integrarse en un pipeline de percepcion en tiempo real para identificar coches, peatones y senales en video de camara frontal.
- Anotacion asistida de nuevos datasets de conduccion: las detecciones en formato BDD100K (`--json`) sirven como preanotaciones que un equipo humano revisa y corrige, reduciendo el coste de etiquetado.
- Analisis de trafico a partir de grabaciones: procesar videos de trafico urbano para contar vehiculos por clase (coche, camion, autobus, motocicleta) y estimar ocupacion de carriles.
- Vigilancia de infraestructura viaria: detectar semaforos y senales de trafico en imagenes de inventario para auditorias de mantenimiento o mapas de alta definicion.
- Educacion y docencia: ejemplo completo y ligero de la pila mmdetection 2.x con backbone transformer, util para ensenar deteccion one-stage, FPN y evaluacion COCO/BDD100K.
- Despliegue en dispositivos de borde: con 21,5 millones de parametros y 0,9 GB de repositorio, es viable en GPUs de consumo o incluso en CPU para procesamiento por lotes no critico en latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuacion de SysCV) sobre BDD100K, metrica Box AP en porcentaje:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 28,5 | 53,2 | 25,9 | 11,8 | 33,5 | 49,8 |
| test | 27,5 | 50,8 | 25,4 | 12,2 | 33,9 | 44,6 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 29,5 |
| rider | 21,1 |
| car | 48,4 |
| truck | 40,5 |
| bus | 43,0 |
| train | 0,0 |
| motorcycle | 20,9 |
| bicycle | 22,0 |
| traffic light | 23,2 |
| traffic sign | 35,9 |

Rendimiento medido en la model card: 0,06 s/imagen en una RTX 4070 SUPER y 1,4 s/imagen con 8 hilos de CPU. No se han publicado resultados de benchmarks adicionales (COCO, KITTI, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21,5 millones de parametros en precision completa el peso de los tensores ronda los 86 MB, por lo que la VRAM necesaria es modesta (del orden de 1-2 GB incluyendo activaciones a 1280 x 720).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; la model card verifica el funcionamiento en una RTX 4070 SUPER. Tambien cabe en GPUs de gama media y en CPU.
- Cabe en GPU de consumo: si, con margen amplio; el cuello de botella es la resolucion de entrada, no el numero de parametros.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 sobre Python 3.10; el repositorio incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,06 s/imagen en RTX 4070 SUPER (aproximadamente 16 imagenes por segundo); 1,4 s/imagen con 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RetinaNet PVT-T-FPN 1x) | 21,5 M | 1280 x 720 | 28,5 | bdd100k (uso no comercial) | Hugging Face, espejo verificado |
| Resto del zoo SysCV BDD100K | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (config) / bdd100k | Parcial; host original caido |
| Detectores COCO genericos (p. ej. RetinaNet ResNet-50) | no disponible en la informacion | no disponible | no evaluado en BDD100K | variable | Amplia |

No se dispone de datos comparativos adicionales en la informacion proporcionada; las alternativas del mismo zoo de SysCV (por ejemplo, variantes con backbone CNN) existen pero sus cifras no se detallan aqui.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere revisar los terminos del dataset y del propietario de los derechos.
- La clase `train` obtiene AP 0,0 en validacion: el modelo practicamente no detecta trenes, probablemente por su escasa representacion en el dataset.
- Rendimiento modesto en objetos pequenos (APs de 11,8 en validacion): no es adecuado para deteccion de objetos lejanos o de pequeno tamano sin un reentrenamiento especifico.
- El modelo esta entrenado exclusivamente sobre BDD100K (escenas de conduccion diurnas y nocturnas de varias ciudades); el rendimiento fuera de ese dominio (interiores, imagenes aereas, otros paises) no esta garantizado.
- Riesgo de falsos positivos y negativos con el umbral por defecto de 0,3; conviene calibrar el umbral segun la aplicacion.
- Dependencia de una pila antigua (mmdetection 2.x, PyTorch 2.0.1, mmcv-full 1.7.2): puede presentar incompatibilidades con entornos modernos.
- El checkpoint original ya no esta disponible en el host de ETH Zurich; este espejo depende de una captura de Wayback Machine, aunque la integridad se verifico por MD5 y por comparacion de predicciones.
- No es un modelo generativo ni linguistico: no admite prompts de texto ni razonamiento; cualquier expectativa de ese tipo es erronea.
- Sesgos potenciales derivados del dataset: sobrerrepresentacion de escenas urbanas y de determinadas condiciones meteorologicas y horarias.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-t-fpn-1x
- Repositorio del zoo de modelos SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvt-t_fpn_1x_det_bdd100k.py
- Paper de PVT (ICCV 2021): https://arxiv.org/abs/2102.12122
- Pesos de inicializacion PVT-T (ImageNet): https://github.com/whai362/PVT/releases/download/v2/pvt_tiny.pth
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-t-fpn-1x/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
