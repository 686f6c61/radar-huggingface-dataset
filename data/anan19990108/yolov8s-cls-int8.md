# anan19990108/yolov8s-cls-int8

## Resumen

YOLOv8s-cls-int8 es un paquete de inferencia cuantizada en INT8 del checkpoint oficial de clasificación YOLOv8s de Ultralytics, publicado por el usuario anan19990108. El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión y calibración determinista del checkpoint original orientada a despliegue en hardware Qualcomm.

El paquete incluye tres artefactos: un modelo ONNX de 6,26 MiB, un modelo TFLite de 6,26 MiB y un contexto compilado para el backend HTP de Qualcomm (context.bin, 6,23 MiB) para Linux AArch64 sobre SoC Qualcomm ID 603 con QAIRT 2.47.0. La relevancia actual está en que demuestra un flujo de cuantización PTQ con pérdida de precisión inferior a un punto porcentual respecto a FP32, con latencias de inferencia del orden de 0,8 ms por imagen en el backend QNN.

El modelo deriva del checkpoint YOLOv8s-cls de Ultralytics v8.4.0 y hereda su licencia AGPL-3.0. El repositorio tiene un tamaño declarado de 0,0 GB y 14 descargas en el momento de la consulta. La model card incluye recetas de reconstrucción, calibración determinista y hashes del checkpoint en config.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8s de clasificación (backbone YOLOv8 adaptado a image-classification) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization); referencia FP32 para comparación |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), contexto compilado QNN HTP (context.bin) |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLOv8s configurada para clasificación de imágenes en lugar de detección. Toma una entrada RGB de 224 × 224 y produce un vector de 1.000 logits correspondientes a las clases de ImageNet. La arquitectura concreta del backbone y la cabeza de clasificación proviene del checkpoint oficial yolov8s-cls.pt de Ultralytics v8.4.0, sin cambios estructurales más allá de las transformaciones de grafo necesarias para la exportación.

El proceso de cuantización es PTQ (post-training quantization) a INT8, con una receta de calibración determinista documentada en examples/rebuild/README.md. La model card indica que la comparación de latencia usa como referencia el mismo checkpoint cuantizado con el flujo por defecto de Qualcomm PTQ train400, reconstruido para la comparación, y no un modelo descargado de Qualcomm. La calibración se realizó sobre un conjunto fijo; el solapamiento con el conjunto de entrenamiento es desconocido según el autor. No se documenta el número de tokens ni composición de dataset de entrenamiento porque el modelo hereda el entrenamiento original de Ultralytics, no reportado en esta ficha.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en CPU vía ONNX Runtime y vía LiteRT/TFLite (ejemplos en Python 3.12 incluidos).
- Inferencia acelerada en el backend QNN HTP de Qualcomm sobre Linux AArch64 (SoC ID 603, QAIRT 2.47.0).
- Salida de las cinco etiquetas y probabilidades con mayor puntuación en el ejemplo de clasificación.
- Soporte de escritura y lectura de tensores nativos (rgb.raw, scores_native.raw) para integración con el runtime QNN.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el paquete incluye un contexto HTP compilado que permite ejecutar la inferencia en el acelerador NPU con latencias de 0,763-2,095 ms p95 por imagen, adecuado para pipelines de visión en tiempo real.
- Preprocesado en pipelines de visión por computador: usar la clasificación ImageNet como etapa de filtrado o etiquetado previo antes de modelos de detección o segmentación, aprovechando el bajo coste computacional del modelo INT8.
- Moderación y etiquetado automático de contenido visual: clasificar imágenes entrantes en categorías amplias de ImageNet para enrutar o descartar contenido antes de revisiones más costosas.
- Aplicaciones móviles y embebidas con TFLite: el artefacto model.tflite permite desplegar clasificación en dispositivos con delegado QNN, con un tamaño de 6,26 MiB que cabe en memoria de dispositivos de gama baja.
- Benchmarking de cuantización: servir como referencia reproducible para comparar la pérdida de precisión INT8 frente a FP32 en distintas distribuciones (ImageNetV2 MatchedFrequency, Threshold0.7, TopImages) con métricas documentadas.
- Prototipado rápido en CPU: el ejemplo en Python con ONNX Runtime permite validar la clasificación de imágenes sin hardware Qualcomm, útil para pruebas de integración y verificación de preprocesado.
- Investigación en eficiencia de inferencia: la receta de reconstrucción y calibración determinista permite reproducir el proceso de cuantización y estudiar el impacto de distintas estrategias PTQ.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, según la model card:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 61,05% / 82,95% | 60,37% / 82,17% | 60,52% / 82,28% | 60,37% / 82,17% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 70,22% / 90,42% | 70,19% / 89,42% | 70,07% / 89,65% | 70,19% / 89,42% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 79,14% / 95,66% | 78,75% / 95,32% | 78,73% / 95,32% | 78,75% / 95,32% |

