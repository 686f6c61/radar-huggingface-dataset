# anan19990108/resnet14t-c3-int8

## Resumen

`anan19990108/resnet14t-c3-int8` es una versión cuantizada a INT8 (pesos y activaciones de 8 bits) del clasificador de imágenes `timm/resnet14t.c3_in1k`, publicado por el usuario anan19990108. El modelo original es una ResNet de la familia "ResNet-T" (variante con stems y bloques optimizados del paquete `timm`) entrenada sobre ImageNet-1k para clasificar recortes RGB de 224x224 píxeles en 1.000 clases.

La relevancia de esta ficha no está en la arquitectura (un CNN clásico de hace años) sino en el empaquetado: se distribuye en tres formatos de despliegue en hardware de borde —ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm (QCS8550)— con un contrato de entrada/salida en bytes crudos y la normalización incorporada dentro del grafo. Está pensado para inferencia en dispositivos Linux aarch64 con NPU Qualcomm, no para servidores GPU.

El repositorio ocupa 0.0 GB según Hugging Face (los artefactos individuales rondan los 9,8 MiB cada uno) y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-T (CNN residual, familia `timm/resnet14t.c3_in1k`) |
| Parámetros totales | no disponible (no se indica en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada fija 224x224 RGB) |
| Tipos de cuantización | INT8 (W8A8: pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (9.78 MiB), TFLite (9.89 MiB), QNN context bin (9.81 MiB) |

## Arquitectura y entrenamiento

El modelo base es `timm/resnet14t.c3_in1k`, una ResNet de la colección ResNet-T de `timm` entrenada sobre ImageNet-1k con recortes de 224x224. La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino adicionales; esos datos corresponden al modelo original de `timm` y no se reproducen aquí.

La aportación de esta versión es la cuantización: se generan tres artefactos independientes con pesos y activaciones de 8 bits, todos con la normalización integrada en el grafo y con entrada en bytes RGB crudos (NCHW para ONNX y nativo, NHWC con signo para TFLite). Según el autor, los tres formatos se ejecutaron de forma independiente sobre el HTP de un QCS8550 con QAIRT 2.47.0.260601114230 y producen exactamente las mismas métricas de precisión entre sí, con una pérdida relativa inferior a 1 punto porcentual frente al modelo FP32.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en NPU Qualcomm HTP (QCS8550) mediante el contexto QNN nativo.
- Entrada en bytes crudos con normalización incluida, lo que simplifica el pipeline de preprocesado en dispositivos de borde.
- Salida con los cinco mejores IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Qualcomm: el contexto QNN nativo permite ejecutar la inferencia en el HTP de un QCS8550 con latencias p95 de 2,166 ms (fin a fin, incluyendo decodificación JPEG, recorte y Top-5), lo que lo hace adecuado para cámaras o sensores conectados.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar recortes antes de pasar a un modelo más pesado, aprovechando su tamaño reducido (~9,8 MiB) y su bajo coste computacional.
- Aplicaciones móviles Android con LiteRT: el artefacto TFLite (9.89 MiB) se integra con el delegado QNN en Linux y con CPU LiteRT en el resto de plataformas, útil para apps de reconocimiento de objetos genéricos.
- Servicios de moderación o etiquetado automático en CPU: el ONNX de 9.78 MiB se ejecuta en ONNX Runtime en CPU sin necesidad de GPU, adecuado para microservicios de bajo tráfico que etiquetan imágenes entrantes.
- Prototipado rápido de clasificadores: al estar cuantizado y con la normalización integrada, sirve como línea base de bajo coste para comparar contra modelos más grandes en tareas de clasificación genérica.
- Despliegue en sistemas embebidos Linux aarch64: el paquete incluye scripts de inferencia nativa (`examples/run-native.sh`) y decodificación de resultados, pensados para integrarse en imágenes de sistema con QAIRT disponible.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y las tres rutas INT8):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 57,89% / 79,74% | 57,63% / 79,56% | 57,63% / 79,56% | 57,63% / 79,56% |
| disjoint | 3.902 | 66,74% / 88,13% | 66,22% / 87,72% | 66,22% / 87,72% | 66,22% / 87,72% |
| topimages-confirm | 3.869 | 77,75% / 93,82% | 77,38% / 93,38% | 77,38% / 93,38% | 77,38% / 93,38% |

Latencia p95 medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto (10 warmups y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,324 | 0,945 | 28,6% |
| tflite | 1,149 | 0,882 | 23,3% |
| nativo | 2,743 | 2,166 | 21,0% |

La referencia se reconstruyó desde el mismo checkpoint con el W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La validación completa de ImageNet-1k no se midió y el solapamiento con el conjunto de preentrenamiento es desconocido.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU y NPU, no para GPU. El tamaño de los artefactos ronda los 9,8 MiB cada uno.
- GPU recomendadas: no disponible; no se documenta ejecución en GPU.
- Consumer GPU: no aplica; el despliegue objetivo es CPU (ONNX Runtime, LiteRT) y NPU Qualcomm HTP.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), QNN nativo en QCS8550 HTP con QAIRT 2.47.0.260601114230. El autor indica Python 3.12 sobre host Linux para los ejemplos.
- Latencia y throughput: p95 de 0,882 ms (TFLite), 0,945 ms (ONNX) y 2,166 ms (nativo) en QCS8550 HTP, según la tabla anterior. No se reporta throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/resnet14t-c3-int8` | no disponible | no aplica (imagen 224x224) | 57,63% Top-1 en ImageNetV2 mf (INT8) | Apache-2.0 | Hugging Face (83 descargas) |
| `timm/resnet14t.c3_in1k` (FP32) | no disponible | no aplica (imagen 224x224) | 57,89% Top-1 en ImageNetV2 mf (FP32) | Apache-2.0 | Hugging Face |
| Referencia W8A8 de Qualcomm AI Hub | no disponible | no aplica (imagen 224x224) | no disponible (solo comprobada en 500 imágenes de diagnóstico) | no disponible | no publicada |

No se han identificado en la información disponible otros modelos cuantizados a INT8 de la misma familia ResNet-T para comparar directamente.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet-1k; no es un modelo de propósito general ni detecta objetos fuera de ese vocabulario.
- La entrada está fijada a 224x224 RGB; cualquier otra resolución requiere recorte y redimensionado previos.
- El preprocesado usado en la evaluación difiere del de los benchmarks del publicador y del paper; el solapamiento con el conjunto de preentrenamiento es desconocido, por lo que las cifras de precisión no son directamente comparables con las publicadas para el modelo base.
- No se midió la validación completa de ImageNet-1k; las métricas provienen de subconjuntos de ImageNetV2.
- La ruta nativa QNN requiere el runtime y las librerías DSP de Qualcomm (`qnn-net-run`, `libQnnHtp.so`) suministradas por separado, y está probada solo en QCS8550 con QAIRT 2.47.0.260601114230.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas de WordNet tienen su propia licencia (`THIRD_PARTY_LICENSES.txt`), que debe revisarse antes de uso comercial.
- El modelo no tiene componente lingüístico ni capacidades de razonamiento; no debe evaluarse con criterios de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet14t-c3-int8
- Modelo base: https://huggingface.co/timm/resnet14t.c3_in1k
- Checkpoint original: https://huggingface.co/timm/resnet14t.c3_in1k/resolve/15ea3e684c1f0556386e3164b03eb789d0e856f2/model.safetensors
- ONNX: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- TFLite: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- QNN context: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/LICENSE
