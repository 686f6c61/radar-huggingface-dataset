# anan19990108/yolov5n-cls-int8

## Resumen

YOLOv5n-cls-int8 es un paquete de modelos de clasificación de imágenes derivado del checkpoint oficial de clasificación YOLOv5n de Ultralytics, cuantizado a INT8 y distribuido en tres formatos: ONNX, TFLite y un contexto compilado para el HTP de Qualcomm (QNN). El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108 en Hugging Face.

El paquete está orientado a despliegue en dispositivos con aceleración NPU de Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64), con runtimes probados mediante ONNX Runtime QNN EP, el delegado QNN de LiteRT/TFLite y el backend nativo HTP. La cuantización INT8 se realiza dentro del grafo, incluyendo la normalización de ImageNet, de modo que la entrada es directamente uint8 RGB sin preprocesado externo de normalización.

Su relevancia práctica radica en que mantiene una precisión muy cercana a FP32 (dentro de un punto porcentual en Top-1 y Top-5 sobre ImageNetV2) con latencias de milisegundos en hardware Qualcomm, y en que publica la receta de transformación y calibración determinista para reproducir la cuantización bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5n en tarea de clasificación (derivada del checkpoint oficial yolov5n-cls.pt) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (ONNX, TFLite y contexto QNN nativo); referencia FP32 para comparación |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (2,55 MiB), TFLite (2,52 MiB), contexto QNN HTP compilado context.bin (2,54 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLOv5n adaptada a clasificación de imágenes, derivada del checkpoint oficial de Ultralytics `yolov5n-cls.pt` (release v7.0). No se trata de un transformer ni de un modelo de lenguaje: es un clasificador de 1.000 clases ImageNet que opera sobre recortes RGB de 224 × 224. La cuantización a INT8 se aplica sobre ese checkpoint mediante transformaciones de grafo y una receta de calibración determinista publicada en el repositorio (`examples/rebuild/README.md`), con los hashes del checkpoint incluidos en `config.json`.

Los detalles concretos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de técnicas de aumento o regularización, si hubo destilación) no están disponibles en la información proporcionada. La innovación destacable del paquete es de despliegue más que de entrenamiento: la normalización de ImageNet se integra dentro del grafo INT8, se ofrecen layouts específicos por runtime (uint8 RGB NCHW para ONNX y nativo, int8 RGB NHWC para TFLite) y se incluye un contexto QNN compilado para HTP en Linux AArch64 (SoC ID 603, QAIRT 2.47.0).

## Capacidades

