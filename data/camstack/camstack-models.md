# camstack/camstack-models

## Resumen

`camstack/camstack-models` no es un modelo de lenguaje, sino un espejo de modelos de visión por computador de terceros que la empresa Dominevo redistribuye ya convertidos a los formatos que consumen sus motores de inferencia: ONNX, OpenVINO IR y CoreML. El repositorio, de 8,0 GB, agrupa detectores de objetos (YOLO26, YOLOv9, RF-DETR), modelos de segmentación, clasificación de imágenes, reconocimiento de matrículas, detección de caras y clasificación de audio, entre otros. Cada carpeta conserva la licencia del modelo original y el repositorio global no tiene una licencia única.

La relevancia práctica del repositorio es de despliegue: evita al integrador tener que exportar y cuantizar cada modelo por su cuenta, ya que ofrece variantes FP16 e INT8 (cuantización NNCF de OpenVINO), reexportaciones a resoluciones reducidas (320×320, 256×256) para hardware limitado y versiones compiladas para EdgeTPU. No obstante, la mezcla de licencias (AGPL-3.0 de Ultralytics, GPL-3.0 del linaje YOLOv9, Apache-2.0 de RF-DETR y otras, además de un modelo no comercial) obliga a revisar carpeta por carpeta antes de usarlo en producción.

El repositorio no contiene pesos de modelos de lenguaje ni parámetros en el sentido habitual de un transformer generativo: sus "modelos" son redes convolucionales y detectores especializados. Por ello, la mayoría de las métricas de esta ficha (contexto, tokens, cuantizaciones de LLM) no aplican y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: YOLO26, YOLOv9, RF-DETR, YOLOX, U²-Net, YAMNet, EfficientNet-Lite0, AuraFace v1, YuNet, entre otras |
| Parámetros totales | No disponible (varía por modelo; el repositorio agrupa decenas de variantes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión y audio) |
| Tipos de cuantización | FP32, FP16 (OpenVINO), INT8 (NNCF post-training), exportaciones a CoreML y TFLite/EdgeTPU |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Mixta: AGPL-3.0 (Ultralytics YOLO26, YOLOv9), GPL-3.0 (linaje YOLOv9), Apache-2.0 (RF-DETR, AuraFace, U²-Net, YAMNet, EfficientNet-Lite0 vía timm, open-lpr), MIT (fast-plate-ocr), CC BY-NC 4.0 (vehicle-type-v1, no comercial) |
| Formato de pesos | ONNX, OpenVINO IR, CoreML, TFLite/EdgeTPU, checkpoints .pth en algunos casos |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: es un espejo de pesos de terceros convertidos por Dominevo. Las arquitecturas incluidas cubren detectores de objetos de una etapa (YOLO26 de Ultralytics, YOLOv9 de Chien-Yao Wang et al., YOLOX de Megvii), un detector basado en transformer (RF-DETR de Roboflow, variante M ajustada a 2 clases a resolución 576), modelos de segmentación (yolo26-seg), clasificación de imágenes (EfficientNet-Lite0 vía timm, clasificador de animales entrenado con Open Images V7, clasificador de vehículos), extracción de características, detección de caras (YuNet de OpenCV Zoo, AuraFace v1 de fal.ai), reconocimiento de matrículas (open-lpr con linaje YOLOX y fast-plate-ocr) y clasificación de audio (YAMNet con etiquetas AudioSet).

Las modificaciones declaradas por el autor son de conversión y optimización, no de reentrenamiento salvo excepciones explícitas: exportación a ONNX, OpenVINO IR y CoreML; reexportación a resoluciones reducidas (320×320 y 256×256) para YOLO26 y YOLOv9; cuantización INT8 mediante NNCF de OpenVINO; exportación FP16 en OpenVINO; y compilación a EdgeTPU para `yolov9s-320-edgetpu` y `yolov9s-512-edgetpu`. El único ajuste fino declarado es el de RF-DETR-M a 2 clases. Los pesos de YOLOv9 publicados por Dan Brown se incluyen sin modificar (byte-idénticos) en las variantes EdgeTPU.

## Capacidades

