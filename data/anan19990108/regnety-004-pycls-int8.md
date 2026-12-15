# anan19990108/regnety-004-pycls-int8

## Resumen

RegNetY-004-pycls INT8 es una versión cuantizada a 8 bits de `timm/regnety_004.pycls_in1k`, un clasificador de imágenes basado en la familia RegNetY (arquitectura de redes neuronales convolucionales con diseño de espacio de búsqueda de red) preentrenado en ImageNet-1k. El modelo recibe una única imagen RGB de 224x224 píxeles y la clasifica en una de las 1.000 clases de ImageNet. El autor, `anan19990108`, publica tres artefactos de despliegue (ONNX, TFLite y un contexto nativo QNN) bajo licencia MIT.

La relevancia de esta ficha reside en su enfoque en despliegue en el borde: los artefactos pesan entre 4,5 y 5,9 MiB, usan cuantización W8A8 (pesos y activaciones en 8 bits) e incluyen la normalización dentro del grafo. El paquete está orientado a ejecución en CPU (ONNX Runtime, LiteRT) y en el acelerador HTP de Qualcomm (QCS8550, Linux aarch64), con métricas de latencia medidas y comparadas frente a una referencia reconstruida.

Se trata de un modelo pequeño de clasificación de imágenes, no de un modelo de lenguaje: no tiene ventana de contexto, no genera texto ni soporta tool calling. Su interés es práctico para pipelines de visión en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red neuronal convolucional), variante 004 del espacio de diseño RegNet |
| Parametros totales | no disponible (el checkpoint base RegNetY-004 ronda los 2,7 M de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones en 8 bits) en ONNX, TFLite y QNN |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (4,50 MiB), TFLite (4,69 MiB), QNN context.bin (5,93 MiB) |

## Arquitectura y entrenamiento

El modelo base es `timm/regnety_004.pycls_in1k`, una RegNetY de la familia RegNet. Las RegNetY son redes convolucionales con bloques residuales y Squeeze-and-Excitation, diseñadas mediante un espacio de búsqueda parametrizado que permite escalar profundidad y anchura de forma sistemática. La variante 004 es la más pequeña de la familia. El checkpoint original se entrenó en ImageNet-1k con el pipeline de `timm` (`pycls_in1k`).

La innovación de esta publicación no está en la arquitectura sino en la cadena de cuantización y empaquetado: se generan tres artefactos INT8 independientes (ONNX, TFLite y QNN para HTP de Qualcomm) con normalización integrada en el grafo, entrada en bytes RGB crudos (NCHW para ONNX y nativo, NHWC con signo para TFLite) y salida de cinco clases con etiquetas y probabilidades cuantizadas. El autor indica que la cuantización se calibró con un conjunto de 400 imágenes y que la referencia de comparación se reconstruyó con la configuración W8A8 por defecto de Qualcomm AI Hub, no es un modelo publicado por Qualcomm. No se detalla el número de tokens ni datos de RLHF/DPO porque no aplica a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en el HTP de Qualcomm (QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230) mediante el contexto QNN incluido.
- Normalización de entrada integrada en el modelo (no requiere preprocesado externo de media/desviación).
- Salida con Top-5 de identificadores de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de visión más allá de la clasificación de una imagen fija.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles o embebidos: el artefacto TFLite de 4,69 MiB cabe en memoria de un teléfono o una placa Linux y se ejecuta con LiteRT en CPU, lo que permite etiquetar fotos localmente sin conexión.
- Inferencia en el borde con aceleración Qualcomm: el contexto QNN de 5,93 MiB está probado en el HTP del QCS8550 con latencias p95 de 1,2-2,6 ms, adecuado para cámaras industriales o robótica que necesitan clasificación en tiempo real.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a un modelo mayor, reduciendo coste computacional en servidores con CPU.
- Prototipado rápido de clasificadores: al incluir normalización y etiquetas en el paquete, se puede integrar en un script Python con `huggingface_hub` y `examples/infer.py` sin escribir preprocesado.
- Monitorización de calidad en líneas de producción: clasificar recortes de 224x224 de piezas o productos en categorías predefinidas en un host Linux aarch64 con QNN.
- Benchmarking de cuantización: el paquete incluye métricas de precisión y latencia comparadas con FP32 y con una referencia W8A8, útil para evaluar el impacto de la cuantización en un caso real.
- Aplicaciones de bajo consumo en Raspberry Pi o similares: el ONNX de 4,50 MiB se ejecuta con ONNX Runtime en CPU sin GPU.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 60,45% / 82,34% | 60,10% / 81,62% | 60,10% / 81,62% | 60,10% / 81,62% |
| disjoint | 3.902 | 68,61% / 89,98% | 67,94% / 89,62% | 67,94% / 89,62% | 67,94% / 89,62% |
| topimages-confirm | 3.869 | 79,81% / 95,37% | 79,48% / 95,22% | 79,48% / 95,22% | 79,48% / 95,22% |

