# anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn

## Resumen

ResNeXt50 32x4d INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/resnext50_32x4d.ra_in1k`, publicada por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en 1.000 clases de ImageNet y se distribuye en tres formatos listos para despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. Todos ellos usan pesos y activaciones de 8 bits y devuelven logits cuantizados (no probabilidades).

El interés de esta ficha radica en que el autor documenta un proceso de cuantización con corrección de sesgo del clasificador (INT32, ajustada sobre 400 imágenes de Imagenette sin usar etiquetas) y compara tanto la precisión frente al modelo FP32 original como la latencia frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub. Los resultados se miden sobre subconjuntos de ImageNetV2 y sobre un QCS8550 con QAIRT 2.47.0, lo que lo convierte en un artefacto orientado a despliegue en dispositivos edge con NPU Qualcomm, no a investigación.

El repositorio ocupa unos 0.1 GB y cada uno de los tres formatos pesa entre 24 y 25 MiB, lo que permite ejecutar inferencia en CPU, en LiteRT o en el HTP de un SoC móvil sin necesidad de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 32x4d (CNN con bloques de convolución agrupada, variante "ra" de timm) |
| Parámetros totales | no disponible (modelo base ResNeXt50 32x4d; el repo pesa 0.1 GB en total) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada fija 224x224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones, W8A8) con corrección de sesgo INT32 en el clasificador |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (24.41 MiB), TFLite (24.77 MiB), QNN context bin (25.12 MiB) |
| Modelo base | timm/resnext50_32x4d.ra_in1k |
| Pipeline | image-classification |
| Salida | logits cuantizados pre-Softmax (1.000 clases) |
| Normalización | incluida dentro del modelo |
| Entrada ONNX/nativo | RGB en NCHW, bytes sin procesar |
| Entrada TFLite | RGB en NHWC con signo |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNeXt-50 con cardinalidad 32 y ancho de grupo 4 (32x4d), en la variante "ra" (ReLU + average pooling) de la librería `timm`. La arquitectura original se entrenó sobre ImageNet-1k, pero esta publicación no aporta detalles sobre el dataset de preentrenamiento, el número de épocas ni el esquema de aumento de datos; esos datos pertenecen al checkpoint upstream `timm/resnext50_32x4d.ra_in1k`.

La contribución propia del autor es la cadena de cuantización: se parte del checkpoint original, se cuantiza a W8A8 con el conjunto de calibración de 400 imágenes ya existente y se añade un sesgo INT32 al clasificador final, ajustado emparejando logits FP32 y HTP sobre 400 imágenes de entrenamiento de Imagenette sin usar etiquetas. Los códigos de peso INT8 y las codificaciones internas de activación no se modifican. El artefacto también incorpora E/S de bytes (en lugar de tensores float en frontera), normalización interna y salida de logits, de modo que la comparación de latencia frente a la referencia de Qualcomm AI Hub mide despliegues completos, no solo algoritmos de cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Inferencia en tres backends: ONNX Runtime (CPU y QNN EP en Linux), LiteRT (CPU y delegado QNN en Linux) y ejecución nativa sobre QNN HTP.
- Normalización de entrada integrada en el grafo, de modo que se pueden pasar bytes RGB sin preprocesar.
- Salida de logits pre-Softmax en INT8, aptos para Top-1/Top-5 o para aplicar Softmax aguas abajo.
- Ejecución en dispositivos edge con NPU Qualcomm (probado en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos móviles o IoT: con 24-25 MiB por formato y latencias p95 de 1.3-2.9 ms en QCS8550, el modelo cabe en memoria y cumple presupuestos de tiempo por fotograma en un SoC con HTP Qualcomm.
- Etiquetado automático de catálogos de producto: se puede integrar en un pipeline de ingesta que recorta a 224x224 y obtiene Top-5 de clases ImageNet para preetiquetar y revisar manualmente solo los casos de baja confianza.
- Filtrado previo en cámaras de seguridad o domótica: clasificar recortes de detecciones (persona, vehículo, animal, objeto) antes de enviar eventos a un servidor, reduciendo ancho de banda y coste de cómputo en la nube.
- Prototipado rápido en CPU: la versión ONNX se ejecuta con ONNX Runtime en CPU sin GPU, útil para validar pipelines de visión en portátiles o servidores sin acelerador.
- Despliegue en NPU Qualcomm con QNN: el contexto nativo `context.bin` permite ejecutar la inferencia en el HTP de un QCS8550 usando `qnn-net-run` y las librerías de runtime de Qualcomm, sin pasar por ONNX o TFLite.
- Benchmarking de cuantización: al incluir referencia FP32, resultados en ImageNetV2 y comparación con la cuantización W8A8 por defecto de Qualcomm AI Hub, sirve como caso de estudio para evaluar el impacto de la corrección de sesgo del clasificador en modelos INT8.
- Clasificación offline en dispositivos Linux aarch64: la combinación de TFLite con delegado QNN y ONNX con QNN EP permite elegir backend según el runtime disponible en el firmware del dispositivo.

## Benchmarks y rendimiento

Precisión sobre subconjuntos de ImageNetV2 (recorte bilineal de 224 píxeles, subconjuntos congelados):

| Subconjunto ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| MatchedFrequency | 10000 | 67.77% / 87.27% | 67.66% / 87.18% | 67.66% / 87.18% | 67.66% / 87.18% |
| Threshold0.7 (subconjunto disjunto) | 3902 | 75.96% / 93.34% | 75.68% / 93.29% | 75.68% / 93.29% | 75.68% / 93.29% |
| TopImages (subconjunto de confirmación) | 3869 | 84.05% / 97.26% | 83.77% / 97.21% | 83.77% / 97.21% | 83.77% / 97.21% |

La pérdida relativa de Top-1 y Top-5 frente a FP32 se mantiene por debajo de 1 punto porcentual en los tres subconjuntos. No se midió la validación oficial completa de ImageNet-1k ni el solapamiento con el conjunto de preentrenamiento.

Latencia medida en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230. El tiempo extremo a extremo incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto. Diez calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por ejecución y brazo:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1.994 | 1.581 | 20.7% |
| tflite | 1.582 | 1.301 | 17.7% |
| nativo | 3.533 | 2.925 | 17.2% |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el mismo conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La precisión de la referencia se comprobó sobre 500 imágenes de diagnóstico, mientras que los conjuntos mayores anteriores comparan este modelo con FP32.

## Requisitos de hardware

- VRAM/almacenamiento: cada formato ocupa entre 24.41 y 25.12 MiB; el repositorio completo, unos 0.1 GB. No requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo está pensado para CPU, LiteRT y NPU Qualcomm HTP.
- Compatibilidad en GPU de consumo: no procede, pero al ser una CNN de ~25 MiB en INT8 puede ejecutarse en cualquier CPU moderna o en GPU integrada vía ONNX Runtime.
- Aceleradores probados: QCS8550 HTP con QAIRT 2.47.0.260601114230 sobre Linux aarch64.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT (CPU y delegado QNN), ejecución nativa con `qnn-net-run` y `libQnnHtp.so`.
- Latencia estimada: p95 de 1.581 ms (ONNX), 1.301 ms (TFLite) y 2.925 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5.
- Throughput: no disponible de forma explícita; con latencias p95 en torno a 1.3-2.9 ms por imagen en HTP, el orden de magnitud es de cientos de imágenes por segundo en ese SoC.
- Entorno de referencia: Python 3.12 en host Linux para los ejemplos de ONNX y TFLite; el runtime nativo QNN se suministra por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNeXt50 32x4d INT8 (este) | no disponible (base ResNeXt50 32x4d) | 224x224 RGB | 67.66% Top-1 en ImageNetV2 MatchedFrequency (INT8) | Apache-2.0 | Hugging Face, 3 formatos (ONNX, TFLite, QNN) |
| timm/resnext50_32x4d.ra_in1k (FP32) | no disponible | 224x224 RGB | 67.77% Top-1 en ImageNetV2 MatchedFrequency | Apache-2.0 | Hugging Face (checkpoint safetensors) |
| Referencia W8A8 Qualcomm AI Hub | no disponible | 224x224 RGB | no disponible en la información (precisión comprobada en 500 imágenes de diagnóstico) | no disponible | Reconstruida por el autor, no publicada por Qualcomm |

No se dispone de comparativas con otros clasificadores cuantizados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo clasifica exclusivamente en las 1.000 clases de ImageNet; no detecta objetos ni genera descripciones, y cualquier uso fuera de ese vocabulario requerirá reentrenamiento o cabecera nueva.
- La evaluación se realizó sobre subconjuntos de ImageNetV2, no sobre la validación oficial completa de ImageNet-1k; el rendimiento en dominios distintos (imágenes médicas, satelitales, industriales) no está medido.
- La cuantización INT8 introduce una pérdida de hasta 1 punto porcentual en Top-1 y Top-5 frente a FP32 en los subconjuntos evaluados; en dominios fuera de distribución la degradación podría ser mayor.
- La corrección de sesgo del clasificador se ajustó sobre 400 imágenes de Imagenette de entrenamiento; su generalización a otros dominios no está verificada.
- La salida son logits cuantizados pre-Softmax, no probabilidades; cualquier umbral de confianza debe calibrarse aguas abajo.
- El contexto QNN nativo está probado únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras versiones de runtime o SoC pueden requerir recompilación.
- El runtime nativo (`qnn-net-run`, `libQnnHtp.so` y librerías DSP) no se incluye en el repositorio y debe obtenerse por separado.
- La licencia Apache-2.0 cubre el artefacto, pero las etiquetas de ImageNet tienen su propia licencia recogida en `THIRD_PARTY_LICENSES.txt`; conviene revisarla antes de uso comercial.
- No se ha medido el solapamiento entre el conjunto de preentrenamiento del checkpoint original y los conjuntos de evaluación, por lo que las cifras de precisión podrían estar ligeramente optimistas.
- El repositorio tiene 0 likes y 53 descargas en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Modelo base (timm): https://huggingface.co/timm/resnext50_32x4d.ra_in1k
- Checkpoint original: https://huggingface.co/timm/resnext50_32x4d.ra_in1k/resolve/5f3db49db76b4ccb53aa11ad65f41647e8063426/model.safetensors
- README del modelo base (versión fijada): https://huggingface.co/timm/resnext50_32x4d.ra_in1k/blob/5f3db49db76b4ccb53aa11ad65f41647e8063426/README.md
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros (etiquetas): https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
- Contrato de tensores y decodificador: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- ImageNetV2 MatchedFrequency: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-matched-frequency.tar.gz
- ImageNetV2 Threshold0.7: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-threshold0.7.tar.gz
- ImageNetV2 TopImages: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-top-images.tar.gz
