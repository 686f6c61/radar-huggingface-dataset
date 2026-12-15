# anan19990108/yolov5s-cls-int8-onnx-tflite-qnn

## Resumen

`anan19990108/yolov5s-cls-int8-onnx-tflite-qnn` es un paquete de artefactos de inferencia derivado del checkpoint oficial de clasificación de YOLOv5s (Ultralytics v7.0), cuantizado a INT8 y exportado a tres formatos: ONNX, TFLite y un contexto HTP compilado para el backend QNN de Qualcomm. El modelo clasifica recortes RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet. Lo publica el usuario `anan19990108` en Hugging Face con licencia AGPL-3.0.

Su relevancia no está en la arquitectura, que es la red convolutional YOLOv5s ya conocida, sino en el empaquetado: incluye los ficheros cuantizados, un `config.json` con etiquetas, preprocesado y disposición de tensores, ejemplos de ejecución para CPU y para el acelerador HTP de Qualcomm, y mediciones de precisión y latencia sobre ImageNetV2 y sobre un SoC Qualcomm ID 603 (Linux AArch64, QAIRT 2.47.0). Cada artefacto pesa unos 5,4 MiB, lo que permite desplegar clasificación de imágenes en dispositivos edge con aceleración NPU.

El paquete está orientado a desarrolladores que necesitan un clasificador de 1.000 clases ya cuantizado y verificado, con recetas de reconstrucción reproducibles y sin dependencia de descargas adicionales de modelos de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLOv5s en modo clasificación (checkpoint `yolov5s-cls.pt` de Ultralytics v7.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-entrenamiento, calibración determinista incluida en el paquete) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (5,40 MiB), TFLite (5,40 MiB), contexto QNN HTP `context.bin` (5,38 MiB) |

## Arquitectura y entrenamiento

El modelo es la variante de clasificación de YOLOv5s: una CNN con backbone CSP y cabeza de clasificación que produce logits sobre 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224. El paquete no reentrena el modelo; parte del checkpoint oficial `yolov5s-cls.pt` y aplica transformaciones de grafo más una receta de calibración determinista para obtener los grafos INT8. La normalización de ImageNet se ejecuta dentro del grafo INT8.

Los detalles de entrenamiento original (número de épocas, composición del dataset, aumentos de datos) no se documentan en la model card; corresponden al checkpoint oficial de Ultralytics. La model card sí documenta el pipeline de cuantización: el ejemplo `examples/rebuild/README.md` contiene las transformaciones de grafo y la receta de calibración, y `config.json` incluye los hashes del checkpoint. Las disposiciones de tensor difieren entre runtimes: ONNX y el contexto nativo esperan RGB uint8 en formato NCHW, mientras que TFLite espera RGB int8 en formato NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado aguas arriba.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia cuantizada INT8 en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecución en CPU mediante los ejemplos en Python (ONNX y TFLite) y ejecución acelerada en HTP en Linux AArch64 con SoC Qualcomm ID 603.
- Salida de las cinco etiquetas y probabilidades con mayor puntuación mediante `examples/classify.py`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- Sin modo de visión generativo ni salida de texto libre; únicamente etiquetas y probabilidades.

## Casos de uso

- Clasificación en dispositivos edge con NPU Qualcomm: el contexto HTP compilado permite ejecutar la inferencia en el acelerador con latencias p95 por debajo de 3 ms (JPEG a top-5), adecuado para cámaras industriales o domóticas que filtran imágenes localmente sin enviar datos a la nube.
- Etiquetado automático de grandes volúmenes de imágenes: con 5,4 MiB por artefacto y precisión top-1 del 57,82 % en ImageNetV2 MatchedFrequency, sirve para preetiquetar datasets y reducir el trabajo manual antes de una revisión humana.
- Filtrado previo en pipelines de visión: clasificar recortes de 224 × 224 para descartar categorías irrelevantes antes de pasar a modelos más costosos (detección, segmentación o VLM).
- Aplicaciones móviles y embebidas con TFLite: el grafo int8 NHWC se integra en LiteRT con delegado QNN, útil para apps Android o Linux embebido que necesitan clasificación offline.
- Servicios de moderación o triaje de contenido: clasificación rápida de imágenes entrantes para enrutar a revisión humana o a modelos especializados según la categoría detectada.
- Validación de pipelines de cuantización: el paquete incluye mediciones de precisión FP32 frente a INT8 en tres distribuciones de ImageNetV2 y auditorías de precisión, lo que lo convierte en una referencia para comparar recetas de cuantización PTQ en hardware Qualcomm.
- Prototipado en CPU: los ejemplos con ONNX Runtime y TFLite permiten probar el modelo en un portátil sin NPU antes de desplegar en el SoC objetivo.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 58,22 % / 80,12 % | 57,82 % / 79,80 % | 57,92 % / 79,83 % | 57,82 % / 79,80 % |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 66,74 % / 88,36 % | 66,53 % / 87,70 % | 66,27 % / 87,78 % | 66,53 % / 87,70 % |
| ImageNetV2 TopImages, confirmación final disjunta | 3869 | 76,74 % / 94,11 % | 76,51 % / 93,95 % | 76,43 % / 93,85 % | 76,51 % / 93,95 % |

