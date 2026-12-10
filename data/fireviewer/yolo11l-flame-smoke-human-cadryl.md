# fireviewer/yolo11l-flame-smoke-human-cadryl

## Resumen

YOLO11L Flame Smoke Human Cadryl es un detector de objetos de la familia YOLO11 en su variante Large, publicado por el usuario fireviewer bajo el identificador `fireviewer/yolo11l-flame-smoke-human-cadryl`. El modelo está especializado en la detección de llama y humo visibles en imágenes, devolviendo etiquetas de clase (`0 = flame`, `1 = smoke`), puntuaciones de confianza y cajas delimitadoras en coordenadas de píxel de la imagen de origen. Se distribuye a través de la librería Ultralytics y el pipeline de Hugging Face es `object-detection`.

El checkpoint procede de un ajuste fino de YOLO11l sobre un corpus pequeño y revisado manualmente (Cadryl), con 566 imágenes elegibles provenientes de siete exportaciones y un split de validación documentado de 85 imágenes y 106 cajas. La model card advierte explícitamente de que la instantánea pública de la época 157 y las métricas embebidas en este checkpoint concreto son registros distintos, y que este modelo debe conservarse como comparador histórico en lugar de como detector por defecto.

La relevancia de esta ficha es doble: por un lado documenta un detector de incendios y humo con evaluación externa sobre el conjunto FASDD_CV filtrado; por otro, la propia model card señala que el modelo sufrió la mayor caída de recall respecto a su validación almacenada y disparó sobre el 39,11 % de imágenes negativas del test, por lo que su utilidad práctica es limitada y su interés es principalmente comparativo y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 en variante Large (YOLO11l), red neuronal convolucional de detección de objetos de una etapa (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase son `flame` y `smoke`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics `8.4.210` |

## Arquitectura y entrenamiento

El modelo es un YOLO11l, es decir, la variante Large de la arquitectura YOLO11 de Ultralytics: un detector de objetos de una etapa basado en CNN con cuello de agregación de características y cabezas de predicción densas, entrenado para regresión de cajas y clasificación. La entrada es una imagen RGB procesada con el letterbox de Ultralytics a `imgsz=928`. La salida son cajas en coordenadas de píxel de la imagen original, tras supresión no máxima consciente de clase con IoU 0,70 y un máximo de 300 detecciones.

El ajuste fino se realizó sobre un corpus estrecho y revisado por humanos (Cadryl): 566 imágenes elegibles procedentes de siete exportaciones, con un split de validación de 85 imágenes y 106 cajas. No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un detector visual). La evaluación reportada se ejecutó con Ultralytics `8.4.210`, en una NVIDIA L4, en FP32, con batch de 16 y post-procesado NMS de IoU 0,70. El checkpoint evaluado está fijado a la revisión `fba01dbc61b00519ccb9bc6ea949f180ddaae770` con SHA-256 `71f93f2df16970637f34a338b01d7b858d5ae6850c620616771420136e7132bd`.

## Capacidades

