# dronefreak/bdd100k-syscv-resnet101-5x-224x224-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet101-5x-224x224-weather` es un clasificador de imágenes basado en ResNet-101 que asigna a cada fotograma de escena de conducción una etiqueta meteorológica entre siete clases: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. Lo publica el usuario dronefreak como espejo (mirror) del modelo original del zoo de modelos BDD100K de SysCV (ETH Zurich), cuyo servidor `dl.cv.ethz.ch` está fuera de servicio; los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025 y se verificaron contra el MD5 publicado por SysCV.

El modelo resuelve una tarea auxiliar dentro del pipeline de percepción para conducción autónoma: el etiquetado automático de condiciones meteorológicas, que condiciona el comportamiento de otros módulos (detección, segmentación o planificación) según si llueve, nieva o hay niebla. Se trata de un modelo pequeño (42,6 millones de parámetros) y puramente de visión, no un modelo de lenguaje: no genera texto ni razona, solo produce una etiqueta y las puntuaciones por clase.

Su relevancia actual es fundamentalmente de reproducibilidad: al estar el host original caído, este espejo con entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y script `infer.py` permite volver a ejecutar el modelo y validar resultados (81,59 % de top-1 en validación) sin depender de infraestructura desaparecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (CNN residual, CVPR 2016) con LinearClsHead |
| Parametros totales | 42.619.847 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | bdd100k (uso educativo, de investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional ResNet-101 estándar (bloques residuales con conexiones de identidad, 101 capas) rematada por una cabeza de clasificación lineal (`LinearClsHead`) de 7 salidas, una por clase meteorológica. La implementación corresponde a MMClassification (mmcls) y el backbone no tiene inicialización preentrenada declarada en la configuración, por lo que se entrena desde cero sobre el conjunto de datos.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (régimen "5x"), con SGD (lr 0,1, momentum 0,9, weight decay 0,0001), decaimiento de la tasa de aprendizaje en las épocas 30 y 45, batch de 128 (4 GPUs x 32 imágenes), recortes aleatorios redimensionados de 224x224 y volteos horizontales. En inferencia, el lado corto se lleva a 256 (1280x720 pasa a 455x256) y se aplica un recorte central de 224x224 con normalización media y desviación estándar de ImageNet. No se documenta RLHF, DPO ni técnicas de decodificación especulativa, al no ser un modelo generativo.

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.
- Procesamiento de imágenes sueltas, carpetas de imágenes, archivos de vídeo y webcam mediante `infer.py`.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases por imagen o fotograma (opción `--json`).
- Funciona tanto en GPU (CUDA 11.8) como en CPU (entorno `requirements-cpu.txt`).
- Verificación de equivalencia numérica con las predicciones originales de SysCV (misma etiqueta para las 10.000 imágenes de validación, puntuaciones dentro de 8e-07).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión de una sola etiqueta.
- No dispone de modo "thinking", visión generativa, audio ni generación de texto.

## Casos de uso

- Etiquetado automático de datasets de conducción: dado un conjunto de fotogramas de cámara frontal, el modelo asigna la condición meteorológica de cada uno, lo que permite filtrar o estratificar datos por clima antes de entrenar detectores o segmentadores. Es adecuado por su velocidad (0,007 s/imagen en RTX 4070 SUPER) y su coste computacional bajo.
- Enrutado condicional en pipelines de percepción: la etiqueta de clima puede seleccionar el modelo o los umbrales adecuados (por ejemplo, un detector ajustado para lluvia o nieve frente al modelo estándar), ya que el modelo ofrece puntuaciones por clase que permiten umbrales de confianza.
- Preprocesado de vídeo para anotación: procesando archivos de vídeo completos con `infer.py`, se obtiene una etiqueta por fotograma que ayuda a los equipos de anotación a localizar segmentos con condiciones adversas dentro de clips largos.
- Monitorización de flotas o vehículos conectados: clasificación en tiempo casi real de las condiciones de la carretera a partir de la cámara del vehículo, con 0,05 s/imagen en 8 hilos de CPU, suficiente para aplicaciones de telemetría no crítica.
- Validación de modelos de percepción: al ser un espejo verificado de un modelo de referencia de SysCV, sirve como baseline reproducible para comparar nuevas implementaciones de etiquetado meteorológico sobre BDD100K.
- Investigación académica en multitarea: BDD100K está diseñado para aprendizaje multitarea heterogéneo (detección, segmentación, etiquetado); este modelo cubre la rama de etiquetado meteorológico y puede integrarse en experimentos que combinen varias tareas.
- Demostración educativa de despliegue con mmcls: el repositorio incluye entorno fijado y `infer.py`, lo que lo hace útil para enseñar el ciclo completo de carga de pesos, inferencia y verificación numérica.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuaciones de SysCV; precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 81,59 | 70,34 | 62,79 | 65,12 |
| test | 81,12 | 73,63 | 62,80 | 65,65 |

Rendimiento medido por el autor: 0,007 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,05 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 42,6 millones de parámetros en precisión completa, los pesos ocupan aproximadamente 170 MB, por lo que cualquier GPU con 1-2 GB libres es suficiente.
- GPU recomendadas: no se requieren GPU de datacenter; el autor valida en una RTX 4070 SUPER. Cualquier GPU NVIDIA compatible con CUDA 11.8 (GTX 10xx en adelante, RTX 20xx/30xx/40xx, A100, H100) puede ejecutarlo.
- Cabe holgadamente en GPU de consumo, incluidas tarjetas de gama baja y con poca VRAM.
- Opciones de despliegue: el repositorio proporciona `infer.py` con mmcls 0.25.0, mmcv-full 1.7.2 y torch 2.0.1 (entornos CUDA 11.8 o CPU). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión de este tipo; para servir en producción habría que envolver el modelo en un servicio propio (por ejemplo, FastAPI) o exportarlo a otro runtime.
- Latencia y throughput: 0,007 s/imagen en RTX 4070 SUPER y 0,05 s/imagen en 8 hilos de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Tarea | Top-1 (BDD100K val) | Licencia |
|---|---|---|---|---|---|
| Este modelo (SysCV ResNet-101 5x 224) | ResNet-101 | 42,6 M | Etiquetado meteorológico (7 clases) | 81,59 | bdd100k (uso educativo/investigación) |
| Otras variantes del zoo SysCV BDD100K | no disponible en la información proporcionada | no disponible | Etiquetado meteorológico y otras tareas | no disponible | Apache-2.0 (config) / bdd100k (datos) |
| Otros clasificadores ResNet sobre BDD100K | no disponible en la información proporcionada | no disponible | Clasificación de escenas | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de modelos alternativos comparables sobre la misma tarea y split, por lo que la comparación cuantitativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos y probablemente obtener permiso adicional.
- Modelo de una sola etiqueta: asigna una única condición meteorológica por imagen, sin detección de condiciones mixtas o transitorias.
- Rendimiento moderado en clases minoritarias: la media macro de recall (62,79 en val) y F1 (65,12) es notablemente inferior a la accuracy top-1, lo que indica dificultades con clases poco representadas como `undefined` o `foggy`.
- Dependencia del dominio: entrenado exclusivamente con BDD100K (escenas de conducción), por lo que su generalización a otros dominios visuales no está validada.
- Riesgo de error en condiciones ambiguas: la clase `undefined` y las fronteras entre `overcast`, `partly cloudy` y `clear` pueden producir confusiones; conviene usar las puntuaciones por clase con umbrales.
- Entorno antiguo y frágil: requiere versiones fijadas (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10); actualizar el stack puede romper la compatibilidad.
- Procedencia de los pesos: al recuperarse de Wayback Machine, la trazabilidad depende de la verificación MD5 documentada; para uso en producción conviene reproducir esa verificación.
- Sin datos de sesgo demográfico o geográfico más allá del propio BDD100K; no se documentan evaluaciones de robustez frente a cámaras, resoluciones o iluminaciones distintas de las del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-224x224-weather
- Repositorio SysCV BDD100K models (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet101_5x_224x224_weather_tag_bdd100k.py
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-224x224-weather/blob/main/LICENSE.txt
- Paper del backbone (ResNet, CVPR 2016): https://arxiv.org/abs/1512.03385
- Paper de BDD100K (CVPR 2020): no se proporciona enlace directo en la información disponible; la referencia BibTeX aparece en la model card
