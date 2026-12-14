# anan19990108/yolov5x-cls-int8

## Resumen

YOLOv5x-cls-int8 es un paquete de inferencia cuantizado en INT8 del checkpoint de clasificación de YOLOv5x, publicado por el usuario anan19990108. No se trata de un modelo de lenguaje, sino de un clasificador de imágenes que predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. El paquete incluye tres artefactos listos para producción: un grafo ONNX, un modelo TFLite y un contexto compilado para el backend HTP de Qualcomm, todos derivados del mismo checkpoint oficial de Ultralytics.

La relevancia de esta ficha reside en su enfoque de despliegue en el borde (edge): los tres artefactos están optimizados para ejecutarse sobre la NPU HTP de SoCs Qualcomm en Linux AArch64, con latencias de pocos milisegundos por imagen. El autor documenta con detalle el proceso de cuantización, la receta de calibración determinista y las comprobaciones de precisión frente al modelo FP32, lo que lo convierte en un ejemplo útil de cómo empaquetar un clasificador visual para inferencia acelerada.

El modelo no incluye pesos en formato safetensors ni GGUF, no soporta texto ni conversación, y su licencia AGPL-3.0 impone obligaciones copyleft para uso en red. Toda la información técnica disponible proviene de la model card y de los ficheros de configuración referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5x en modo clasificación (backbone CSP + cabeza de clasificación) |
| Parametros totales | no disponible (repo de 0,1 GB; artefactos de ~46 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization con calibración determinista) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |

## Arquitectura y entrenamiento

El modelo es el checkpoint oficial `yolov5x-cls.pt` de Ultralytics (release v7.0) en su variante de clasificación, una red convolucional con backbone CSP y cabeza de clasificación que produce logits sobre las 1.000 clases de ImageNet. El autor no reentrena el modelo: parte del checkpoint FP32 y aplica transformaciones de grafo y una receta de calibración determinista para generar los artefactos INT8. La normalización de ImageNet se integra dentro del grafo cuantizado, de modo que la entrada es directamente RGB en uint8.

Los detalles de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no aplican a un clasificador visual y no se documentan en la model card. La innovación técnica destacable es el empaquetado multi-runtime: un mismo checkpoint exportado a ONNX, TFLite y contexto QNN HTP, con layouts de tensor distintos según runtime (NCHW uint8 para ONNX y nativo, NHWC int8 para TFLite) y una receta de calibración reproducible documentada en `examples/rebuild/README.md`. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV del upstream.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia cuantizada INT8 con precisión prácticamente idéntica al FP32 (dentro de un punto porcentual en Top-1 y Top-5).
- Ejecución en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y backend nativo QNN HTP.
- Aceleración en NPU HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0) en Linux AArch64.
- Ejemplo en Python que imprime las cinco etiquetas con mayor probabilidad.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general ni audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Qualcomm: el contexto compilado para HTP permite inferencia en pocos milisegundos por imagen, adecuado para cámaras y dispositivos IoT con SoC Qualcomm.
- Etiquetado automático de lotes de imágenes: el modelo ONNX puede ejecutarse en CPU o con QNN EP para preetiquetar datasets de ImageNet-like antes de revisión humana.
- Filtrado rápido de contenido visual: clasificación en tiempo real de fotogramas o imágenes entrantes para descartar o enrutar según categoría.
- Pipelines de visión en producción con requisitos de latencia estrictos: los tiempos p95 de 2,3 a 5,4 ms por imagen (según runtime) permiten procesar cientos de imágenes por segundo por instancia.
- Prototipado de aplicaciones móviles o embebidas: el artefacto TFLite con delegado QNN se integra en flujos LiteRT para Android/Linux.
- Validación de cadenas de cuantización: el paquete sirve como referencia reproducible para comparar precisión y latencia entre ONNX, TFLite y nativo sobre el mismo checkpoint.
- Benchmarking de hardware: comparación de rendimiento entre backends QNN sobre un mismo SoC con una carga de trabajo de clasificación estandarizada.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,90% / 86,76% | 66,80% / 86,51% | 66,87% / 86,39% | 66,80% / 86,51% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,30% / 92,95% | 74,24% / 92,52% | 74,35% / 92,57% | 74,24% / 92,52% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 83,33% / 96,48% | 83,10% / 96,33% | 83,07% / 96,43% | 83,10% / 96,33% |