- Detección de llama y humo visibles en imágenes RGB, con dos clases: `0 = flame` y `1 = smoke`.
- Devolución de etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de píxel de la imagen de origen.
- Inferencia a resolución de 928 px con letterbox de Ultralytics.
- Post-procesado con NMS consciente de clase (IoU 0,70) y límite de 300 detecciones.
- Integración con la librería Ultralytics mediante `YOLO(weights).predict(...)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un detector visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Revisión offline de imágenes autorizadas: el modelo permite etiquetar flame y smoke en lotes de imágenes para análisis comparativo, tal como indica su uso previsto de investigación y revisión offline.
- Comparador histórico de detectores: sirve como referencia de línea base frente a versiones posteriores (por ejemplo, Human V2) en la misma tarea de detección de llama y humo.
- Evaluación de pipelines de detección de incendios: útil para medir el comportamiento de un YOLO11l a 928 px sobre el conjunto FASDD_CV filtrado y contrastar métricas nativas frente a COCOeval.
- Prototipado de sistemas de alerta temprana en entornos controlados: permite experimentar con umbrales de confianza (por ejemplo, 0,25) sabiendo que no se garantiza la fiabilidad de alerta en vivo.
- Investigación sobre falsos positivos: dado que dispara sobre el 39,11 % de imágenes negativas del test, es útil para estudiar el impacto de nubes, niebla, vapor y reflejos en detectores de humo.
- Docencia y experimentación con Ultralytics: su formato `best.pt` y su integración con la API de Ultralytics lo hacen adecuado para prácticas de detección de objetos y ajuste fino.
- Análisis de imágenes de cámaras no familiares: permite caracterizar la degradación del detector ante dominios visuales distintos de los del entrenamiento.

## Benchmarks y rendimiento

Validación original almacenada con el checkpoint evaluado (no son resultados del test FASDD_CV):

| Metrica | Valor |
|---|---:|
| Precision | 56,09 % |
| Recall | 66,49 % |
| mAP50 | 61,95 % |
| mAP50–95 | 34,60 % |

Test FASDD_CV V9 filtrado por solapamientos conocidos (9 de diciembre de 2026; 13.789 imágenes, 16.787 cajas de llama/humo, 4.863 imágenes negativas, 2.095 IDs solapados excluidos):

| Metrica | Test filtrado |
|---|---:|
| mAP50–95, evaluación nativa de Ultralytics | 15,28 % |
| mAP50–95, verificación cruzada COCOeval, maxDets=100 | 15,62 % |
| Recall nativo en el mejor F1 medio del test | 36,53 % |
| Recall nativo menos recall de validación del checkpoint | -29,96 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 40,81 % |
| Imágenes negativas con al menos una detección a confianza 0,25 | 1.902 / 4.863 (39,11 %) |

No se han publicado en la información disponible resultados comparativos con modelos similares más allá de la mención cualitativa a Human V2, que según la model card obtuvo un rendimiento sustancialmente mejor en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la variante YOLO11l y de la resolución de entrada (928 px).
- GPU recomendadas: la evaluación documentada se ejecutó en una NVIDIA L4 en FP32 con batch de 16.
- Cabe en GPU de consumo: no confirmado en la información disponible; YOLO11l es una variante Large y su viabilidad en GPU de consumo no se documenta en la model card.
- Opciones de despliegue: Ultralytics `8.4.210` con `huggingface_hub` para descargar los pesos; no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector visual de este tipo en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11l-flame-smoke-human-cadryl | no disponible | no aplica | mAP50–95 15,28 % en FASDD_CV filtrado; recall 36,53 % | AGPL-3.0 | Hugging Face |
| Human V2 (mismo autor) | no disponible | no aplica | sustancialmente mejor en FASDD_CV según la model card, sin cifras disponibles | no disponible | no disponible |
| YOLO11l base (Ultralytics) | no disponible | no aplica | no disponible para esta tarea | AGPL-3.0 | Ultralytics |

No se dispone de datos numéricos de los modelos alternativos en la información proporcionada; la comparación cuantitativa queda por tanto limitada al propio checkpoint.

## Limitaciones y advertencias

- El modelo sufrió la mayor caída de recall respecto a su validación almacenada (-29,96 pp) y disparó sobre el 39,11 % de imágenes negativas del test; la model card recomienda conservarlo como comparador histórico y no como detector por defecto.
- Humo tenue o lejano, incendios pequeños, reflejos, nubes, niebla y vapor pueden provocar fallos o falsas alertas.
- Cámaras no familiares pueden degradar el rendimiento; el benchmark no establece la fiabilidad de alerta en vivo ni las tasas reales de falsa alarma.
- El benchmark no garantiza el origen geográfico de las imágenes ni la independencia total del test: pueden permanecer escenas de linaje desconocido o casi duplicadas.
- No debe usarse este detector de forma aislada para decisiones de emergencia.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; las imágenes de entrenamiento y evaluación conservan sus propios términos de origen.
- Sesgos conocidos: no documentados en la información disponible más allá de los derivados de la composición del corpus Cadryl.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-cadryl
- Checkpoint evaluado: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-annotate-928px
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Ultralytics: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
