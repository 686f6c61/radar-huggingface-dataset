# anan19990108/resnet50d-ra2-int8

## Resumen

`anan19990108/resnet50d-ra2-int8` es una versión cuantizada a INT8 del modelo de clasificación de imágenes `timm/resnet50d.ra2_in1k`, publicado por el usuario anan19990108. El modelo original es una ResNet-50 con variante "d" (deep stem) entrenada con el esquema de augmentación RA2 (RandAugment v2) sobre ImageNet-1k, y esta versión ofrece el mismo clasificador de 1.000 clases en tres formatos cuantizados: ONNX, TFLite y QNN context para aceleración en hardware Qualcomm.

La relevancia de esta ficha radica en que el paquete no solo redistribuye pesos INT8, sino que documenta con detalle la pérdida de precisión frente a FP32 en tres splits de ImageNetV2 y compara latencias p95 en el NPU HTP de un SoC QCS8550. Es un ejemplo poco habitual de model card con evaluación reproducible de artefactos desplegables en edge.

El modelo está pensado para inferencia de bajo consumo en dispositivos con NPU Qualcomm, aunque los ficheros ONNX y TFLite también funcionan en CPU con ONNX Runtime y LiteRT respectivamente. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50d (CNN con deep stem), variante RA2 de timm |
| Parámetros totales | no disponible en la información proporcionada (el repo ocupa 0,1 GB en INT8) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada 224x224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (tarea de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (24,83 MiB), TFLite (25,11 MiB), QNN context (24,71 MiB) |

## Arquitectura y entrenamiento

El modelo base `timm/resnet50d.ra2_in1k` es una ResNet-50 con stem "deep" (tres convoluciones 3x3 en lugar de la única 7x7 estándar) entrenada sobre ImageNet-1k con el pipeline de augmentación RA2 de timm. La versión publicada aquí cuantiza pesos y activaciones a 8 bits enteros (W8A8) y exporta el grafo a tres formatos: ONNX, TFLite y un contexto QNN para el HTP de Qualcomm.

La model card indica que el modelo incorpora la normalización dentro del grafo: la entrada es píxel RGB en bruto, con layout NCHW para ONNX y nativo, y NHWC con enteros con signo para TFLite. La calibración se realizó con un conjunto de 400 imágenes, y la cuantización se comparó contra una referencia reconstruida desde el mismo checkpoint con el pipeline por defecto W8A8 de Qualcomm AI Hub (que mantiene I/O en float, mientras que esta versión usa I/O en bytes). No se detalla el número de tokens ni el proceso de entrenamiento del modelo original más allá de la referencia a timm.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a partir de un recorte RGB de 224x224 píxeles.
- Inferencia en tres backends: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y QNN delegate en Linux) y QNN nativo sobre HTP.
- Normalización integrada en el grafo, lo que simplifica el pipeline de preprocesado (entrada en bytes RGB).
- Salida con Top-5 de IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- Compatibilidad verificada con QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el paquete QNN context está pensado para ejecutarse sobre el HTP de un QCS8550 con Linux aarch64, reduciendo la latencia p95 a 2,685 ms en el benchmark del autor.
- Sistemas de visión en tiempo real en cámaras IP o drones: con 224x224 de entrada y latencias p95 por debajo de 2 ms en NPU, el modelo puede procesar decenas de fotogramas por segundo en un SoC de bajo consumo.
- Etiquetado automático de catálogos de producto: las 1.000 clases de ImageNet cubren categorías genéricas de objetos, animales y escenas, útiles para triaje previo antes de un modelo más específico.
- Filtrado y moderación de contenido en pipelines de subida de imágenes: el clasificador puede descartar o marcar categorías sensibles antes de pasar a un modelo mayor.
- Prototipado en móvil con TFLite: el fichero de 25,11 MiB se integra en LiteRT para Android o Linux embebido con el delegate QNN, sin necesidad de servidor.
- Benchmarking de cuantización en pipelines de MLOps: al publicar precisión FP32 vs INT8 en tres splits de ImageNetV2 y latencias por runtime, sirve como referencia reproducible para comparar técnicas de cuantización en hardware Qualcomm.
- Clasificación por lotes en CPU con ONNX Runtime: el fichero ONNX de 24,83 MiB funciona en CPU sin NPU, adecuado para entornos sin acelerador dedicado.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilinear de 224 píxeles, mismo preprocesado para FP32 y las tres rutas INT8):

