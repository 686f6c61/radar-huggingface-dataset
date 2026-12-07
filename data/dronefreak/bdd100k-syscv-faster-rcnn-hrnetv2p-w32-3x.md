# dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-3x` es un detector de objetos para escenas de conduccion autonoma, entrenado sobre el conjunto de datos BDD100K con diez clases de trafico (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). Se trata de un espejo (mirror) del checkpoint publicado originalmente por el grupo SysCV de la ETH Zurich, cuyo host `dl.cv.ethz.ch` esta fuera de servicio; los pesos se recuperaron de la Wayback Machine (captura de 2025-02-20) y se reempaquetaron con un entorno fijado y un script de inferencia propio.

La arquitectura combina Faster R-CNN como detector con un backbone HRNetV2p-W32 y una cabeza FPN de alta resolucion (HRFPN), entrenado durante 36 epocas (esquema 3x) sobre las 70.000 imagenes de entrenamiento de BDD100K. El resultado oficial declarado por SysCV es un Box AP de 33,97 en validacion. El checkpoint contiene 46.978.306 parametros y se distribuye en formato safetensors (ademas del `.pth` original), con un tamano de repositorio de 0,6 GB.

Su relevancia es practica: permite reproducir un baseline de deteccion en escenas de conduccion sin depender de un host caido, con verificacion bit a bit frente a las predicciones originales de SysCV. Es un modelo de vision clasico (no generativo, sin capacidades de lenguaje), pensado para investigacion y prototipado en percepcion para vehiculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone HRNetV2p-W32 y HRFPN (mmdetection) |
| Parametros totales | 46.978.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro; config de SysCV bajo Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original |
| Clases detectadas | 10 (pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign) |
| Resolucion de entrada | 1280 x 720 (tamano nativo BDD100K, sin redimensionado) |
| Framework | mmdetection 2.28.2, mmcv-full 1.7.2, PyTorch 2.0.1, Python 3.10 |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Faster R-CNN de dos etapas: una red troncal HRNetV2p-W32 extrae representaciones de alta resolucion que se mantienen a lo largo de toda la red (en lugar de degradarse progresivamente como en las CNN piramidales clasicas), y una HRFPN fusiona las distintas escalas antes de alimentar la cabeza de propuestas de region (RPN) y la cabeza de clasificacion y regresion de cajas. La entrada se procesa a 1280 x 720 sin redimensionar, con normalizacion media y desviacion estandar de ImageNet.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 36 epocas (esquema 3x), con SGD de tasa de aprendizaje 0,02, weight decay 0,0001, decaimiento de la tasa en las epocas 24 y 33, batch de 32 (8 GPU x 2) y aumento de datos multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializo con pesos de ImageNet (`open-mmlab://msra/hrnetv2_w32`). En test se aplica umbral de puntuacion 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. El mirror verifica que los pesos cargan de forma estricta en la configuracion de SysCV y que el MD5 coincide con el original.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases de trafico.
- Deteccion de peatones y ciclistas, relevante para sistemas de seguridad y frenado de emergencia.
- Deteccion de vehiculos (coche, camion, autobus, motocicleta, tren, bicicleta) con cajas delimitadoras y puntuaciones de confianza.
- Deteccion de elementos de infraestructura viaria: semaforos y senales de trafico.
- Inferencia sobre imagen individual, carpeta de imagenes, video y webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni generacion de texto.

## Casos de uso

- Percepcion en prototipos de conduccion autonoma: el modelo detecta las 10 clases de trafico de BDD100K a resolucion nativa 1280 x 720, lo que permite integrarlo como modulo de deteccion en pipelines de investigacion sobre escenas de conduccion diurna y nocturna.
- Deteccion de peatones y ciclistas para sistemas de seguridad: la clase pedestrian alcanza AP 37,6 y rider 29,0, suficiente para experimentar con alertas de colision y analisis de trayectorias vulnerables.
- Analisis de video de trafico: `infer.py` acepta archivos de video y webcam, de modo que puede usarse para contar vehiculos, medir ocupacion de carriles o generar estadisticas de flujo en grabaciones de camaras de vigilancia viaria.
- Anotacion asistida de datasets: las detecciones en formato BDD100K (`--json`) sirven como preanotaciones para revisar y corregir manualmente, reduciendo el coste de etiquetado en nuevos conjuntos de imagenes de conduccion.
- Reproduccion de baselines academicos: al ser un espejo verificado del checkpoint de SysCV (mismos 645 boxes y puntuaciones en 20 imagenes de validacion), permite reproducir resultados de papers de deteccion en BDD100K sin depender del host original.
- Evaluacion comparativa de detectores: sirve como referencia frente a modelos mas modernos (YOLO, DETR, RT-DETR) en el mismo conjunto y resolucion, con metricas AP, AP50, AP75 y desglose por tamano de objeto.
- Despliegue en entornos con recursos limitados: con 46,9 M de parametros y 0,08 s/imagen en una RTX 4070 SUPER, cabe en GPU de consumo y permite iterar rapidamente en prototipos.

