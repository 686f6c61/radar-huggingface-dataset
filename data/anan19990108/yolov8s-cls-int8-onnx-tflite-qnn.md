# anan19990108/yolov8s-cls-int8-onnx-tflite-qnn

## Resumen

El paquete `anan19990108/yolov8s-cls-int8-onnx-tflite-qnn` es una distribución cuantizada a INT8 del checkpoint oficial de clasificación YOLOv8s de Ultralytics, orientada a despliegue en dispositivos con aceleración Qualcomm. Incluye tres artefactos equivalentes: un grafo ONNX, un modelo TFLite y un contexto nativo compilado para el backend HTP (Hexagon Tensor Processor) de Qualcomm, todos capaces de predecir las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles.

El modelo resuelve el problema de llevar un clasificador de imágenes compacto a hardware móvil y de borde con latencias por debajo del milisegundo en la fase de inferencia sobre HTP. La relevancia actual radica en que ofrece una receta reproducible de cuantización PTQ (post-training quantization) con calibración determinista, junto con métricas de precisión y latencia medidas sobre subconjuntos disjuntos de ImageNetV2, lo que permite auditar la pérdida de precisión frente al modelo FP32 original.

El repositorio tiene un tamaño declarado de 0,0 GB y cada artefacto pesa aproximadamente 6,26 MiB, lo que confirma que se trata de un modelo pequeño pensado para integración embebida y no para servidores de altas prestaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (YOLOv8s-cls, familia Ultralytics YOLOv8) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantización | INT8 (PTQ con calibración determinista) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite y contexto QNN nativo (`context.bin`) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint oficial `yolov8s-cls.pt` de Ultralytics (versión 8.4.0). La arquitectura es una red convolucional de clasificación de la familia YOLOv8 en su variante "s" (small), que procesa una entrada RGB de 224 × 224 y produce logits sobre las 1.000 clases de ImageNet. No se dispone de información sobre el número exacto de parámetros ni sobre el detalle de capas en la documentación proporcionada.

El proceso de cuantización a INT8 se realizó mediante PTQ con una receta de calibración determinista documentada en `examples/rebuild/README.md`, que incluye las transformaciones de grafo aplicadas y los hashes del checkpoint en `config.json`. El paquete también incluye un contexto nativo compilado para el backend QNN HTP (Qualcomm SoC ID 603, QAIRT 2.47.0, Linux AArch64), lo que permite ejecutar la inferencia directamente sobre el acelerador Hexagon sin pasar por el runtime de ONNX o TFLite.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes distintos: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecución en CPU mediante los ejemplos Python incluidos (ONNX y TFLite), útil para validación y desarrollo.
- Ejecución acelerada en hardware Qualcomm (HTP) con latencias de inferencia por debajo del milisegundo.
- Salida de las cinco etiquetas con mayor probabilidad junto con sus puntuaciones.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el modelo puede integrarse en aplicaciones Android o Linux embebido con SoC Qualcomm para clasificar fotos en tiempo real, aprovechando el contexto QNN nativo y latencias p95 inferiores a 1 ms en el runtime TFLite.
- Etiquetado automático de catálogos de producto: útil para preprocesar grandes volúmenes de imágenes en pipelines de e-commerce, asignando categorías ImageNet como paso previo a un clasificador específico de dominio.
- Filtrado y moderación de contenido visual: como primer nivel de triaje en sistemas que necesitan descartar o enrutar imágenes antes de modelos más costosos, gracias a su reducido tamaño (6,26 MiB) y bajo coste computacional.
- Sistemas de visión en robótica o drones: la combinación de tamaño reducido y ejecución sobre HTP permite clasificar escenas o objetos en plataformas con presupuesto energético limitado.
- Validación de pipelines de cuantización: el paquete sirve como referencia reproducible para equipos que quieran auditar la pérdida de precisión de sus propias recetas PTQ frente a un baseline FP32 documentado.
- Prototipado de aplicaciones de visión en Python: los ejemplos incluidos (`examples/classify.py`) permiten ejecutar el modelo en CPU con ONNX o TFLite para pruebas rápidas antes de desplegar en hardware Qualcomm.
- Benchmarking de runtimes: las mediciones de latencia comparadas entre ONNX QNN EP, TFLite QNN delegate y QNN nativo permiten evaluar qué runtime conviene en un SoC concreto.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, comparando FP32 con cada runtime INT8:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 61,05 % / 82,95 % | 60,37 % / 82,17 % | 60,52 % / 82,28 % | 60,37 % / 82,17 % |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 70,22 % / 90,42 % | 70,19 % / 89,42 % | 70,07 % / 89,65 % | 70,19 % / 89,42 % |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 79,14 % / 95,66 % | 78,75 % / 95,32 % | 78,73 % / 95,32 % | 78,75 % / 95,32 % |

