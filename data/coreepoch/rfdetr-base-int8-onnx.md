# CoreEpoch/rfdetr-base-int8-onnx

## Resumen

RF-DETR Base Kenosis es una versión cuantizada a INT8 del detector de objetos RF-DETR Base de Roboflow, publicada por CoreEpoch bajo el nombre `rfdetr-base-int8-onnx`. Se distribuye como un único fichero ONNX estándar de 36,3 MB que mantiene 53,1 AP en COCO val2017, frente a los 53,32 AP del modelo original en FP32 (115,1 MB). El objetivo es claro: reducir el peso y la latencia en CPU sin reentrenar, de modo que el detector sea desplegable en entornos de borde y servidores sin GPU.

La relevancia actual del modelo está en su formato: al ser un `.onnx` estándar de opset 17, funciona tanto en ONNX Runtime como en OpenVINO sin conversiones adicionales, lo que simplifica el despliegue en infraestructura heterogénea. La cuantización se calibró con 128 imágenes de COCO y no requirió ajuste fino, lo que abarata enormemente el proceso de compresión.

Conviene subrayar que la licencia Apache-2.0 cubre exclusivamente los ficheros del modelo; el cuantizador Kenosis de Core Epoch, utilizado para generar los pesos INT8, es propietario y no se incluye. El modelo base es RF-DETR, un transformer de detección con búsqueda de arquitectura neuronal (NAS) orientado a tiempo real, presentado en ICLR 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección (RF-DETR, DETR con NAS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 1x3x560x560) |
| Tipos de cuantizacion | INT8 (calibración post-entrenamiento, 128 imágenes COCO) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (solo ficheros del modelo; cuantizador Kenosis propietario) |
| Formato de pesos | ONNX (opset 17), fichero único de 36.320.485 bytes |
| Resolucion de entrada | 560x560, RGB, normalización ImageNet |
| Salidas | `dets [1,300,4]` (cxcywh normalizado), `labels [1,300,91]` (logits por categoría COCO) |
| Dataset de evaluación | COCO val2017 (4.800 imágenes) |
| Modelo base | Roboflow/rf-detr-base |
| Version de exportacion | rfdetr 1.8.3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR Base de Roboflow, un detector basado en transformer (familia DETR) cuya configuración se obtuvo mediante búsqueda de arquitectura neuronal orientada a detección en tiempo real, según el artículo "RF-DETR: Neural Architecture Search for Real-Time Detection Transformers" (ICLR 2026, arXiv:2511.09554). El modelo original se exportó en FP32 a 560x560 con la librería `rfdetr` 1.8.3 y se convirtió a ONNX opset 17.

La innovación de esta ficha no está en el entrenamiento, sino en la compresión: CoreEpoch aplicó cuantización INT8 post-entrenamiento con calibración sobre 128 imágenes de COCO, sin reentrenamiento ni ajuste fino. El resultado es un fichero de 36,3 MB que conserva prácticamente la precisión del original (53,12 AP frente a 53,32 AP en ONNX Runtime). No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento original ni sobre el uso de RLHF o DPO, ya que se trata de un modelo de visión y esos datos no aparecen en la información proporcionada.

## Capacidades

- Detección de objetos en imágenes RGB con 91 categorías COCO y hasta 300 detecciones por imagen.
- Salida de cajas en formato cxcywh normalizado y logits por categoría, con puntuaciones obtenidas mediante sigmoide.
- Inferencia en CPU con ONNX Runtime y OpenVINO, sin necesidad de GPU.
- Ejecución en entornos de borde gracias al tamaño reducido del fichero (36,3 MB).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No dispone de capacidades multilingües, de generación de texto, de código ni de matemáticas.
- No incluye modo de razonamiento (thinking) ni procesamiento de audio o vídeo de forma nativa.

## Casos de uso

