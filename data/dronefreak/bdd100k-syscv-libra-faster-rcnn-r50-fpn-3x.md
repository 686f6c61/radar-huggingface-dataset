# dronefreak/bdd100k-syscv-libra-faster-rcnn-r50-fpn-3x

## Resumen

Libra R-CNN R50-FPN 3x sobre BDD100K es un detector de objetos de dos etapas especializado en escenas de conduccion. No es un modelo de lenguaje: es un checkpoint de vision por computador entrenado para localizar y clasificar diez categorias de objetos viales (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) en imagenes de 1280 x 720. Lo publica el usuario dronefreak como espejo del modelo zoo de SysCV (ETH Zurich), cuyos pesos originales estaban alojados en `dl.cv.ethz.ch`, un host actualmente fuera de linea; los pesos se recuperaron via Wayback Machine y se verificaron contra el MD5 original.

Tecnicamente es una implementacion de Libra R-CNN, variante de Faster R-CNN presentada en CVPR 2019 que corrige el desequilibrio en el muestreo de regiones, la fusion de caracteristicas multinivel y los niveles de refinamiento. El backbone es un ResNet-50 con FPN inicializado con pesos ImageNet, y el entrenamiento cubre las 70.000 imagenes del split train de BDD100K durante 36 epocas (calendario 3x) con aumento multi-escala. El resultado son 41,7 millones de parametros y un repo de 0,6 GB.

Su relevancia ahora es practica: el host oficial de SysCV ya no responde, de modo que este espejo con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) y script `infer.py` funcional permite reproducir el baseline de deteccion de BDD100K sin depender de infraestructura caida. La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libra R-CNN (Faster R-CNN de dos etapas) con backbone ResNet-50 y cuello FPN |
| Parametros totales | 41.710.594 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 1280 x 720 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (deteccion visual; las clases son etiquetas en ingles) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Libra R-CNN parte de Faster R-CNN y anade tres componentes de "aprendizaje equilibrado": IoU-balanced sampling para seleccionar muestras negativas mas informativas, balanced feature pyramid para reequilibrar la fusion multinivel mediante integracion y refinamiento, y balanced L1 loss para redistribuir el gradiente entre muestras faciles y dificiles. El backbone ResNet-50 se inicializa con pesos `torchvision://resnet50` y el cuello FPN produce cinco niveles de caracteristicas; la cabeza RPN y la cabeza ROI operan sobre ellos con NMS a IoU 0,5 y hasta 100 cajas por imagen en inferencia.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 36 epocas con SGD a learning rate 0,04, weight decay 0,0001, batch 32 (8 GPUs x 4), decaimiento en las epocas 24 y 33 y aumento multi-escala con seis escalas entre (1280, 600) y (1280, 720). La entrada se procesa a resolucion nativa 1280 x 720 sin redimensionado, en RGB con media y desviacion estandar de ImageNet. No se documenta RLHF, DPO ni etapas de alineacion, logicas en un detector supervisado.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con diez clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Salida en formato BDD100K mediante `--json out.json`, con umbral de puntuacion configurable (`--score-thr`, por defecto 0,3).
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video (`drive.mov`) o webcam (`0 --show`).
- Cajas delimitadoras con puntuaciones de confianza; no genera mascaras, keypoints ni descripciones textuales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingues, de audio ni de thinking mode.
- Verificado para producir las mismas 951 cajas y puntuaciones que las predicciones de validacion de SysCV en 20 imagenes aleatorias, tanto en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) como en CPU.

## Casos de uso