- Detección de objetos en imagen con YOLO26 (n, s, m, l, x) y YOLOv9 (t, s, m, c), con variantes a 256, 320 y 640 píxeles.
- Segmentación de instancias con yolo26-seg (n, s, m).
- Detección de matrículas y reconocimiento óptico de caracteres sobre matrícula con open-lpr y fast-plate-ocr.
- Detección de caras con YuNet y AuraFace v1, y extracción de embeddings faciales.
- Clasificación de imágenes genérica con EfficientNet-Lite0 y clasificación de animales y de tipos de vehículo con modelos especializados.
- Extracción de características visuales (pipeline declarado en Hugging Face: feature-extraction).
- Clasificación de audio con YAMNet sobre las 521 clases de AudioSet.
- Detección de paquetes con RF-DETR afinado a 2 clases.
- Ejecución en CPU, GPU y aceleradores: OpenVINO para Intel, CoreML para Apple, TFLite/EdgeTPU para Coral.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Vigilancia y analítica de vídeo en tiempo real: YOLO26 en variantes n o s, exportadas a OpenVINO IR o CoreML, permiten detección de objetos por fotograma en CPU de portátil o en NPU Intel sin GPU dedicada.
- Control de accesos y conteo de personas en dispositivos de borde: las variantes `yolov9s-320-edgetpu` y `yolov9t-320-int8` están pensadas para Coral EdgeTPU y ofrecen latencia baja con consumo mínimo.
- Aparcamiento y gestión de flotas: el detector de matrículas (open-lpr) junto con fast-plate-ocr permite leer matrículas en accesos, y el clasificador `vehicle-type-v1` distingue tipos de vehículo (con la salvedad de que este último no es comercial).
- Inspección industrial y logística: `rfdetr-package` detecta paquetes en cintas transportadoras y se puede desplegar en ONNX Runtime o CoreML dentro de una línea de producción.
- Moderación y búsqueda de contenido visual: EfficientNet-Lite0 como extractor de características y clasificador permite indexar imágenes o filtrar categorías en un backend, con la ventaja de que el modelo es pequeño y corre en CPU.
- Aplicaciones móviles de fotografía y edición: los pesos CoreML y TFLite permiten segmentación (yolo26-seg) y detección de caras (YuNet) directamente en el dispositivo, sin enviar imágenes a un servidor.
- Análisis de audio ambiental: YAMNet clasifica eventos sonoros (cristales, alarmas, voces) en aplicaciones de domótica o monitorización, con etiquetas AudioSet ya mapeadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de mAP, latencia ni precisión para las variantes exportadas; solo describe las conversiones y cuantizaciones realizadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del modelo. Las variantes YOLO26n/s y YOLOv9t/s en INT8 caben en menos de 1 GB de memoria y funcionan en CPU.
- GPU recomendadas: no especificadas por el autor. Por el tipo de modelos, son adecuadas GPUs de consumo (RTX 3060 en adelante) para las variantes m/l, y hardware Intel con iGPU o NPU para las versiones OpenVINO.
- Cabe en GPU de consumo: sí, las variantes n y s de YOLO26 y YOLOv9, así como EfficientNet-Lite0 y YuNet, se ejecutan en GPUs integradas o incluso en CPU.
- Opciones de despliegue: ONNX Runtime, OpenVINO Runtime (CPU, iGPU, NPU), CoreML en macOS/iOS, TFLite y EdgeTPU para Coral. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a estos modelos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formatos | Contexto / resolución | Disponibilidad |
|---|---|---|---|---|---|
| camstack/camstack-models (este repo) | Espejo multi-modelo de visión y audio | Mixta (AGPL-3.0, GPL-3.0, Apache-2.0, MIT, CC BY-NC 4.0) | ONNX, OpenVINO IR, CoreML, TFLite/EdgeTPU | Resoluciones 256, 320, 576, 640 según modelo | Hugging Face, 838 descargas |
| Ultralytics YOLO26 (upstream) | Detección y segmentación | AGPL-3.0 | PyTorch, ONNX, OpenVINO, CoreML | 640 por defecto | GitHub y Hugging Face de Ultralytics |
| YOLOv9 (upstream) | Detección | GPL-3.0 | PyTorch, ONNX | 640 por defecto | GitHub de WongKinYiu |
| Roboflow RF-DETR (upstream) | Detección basada en transformer | Apache-2.0 | PyTorch, ONNX | 576 en la variante M | GitHub de Roboflow |

La ventaja de este repositorio frente a los upstream es la disponibilidad inmediata de variantes cuantizadas y compiladas para varios runtimes; la desventaja es la opacidad sobre métricas y la mezcla de licencias.

## Limitaciones y advertencias

- Licencia mixta y no unificada: el repositorio global declara "other" con nombre `dominevo-models-collection`, pero cada carpeta tiene su propia licencia. Usar YOLO26 o YOLOv9 en un producto implica cumplir AGPL-3.0 o GPL-3.0, lo que puede obligar a liberar el código del servicio.
- `vehicleClassification/vehicle-type-v1` está entrenado con un dataset CC BY-NC 4.0 y no puede usarse comercialmente.
- Varias entradas del catálogo figuran como "unknown" en la tabla de licencias; el propio autor advierte que eso no significa que sean libres de uso.
- Las variantes INT8 (NNCF) pueden perder precisión frente a FP16 o FP32; no se publican métricas de degradación.
- Las reexportaciones a 256×256 y 320×320 reducen la precisión en objetos pequeños; conviene validar en el caso de uso concreto.
- Los pesos son versiones modificadas de los originales (conversión de formato, cuantización, cambios de resolución), por lo que los resultados pueden diferir de los publicados por los autores upstream.
- No hay información sobre sesgos, ya que no se documentan las distribuciones de entrenamiento de cada modelo.
- El repositorio se actualiza con frecuencia (última actualización en noviembre de 2026) y las rutas o identificadores pueden cambiar; conviene fijar versiones por commit.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/camstack/camstack-models
- Sitio de Dominevo: https://dominevo.app
- Ultralytics YOLO26 (upstream, AGPL-3.0): https://github.com/ultralytics/ultralytics
- YOLOv9 (upstream, GPL-3.0): https://github.com/WongKinYiu/yolov9
- Roboflow RF-DETR (upstream, Apache-2.0): https://github.com/roboflow/rf-detr
- OpenCV Zoo YuNet: https://github.com/opencv/opencv_zoo
- fast-plate-ocr (MIT): https://github.com/ankandrew/fast-plate-ocr
- Dataset de clasificación de vehículos (CC BY-NC 4.0): https://huggingface.co/datasets/DrBimmer/vehicle-classification
- Open Images V7 (anotaciones CC BY 4.0): https://storage.googleapis.com/openimages/web/index.html
- AudioSet (etiquetas CC BY 4.0): https://research.google.com/audioset/