Latencia en Linux (JPEG a top-5 p95, medido el 2026-12-03, misma placa y afinidad de CPU, 224 × 224, 10 calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 3,270 ms | 3,317 ms | 1,44% |
| TFLite QNN delegate | 2,314 ms | 2,484 ms | 6,86% |
| QNN nativo | 5,366 ms | 5,683 ms | 5,58% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparación. El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. No se midieron consumo, térmica ni memoria.

## Requisitos de hardware

- VRAM/RAM estimada: los artefactos pesan entre 46,37 y 46,58 MiB; el modelo requiere muy poca memoria, adecuado para dispositivos embebidos.
- GPU recomendadas: no aplica; el diseño está orientado a NPU HTP de Qualcomm (SoC ID 603) en Linux AArch64. El ONNX puede ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, cualquier GPU moderna puede ejecutar el grafo ONNX, aunque el objetivo del paquete es la NPU HTP.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, backend nativo QNN HTP (QAIRT 2.47.0), y ejecución en CPU mediante ONNX Runtime.
- Latencia y throughput: p95 de 2,314 ms (TFLite QNN), 3,270 ms (ONNX QNN EP) y 5,366 ms (nativo) por imagen JPEG en el hardware de referencia; el tiempo incluye decodificación JPEG en memoria, redimensionado, empaquetado, inferencia HTP y ranking.
- Requisitos de software: Python 3.12 para los ejemplos; QAIRT 2.47.0 para el contexto nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5x-cls-int8 (este) | no disponible | 224 × 224 RGB | Top-1 66,90% (FP32) / 66,80% (INT8) en ImageNetV2 MatchedFrequency | AGPL-3.0 | Hugging Face |
| YOLOv5x-cls (FP32, Ultralytics) | no disponible | 224 × 224 RGB | Top-1 ~66,9% en ImageNetV2 MatchedFrequency | AGPL-3.0 | GitHub Ultralytics |
| Otros clasificadores ImageNet cuantizados INT8 | no disponible | 224 × 224 | no disponible | variable | no disponible |

La comparación con alternativas de la misma categoría (ResNet, EfficientNet, ViT cuantizados) no está documentada en la información proporcionada; no se dispone de datos de benchmarks cruzados.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no procesa texto, audio ni vídeo de forma nativa.
- Solo reconoce las 1.000 clases de ImageNet; cualquier imagen fuera de ese vocabulario se asignará a la clase más cercana, con riesgo de error.
- El recorte con Pillow difiere del recorte legacy con OpenCV del upstream, lo que puede introducir pequeñas diferencias respecto a evaluaciones originales.
- El solapamiento del conjunto de evaluación con el de entrenamiento es desconocido; las cifras no sustituyen el benchmark oficial de ImageNet.
- La licencia AGPL-3.0 impone obligaciones copyleft, incluida la distribución del código fuente modificado y, en el caso de uso en red, la publicación del código correspondiente. Revisar la licencia de Ultralytics para uso comercial.
- El contexto nativo está compilado para un SoC Qualcomm concreto (ID 603) y QAIRT 2.47.0; no es portable a otro hardware sin recompilación.
- No se han medido consumo energético, comportamiento térmico ni uso de memoria.
- Riesgo de sesgo heredado del dataset ImageNet en las categorías predichas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov5x-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5x-cls-int8/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5x-cls-int8/resolve/main/tflite/model.tflite
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5x-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin
- Checkpoint original YOLOv5x-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5x-cls.pt
- Repositorio Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: https://huggingface.co/anan19990108/yolov5x-cls-int8/blob/main/evaluation/results.json
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolov5x-cls-int8/blob/main/examples/rebuild/README.md
