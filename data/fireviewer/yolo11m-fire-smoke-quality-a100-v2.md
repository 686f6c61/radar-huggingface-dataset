# fireviewer/yolo11m-fire-smoke-quality-a100-v2

## Resumen

El modelo `fireviewer/yolo11m-fire-smoke-quality-a100-v2` es un detector de objetos basado en la arquitectura YOLO11 en su variante mediana (YOLO11m), desarrollado por el proyecto FireViewer y publicado en Hugging Face bajo la librería Ultralytics. Su tarea es la detección de incendios y humo visibles en imágenes RGB, devolviendo cajas delimitadoras y puntuaciones de confianza para dos clases: `fire` (fuego) y `smoke` (humo). El repositorio ocupa aproximadamente 0,2 GB y está orientado a investigación offline.

El modelo se entrena sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` y está pensado para escenarios de vigilancia de incendios forestales. Su relevancia actual radica en que ofrece un punto de partida reproducible y evaluado sobre un subconjunto del benchmark FASDD_CV, con métricas publicadas (46,79 % mAP50-95 y 69,15 % de recall de cajas), lo que permite compararlo con otros detectores de la misma familia dentro del catálogo FireViewer.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante mediana, YOLO11m), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint `best.pt` en FP32 para evaluación) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; etiquetas de clase en inglés: `fire`, `smoke`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante mediana, un detector de objetos de una etapa basado en redes convolucionales y mecanismos de atención propios de la familia YOLO11 de Ultralytics. La entrada es una imagen RGB redimensionada mediante letterbox de Ultralytics a `imgsz=928`, y la salida son cajas delimitadoras con identificadores de clase (`0 = fire`, `1 = smoke`) y puntuaciones de confianza. La inferencia de referencia se realizó con Ultralytics `8.4.210` sobre una NVIDIA L4 en FP32, con NMS consciente de clase (IoU 0,70), sin aumento de datos, suelo de confianza de 0,001 y hasta 300 detecciones por imagen.

El entrenamiento se realizó sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. No se dispone de información sobre el número de tokens, épocas, composición detallada del dataset, técnicas de aumento de datos ni si se aplicaron métodos de ajuste fino adicionales. La model card indica que la etiqueta original `fire` se mapea a `flame` únicamente a efectos del benchmark.

## Capacidades

- Detección de objetos en imágenes RGB para dos clases: fuego (`fire`) y humo (`smoke`).
- Salida de cajas delimitadoras con coordenadas y puntuaciones de confianza.
- Inferencia configurable con parámetros de Ultralytics: `imgsz`, `conf`, `max_det`, `iou` y `augment`.
- Procesamiento de imágenes individuales mediante la API `YOLO.predict` de Ultralytics.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión generativa, audio ni modo de razonamiento extendido.
- Capacidades multilingües no aplicables; las etiquetas de clase están en inglés.

## Casos de uso

- Vigilancia forestal con cámaras fijas: el modelo puede procesarse en un pipeline de visión por computador que analice fotogramas periódicos de torres de vigilancia o cámaras de parques naturales para detectar columnas de humo o focos de fuego visibles, aprovechando su capacidad de devolver cajas y confianza para priorizar alertas.
- Investigación offline sobre detección de incendios: sirve como línea base reproducible para comparar arquitecturas y técnicas de aumento de datos sobre el subconjunto FASDD_CV, dado que el autor publica métricas y configuración de evaluación.
- Análisis retrospectivo de imágenes de archivo: permite etiquetar automáticamente fotografías históricas de incendios (como los ejemplos de Wedge Fire y KNP Complex incluidos en la model card) para construir datasets anotados o estudiar la evolución de incidentes.
- Prototipado de sistemas de alerta temprana en entornos de laboratorio: integrable en scripts de Python con `ultralytics` y `huggingface_hub` para validar umbrales de confianza y comportamiento del detector antes de pasar a producción.
- Monitorización de imágenes satelitales o aéreas de baja resolución: el modelo acepta imágenes RGB redimensionadas a 928 px, por lo que puede aplicarse a recortes de imágenes de drones o satélites para localizar plumas de humo.
- Filtrado de falsos positivos en pipelines existentes: al devolver puntuaciones de confianza y permitir ajustar `conf` e `iou`, puede usarse como segunda etapa de verificación sobre candidatos generados por otros detectores.
- Evaluación comparativa dentro del catálogo FireViewer: el autor enlaza una comparativa de modelos sobre el mismo test, lo que permite seleccionar el checkpoint adecuado según el compromiso entre recall y tasa de disparo en imágenes negativas.

## Benchmarks y rendimiento

El autor publica resultados sobre el subconjunto FASDD_CV V9 test filtrado por solapamientos conocidos (13.789 imágenes tras excluir 2.095 IDs solapados), evaluado el 9 de diciembre de 2026 con Ultralytics 8.4.210, NVIDIA L4, FP32, NMS consciente de clase (IoU 0,70), sin aumento de datos:

| Metrica | Valor |
|---|---|
| mAP50-95 | 46,79 % |
| Box recall (conf. 0,25 / IoU 0,50) | 69,15 % |
| Imagenes negativas con deteccion (conf. 0,25) | 291 / 4.863 (5,98 %) |

Notas del autor: pueden persistir solapamientos adicionales no identificados; la tasa de disparo en imágenes negativas no equivale a una tasa de falsas alertas de emergencia. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un detector de objetos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint `best.pt` ocupa parte de los 0,2 GB del repositorio y la evaluación se realizó en FP32 sobre NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (utilizada en la evaluación oficial); no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible; no se indica si el modelo se ha probado en GPU de consumo como RTX 4090 o similares.
- Opciones de despliegue: Ultralytics (`YOLO.predict`) con `ultralytics==8.4.210` y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector YOLO).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada. El autor enlaza una página de comparativa dentro del catálogo FireViewer (`https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison`), pero los valores concretos de esos modelos no están incluidos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11m-fire-smoke-quality-a100-v2 | no disponible | no aplica | 46,79 % mAP50-95; 69,15 % recall; 5,98 % disparo en negativas | AGPL-3.0 | Hugging Face |
| Alternativas de la familia YOLO11 / FireViewer | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es para investigación offline y no para decisiones de emergencia.
- La tasa de disparo en imágenes negativas (5,98 %) no debe interpretarse como tasa de falsas alertas reales en producción.
- Pueden existir solapamientos no identificados en el conjunto de test FASDD_CV tras el filtrado, lo que podría afectar la comparabilidad de las métricas.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribución; las imágenes de entrenamiento y evaluación conservan sus propios términos de origen.
- Riesgo de alucinación no aplicable en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y falsos negativos en la detección.
- No se dispone de información sobre sesgos por tipo de vegetación, condiciones de iluminación, resolución o geografía.
- No se especifican requisitos de hardware mínimos ni latencias, lo que dificulta planificar un despliegue en producción.
- El modelo está entrenado para dos clases (`fire`, `smoke`); no detecta otras clases ni proporciona segmentación.
- La model card advierte de que el umbral de confianza 0,25 usado en los ejemplos es ilustrativo y no una recomendación de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke-quality-a100-v2
- Checkpoint evaluado (`best.pt`): https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first/blob/96c02e0404ff47db85b0aca2b66046d3564bb8b9/best.pt
- Catálogo FireViewer (RESOURCE_INDEX): https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparativa de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen Wedge Fire (NPS, dominio público): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen KNP Complex (NPS, dominio público): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