| Split | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 68,73% / 88,09% | 68,72% / 87,63% | 68,72% / 87,63% | 68,72% / 87,63% |
| disjoint | 3.902 | 76,76% / 94,23% | 76,65% / 94,13% | 76,65% / 94,13% | 76,65% / 94,13% |
| topimages-confirm | 3.869 | 84,52% / 97,39% | 84,29% / 97,29% | 84,29% / 97,29% | 84,29% / 97,29% |

La pérdida relativa de cada ruta INT8 respecto a FP32 está dentro de 1 punto porcentual. La model card advierte de que el preprocesado difiere de los benchmarks del paper y del publicador, y que el solapamiento con el pretraining es desconocido. No se midió la validación completa de ImageNet-1k.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5 (excluye I/O de fichero, carga y creación de contexto; 10 warmups y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,836 | 1,483 | 19,3% |
| tflite | 1,546 | 1,262 | 18,4% |
| nativo | 3,308 | 2,685 | 18,8% |

La referencia es una reconstrucción desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el mismo conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación mide artefactos desplegables con distintos presupuestos de optimización local, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 25 MiB de pesos por formato (ONNX 24,83 MiB, TFLite 25,11 MiB, QNN 24,71 MiB), más el buffer de activaciones de una imagen 224x224; cabe holgadamente en cualquier dispositivo.
- GPU/NPU recomendadas: NPU HTP de Qualcomm QCS8550 (verificado con QAIRT 2.47.0.260601114230); en CPU funciona con ONNX Runtime y LiteRT sin acelerador.
- Cabe en cualquier GPU consumer y en CPU de escritorio o embebida; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y QNN delegate), QNN nativo (`qnn-net-run` con `libQnnHtp.so` y librerías DSP del target).
- Latencia y throughput: p95 de 1,483 ms (ONNX), 1,262 ms (TFLite) y 2,685 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG y Top-5; el throughput no se reporta explícitamente, pero a esas latencias equivale a varios cientos de imágenes por segundo en el NPU.
- Entorno de referencia: Python 3.12 en host Linux para los ejemplos; el paquete nativo requiere Linux aarch64 en el target.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/resnet50d-ra2-int8` | ResNet-50d (INT8, repo 0,1 GB) | Imagen 224x224 RGB | ImageNetV2 mf Top-1 68,72% (INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| `timm/resnet50d.ra2_in1k` (base FP32) | ResNet-50d | Imagen 224x224 RGB | ImageNetV2 mf Top-1 68,73% (FP32) | Apache-2.0 | Hugging Face, safetensors |
| ResNet-50 estándar INT8 (p. ej. exportaciones de torchvision) | ResNet-50 | Imagen 224x224 RGB | no disponible en la información proporcionada | BSD/Apache según origen | Múltiples repositorios |

La comparativa directa más fiable es contra el modelo base FP32: la pérdida de precisión es inferior a 0,5 puntos porcentuales en Top-1 en los tres splits medidos, con una reducción de latencia p95 de entre el 18% y el 19% frente a la referencia W8A8 de Qualcomm AI Hub. No se dispone de datos de otros clasificadores INT8 comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de ImageNet-1k y del checkpoint original de timm; no se documenta análisis de sesgo en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar con confianza clases incorrectas en imágenes fuera de distribución; las probabilidades están cuantizadas a INT8 y no son calibradas como en FP32.
- Limitaciones de contexto o idioma: no hay componente textual; las etiquetas son las 1.000 clases de ImageNet-1k en inglés, sujetas a la licencia de WordNet (ver `THIRD_PARTY_LICENSES.txt`).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia que debe respetarse; se incluye fichero `NOTICE` de atribución.
- El preprocesado del benchmark difiere del usado en el paper y en el publicador, y el solapamiento con el pretraining es desconocido; la validación completa de ImageNet-1k no se midió.
- La ruta nativa QNN requiere librerías de runtime y DSP de Qualcomm suministradas por separado (`qnn-net-run`, `libQnnHtp.so`), no incluidas en el repositorio.
- La comparación de latencia frente a la referencia W8A8 de Qualcomm AI Hub no es una comparación de algoritmos de cuantización aislados, sino de artefactos con distintos presupuestos de optimización.
- El modelo está verificado en QCS8550 HTP con QAIRT 2.47.0.260601114230; otros SoC o versiones de QAIRT no están validados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet50d-ra2-int8
- Paquete completo (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet50d.ra2_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet50d.ra2_in1k/resolve/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b/model.safetensors
- README del modelo base: https://huggingface.co/timm/resnet50d.ra2_in1k/blob/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