- Clasificación de imágenes en 1.000 clases ImageNet a partir de un recorte RGB de 224 × 224.
- Inferencia cuantizada INT8 con precisión cercana a FP32 (diferencia inferior a un punto porcentual en Top-1 y Top-5).
- Ejecución en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y backend nativo QNN HTP.
- Preprocesado de normalización integrado en el grafo INT8 (entrada directa uint8 RGB).
- Script de ejemplo en Python que imprime las cinco etiquetas y probabilidades más altas.
- Flujo nativo con escritura de entrada RGB cruda y lectura de puntuaciones nativas (`rgb.raw`, `scores_native.raw`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificación en dispositivos móviles o embebidos con NPU Qualcomm: el contexto QNN compilado permite ejecutar la inferencia en el HTP con latencias p95 de 0,7 a 2,4 ms según runtime, adecuado para aplicaciones de cámara en tiempo real.
- Etiquetado automático de imágenes en pipelines de datos: el modelo puede preclasificar lotes de imágenes en las 1.000 clases ImageNet antes de una revisión humana, reduciendo el coste de anotación.
- Filtrado rápido de contenido visual: con latencias de milisegundos y un modelo de 2,5 MiB, es viable descartar o enrutar imágenes en un servicio de ingesta antes de modelos más costosos.
- Prototipado de visión en Linux AArch64: los ejemplos incluidos (`examples/classify.py` con `--runtime tflite` y el flujo nativo) permiten validar el despliegue en el SoC objetivo sin escribir código de integración desde cero.
- Benchmarking de cuantización y runtimes: el paquete publica métricas comparativas frente a una referencia PTQ train400 de Qualcomm, útil para evaluar el impacto de la cuantización INT8 en un pipeline propio.
- Clasificación en el borde sin conexión: al ser un modelo de 2,5 MiB con normalización integrada, puede embeberse en aplicaciones que no pueden enviar imágenes a la nube por privacidad o latencia.
- Componente de un sistema de búsqueda o recuperación visual: las etiquetas y probabilidades Top-5 pueden usarse como metadatos para indexar imágenes por categoría.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, medidos el 2026-12-10:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 50,54% / 74,16% | 50,21% / 73,71% | 50,27% / 73,75% | 50,21% / 73,71% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 59,76% / 83,06% | 59,23% / 82,37% | 59,25% / 82,34% | 59,23% / 82,37% |
| ImageNetV2 TopImages, confirmación disjunta final | 3869 | 71,44% / 91,26% | 70,66% / 90,70% | 70,79% / 90,93% | 70,66% / 90,70% |

Latencia Linux (JPEG a Top-5 p95, 2026-12-03, mismo checkpoint, placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución; mediana de cuatro mediciones p95 por brazo; incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia HTP y ranking):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,166 ms | 1,210 ms | 3,57% |
| TFLite QNN delegate | 0,725 ms | 0,916 ms | 20,86% |
| QNN nativo | 2,423 ms | 2,645 ms | 8,41% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ train400 por defecto de Qualcomm, reconstruido para la comparación. La precisión de la referencia se comprobó sobre el fixture de 500 imágenes de la medición de latencia. Consumo, temperatura y memoria no se midieron. Estas mediciones no sustituyen al benchmark oficial de validación de ImageNet.

## Requisitos de hardware

- VRAM/memoria: el modelo pesa entre 2,52 y 2,55 MiB en INT8; la memoria de trabajo es mínima, aunque no se publican cifras de memoria en ejecución.
- GPU/NPU recomendadas: el paquete está probado en NPU HTP de Qualcomm (SoC ID 603) con QAIRT 2.47.0 sobre Linux AArch64. Para el ejemplo en CPU se indica Python 3.12.
- GPU de consumo: no hay datos de ejecución en GPU de consumo; los runtimes documentados son QNN EP, delegado QNN de LiteRT y backend nativo HTP.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, y runtime QNN nativo (`examples/run-native.sh`). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia: p95 de 0,725 ms (TFLite QNN delegate), 1,166 ms (ONNX QNN EP) y 2,423 ms (QNN nativo) en el hardware de referencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Precisión publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5n-cls-int8 (este) | CNN clasificación, INT8 | 224 × 224 RGB | Top-1 50,21–70,79% / Top-5 73,71–90,93% según subconjunto ImageNetV2 | AGPL-3.0 | Hugging Face, ONNX/TFLite/QNN |
| YOLOv5n-cls FP32 (checkpoint oficial Ultralytics) | CNN clasificación, FP32 | 224 × 224 RGB | Top-1 50,54–71,44% / Top-5 74,16–91,26% en los mismos subconjuntos | AGPL-3.0 | GitHub Ultralytics (v7.0) |
| Referencia PTQ train400 de Qualcomm | CNN clasificación, INT8 | 224 × 224 RGB | Comprobada solo en el fixture de 500 imágenes de latencia | no disponible | no disponible (reconstruida para la comparación) |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de precisión se midieron sobre subconjuntos de ImageNetV2, no sobre la validación oficial de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido. Threshold0.7 y TopImages usan subconjuntos disjuntos fijos y el conjunto final de TopImages se evaluó después de que los dos primeros pasaran.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado por el modelo original, lo que puede introducir pequeñas diferencias de precisión frente a pipelines upstream.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; para uso comercial conviene revisar la licencia de Ultralytics.
- El modelo está probado específicamente en Linux AArch64 con SoC Qualcomm ID 603 y QAIRT 2.47.0; otros SoC, versiones de QAIRT u otros sistemas operativos no están validados en la documentación.
- No se midieron consumo energético, temperatura ni memoria en ejecución.
- No hay información sobre sesgos del modelo ni sobre su comportamiento fuera de las 1.000 clases ImageNet.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.
- El repositorio aparece con tamaño 0.0 GB y las descargas apuntan a una ruta de otro repositorio (`yolov5n-cls-int8-onnx-tflite-qnn`); conviene verificar la integridad de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5n-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLOv5n-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