- Baseline academico para deteccion en BDD100K: sirve como referencia reproducible (32,0 AP en val) contra la que comparar detectores nuevos, con pesos verificados por MD5 y predicciones de validacion archivadas.
- Auditoria de pipelines de conduccion autonoma: permite comprobar si un detector propietario infravalora clases minoritarias como rider (26,8 AP) o motorcycle (24,3 AP) comparando con este checkpoint de referencia.
- Etiquetado asistido de nuevos datasets de trafico: las detecciones con umbral bajo (0,05 en test) y hasta 100 cajas por imagen pueden preanotar frames y reducir el coste de anotacion manual.
- Analisis de video de trafico urbano: el script `infer.py` procesa ficheros de video y webcams, util para contar vehiculos o peatones en grabaciones de camara fija.
- Investigacion sobre condiciones nocturnas y diurnas: el banner de demo del autor incluye clips de dia y de noche, lo que facilita estudiar la degradacion del detector segun iluminacion.
- Prototipado en CPU: con 1,6 s/imagen en 8 hilos de CPU, es viable montar demos o validaciones sin GPU dedicada, algo relevante para entornos docentes.
- Docencia en vision por computador: el stack fijado (mmdetection 2.28.2) y el entorno reproducible permiten usar el modelo como ejemplo practico de detectores de dos etapas.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuacion de SysCV; metrica no verificada de forma independiente en el model-index):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,0 | 56,3 | 30,9 | 15,1 | 37,1 | 52,1 |
| test | 31,0 | 53,8 | 31,0 | 15,8 | 37,9 | 46,5 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 34,8 |
| rider | 26,8 |
| car | 52,2 |
| truck | 47,0 |
| bus | 48,2 |
| train | 0,0 |
| motorcycle | 24,3 |
| bicycle | 25,6 |
| traffic light | 24,3 |
| traffic sign | 36,9 |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos (MMLU, HumanEval, GSM8K y similares no aplican a un detector).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 41,7 millones de parametros en precision completa el peso ronda los 170 MB, por lo que la inferencia a 1280 x 720 cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU verificada por el autor: RTX 4070 SUPER, con 0,05 s/imagen (20 imagenes por segundo) en el entorno CUDA 11.8 con TF32 desactivado.
- CPU: 1,6 s/imagen con 8 hilos, segun el autor.
- Cabe en GPU de consumo: si, cualquier tarjeta moderna con al menos 4 GB de VRAM; tambien en CPU para uso no interactivo.
- Despliegue: el repo incluye entorno fijado (`env/requirements-cu118.txt` para NVIDIA y `env/requirements-cpu.txt` para CPU) y `infer.py`; el stack es mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: 20 imagenes por segundo en RTX 4070 SUPER; latencia de 1,6 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Libra R-CNN R50-FPN 3x (este) | 41,7 M | 1280 x 720 px | 32,0 | BDD100K (no comercial) | Hugging Face, espejo verificado |
| Faster R-CNN R50-FPN 3x (SysCV) | no disponible en esta ficha | 1280 x 720 px | no disponible | Apache-2.0 (config) | Host de SysCV caido; espejos no confirmados |
| Otros detectores del zoo de SysCV (p. ej. variantes con backbone mayor) | no disponible | 1280 x 720 px | no disponible | Apache-2.0 / BDD100K | Host de SysCV caido |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada; la comparativa cuantitativa con otros detectores queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso limitado a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar `LICENSE.txt` y probablemente negociar con los titulares del dataset.
- La clase train obtiene 0,0 AP en validacion, lo que indica que el modelo no detecta eficazmente esa categoria; no debe usarse para aplicaciones ferroviarias.
- AP bajo en objetos pequenos (15,1 APs en val), relevante para peatones o senales lejanos en imagenes de alta resolucion.
- El modelo es un detector puro: no genera texto, no razona y no admite instrucciones; cualquier caso de uso conversacional o agentico queda fuera de su alcance.
- Riesgo de falsos negativos y positivos en condiciones adversas (noche, lluvia, deslumbramiento); la demo del autor incluye clips nocturnos, pero no se publican metricas desagregadas por condicion.
- Los pesos originales dependian de un host caido; este espejo es funcional pero su mantenimiento futuro no esta garantizado.
- La verificacion se limita a 20 imagenes de validacion y a la coincidencia de MD5; no hay una evaluacion independiente de terceros.
- El stack es antiguo (mmdetection 2.x, torch 2.0.1), lo que puede complicar la integracion con pipelines modernos y requiere Python 3.10.
- No se documentan sesgos demograficos ni geograficos del dataset BDD100K mas alla de lo publicado en el paper original; el modelo hereda los sesgos de sus datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-libra-faster-rcnn-r50-fpn-3x
- Repo de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/libra_faster_rcnn_r50_fpn_3x_det_bdd100k.py
- Paper de Libra R-CNN (CVPR 2019): https://arxiv.org/abs/1904.02701
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-libra-faster-rcnn-r50-fpn-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
