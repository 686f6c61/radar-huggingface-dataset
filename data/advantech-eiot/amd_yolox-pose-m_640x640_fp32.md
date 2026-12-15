# Advantech-EIOT/AMD_yolox-pose-m_640x640_FP32

## Resumen

YOLOX-Pose-m es un modelo de estimación de pose humana multi-persona en una sola etapa, desarrollado originalmente por OpenMMLab dentro del ecosistema MMPose y entrenado sobre el conjunto de datos COCO keypoints. Detecta la caja delimitadora de cada persona y 17 puntos clave (keypoints) en formato COCO en una única pasada de red, combinando la cabeza de detección de YOLOX con una cabeza de regresión de keypoints.

Este repositorio concreto, publicado por Advantech-EIOT, no contiene un modelo nuevo: distribuye el checkpoint oficial de MMPose convertido a ONNX en precisión FP32 con entrada fija de 640x640, pensado para su uso en la plataforma AMD VisionAI (CPU e iGPU de procesadores Ryzen AI). La conversión mantiene los pesos sin cambios y conserva dentro del grafo la decodificación de priors, strides y sigmoides, pero excluye el filtrado por score y la supresión de no máximos (NMS).

Su relevancia radica en que ofrece un artefacto ONNX autocontenido, con interfaz de tensores documentada y verificado frente a la decodificación de referencia de MMPose, lo que simplifica el despliegue en pipelines de visión por computador sobre hardware AMD sin necesidad de dependencias de PyTorch en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-Pose (detector de una etapa con cabeza de keypoints), exportado a ONNX opset 17 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP32 (unica version distribuida en este repositorio) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`yolox-pose-m_640x640_fp32.onnx`), batch 1, entrada 640x640, sin NMS |

Interfaz de tensores:

| Tensor | Tipo | Forma | Descripcion |
|---|---|---|---|
| Entrada `images` | F32 | `[1, 3, 640, 640]` | NCHW, BGR, rango 0-255, sin normalizar, letterbox con relleno 114 |
| Salida `output0` | F32 | `[1, 56, 8400]` | `cx, cy, w, h` en píxeles de entrada, score de persona y 17 x (`x, y, visibility`) |

El score de persona es sigmoid(clase) x sigmoid(objectness) y la visibilidad de cada keypoint es una sigmoide. Las coordenadas están en píxeles de la entrada y siguen el orden de keypoints de COCO. Los metadatos del modelo (`names`, `kpt_shape`) almacenan el nombre de clase y la forma de los keypoints.

## Arquitectura y entrenamiento

YOLOX-Pose es un modelo de estimación de pose de una sola etapa basado en la familia YOLOX. En lugar de un pipeline de dos etapas (detector de personas seguido de un estimador de pose por recorte), predice simultáneamente las cajas de persona y los 17 keypoints directamente sobre el mapa de características, con decodificación basada en priors y strides 8/16/32. La variante "m" corresponde al tamaño medio de la familia YOLOX-Pose.

Los pesos proceden del checkpoint oficial `yoloxpose_m_8xb32-300e_coco-640-84e9a538_20230829.pth` de MMPose 1.3.2, entrenado durante 300 épocas sobre COCO keypoints con configuración 8xb32 y resolución 640. Advantech no ha reentrenado el modelo ni aplicado cuantización: la conversión a ONNX mantiene los pesos originales y embebe en el grafo la lógica de decodificación de `YOLOXPoseHead.predict` (priors, strides y sigmoides), omitiendo el filtro por score y el NMS. La salida se validó contra la decodificación propia de MMPose con una diferencia máxima de 0,009 px en cajas y 0,005 px en keypoints. No se declara una reevaluación de precisión para esta conversión.

## Capacidades

- Detección de personas y estimación de pose 2D multi-persona en una sola pasada.
- Predicción de 17 keypoints por persona en el orden estándar de COCO (nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos).
- Salida con cajas delimitadoras (`cx, cy, w, h`), score de persona y visibilidad por keypoint.
- Decodificación integrada en el grafo ONNX (priors, strides 8/16/32 y sigmoides), lo que reduce el preprocesado posterior.
- Entrada de tamaño fijo 640x640 con letterbox, pensada para despliegue determinista en CPU e iGPU.
- No incluye NMS ni filtrado por score: el consumidor debe aplicar ambos pasos.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen.

## Casos de uso

