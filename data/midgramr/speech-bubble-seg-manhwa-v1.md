# midgramr/speech-bubble-seg-manhwa-v1

## Resumen

`speech-bubble-seg-manhwa-v1` es un modelo de segmentación de instancias basado en YOLOv8m-seg, desarrollado por el usuario midgramr, especializado en la detección y segmentación de globos de diálogo (speech bubbles) en páginas de manhwa y manga. Se trata de un fine-tuning del modelo `kitsumed/yolov8m_seg-speech-bubble` sobre un conjunto de datos anotado manualmente de globos de manhwa.

El modelo resuelve un problema concreto en el procesado automatizado de cómics: localizar con precisión los globos de texto para su posterior OCR, traducción o limpieza (inpainting). Con 27,2 M de parámetros y 104,7 GFLOPs, es lo suficientemente ligero para ejecutarse en GPU de consumo, y reporta métricas muy altas en su conjunto de test (mask mAP@50-95 de 0,975).

Es relevante porque los pipelines de traducción automática de manhwa dependen de una segmentación fiable de los globos; este modelo ofrece una mejora sustancial frente a su base (mask mAP@50-95 de 0,786 en el modelo base frente a 0,975 en esta versión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m-seg (CNN, deteccion + segmentacion de instancias) |
| Parametros totales | 27,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics; exportacion a ONNX/TensorRT no documentada en la model card) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma del texto) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8m-seg de Ultralytics, una red convolucional de una etapa que predice simultáneamente cajas delimitadoras y máscaras poligonales por instancia. La resolución de entrenamiento es `imgsz=640`, con 27,2 M de parámetros y 104,7 GFLOPs. La tarea es de clase única: `0 = speech bubble`.

El fine-tuning parte de `kitsumed/yolov8m_seg-speech-bubble` y se realiza sobre el dataset privado de Roboflow `manhwa-bubbles v1`, con 1.454 imágenes de entrenamiento, 415 de validación y 207 de test, anotadas manualmente. El entrenamiento duró 90 épocas con parada temprana, siendo la mejor época la 70. La configuración de entrenamiento y las métricas por época están disponibles en `args.yaml` y `results.csv` del repositorio. No se documenta en la model card el uso de técnicas como RLHF, DPO ni aumentos de datos específicos.

## Capacidades

- Detección de globos de diálogo en páginas de manhwa y manga (clase única `speech bubble`).
- Segmentación de instancias: devuelve cajas delimitadoras y máscaras poligonales por cada globo detectado.
- Salida con máscaras de alta resolución mediante `retina_masks=True`.
- Control de umbrales de confianza (`conf`) e IoU (`iou`) en inferencia.
- Procesamiento por imagen a resolución 640.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Pipeline de traducción automática de manhwa: el modelo segmenta cada globo y permite recortar la región para enviarla a un motor OCR y a un traductor; la máscara poligonal facilita además el borrado del texto original (inpainting) antes de reintegrar la traducción.
- Limpieza y reedición de páginas: usar las máscaras para eliminar los globos originales y reconstruir el fondo mediante inpainting, preparando la página para una nueva maquetación.
- Indexación y búsqueda de cómics: detectar globos para extraer el texto asociado y construir un índice de diálogos por página y capítulo.
- Control de calidad editorial: verificar de forma automática que todas las páginas de un capítulo contienen globos detectables y señalar páginas sin diálogo o con detecciones anómalas.
- Aplicaciones de accesibilidad: localizar los globos para aplicar zoom o resaltado sobre el texto en lectores de cómic adaptados.
- Análisis de layout de páginas: combinar las máscaras de globos con detectores de viñetas para reconstruir la estructura de la página y el orden de lectura.
- Preprocesado para OCR en producción: filtrar regiones candidatas antes de ejecutar OCR costoso, reduciendo el área a procesar a solo los globos detectados.

## Benchmarks y rendimiento

Conjunto de test retenido (207 imágenes):

| Modelo | box mAP@50 | box mAP@50-95 | mask mAP@50 | mask mAP@50-95 |
|---|---|---|---|---|
| base (`kitsumed/yolov8m_seg-speech-bubble`) | 0,907 | 0,692 | 0,910 | 0,786 |
| **v1 (`speech-bubble-seg-manhwa-v1`)** | 0,994 | 0,972 | 0,994 | 0,975 |

Validación mAP@50: 0,982 (box y mask). Mejor época: 70, entrenado durante 90 épocas con parada temprana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (27,2 M de parámetros, 104,7 GFLOPs a 640 px), es un modelo ligero que cabe holgadamente en GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, es apto para GPU de consumo (por ejemplo, RTX 3060/4070/4090) y para GPU de datacenter (A100, H100) si se requiere alto throughput por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; el autor no publica cifras concretas.
- Opciones de despliegue: Ultralytics (Python, `YOLO(ckpt).predict(...)`); exportación a otros formatos (ONNX, TensorRT) no documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speech-bubble-seg-manhwa-v1 | 27,2 M | no aplica | mask mAP@50-95 0,975 | no disponible | Hugging Face (117 descargas) |
| kitsumed/yolov8m_seg-speech-bubble (base) | no disponible | no aplica | mask mAP@50-95 0,786 | no disponible | Hugging Face |
| Otras alternativas de segmentacion de globos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor; además, la licencia del modelo base (`kitsumed/yolov8m_seg-speech-bubble`) y de Ultralytics YOLOv8 (AGPL-3.0 en su versión comunitaria) puede condicionar el despliegue en producción.
- Entrenado específicamente sobre manhwa; el rendimiento en manga japonés, cómic occidental u otros estilos no está documentado.
- Clase única: no distingue entre globos de diálogo, narración, cartelas u onomatopeyas; todo se etiqueta como `speech bubble`.
- Riesgo de falsos positivos en elementos con forma similar a un globo (cartelas, recuadros de texto, fondos claros); no se documentan análisis de errores.
- Riesgo de falsos negativos en globos muy pequeños, con texto denso o con bordes atípicos; no se documenta el comportamiento en esos casos.
- El dataset de entrenamiento es privado, lo que impide reproducir el entrenamiento o auditar la composición y posibles sesgos.
- Métricas muy altas sobre un test de 207 imágenes; conviene validar en datos propios antes de confiar en ellas en producción.
- No se documentan requisitos de hardware, latencias ni cuantizaciones; habrá que medirlos en el entorno de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/midgramr/speech-bubble-seg-manhwa-v1
- Modelo base: https://huggingface.co/kitsumed/yolov8m_seg-speech-bubble
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Dataset (privado): Roboflow `manhwa-bubbles v1` (no se proporciona URL pública)