La pérdida relativa de cada ruta INT8 frente a FP32 es inferior a 1 punto porcentual. El autor advierte que el preprocesado difiere de los benchmarks del paper y que el solapamiento con el preentrenamiento es desconocido; no se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), p95 en milisegundos, mediana de cuatro valores p95 por brazo, 10 calentamientos y 500 imágenes por ejecución, incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,694 | 1,280 | 24,4% |
| tflite | 1,450 | 1,209 | 16,6% |
| nativo | 3,215 | 2,576 | 19,9% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación mide artefactos desplegables con distintos presupuestos de optimización local, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; los artefactos ocupan entre 4,50 y 5,93 MiB en disco y una fracción similar en memoria. En CPU o NPU no se requiere VRAM dedicada.
- GPU recomendadas: no disponible; el paquete está orientado a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm (QCS8550). No se documenta ejecución en GPU NVIDIA o AMD.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU: el tamaño de 4-6 MiB es trivial para cualquier hardware moderno.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y QNN delegate en Linux), y ejecución nativa con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64. Los scripts de ejemplo requieren Python 3.12 en un host Linux.
- Latencia y throughput: p95 de 1,209 ms (TFLite), 1,280 ms (ONNX) y 2,576 ms (nativo) en QCS8550 HTP con el pipeline completo descrito; no se reporta throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión (ImageNetV2 mf Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetY-004-pycls INT8 (este) | no disponible (RegNetY-004 ~2,7 M) | 224x224 RGB | 60,10% (INT8) / 60,45% (FP32) | MIT | ONNX, TFLite, QNN |
| timm/regnety_004.pycls_in1k (FP32) | ~2,7 M | 224x224 RGB | 60,45% (FP32) | MIT | safetensors en Hugging Face |
| MobileNetV3-Small | ~2,5 M | 224x224 RGB | no disponible en la información proporcionada | Apache 2.0 (timm) | safetensors, ONNX, TFLite |
| EfficientNet-B0 | ~5,3 M | 224x224 RGB | no disponible en la información proporcionada | Apache 2.0 (timm) | safetensors, ONNX, TFLite |

La comparativa con MobileNetV3-Small y EfficientNet-B0 es cualitativa: no se dispone de sus métricas en ImageNetV2 en la información proporcionada, por lo que no se ofrecen números comparativos de precisión.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no es un modelo de propósito general ni un detector de objetos.
- La precisión se midió en ImageNetV2, no en la validación completa de ImageNet-1k; el autor indica que el preprocesado difiere de los benchmarks del paper y que el solapamiento con el preentrenamiento es desconocido.
- La comparación de latencia frente a la referencia W8A8 de Qualcomm AI Hub no aísla el algoritmo de cuantización, sino que compara artefactos con distintos presupuestos de optimización.
- El contexto QNN está probado únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras plataformas no están verificadas.
- La ejecución nativa requiere `RUNTIME_DIR` con `qnn-net-run`, `libQnnHtp.so` y librerías de runtime/DSP suministradas por separado.
- Los ejemplos requieren Python 3.12 en un host Linux; no se documenta soporte en Windows o macOS.
- Riesgo de sesgo heredado del preentrenamiento en ImageNet-1k (sesgos de representación de clases y dominios visuales).
- Licencia MIT: permite uso comercial, pero se debe conservar la atribución y las licencias de terceros incluidas en el paquete (`NOTICE`, `THIRD_PARTY_LICENSES.txt`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-004-pycls-int8
- Modelo base: https://huggingface.co/timm/regnety_004.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_004.pycls_in1k/resolve/9a992e3b1048eea5a20877cca4722720733c3dcc/model.safetensors
- README del modelo base (pinneado): https://huggingface.co/timm/regnety_004.pycls_in1k/blob/9a992e3b1048eea5a20877cca4722720733c3dcc/README.md
- Paquete de descarga (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn
- Licencia MIT: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/NOTICE
- Licencias de ejemplo y etiquetas: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/SHA256SUMS
- Detalles de evaluación: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/evaluation/results.json
- Contrato de tensores: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnety-004-pycls-int8/blob/main/assets/labels.json