- Análisis de aforo y ocupación en espacios comerciales: el modelo detecta personas y sus keypoints en una sola pasada a 640x640, lo que permite contar individuos y filtrar detecciones con NMS en el lado del cliente sobre CPU o iGPU AMD.
- Monitorización ergonómica en puestos de trabajo: los 17 keypoints con visibilidad permiten estimar ángulos de hombros, codos y cadera para alertar de posturas mantenidas, usando la salida `output0` directamente en píxeles de entrada.
- Seguridad industrial y detección de caídas: la combinación de caja de persona y keypoints facilita reglas geométricas (por ejemplo, altura de la cadera respecto a los tobillos) sin necesidad de un segundo modelo.
- Aplicaciones de fitness y rehabilitación: el seguimiento de keypoints por fotograma permite contar repeticiones y corregir la ejecución de ejercicios en aplicaciones de escritorio o embebidas sobre Ryzen AI.
- Control de calidad en líneas de montaje: la detección de pose del operario puede usarse para verificar gestos o posiciones de trabajo en cámaras fijas, con inferencia ONNX local sin dependencias de PyTorch.
- Investigación en visión por computador: el artefacto ONNX sirve como referencia reproducible para comparar decodificaciones propias frente a MMPose, dado que la conversión está validada con diferencias subpíxel documentadas.
- Integración en pipelines de videovigilancia edge: al ser un único fichero ONNX de unos 0,1 GB con entrada fija, encaja en dispositivos con recursos limitados y despliegue mediante runtime ONNX Runtime o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se declara una reevaluación de precisión para la conversión ONNX; únicamente se documenta la verificación numérica frente a la decodificación de MMPose (diferencia máxima de 0,009 px en cajas y 0,005 px en keypoints).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo es FP32 con entrada fija `[1, 3, 640, 640]`, por lo que el peso en memoria es del orden de decenas o pocos cientos de MB.
- GPU recomendadas: no disponibles en la documentación; el autor orienta el artefacto a CPU e iGPU de la plataforma AMD VisionAI (etiqueta `ryzen-ai`, nota "AMD P100 : CPU / iGPU").
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; al ser ONNX estándar (opset 17) es ejecutable en cualquier runtime compatible con ONNX, incluido ONNX Runtime con proveedores CUDA, DirectML o ROCm, aunque no se documentan rendimientos.
- Opciones de despliegue: ONNX Runtime (CPU, iGPU o GPU según proveedor de ejecución); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Keypoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-Pose-m (este repositorio) | Una etapa, ONNX FP32 | 640x640 fija | 17 COCO | Apache-2.0 | Hugging Face (Advantech-EIOT) |
| MMPose YOLOX-Pose-m original | Una etapa, PyTorch | Configurable (640 en entrenamiento) | 17 COCO | Apache-2.0 | OpenMMLab / MMPose |
| Otros estimadores de pose de una etapa (p. ej. variantes YOLO-Pose) | Una etapa | Configurable | 17 COCO | Variable según implementación | Repositorios de terceros |

No se dispone de datos comparativos de precisión (AP) ni de latencia en la información proporcionada, por lo que la comparativa se limita a formato, licencia y origen de los pesos.

## Limitaciones y advertencias

- El modelo no incluye NMS ni filtrado por score; el consumidor debe implementar ambos pasos o obtendrá múltiples detecciones solapadas por persona.
- La entrada es fija a 640x640 con letterbox de relleno 114 y formato BGR sin normalizar; cualquier desviación en el preprocesado degrada las predicciones.
- La salida está en píxeles de la entrada (640x640), por lo que es necesario reescalar a las coordenadas de la imagen original.
- No se declara reevaluación de precisión tras la conversión ONNX; la única garantía es la equivalencia numérica con la decodificación de MMPose.
- Los pesos se entrenaron sobre COCO keypoints, cuyas imágenes provienen de Flickr con licencias diversas; el uso comercial debe evaluar posibles restricciones sobre las imágenes de entrenamiento, aunque el código y los pesos se distribuyen bajo Apache-2.0.
- No hay información sobre sesgos del modelo (por ejemplo, diferencias de precisión por oclusión, escala o condiciones de iluminación) en la documentación proporcionada.
- El modelo está orientado a pose humana de 17 keypoints; no cubre pose de manos, rostro detallado ni keypoints de animales.
- No se documentan requisitos mínimos de hardware ni rendimientos medidos en Ryzen AI; las etiquetas indican compatibilidad con CPU e iGPU, pero sin cifras de latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Advantech-EIOT/AMD_yolox-pose-m_640x640_FP32
- Página del modelo YOLOX-Pose en MMPose: https://github.com/open-mmlab/mmpose/blob/main/configs/body_2d_keypoint/yoloxpose/coco/yoloxpose_coco.md
- Paper YOLO-Pose: https://arxiv.org/abs/2204.06806
- Checkpoint original: https://download.openmmlab.com/mmpose/v1/body_2d_keypoint/yolox_pose/yoloxpose_m_8xb32-300e_coco-640-84e9a538_20230829.pth
- Licencia de MMPose: https://github.com/open-mmlab/mmpose/blob/main/LICENSE
