# dronefreak/bdd100k-syscv-atss-r50-fpn-1x

## Resumen

ATSS R50-FPN 1x sobre BDD100K es un detector de objetos de dos etapas basado en el método ATSS (Adaptive Training Sample Selection), publicado en CVPR 2020, con backbone ResNet-50 y cuello FPN. No es un modelo de lenguaje: es un checkpoint de visión por computador entrenado para detectar 10 clases de objetos relevantes en escenas de conducción (peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico). Lo desarrolla originalmente el grupo SysCV de la ETH Zurich como parte de su zoo de modelos para BDD100K, y esta ficha concreta es un espejo publicado por el usuario dronefreak.

La relevancia de este repositorio es fundamentalmente práctica: el host original de SysCV (`dl.cv.ethz.ch`) está fuera de servicio, y este espejo recupera los pesos desde una captura de Wayback Machine del 19 de febrero de 2025, verificando el MD5 contra el fichero original y reproduciendo exactamente las predicciones de validación de SysCV. Se distribuye con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script `infer.py` que acepta imágenes, vídeo o webcam.

El modelo tiene 32.187.087 parámetros, un tamaño de repositorio de 0,9 GB y una licencia BDD100K que restringe el uso a fines educativos, de investigación y sin ánimo de lucro. Es, por tanto, una pieza de referencia para investigación en detección en escenas de conducción, no un componente listo para producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ATSS (anchor-free con asignación adaptativa de muestras), backbone ResNet-50, cuello FPN, cabeza de dos etapas |
| Parametros totales | 32.187.087 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, safetensors) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BDD100K (educational, research and not-for-profit use); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; también `original/` con artefactos de SysCV |
| Clases detectadas | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Resolución de entrada | 1280 x 720 (tamaño nativo de BDD100K, sin redimensionado) |
| Framework | mmdetection 2.28.2 / mmcv-full 1.7.2 / PyTorch 2.0.1 / Python 3.10 |

## Arquitectura y entrenamiento

ATSS es un detector que tiende un puente entre los enfoques anchor-based y anchor-free mediante una selección adaptativa de muestras de entrenamiento: en lugar de fijar umbrales de IoU globales, calcula para cada objeto la media y la desviación típica del IoU de los candidatos y selecciona positivos y negativos de forma dinámica por nivel FPN. El backbone es un ResNet-50 inicializado con pesos ImageNet (`torchvision://resnet50`), seguido de un FPN y una cabeza de detección de dos etapas. La entrada se procesa a 1280 x 720, la resolución nativa de BDD100K, sin redimensionado, con normalización ImageNet (media y desviación típica estándar).

El entrenamiento se realizó sobre el split de entrenamiento de BDD100K (70.000 imágenes) durante 12 épocas (esquema 1x), con SGD de momento, learning rate 0.02, weight decay 0.0001, batch de 32 (8 GPUs x 4) y decaimientos de learning rate en las épocas 8 y 11, siguiendo la configuración del README de SysCV. En inferencia se aplica un umbral de score de 0.05, NMS con IoU 0.6 y un máximo de 100 cajas por imagen. No se reporta uso de RLHF, DPO ni técnicas de alineación, por tratarse de un modelo puramente discriminativo de visión.

## Capacidades

- Detección de objetos en escenas de conducción para 10 clases de BDD100K (peatón, rider, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico).
- Inferencia sobre imágenes individuales, carpetas de imágenes, ficheros de vídeo y webcam mediante `infer.py` (`python infer.py image.jpg`, `drive.mov`, `0 --show`).
- Exportación de detecciones en formato BDD100K JSON mediante `--json out.json`, con umbral de score configurable (`--score-thr`, por defecto 0.3).
- Ejecución en GPU (CUDA 11.8) y en CPU (requirements-cpu), con resultados idénticos verificados en ambos entornos.
- Carga segura de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un detector de objetos puro.

## Casos de uso

- Investigación en detección para conducción autónoma: sirve como línea base reproducible para comparar nuevos detectores sobre BDD100K, ya que reproduce exactamente las predicciones de validación del zoo de SysCV y permite aislar mejoras de arquitectura sin ruido de implementación.
- Reproducción de resultados académicos: el espejo incluye config, predicciones de validación y ficheros de scores originales, lo que permite verificar cifras publicadas (AP 31,5 en val, 29,9 en test) sin depender del host caído de ETH Zurich.
- Análisis de escenas nocturnas y diurnas: el banner de demostración muestra detecciones sobre dos clips de validación, uno de día y otro de noche, útil para estudiar la degradación del detector en condiciones de baja iluminación.
- Etiquetado asistido y pre-anotación: con umbral de score configurable y salida JSON en formato BDD100K, puede generar cajas candidatas para revisión humana en pipelines de anotación de nuevos datasets de tráfico.
- Prototipado de sistemas ADAS en laboratorio: con 0,08 s/imagen en una RTX 4070 SUPER, permite iterar rápidamente sobre vídeo de dashcam para estudiar detección de peatones, vehículos y señalización.
- Docencia y formación: su entorno fijado (Python 3.10, PyTorch 2.0.1, mmdetection 2.28.2) y su script de inferencia simple lo hacen adecuado para prácticas de visión por computador y detección de objetos.
- Análisis de tráfico urbano offline: procesamiento por lotes de grabaciones para cuantificar flujos de vehículos y peatones por clase, aprovechando la salida estructurada JSON.

