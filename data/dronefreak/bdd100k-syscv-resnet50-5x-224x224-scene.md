# dronefreak/bdd100k-syscv-resnet50-5x-224x224-scene

## Resumen

Este modelo es un clasificador de imágenes ResNet-50 entrenado para la tarea de *scene tagging* (etiquetado de escena) sobre el conjunto de datos BDD100K, un benchmark de conducción autónoma. Asigna a cada imagen una única etiqueta de escena entre siete posibles: túnel, residencial, aparcamiento, indefinida (*undefined*), calle urbana, gasolinera y autopista. Lo desarrolla el grupo SysCV de la ETH Zurich dentro de su *model zoo* de BDD100K, y este repositorio de Hugging Face es un espejo del checkpoint original, ya que el host oficial `dl.cv.ethz.ch` está caído y los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025.

La relevancia del modelo es fundamentalmente práctica: proporciona un clasificador ligero (23,5 millones de parámetros, 0,2 GB de repositorio) que sirve como módulo de preprocesado o etiquetado contextual en pipelines de visión para automoción, robótica y análisis de vídeo de tráfico. No es un modelo generativo ni de lenguaje: es una CNN de clasificación de imágenes con arquitectura ResNet-50 y una cabeza `LinearClsHead`, implementada en la librería MMClassification (mmcls 0.25.0).

