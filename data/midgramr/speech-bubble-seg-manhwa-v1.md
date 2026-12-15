# midgramr/speech-bubble-seg-manhwa-v1

## Resumen

`midgramr/speech-bubble-seg-manhwa-v1` es un modelo de segmentación de instancias basado en YOLOv8m-seg, desarrollado por el usuario `midgramr`, que detecta y segmenta globos de diálogo (speech bubbles) en páginas de manhwa y manga. Es un fine-tune de `kitsumed/yolov8m_seg-speech-bubble` sobre un conjunto anotado manualmente de globos de manhwa, pensado para aislar los globos antes de aplicar OCR e inpainting en un pipeline de traducción denominado `manhwa2`.

El modelo tiene 27,2 millones de parámetros y 104,7 GFLOPs a 640 px, con una única clase (`0 = speech bubble`). La entrada es una imagen RGB redimensionada con letterbox a `imgsz=640` y la salida consiste en máscaras poligonales por globo junto con sus cajas delimitadoras. El fine-tune mejora de forma notable al modelo base en el conjunto de test reservado: pasa de 0,907 a 0,994 en box mAP@50 y de 0,786 a 0,975 en mask mAP@50-95.

Su relevancia práctica radica en que resuelve una tarea muy específica de preprocesado para traducción automática de cómics: separar limpiamen­te los globos de texto del arte para poder aplicar OCR y reconstruir la imagen sin el texto original. Al ser un fine-tune del mismo esquema de clases que el modelo base, se puede sustituir directamente sin remapear etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m-seg (CNN, detección + segmentación de instancias) |
| Parametros totales | 27,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a `imgsz=640`) |
| Tipos de cuantizacion | no disponible (pesos en fp32; compatible con exportaciones estándar de Ultralytics) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | AGPL-3.0 (heredada del modelo base Ultralytics YOLOv8) |
| Formato de pesos | PyTorch `.pt` (fp32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8m-seg de Ultralytics, una red convolucional de detección y segmentación de instancias con 27,2 M de parámetros y 104,7 GFLOPs a 640 px. La tarea es de una sola clase (`0 = speech bubble`) y la salida son máscaras poligonales por globo más sus cajas delimitadoras. La entrada es una imagen RGB con letterbox a `imgsz=640` por defecto.

El fine-tune se realizó sobre el proyecto de Roboflow `manhwa-bubbles v1` (privado), con 1454 imágenes de entrenamiento, 415 de validación (565 instancias) y 207 de test (565 instancias). El preprocesado incluyó auto-orientación EXIF y redimensionado tipo stretch a 432×432, sin aumentos de datos en la exportación. El entrenamiento se ejecutó durante 90 épocas (de 100 solicitadas, con parada temprana `patience=20`), con mejor época en la 70, `imgsz=640`, `batch=8` (AutoBatch cae a 16 en Apple MPS y agota la memoria de una máquina de 18 GB), dispositivo Apple M3 Pro (MPS), optimizador AdamW con `lr0=0.002`, warmup de 3 épocas, semilla 0 y un tiempo total de 4,93 horas. El modelo converge muy rápido: la mAP@50 de validación ya era 0,965 tras dos épocas y se estabilizó alrededor de 0,98.

## Capacidades

- Segmentación de instancias de globos de diálogo en páginas de manhwa y manga, con máscaras poligonales y cajas delimitadoras por instancia.
- Detección de una única clase (`speech bubble`), sin clases adicionales.
- Salida directa compatible con el ecosistema Ultralytics (`r.boxes.xyxy`, `r.masks.xy`).
- Integración en pipelines de traducción: aislamiento de globos previo a OCR e inpainting.
- Independencia del idioma del texto contenido en los globos (es un modelo de visión).
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Traducción automática de manhwa y manga: el modelo aísla cada globo de diálogo con su máscara poligonal, lo que permite aplicar OCR solo sobre la región del globo y después reconstruir la imagen con inpainting. Es el caso de uso original del pipeline `manhwa2`.
- Limpieza de texto en escaneos de cómics: las máscaras generadas sirven para eliminar el texto original de la página antes de incrustar la traducción, manteniendo el arte intacto.
- Indexación y búsqueda de diálogos: al segmentar los globos se pueden recortar y almacenar como unidades independientes para construir un índice de texto por página o por capítulo.
- Control de calidad editorial: la detección de globos permite verificar automáticamente que no quedan globos sin traducir o mal recortados en un lote de páginas.
- Preprocesado para modelos de visión-lenguaje: las máscaras y recortes de globos pueden alimentar un VLM de OCR o traducción con entradas limpias y centradas en el texto.
- Herramientas de asistencia al traductor: integración en editores o visores que resaltan los globos detectados y permiten revisar o corregir la segmentación antes de traducir.
- Procesado por lotes de capítulos completos: con 104,7 GFLOPs a 640 px y un modelo de 27,2 M de parámetros, es viable procesar cientos de páginas en una GPU de consumo en tiempos reducidos.

## Benchmarks y rendimiento

Validación (415 imágenes / 565 instancias), mejor checkpoint:

| | P | R | mAP@50 | mAP@50-95 |
|---|---|---|---|---|
| box | 0,987 | 0,968 | 0,982 | 0,947 |
| mask | 0,987 | 0,968 | 0,982 | 0,962 |

Test reservado (207 imágenes / 565 instancias), fine-tune frente al modelo base:

| Modelo | box mAP@50 | box mAP@50-95 | mask mAP@50 | mask mAP@50-95 |
|---|---|---|---|---|
| base (`kitsumed/yolov8m_seg-speech-bubble`) | 0,907 | 0,692 | 0,910 | 0,786 |
| este modelo | 0,994 | 0,972 | 0,994 | 0,975 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27,2 M de parámetros en fp32 (unos 109 MB de pesos); la VRAM efectiva depende del tamaño de lote y de la resolución de entrada (`imgsz=640`), pero cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060 o superior es más que suficiente), Apple Silicon vía MPS (el propio entrenamiento se hizo en un M3 Pro de 18 GB), o CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas; incluso en CPU es viable para procesado por lotes pequeño.
- Opciones de despliegue: Ultralytics (`YOLO(ckpt).predict(...)`), exportación a ONNX, TensorRT o CoreML mediante las utilidades de Ultralytics; también se puede servir con FastAPI o similar envolviendo la inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `midgramr/speech-bubble-seg-manhwa-v1` | 27,2 M | no aplica (imagen) | box mAP@50 0,994; mask mAP@50-95 0,975 | AGPL-3.0 | Hugging Face |
| `kitsumed/yolov8m_seg-speech-bubble` (base) | 27,2 M (YOLOv8m-seg) | no aplica (imagen) | box mAP@50 0,907; mask mAP@50-95 0,786 | AGPL-3.0 | Hugging Face |
| Otros modelos de segmentación de globos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado específicamente sobre globos de manhwa; su rendimiento en manga japonés, cómics occidentales u otros estilos puede degradarse respecto al conjunto de test.
- El conjunto de test contenía una imagen con etiqueta en formato detección dentro del conjunto de segmentación, excluida de las estadísticas; entrenamiento y validación estaban limpios.
- Licencia AGPL-3.0 heredada de Ultralytics YOLOv8: el uso comercial en productos distribuidos o servidos por red puede exigir liberar el código fuente; revisar antes de integrar en producción.
- La licencia del conjunto de datos de anotación no se detalla más allá de ser una exportación propia del autor.
- Riesgo de falsos positivos en elementos visuales similares a globos (cartelas, rótulos, onomatopeyas encerradas) y de falsos negativos en globos muy pequeños o con bordes tenues.
- No se han publicado datos sobre sesgos, robustez frente a ruido o compresión JPEG, ni sobre latencia en distintos hardware.
- El modelo solo detecta la clase `speech bubble`; no identifica texto, personajes ni otros elementos de la página.

## Enlaces

- Hugging Face: https://huggingface.co/midgramr/speech-bubble-seg-manhwa-v1
- Modelo base: https://huggingface.co/kitsumed/yolov8m_seg-speech-bubble
- Proyecto de datos (privado): https://universe.roboflow.com/kevin-zhang-ulog8/manhwa-bubbles-qpiuh
