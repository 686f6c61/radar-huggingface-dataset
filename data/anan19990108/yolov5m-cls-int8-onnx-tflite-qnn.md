# anan19990108/yolov5m-cls-int8-onnx-tflite-qnn

## Resumen

El repositorio `anan19990108/yolov5m-cls-int8-onnx-tflite-qnn` publica una versión cuantizada a INT8 del checkpoint oficial de clasificación de YOLOv5m (Ultralytics), que predice las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. El paquete incluye tres artefactos equivalentes: un modelo ONNX, un modelo TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN), todos de aproximadamente 12,6–12,7 MiB.

El objetivo es desplegar clasificación de imagen de baja latencia en hardware Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47.0), manteniendo la precisión del modelo FP32 original dentro de un margen inferior al punto porcentual. La normalización de ImageNet se ejecuta dentro del grafo INT8, de modo que la entrada es directamente un tensor de píxeles sin preprocesado externo.

Es relevante para desarrolladores que necesitan llevar un clasificador de imagen a producción en dispositivos edge con aceleración NPU, con artefactos listos para usar y una receta de reconstrucción reproducible. La licencia AGPL-3.0 y la ausencia de información sobre idiomas o contexto de texto lo sitúan como una pieza de visión por computador, no como un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5m en tarea de clasificación (CNN, checkpoint `yolov5m-cls.pt` v7.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ; receta de calibración determinista incluida) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12,67 MiB), TFLite (12,69 MiB), contexto QNN HTP compilado `context.bin` (12,64 MiB) |

## Arquitectura y entrenamiento

Se trata de una red convolucional YOLOv5m configurada para clasificación de imagen, derivada del checkpoint oficial `yolov5m-cls.pt` de Ultralytics v7.0. El modelo original se entrenó sobre ImageNet (1.000 clases) y este repositorio no reentrena los pesos: aplica transformaciones de grafo y cuantización post-entrenamiento (PTQ) a INT8 para generar los tres artefactos.

La cuantización se realizó con una receta de calibración determinista documentada en `examples/rebuild/README.md`, junto con los hashes del checkpoint en `config.json`. La normalización de ImageNet está integrada en el grafo INT8. Las diferencias de layout de entrada son explícitas: ONNX y el contexto nativo esperan RGB uint8 en formato NCHW, mientras que TFLite espera RGB int8 en NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado aguas arriba.

## Capacidades

- Clasificación de imagen en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto QNN HTP nativo.
- Normalización de ImageNet embebida en el grafo INT8, sin preprocesado externo.
- Ejemplos en Python para CPU (ONNX y TFLite) y para el backend HTP nativo en Linux AArch64.
- Salida de las cinco etiquetas y probabilidades con mayor puntuación en el ejemplo incluido.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Clasificación en dispositivos edge con NPU Qualcomm: el contexto `context.bin` se ejecuta sobre el backend HTP en Linux AArch64 (SoC ID 603, QAIRT 2.47.0) con latencias p95 de 1,06–2,97 ms por imagen, adecuado para pipelines de cámara en tiempo real.
- Moderación y etiquetado automático de imágenes en servidores: el modelo ONNX INT8 (12,67 MiB) se integra en servicios Python con ONNX Runtime y clasifica recortes de 224 × 224 sin dependencias pesadas.
- Aplicaciones móviles y embebidas con TFLite: el artefacto TFLite (12,69 MiB) con delegado QNN permite desplegar clasificación en Android/Linux con un tamaño de modelo reducido.
- Preetiquetado en pipelines de anotación: usar las probabilidades top-5 para acelerar el etiquetado humano de datasets de imagen antes de un entrenamiento supervisado.
- Filtrado rápido de contenido en cámaras de seguridad o IoT: la latencia sub-3 ms p95 en HTP permite descartar o priorizar fotogramas antes de enviarlos a un modelo mayor.
- Clasificación de productos o escenas en comercio minorista: recortes de 224 × 224 de estanterías o productos se clasifican con un modelo de 12 MiB desplegable en hardware de bajo consumo.
- Validación de pipelines de cuantización: el repositorio incluye la receta de reconstrucción y las auditorías de precisión, útil como referencia para comparar PTQ INT8 frente a FP32 en otros modelos.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 63,45% / 83,80% | 63,22% / 83,54% | 63,23% / 83,61% | 63,22% / 83,54% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 71,71% / 91,47% | 71,53% / 91,16% | 71,53% / 91,16% | 71,53% / 91,16% |
| ImageNetV2 TopImages, confirmación final disjunta | 3869 | 80,98% / 95,53% | 80,67% / 95,48% | 80,56% / 95,50% | 80,67% / 95,48% |