## Benchmarks y rendimiento

Resultados declarados por SysCV (Box AP en BDD100K, archivos de puntuacion del autor original):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,0 | 59,5 | 32,9 | 16,7 | 39,1 | 54,1 |
| test | 33,2 | 56,7 | 33,2 | 17,7 | 39,7 | 49,0 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 37,6 |
| rider | 29,0 |
| car | 53,0 |
| truck | 48,0 |
| bus | 50,0 |
| train | 0,0 |
| motorcycle | 27,8 |
| bicycle | 28,0 |
| traffic light | 25,8 |
| traffic sign | 40,4 |

Rendimiento de inferencia medido por el autor del mirror: 0,08 s/imagen en una RTX 4070 SUPER y 2,0 s/imagen en 8 hilos de CPU. No se han publicado en la informacion disponible resultados comparativos con otros detectores en la misma tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 46,9 M de parametros en fp32 el peso de los pesos ronda los 188 MB, y el consumo total dependera del tamano de lote y de las activaciones a 1280 x 720.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para lotes pequenos; el autor verifico el modelo en una RTX 4070 SUPER (12 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se ajuste el tamano de lote.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno CUDA 11.8 o CPU incluido en `env/`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (aproximadamente 12,5 imagenes por segundo) y 2,0 s/imagen en 8 hilos de CPU.
- Script de inferencia: `infer.py` admite imagen, carpeta, video y webcam, con salida JSON en formato BDD100K y umbral de puntuacion configurable (por defecto 0,3).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faster R-CNN HRNetV2p-W32 3x (este) | 46,9 M | 1280 x 720 | 34,0 | bdd100k (uso no comercial) | Hugging Face (mirror) |
| Faster R-CNN ResNet-50 FPN (mmdetection, baseline BDD100K) | no disponible | no disponible | no disponible | Apache-2.0 (mmdetection) | open-mmlab |
| YOLOv8 / YOLO11 (Ultralytics) | no disponible | variable | no disponible | AGPL-3.0 / comercial | Ultralytics |
| RT-DETR (Peking University / Baidu) | no disponible | variable | no disponible | Apache-2.0 | Hugging Face / GitHub |

No se dispone en la informacion proporcionada de resultados de estos modelos sobre BDD100K que permitan una comparacion numerica directa; las filas se incluyen solo como referencia de categoria y licencia.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial requiere licencia adicional del propietario del dataset. La config de SysCV es Apache-2.0, pero los pesos entrenados sobre BDD100K heredan las restricciones del dataset.
- La clase `train` obtiene AP 0,0 en validacion, lo que indica que el modelo no detecta trenes de forma fiable pese a estar entre las clases entrenadas.
- Rendimiento bajo en objetos pequenos (APs 16,7 en validacion) y moderado en clases como semaforos (25,8) y bicicletas (28,0); no es adecuado para deteccion de objetos muy pequenos o lejanos sin postprocesado adicional.
- El modelo esta entrenado especificamente en escenas de conduccion de BDD100K; su generalizacion a otros dominios (interiores, imagenes aereas, camaras no viales) no esta documentada.
- No procesa lenguaje ni texto: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional o agentico queda fuera de su alcance.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminacion o clima adverso; el autor solo verifica la reproduccion numerica, no una evaluacion exhaustiva por condiciones.
- El checkpoint proviene de la Wayback Machine y no del host original; aunque el MD5 coincide con el archivo de SysCV, conviene validar la integridad en cada descarga.
- Requiere un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, PyTorch 2.0.1, Python 3.10); la compatibilidad con versiones mas recientes de PyTorch o CUDA no esta garantizada.
- El repositorio incluye material de demo (video con detecciones) verificado por el autor para evitar matriculas legibles y rostros identificables, pero no se documenta un analisis de sesgos por genero, edad o etnia en las detecciones de peatones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-3x
- Repositorio SysCV BDD100K models (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_hrnetv2p_w32_3x_det_bdd100k.py
- Paper HRNet (Deep High-Resolution Representation Learning for Visual Recognition): https://arxiv.org/abs/1908.07919
- Paper BDD100K: https://arxiv.org/abs/1805.04687
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-3x/blob/main/LICENSE.txt