Latencia Linux (JPEG a top-5, p95; mediciones del 2026-12-03, 224 × 224, misma placa y afinidad de CPU, orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,265 ms | 1,315 ms | 3,79 % |
| TFLite QNN delegate | 0,874 ms | 1,036 ms | 15,65 % |
| QNN nativo | 2,546 ms | 2,752 ms | 7,47 % |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ train400 por defecto de Qualcomm, reconstruido para la comparación. Los tiempos incluyen decodificación JPEG en memoria, redimensionado y recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. La aritmética neuronal se ejecuta en HTP y el preprocesado JPEG y el ranking en el host. No hay mediciones de potencia, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada: no disponible. Los artefactos pesan 5,40 MiB (ONNX y TFLite) y 5,38 MiB (contexto QNN), por lo que la huella de memoria es mínima y cabe en cualquier dispositivo con unos pocos cientos de MiB libres.
- GPU recomendadas: no aplica para GPU de escritorio; el paquete está probado en CPU (ONNX Runtime y TFLite) y en el acelerador HTP de Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47.0).
- Cabe en GPU de consumo: no se han publicado pruebas en GPU de consumo; el caso de uso es CPU o NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo mediante `examples/run-native.sh`, y ejecución en CPU con los ejemplos de Python (Python 3.12).
- Latencia y throughput: p95 de JPEG a top-5 de 0,874 ms (TFLite QNN delegate), 1,265 ms (ONNX QNN EP) y 2,546 ms (QNN nativo) en el hardware Qualcomm probado. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión top-1 (ImageNetV2 MatchedFrequency) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (YOLOv5s-cls INT8) | no disponible | 224 × 224 RGB | 57,82 % (ONNX INT8); 58,22 % (FP32) | AGPL-3.0 | Hugging Face, 5,40 MiB por artefacto |
| YOLOv5s-cls FP32 oficial (Ultralytics v7.0) | no disponible | 224 × 224 RGB | 58,22 % en la evaluación del autor | AGPL-3.0 | GitHub Ultralytics |
| MobileNetV2 / MobileNetV3 (INT8 TFLite) | no disponible en esta ficha | 224 × 224 RGB | no disponible | Apache-2.0 (referencia) | TensorFlow Hub / Keras |
| ResNet-50 INT8 (ONNX) | no disponible en esta ficha | 224 × 224 RGB | no disponible | Apache-2.0 (referencia) | ONNX Model Zoo |

Los datos de los modelos alternativos no se han extraído de la información proporcionada; se listan únicamente como categorías comparables. No se dispone de comparativas directas publicadas en el paquete.

## Limitaciones y advertencias

- Las mediciones de precisión se han hecho sobre ImageNetV2 y subconjuntos disjuntos, no sobre la validación oficial de ImageNet; el propio autor advierte de que no reemplazan ese benchmark.
- El solapamiento con el conjunto de entrenamiento es desconocido.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado aguas arriba, lo que puede introducir diferencias menores frente a evaluaciones de referencia.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red requiere publicar el código fuente correspondiente o negociar una licencia con Ultralytics.
- El contexto QNN compilado está atado a un entorno concreto (Linux AArch64, SoC Qualcomm ID 603, QAIRT 2.47.0); no es portable a otros SoC ni versiones de runtime sin recompilar.
- No hay mediciones de potencia, temperatura ni memoria, lo que limita las estimaciones de consumo en producción.
- El modelo clasifica únicamente 1.000 clases de ImageNet; no detecta objetos, no localiza regiones y no genera texto.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint original de Ultralytics, no evaluado en la model card.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Solo se ha probado en CPU y en el HTP Qualcomm indicado; no hay validación en GPU de consumo ni en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLOv5s-cls (Ultralytics v7.0): https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Configuración y etiquetas: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn/blob/main/config.json
- Resultados de evaluación: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolov5s-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