- Vigilancia en dispositivos de borde: el fichero de 36,3 MB y la inferencia en CPU permiten desplegar detección de objetos en cámaras IP o gateways sin GPU, con latencias de 112 ms por imagen en OpenVINO con 4 hilos.
- Análisis de imágenes en servidores sin acelerador: con 210 ms por imagen en ONNX Runtime a 4 hilos, es viable procesar lotes moderados en infraestructura CPU convencional.
- Preprocesado en pipelines de visión: el modelo puede actuar como etapa de detección previa a clasificación o segmentación, filtrando regiones de interés antes de modelos más costosos.
- Aplicaciones de conteo y seguimiento: al devolver hasta 300 detecciones con categoría y caja, sirve para contar personas, vehículos o animales en secuencias de imágenes.
- Prototipado rápido con ONNX Runtime: la API de inferencia es un único `InferenceSession`, lo que facilita integrar el detector en scripts de Python y cuadernos de experimentación.
- Despliegue en OpenVINO sobre hardware Intel: la compatibilidad nativa con OpenVINO permite aprovechar aceleraciones de CPU Intel y obtener la latencia más baja de la tabla (112 ms con 4 hilos).
- Moderación de contenido visual: la detección de categorías COCO permite filtrar imágenes con determinados objetos antes de su publicación o almacenamiento.

## Benchmarks y rendimiento

Precisión en COCO val2017 (4.800 imágenes, AP50:95 con pycocotools):

| Modelo | ONNX Runtime | OpenVINO | Tamano |
|---|---|---|---|
| Original (FP32) | 53,32 | 53,32 | 115,1 MB |
| Kenosis (INT8) | 53,12 | 53,05 | 36,3 MB |

Latencia media por imagen (mediana de 60 ejecuciones, CPU con AVX-VNNI):

| Runtime | Hilos | Original | Kenosis |
|---|---|---|---|
| ONNX Runtime | 1 | 877 ms | 520 ms |
| ONNX Runtime | 4 | 304 ms | 210 ms |
| OpenVINO | 1 | 746 ms | 386 ms |
| OpenVINO | 4 | 215 ms | 112 ms |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU y no requiere GPU.
- GPU recomendadas: no disponibles; el modelo no está optimizado para GPU en esta ficha, aunque un `.onnx` puede ejecutarse en GPU con los proveedores correspondientes de ONNX Runtime.
- Cabe en cualquier CPU consumer moderna; el requisito relevante es el soporte de AVX-VNNI para obtener las latencias de la tabla.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider) y OpenVINO.
- Latencia estimada: 112 ms por imagen con OpenVINO y 4 hilos; 520 ms con ONNX Runtime y 1 hilo.
- Memoria en disco: 36,3 MB para el fichero ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision COCO | Licencia | Formato |
|---|---|---|---|---|---|
| RF-DETR Base Kenosis (INT8) | no disponible | no aplica | 53,12 AP | Apache-2.0 (modelo) | ONNX |
| RF-DETR Base original (FP32) | no disponible | no aplica | 53,32 AP | Apache-2.0 | ONNX / PyTorch |
| Otros detectores DETR cuantizados | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros detectores comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La licencia Apache-2.0 cubre únicamente los ficheros del modelo; no otorga derechos sobre el cuantizador Kenosis de Core Epoch, que es propietario.
- El modelo está limitado a las 91 categorías de COCO; no detecta clases fuera de ese conjunto sin reentrenamiento.
- La cuantización INT8 introduce una pérdida mínima de precisión (0,2 AP en ONNX Runtime, 0,27 AP en OpenVINO), aceptable en la mayoría de casos pero relevante en aplicaciones de alta exigencia.
- Las latencias publicadas se midieron en una CPU con AVX-VNNI; en hardware sin esa extensión los tiempos pueden ser notablemente superiores.
- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en dominios distintos de COCO.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- La evaluación se realizó sobre 4.800 imágenes de COCO val2017, excluyendo las 200 imágenes usadas para calibración; los resultados pueden no extrapolarse a otros dominios visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/rfdetr-base-int8-onnx
- Página de Kenosis (Core Epoch): https://coreepoch.dev/kenosis/
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Artículo RF-DETR (arXiv): https://arxiv.org/abs/2511.09554
- Modelo base en Hugging Face: https://huggingface.co/Roboflow/rf-detr-base
- Contacto: contact@coreepoch.dev