El espejo incluye un script `infer.py`, un entorno fijado con versiones concretas de PyTorch, mmcv-full y mmcls, y verificación de que las predicciones coinciden con las del autor original. La licencia del dataset (BDD100K) restringe el uso a fines educativos, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) con cabeza de clasificación lineal (`LinearClsHead`) |
| Parametros totales | 23.575.495 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precisión original) |
| Idiomas soportados | no aplica (modelo de clasificación de imágenes) |
| Licencia | BDD100K (`license: other`, uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original, `config.json` |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 clásica (paper *Deep Residual Learning for Image Recognition*, CVPR 2016) adaptada a clasificación de escenas con una cabeza lineal de 7 clases. La entrada se preprocesa redimensionando el lado corto a 256 píxeles (una imagen de 1280x720 pasa a 455x256) y recortando un centro de 224x224, con normalización RGB según media y desviación estándar de ImageNet.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (esquema "5x"), con SGD (lr 0.1, momentum 0.9, weight decay 0.0001), decaimiento de la tasa de aprendizaje en las épocas 30 y 45, batch de 128 (4 GPUs x 32 imágenes), recortes aleatorios redimensionados a 224x224 y volteos horizontales. El config no fija inicialización del backbone (no se especifica `pretrained`). No se mencionan etapas de RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal, al tratarse de una CNN de clasificación convencional.

## Capacidades

- Clasificación de imágenes en 7 categorías de escena de conducción: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Etiquetado por imagen individual o por fotograma de vídeo (el script `infer.py` acepta imágenes, carpetas, vídeos y webcam).
- Salida de la etiqueta predicha y de todas las puntuaciones por clase (opción `--json`).
- Procesamiento en GPU (0,005 s/imagen en una RTX 4070 SUPER, incluyendo decodificación JPEG) y en CPU (0,03 s/imagen con 8 hilos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por su naturaleza de clasificador visual.
- No dispone de modo *thinking*, visión generativa, audio ni generación de texto.

## Casos de uso

- Etiquetado automático de datasets de conducción: clasificar grandes volúmenes de imágenes o fotogramas de vídeo por tipo de escena para organizar, filtrar o muestrear subconjuntos (por ejemplo, separar clips nocturnos en autopista de clips urbanos) antes de tareas de detección o segmentación.
- Preprocesado en pipelines de percepción para vehículos: usar la etiqueta de escena como contexto para conmutar entre configuraciones de detección, ajustar umbrales o activar módulos específicos (por ejemplo, modo túnel con iluminación artificial).
- Análisis de vídeo de tráfico y movilidad: clasificar secuencias de cámaras urbanas o de autopista para estadísticas de uso de infraestructura, con inferencia rápida (0,005 s/imagen en GPU) que permite procesar vídeo casi en tiempo real.
- Indexación y búsqueda en archivos de vídeo: generar etiquetas por fotograma y construir índices que permitan buscar fragmentos por tipo de escena (gasolinera, aparcamiento, túnel) en archivos de dashcam o flotas.
- Validación y control de calidad de datasets: detectar imágenes mal etiquetadas o fuera de distribución comparando la etiqueta declarada con la predicha por el modelo.
- Módulo de *scene understanding* en sistemas de asistencia a la conducción: aportar una señal contextual ligera y barata computacionalmente que complemente detectores de objetos y segmentadores en un stack de percepción.
- Docencia e investigación en visión por computador: ejemplo reproducible de entrenamiento y evaluación sobre BDD100K con entorno fijado y verificación de pesos, útil para comparativas de baselines.

## Benchmarks y rendimiento

Resultados declarados por el autor (SysCV) en la model card; precisión, recall y F1 son medias macro sobre las 7 clases (incluida `undefined`).

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,66 | 66,50 | 45,86 | 47,67 |
| test | 77,17 | 45,98 | 42,01 | 43,46 |

Verificación del espejo: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) sobre las 10.000 imágenes de validación, la etiqueta coincide con las predicciones de SysCV en todas las imágenes y las puntuaciones por clase difieren en menos de 1e-06; en CPU, sobre 20 imágenes, las puntuaciones difieren en menos de 5e-07. El MD5 de los pesos (`cf75e1f6d54aec1988c4bcd5bad74882`) coincide con el archivo MD5 de SysCV.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 23,5 millones de parámetros en FP32 ocupa aproximadamente 90 MB de pesos, más el *overhead* de activaciones y del runtime (del orden de cientos de MB en total).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verificó con una RTX 4070 SUPER. También funciona en CPU (0,03 s/imagen con 8 hilos).
- Cabe holgadamente en GPU de consumo (RTX 3060, 4060, 4070, 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: el repositorio incluye `infer.py` con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y requisitos separados para CUDA 11.8 y CPU; los pesos se cargan con `torch.load(weights_only=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,03 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos de *scene tagging* sobre BDD100K para una comparación cuantitativa. Como referencia cualitativa de la misma familia:

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-50, 5x, 224x224) | ResNet-50 + LinearClsHead | 23,5 M | imagen 224x224 | BDD100K (solo investigación) | Hugging Face (espejo) |
| Otros clasificadores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) / BDD100K (pesos) | GitHub SysCV |
| ResNet-50 estándar (ImageNet) | ResNet-50 | ~25,6 M | imagen 224x224 | variable según checkpoint | Amplia |

## Limitaciones y advertencias

- Licencia BDD100K: uso permitido únicamente educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del dataset y no está cubierto por esta licencia.
- Modelo de clasificación de escena única: no detecta objetos, no segmenta y no genera descripciones; su salida es una etiqueta entre 7 clases.
- Métricas de precisión, recall y F1 macro bajas (45,86 de recall en validación, 45,98 de precisión en test), lo que indica un desequilibrio notable entre clases y un rendimiento desigual; la clase `undefined` y las minoritarias pueden concentrar errores.
- El modelo se entrenó exclusivamente con imágenes de BDD100K (conducción en entornos principalmente estadounidenses); puede generalizar mal a otras geografías, condiciones de iluminación extremas o dominios visuales distintos.
- Riesgo de alucinación en sentido figurado: asignará una de las 7 etiquetas incluso a imágenes que no correspondan a ninguna escena de conducción, sin mecanismo de rechazo.
- El host original de los pesos (`dl.cv.ethz.ch`) está caído; la reproducibilidad depende del espejo y de la captura de Wayback Machine, aunque el espejo verifica MD5 y coincidencia de predicciones.
- No se documentan sesgos demográficos o geográficos específicos más allá de la composición del dataset BDD100K.
- El config no fija inicialización preentrenada del backbone, lo que puede afectar a la comparabilidad con otros baselines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-5x-224x224-scene
- Repositorio SysCV BDD100K models (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet50_5x_224x224_scene_tag_bdd100k.py
- Paper ResNet (CVPR 2016): https://arxiv.org/abs/1512.03385
- Paper BDD100K (CVPR 2020): incluido en la model card (referencia BibTeX)
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-5x-224x224-scene/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