Latencia en Linux (JPEG a top-5, p95, mediana de cuatro mediciones por brazo, 500 imágenes por ejecución, 10 warmups, orden ABBABAAB):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,817 ms | 0,973 ms | 16,06 % |
| TFLite QNN delegate | 0,763 ms | 0,841 ms | 9,21 % |
| QNN nativo | 2,095 ms | 2,379 ms | 11,93 % |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparación. Las mediciones incluyen decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lectura de ficheros e inicialización. El consumo de energía, la temperatura y el uso de memoria no se han medido.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa 6,26 MiB por artefacto, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el caso de uso principal es hardware Qualcomm con HTP (SoC ID 603, QAIRT 2.47.0, Linux AArch64). En CPU se ejecuta mediante los ejemplos Python con ONNX Runtime o LiteRT/TFLite.
- Cabe en GPU consumer: sí, dado su tamaño reducido, aunque no es el objetivo del paquete.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, contexto nativo QNN HTP y ejecución en CPU con los ejemplos Python incluidos.
- Latencia y throughput: p95 de 0,763 ms (TFLite QNN), 0,817 ms (ONNX QNN EP) y 2,095 ms (QNN nativo) en el hardware de referencia; throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| yolov8s-cls-int8 (este paquete) | no disponible | 224 × 224 RGB | AGPL-3.0 | ONNX, TFLite, QNN | INT8, orientado a HTP Qualcomm |
| YOLOv8s-cls oficial (FP32) | no disponible | 224 × 224 RGB | AGPL-3.0 | PyTorch (`.pt`) | Baseline sin cuantizar del que deriva |
| Otros clasificadores ImageNet cuantizados (p. ej. MobileNetV3, EfficientNet-Lite) | no disponible | 224 × 224 RGB | variable | TFLite, ONNX | No se dispone de comparación directa en la información proporcionada |

No se han publicado en la información disponible comparativas directas con modelos alternativos de la misma categoría; la única referencia interna es el checkpoint FP32 original y la cuantización PTQ por defecto de Qualcomm.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el código y las modificaciones derivadas; para uso comercial propietario es necesario revisar las condiciones de Ultralytics y considerar una licencia comercial.
- La superposición con el conjunto de entrenamiento de ImageNet es desconocida, por lo que las métricas de precisión sobre ImageNetV2 no sustituyen al benchmark oficial de validación de ImageNet.
- Las mediciones de precisión se realizaron sobre subconjuntos fijos y disjuntos de ImageNetV2; el subconjunto TopImages se evaluó después de que los dos anteriores pasaran, lo que introduce un sesgo de selección.
- Las mediciones de latencia corresponden a un hardware concreto (SoC Qualcomm ID 603, QAIRT 2.47.0, Linux AArch64) y no son extrapolables a otras plataformas.
- No se han medido consumo energético, temperatura ni uso de memoria.
- El modelo está limitado a clasificación de imágenes con entrada fija de 224 × 224 RGB; no admite otras resoluciones ni tareas como detección o segmentación.
- El riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de la distribución de ImageNet.
- El contexto QNN nativo está compilado para una versión concreta de QAIRT y un SoC concreto; no es portable a otras versiones sin recompilación.
- No se dispone de información sobre sesgos del modelo más allá de los inherentes al conjunto de entrenamiento de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn
- Checkpoint oficial de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Receta de reconstrucción y calibración: `examples/rebuild/README.md` (incluido en el repositorio)
- Detalles de evaluación y checksums: `evaluation/results.json` (incluido en el repositorio)
