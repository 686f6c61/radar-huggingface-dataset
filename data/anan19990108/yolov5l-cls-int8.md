# anan19990108/yolov5l-cls-int8

## Resumen

YOLOv5l-cls-int8 es un paquete de despliegue del checkpoint oficial de clasificación de YOLOv5l (Ultralytics), convertido a cuantización INT8 y exportado a tres formatos de inferencia: ONNX, TFLite y un contexto nativo compilado para el backend HTP de Qualcomm (QNN). El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108 en Hugging Face bajo licencia AGPL-3.0.

La relevancia del paquete no está en el modelo en sí, sino en el pipeline de cuantización y despliegue: ofrece artefactos INT8 listos para ejecutarse en aceleradores Qualcomm (SoC ID 603, QAIRT 2.47.0) con latencias de inferencia en el rango de 1,4 a 3,5 ms p95 (JPEG a top-5) y una degradación de precisión inferior a un punto porcentual respecto a FP32 en las distribuciones evaluadas.

El repositorio ocupa 0,1 GB y contiene los pesos en tres formatos (aproximadamente 25,6 MiB cada uno), un `config.json` con etiquetas, preprocesado y layouts de tensores, ejemplos de ejecución en Python y scripts de reconstrucción del grafo y calibración determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5l en modo clasificación (backbone CSP + cabeza de clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization con receta de calibración determinista) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (25,78 MiB), TFLite (25,82 MiB), contexto QNN HTP compilado `context.bin` (25,61 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint oficial `yolov5l-cls.pt` de Ultralytics (release v7.0), una red convolucional de la familia YOLOv5 configurada para clasificación de ImageNet en lugar de detección. La entrada es un recorte RGB de 224 × 224 y la salida es un vector de 1.000 clases. Los detalles de entrenamiento original (número de tokens o épocas, composición del dataset, uso de RLHF) no están disponibles en la información proporcionada; se remite al repositorio de Ultralytics.

La contribución técnica del paquete es la cadena de cuantización y exportación: transformaciones de grafo sobre el checkpoint, calibración determinista para INT8 y generación de tres artefactos equivalentes. La normalización de ImageNet se ejecuta dentro del grafo INT8. Los layouts de tensores difieren por runtime: ONNX y el contexto nativo esperan uint8 RGB en formato NCHW; TFLite espera int8 RGB en NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV del pipeline original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes de 224 × 224.
- Inferencia INT8 con precisión prácticamente equivalente a FP32 (diferencia inferior a 1 punto porcentual en top-1 y top-5).
- Ejecución en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Preprocesado integrado: normalización de ImageNet dentro del grafo INT8.
- Ejemplos de uso en Python 3.12 que imprimen las cinco etiquetas y probabilidades más altas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con acelerador Qualcomm: el contexto nativo HTP permite ejecutar la inferencia en el DSP del SoC con latencias p95 de 3,5 ms, adecuado para aplicaciones embebidas con restricciones de consumo.
- Preetiquetado de datasets de imagen: usar el modelo INT8 para generar etiquetas top-1/top-5 sobre grandes colecciones de recortes y reducir el trabajo de anotación manual, con la ventaja de que la precisión INT8 está a menos de un punto de FP32.
- Filtrado y enrutado en pipelines de visión: clasificar recortes antes de pasarlos a modelos más costosos (detección, segmentación u OCR), aprovechando el throughput bajo (1,4 ms p95 en TFLite QNN).
- Moderación de contenido por categoría visual: clasificar imágenes entrantes en las 1.000 clases de ImageNet para aplicar políticas por categoría en servicios de subida de contenido.
- Validación de pipelines de cuantización: el paquete incluye scripts de reconstrucción y calibración determinista, útil como referencia para equipos que necesiten replicar el flujo PTQ sobre otros checkpoints.
- Benchmarking de runtimes en hardware Qualcomm: los artefactos y las mediciones publicadas (ONNX QNN EP, TFLite QNN delegate, QNN nativo) sirven para comparar el rendimiento de distintos caminos de despliegue sobre el mismo SoC.
- Búsqueda visual o indexación por categoría: generar embeddings de clase para organizar bibliotecas de imágenes por categoría ImageNet en aplicaciones móviles o embebidas.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos (medición del 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,76% / 85,77% | 65,68% / 85,42% | 65,60% / 85,46% | 65,68% / 85,42% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,63% / 92,36% | 74,88% / 92,26% | 74,63% / 92,41% | 74,88% / 92,26% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 83,33% / 96,67% | 83,10% / 96,74% | 83,28% / 96,72% | 83,10% / 96,74% |

Latencia en Linux (JPEG a top-5 p95, medición del 2026-12-03, 224 × 224, misma placa y afinidad de CPU, orden ABBABAAB, 10 calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95 por brazo):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,229 ms | 2,278 ms | 2,13% |
| TFLite QNN delegate | 1,420 ms | 1,624 ms | 12,54% |
| QNN nativo | 3,516 ms | 3,905 ms | 9,98% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparación. El solapamiento con el conjunto de entrenamiento es desconocido y estas mediciones no sustituyen el benchmark oficial de validación de ImageNet. No se han publicado resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; los artefactos INT8 ocupan aproximadamente 25,6 MiB cada uno y el modelo está pensado para ejecutarse en el DSP HTP de Qualcomm, no en GPU.
- GPU recomendadas: no disponibles; el paquete está orientado a aceleradores Qualcomm (SoC ID 603, QAIRT 2.47.0) y a CPU para los ejemplos en Python.
- Cabe en cualquier dispositivo con memoria suficiente para cargar 25,6 MiB de pesos; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y runtime nativo QNN HTP en Linux AArch64. No se documentan integraciones con vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput: p95 de 1,420 ms (TFLite QNN), 2,229 ms (ONNX QNN EP) y 3,516 ms (QNN nativo) de JPEG a top-5. Consumo, temperatura y uso de memoria no están medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión top-1 (ImageNetV2 MF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5l-cls-int8 (este) | no disponible | 224 × 224 | 65,68% (ONNX INT8) | AGPL-3.0 | ONNX, TFLite, contexto QNN |
| YOLOv5l-cls FP32 (checkpoint original) | no disponible | 224 × 224 | 65,76% | AGPL-3.0 | PyTorch (`.pt`) |
| Modelos de clasificación ImageNet de referencia (p. ej. ResNet, EfficientNet) | no disponible en la información | 224 × 224 | no disponible | variable | variable |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente a clasificación de imágenes de 224 × 224; no genera texto ni soporta tareas de lenguaje.
- El recorte con Pillow difiere del recorte legacy con OpenCV del pipeline original, lo que puede introducir diferencias de precisión respecto a evaluaciones previas.
- El solapamiento entre los subconjuntos de evaluación y el conjunto de entrenamiento es desconocido; las cifras no sustituyen el benchmark oficial de validación de ImageNet.
- Solo se han medido latencias en Linux AArch64 sobre hardware Qualcomm concreto (SoC ID 603, QAIRT 2.47.0); el rendimiento en otros dispositivos no está caracterizado.
- Consumo energético, temperatura y uso de memoria no están medidos.
- Licencia AGPL-3.0: el uso comercial requiere cumplir las obligaciones de copyleft de la AGPL, incluida la publicación del código fuente correspondiente en el caso de ofrecer el modelo como servicio en red. Ultralytics ofrece licencias comerciales alternativas.
- No se documentan sesgos específicos del modelo, pero al entrenarse sobre ImageNet hereda los sesgos de dicho dataset (representación desigual de categorías, etiquetas culturalmente sesgadas).
- Riesgo de confusión entre clases visualmente similares inherente a la tarea de clasificación de 1.000 clases.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5l-cls-int8
- Modelo ONNX: https://huggingface.co/anan19990108/yolov5l-cls-int8/resolve/main/onnx/model.onnx?download=true
- Modelo TFLite: https://huggingface.co/anan19990108/yolov5l-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN nativo: https://huggingface.co/anan19990108/yolov5l-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original YOLOv5l-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5l-cls.pt
- Repositorio Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: https://huggingface.co/anan19990108/yolov5l-cls-int8/blob/main/evaluation/results.json
- Ejemplo de reconstrucción: https://huggingface.co/anan19990108/yolov5l-cls-int8/blob/main/examples/rebuild/README.md