Latencia en Linux (JPEG a top-5, p95), medidas el 2026-12-10 con el mismo checkpoint, placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución:

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,817 ms | 0,973 ms | 16,06% |
| TFLite QNN delegate | 0,763 ms | 0,841 ms | 9,21% |
| QNN native | 2,095 ms | 2,379 ms | 11,93% |

El autor advierte que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. No se reportan mediciones de consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 6,26 MiB en INT8 y está pensado para ejecución en CPU o NPU, no en GPU.
- GPU recomendadas: no aplica; el paquete está orientado a CPU (ONNX Runtime, LiteRT) y a la NPU HTP de Qualcomm.
- Consumer GPU: no procede; no se documenta soporte CUDA.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, y runtime QNN nativo sobre Linux AArch64 con SoC Qualcomm ID 603 y QAIRT 2.47.0.
- Latencia: 0,763-2,095 ms p95 por imagen (JPEG a top-5) en el hardware Qualcomm de referencia, con preprocesado JPEG y ranking en host y aritmética neuronal en HTP.
- Throughput: no disponible de forma explícita; a partir de la latencia p95 se puede estimar el orden de 1.000 imágenes por segundo en el mejor caso, pero el autor no lo reporta.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión Top-1 (ImageNetV2 MF) | Licencia | Formatos |
|---|---|---|---|---|---|
| YOLOv8s-cls-int8 (este) | no disponible | 224 × 224 | 60,37% (ONNX/TFLite/Native) | AGPL-3.0 | ONNX, TFLite, QNN HTP |
| YOLOv8s-cls FP32 (Ultralytics) | no disponible | 224 × 224 | 61,05% | AGPL-3.0 | PyTorch (.pt) |
| MobileNetV3 / EfficientNet-lite (referencia cualitativa) | no disponible en esta ficha | 224 × 224 | no disponible | variable | TFLite, ONNX |

No se dispone de datos de benchmarks de alternativas en la información proporcionada para una comparación cuantitativa rigurosa; la comparación con MobileNetV3 o EfficientNet-lite es cualitativa y no debe interpretarse como medición directa.

## Limitaciones y advertencias

- El modelo clasifica únicamente en las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto.
- El solapamiento entre el conjunto de calibración y el de entrenamiento es desconocido, lo que puede inflar las métricas reportadas.
- Las métricas de precisión no sustituyen al benchmark oficial de validación de ImageNet; el autor lo indica explícitamente.
- No se reportan mediciones de consumo energético, temperatura ni memoria, lo que limita la evaluación para despliegues en producción con restricciones térmicas.
- La licencia AGPL-3.0 impone obligaciones de liberación de código fuente derivado en servicios en red; para uso comercial es necesario revisar los términos de Ultralytics.
- El contexto compilado QNN está atado a un SoC concreto (Qualcomm ID 603) y a QAIRT 2.47.0; no es portable a otro hardware sin recompilación.
- El repositorio tiene un tamaño declarado de 0,0 GB, lo que puede indicar que los artefactos se sirven vía enlaces de descarga y no están incluidos en el árbol principal.
- Riesgo de sesgo y alucinación: no aplica en el sentido generativo, pero el modelo hereda los sesgos del dataset ImageNet y del checkpoint original de Ultralytics.
- No se documentan idiomas ni capacidades multilingües porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8s-cls-int8
- Modelo ONNX: https://huggingface.co/anan19990108/yolov8s-cls-int8/resolve/main/onnx/model.onnx?download=true
- Modelo TFLite: https://huggingface.co/anan19990108/yolov8s-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN HTP: https://huggingface.co/anan19990108/yolov8s-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original YOLOv8s-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolov8s-cls-int8/tree/main/examples/rebuild
- Detalles de evaluación: https://huggingface.co/anan19990108/yolov8s-cls-int8/blob/main/evaluation/results.json