Latencia Linux de JPEG a top-5 p95 (medido el 2026-12-03; misma placa, entrada 224 × 224, afinidad de CPU, orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,647 ms | 1,702 ms | 3,22% |
| Delegado QNN de TFLite | 1,063 ms | 1,236 ms | 13,98% |
| QNN nativo | 2,967 ms | 3,225 ms | 7,98% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ `train400` por defecto de Qualcomm, reconstruido para la comparación. Los tiempos incluyen decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. El consumo de energía, térmico y de memoria no se midió. Estas mediciones no sustituyen al benchmark oficial de validación de ImageNet y el solapamiento con el conjunto de entrenamiento es desconocido.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo INT8 ocupa 12,6–12,7 MiB en disco; el consumo de memoria en ejecución no está medido en la información disponible.
- GPU recomendadas: no aplica; el paquete está orientado a NPU Qualcomm HTP (SoC ID 603, Linux AArch64, QAIRT 2.47.0). Los ejemplos ONNX y TFLite también se ejecutan en CPU.
- Cabe en cualquier GPU de consumo y en hardware embebido, dado el tamaño de 12 MiB, aunque no se proporcionan datos de rendimiento en GPU de consumo.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo mediante `examples/run-native.sh`, y ejecución en CPU con los ejemplos Python.
- Latencia estimada: p95 de 1,647 ms (ONNX QNN EP), 1,063 ms (TFLite QNN) y 2,967 ms (QNN nativo) en el hardware de referencia.
- Throughput: no disponible de forma explícita; con latencias p95 en torno a 1–3 ms por imagen se puede inferir un orden de cientos de imágenes por segundo, pero no se publica una cifra medida.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Precisión ImageNetV2 (Top-1/Top-5) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| yolov5m-cls INT8 (este repo) | 12,67 MiB | ONNX, TFLite, QNN | 63,22% / 83,54% (MatchedFrequency) | AGPL-3.0 | Hugging Face |
| yolov5m-cls FP32 (Ultralytics v7.0) | no disponible | PyTorch `.pt` | 63,45% / 83,80% (MatchedFrequency) | AGPL-3.0 | GitHub Ultralytics |
| Referencia PTQ train400 de Qualcomm | no disponible | contexto QNN | no disponible (solo se reporta latencia) | no disponible | no disponible |

No se dispone de comparativas con otros clasificadores cuantizados (por ejemplo, ResNet o EfficientNet en INT8) en la información proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir publicar el código fuente correspondiente. Revisar las condiciones de Ultralytics antes de uso comercial.
- Las mediciones de precisión se hicieron sobre subconjuntos de ImageNetV2, no sobre el conjunto oficial de validación de ImageNet; el solapamiento con el entrenamiento es desconocido.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV de Ultralytics, lo que puede introducir pequeñas diferencias respecto a evaluaciones previas.
- Los layouts de entrada son distintos entre runtimes (NCHW uint8 en ONNX/nativo, NHWC int8 en TFLite); un empaquetado incorrecto produce resultados erróneos.
- El contexto nativo está compilado para un SoC y versión de QAIRT concretos (SoC ID 603, QAIRT 2.47.0, Linux AArch64); no es portable a otros targets sin recompilar.
- No se han medido consumo energético, comportamiento térmico ni uso de memoria.
- El repositorio tiene 37 descargas y 0 likes, por lo que la validación comunitaria es mínima.
- Al ser un modelo de clasificación de imagen, no ofrece generación de texto, razonamiento ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5m-cls-int8-onnx-tflite-qnn
- Modelo ONNX: https://huggingface.co/anan19990108/yolov5m-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Modelo TFLite: https://huggingface.co/anan19990108/yolov5m-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/yolov5m-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Checkpoint original YOLOv5m-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