## Benchmarks y rendimiento

Resultados declarados por SysCV en la model card (Box AP en %, sobre BDD100K):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,5 | 55,7 | 30,1 | 13,7 | 36,6 | 52,9 |
| test | 29,9 | 52,4 | 29,0 | 13,7 | 36,5 | 47,6 |

AP por clase (val, %):

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 33,6 | 22,7 | 51,9 | 46,0 | 47,4 | 0,0 | 22,0 | 24,4 | 26,9 | 39,6 |

Notas de rendimiento: 0,08 s/imagen en una RTX 4070 SUPER (TF32 desactivado) y 1,2 s/imagen en 8 hilos de CPU. La verificación con 20 imágenes aleatorias de validación produjo las mismas 1.999 cajas y scores que las predicciones de SysCV, tanto en GPU como en CPU. El MD5 de los pesos (`c1b49df40f61786c81ff8256f612890d`) coincide con el fichero original de SysCV.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 32,2 M de parámetros y entrada 1280 x 720, el consumo es moderado y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,08 s/imagen); cualquier GPU NVIDIA con CUDA 11.8 y suficiente memoria es válida. No se documentan pruebas en A100 o H100.
- Cabe en GPU de consumo: sí, verificado en RTX 4070 SUPER; el tamaño del repo (0,9 GB) y los 32 M de parámetros lo permiten.
- Opciones de despliegue: entorno fijado con mmdetection 2.28.2, mmcv-full 1.7.2 y PyTorch 2.0.1 (requirements-cu118.txt o requirements-cpu.txt), instalable con `uv`; script `infer.py` para imagen, carpeta, vídeo o webcam. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (aproximadamente 12,5 imágenes/s en ese hardware); 1,2 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ATSS R50-FPN 1x (este) | ATSS, R50 + FPN | 32,2 M | 1280 x 720 | 31,5 | BDD100K (solo investigación) | Espejo en HF; host original caído |
| Otros detectores del zoo SysCV BDD100K | Faster R-CNN, RetinaNet, FCOS, etc. | no disponible | 1280 x 720 | no disponible en esta ficha | BDD100K | Depende del zoo de SysCV |
| Detectores genéricos COCO (p. ej. ATSS R50 en COCO) | ATSS, R50 + FPN | ~32 M | variable | no aplica (otro dataset) | Apache-2.0 / MIT según implementación | Amplia |

No se dispone en la información proporcionada de cifras de benchmarks de los modelos alternativos del zoo de SysCV, por lo que la comparación cuantitativa con ellos queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigación y sin ánimo de lucro. El uso comercial no está permitido sin autorización adicional; la config de SysCV es Apache-2.0, pero los pesos derivan del dataset BDD100K.
- Clase `train` con AP 0,0 en validación: el detector no es fiable para esa categoría, probablemente por escasez de ejemplos.
- Rendimiento bajo en objetos pequeños (APs 13,7) y en clases minoritarias como `motorcycle` (22,0) y `rider` (22,7); no es adecuado para aplicaciones que dependan de detección precisa de estos elementos.
- Sesgos de dominio: entrenado exclusivamente con BDD100K (escenas de conducción, principalmente Estados Unidos); su generalización a otras geografías, condiciones meteorológicas extremas o dominios distintos no está validada.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminación, oclusión o desenfoque de movimiento; el umbral de score por defecto (0,3 en `infer.py`, 0,05 en evaluación) debe calibrarse por caso de uso.
- Modelo puramente de visión: no procesa texto, no tiene capacidades conversacionales ni de razonamiento, y no admite tool calling.
- Dependencia de un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, PyTorch 2.0.1): la integración con versiones modernas de PyTorch o CUDA puede requerir trabajo adicional.
- Procedencia de los pesos: recuperados de Wayback Machine; aunque el MD5 coincide con el original de SysCV, la cadena de custodia depende de esa captura.
- No apto para producción crítica de seguridad (p. ej. frenado autónomo) sin validación exhaustiva y sin una licencia que lo permita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-1x
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-1x/blob/main/LICENSE.txt
- Repositorio de modelos de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/atss_r50_fpn_1x_det_bdd100k.py
- Paper de ATSS (CVPR 2020): https://arxiv.org/abs/1912.02424
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1912.02424 (referencia cruzada en la model card; cita BibTeX incluida en el README)
