# anan19990108/resnet18d-ra2-int8

## Resumen

`anan19990108/resnet18d-ra2-int8` es una versión cuantizada a INT8 de la red convolucional ResNet18d-Ra2 (checkpoint `timm/resnet18d.ra2_in1k`), publicada por el usuario anan19990108. El modelo clasifica recortes RGB de 224x224 píxeles en 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y contexto nativo QNN para el HTP de Qualcomm. La cuantización W8A8 (pesos y activaciones de 8 bits) reduce el peso de cada artefacto a unos 11 MiB, lo que lo hace adecuado para inferencia en el borde.

El interés principal está en la orientación a despliegue real: incluye normalización integrada, entrada de bytes RGB sin preprocesado externo, scripts de inferencia para CPU y para el acelerador HTP de QCS8550, y mediciones de precisión y latencia frente al modelo FP32 original. La pérdida de precisión reportada es inferior a un punto porcentual en los conjuntos de validación de ImageNetV2 evaluados, y la latencia p95 en el HTP se reduce entre un 21,5 % y un 30,8 % respecto a una referencia cuantizada con la configuración por defecto de Qualcomm AI Hub.

Es relevante para desarrolladores que necesitan un clasificador de imágenes compacto y portable en dispositivos con NPU Qualcomm o entornos embebidos Linux aarch64, con licencia Apache-2.0 y artefactos listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18d (CNN residual, variante "d" con deep stem de 3 convoluciones), receta Ra2 de timm |
| Parametros totales | no disponible (el checkpoint base ResNet18d tiene ~11,7 M en FP32; el artefacto INT8 pesa ~11,3 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés derivadas de WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (~11,27 MiB), TFLite (~11,33 MiB), QNN context.bin (~11,29 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet18d, una red convolucional residual de 18 capas con el "deep stem" característico de la variante `d` de timm (tres convoluciones en la etapa inicial en lugar de una). El checkpoint base `timm/resnet18d.ra2_in1k` fue entrenado con la receta Ra2 de timm sobre ImageNet-1k, que combina aumentos de datos agresivos, Random Erasing, mezcla de imágenes y regularización estocástica de profundidad. No se dispone de detalles adicionales sobre el número exacto de épocas, tokens o composición del dataset de entrenamiento en la información proporcionada.

La contribución de esta publicación es la cuantización a INT8 de pesos y activaciones con normalización integrada en el grafo, de modo que la entrada es directamente un tensor de bytes RGB (NCHW para ONNX y nativo, NHWC con signo para TFLite). Se generaron tres artefactos ejecutables de forma independiente y se validaron en el HTP de un QCS8550 con QAIRT 2.47.0.260601114230. La calibración de la cuantización se realizó con un conjunto de 400 imágenes; el modelo de referencia para comparar latencias se reconstruyó desde el mismo checkpoint con la configuración W8A8 por defecto de Qualcomm AI Hub.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite), y en NPU mediante el QNN EP o el delegado QNN de LiteRT.
- Ejecución nativa en Linux aarch64 sobre el HTP de Qualcomm (QCS8550 validado) con `qnn-net-run`.
- Normalización de entrada integrada: acepta bytes RGB crudos sin preprocesado externo.
- Devuelve las cinco clases principales con etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo cabe en ~11 MiB y se ejecuta en el HTP de un QCS8550 con latencia p95 inferior a 1 ms en ONNX/TFLite, adecuado para cámaras inteligentes o IoT con NPU Qualcomm.
- Filtrado previo en pipelines de visión: como primera etapa de un sistema mayor, descarta o etiqueta recortes antes de invocar modelos más pesados, reduciendo el coste computacional.
- Moderación de contenido basada en categorías de ImageNet: detección rápida de clases sensibles en flujos de subida de imágenes en servidores Linux aarch64.
- Aplicaciones móviles con LiteRT: el artefacto TFLite se integra en apps Android o Linux embebido mediante el delegado QNN, con entrada NHWC ya normalizada.
- Servicios de clasificación en CPU: el ONNX de 11 MiB se despliega con ONNX Runtime en contenedores ligeros sin GPU para volúmenes moderados de peticiones.
- Prototipado y validación de cuantización: sirve como referencia reproducible para comparar estrategias W8A8 en ResNet18d frente a la configuración por defecto de Qualcomm AI Hub.
- Indexado y etiquetado automático de catálogos de imágenes: clasificación masiva en lotes con coste energético bajo en hardware embebido.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma entrada para FP32 y las tres rutas INT8):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 59,24 % / 81,66 % | 59,09 % / 81,54 % | 59,09 % / 81,54 % | 59,09 % / 81,54 % |
| disjoint | 3.902 | 68,48 % / 89,72 % | 68,61 % / 89,70 % | 68,61 % / 89,70 % | 68,61 % / 89,70 % |
| topimages-confirm | 3.869 | 79,53 % / 95,37 % | 79,56 % / 95,45 % | 79,56 % / 95,45 % | 79,56 % / 95,45 % |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,291 | 0,894 | 30,8 % |
| tflite | 1,086 | 0,801 | 26,2 % |
| nativo | 2,730 | 2,141 | 21,5 % |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. No se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM/huella de memoria: ~11 MiB por artefacto INT8; en CPU o NPU la memoria de trabajo es mínima (decenas de MiB incluyendo buffers de inferencia).
- GPU: no requiere GPU; el modelo está pensado para CPU y NPU. No se han publicado requisitos para GPU dedicadas.
- Cabe en cualquier GPU de consumo y en hardware embebido; la ruta nativa requiere un SoC Qualcomm con HTP (validado en QCS8550).
- Despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y delegado QNN), `qnn-net-run` con QAIRT 2.47.0.260601114230 en Linux aarch64.
- Latencia: p95 de 0,80–0,89 ms en ONNX/TFLite y 2,14 ms en nativo sobre QCS8550 HTP (extremo a extremo, sin E/S de fichero ni carga de contexto).
- Entorno de referencia: Python 3.12 en host Linux; el paquete incluye `requirements.txt`, `examples/infer.py`, `examples/run-native.sh`, `config.json`, `assets/labels.json` y `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18d-ra2-int8 (este) | ~11,7 M (base FP32; INT8 ~11 MiB) | 224x224 RGB | ImageNetV2 mf 59,09 % Top-1 (INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| timm/resnet18d.ra2_in1k | ~11,7 M | 224x224 RGB | ImageNetV2 mf 59,24 % Top-1 (FP32) | Apache-2.0 | Hugging Face, safetensors |
| ResNet18 estándar (torchvision) | ~11,7 M | 224x224 RGB | no disponible en esta ficha | BSD-3-Clause | torchvision |
| MobileNetV3-Small | ~2,5 M | 224x224 RGB | no disponible en esta ficha | Apache-2.0 | torchvision, timm |

La comparativa se limita a modelos de la misma categoría (clasificadores CNN de ImageNet); no se dispone de datos de benchmarks de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; no es un modelo generalista ni detecta objetos con cajas.
- La precisión se midió en subconjuntos de ImageNetV2 con un preprocesado distinto al de los benchmarks publicados; el solapamiento con el entrenamiento es desconocido y no se evaluó la validación completa de ImageNet-1k.
- La cuantización INT8 introduce una pérdida pequeña (inferior a 1 punto porcentual en los conjuntos evaluados), pero puede degradar más en dominios fuera de distribución.
- La ruta nativa QNN está validada únicamente en QCS8550 con QAIRT 2.47.0.260601114230 y Linux aarch64; otras versiones de runtime o DSP pueden requerir recompilación del contexto.
- El paquete no incluye las librerías de runtime de Qualcomm (`qnn-net-run`, `libQnnHtp.so`, librerías DSP); deben obtenerse por separado.
- La entrada debe ser un recorte RGB de 224x224 ya normalizado según el contrato del tensor (NCHW para ONNX/nativo, NHWC con signo para TFLite); un preprocesado incorrecto degrada la precisión.
- Las etiquetas derivan de WordNet y su licencia se documenta en `THIRD_PARTY_LICENSES.txt`; el uso comercial está permitido por Apache-2.0, pero conviene revisar la atribución en `NOTICE`.
- No hay información sobre sesgos del modelo base más allá de los inherentes a ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet18d-ra2-int8
- Paquete de artefactos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet18d.ra2_in1k
- Checkpoint original: https://huggingface.co/timm/resnet18d.ra2_in1k/resolve/ad962375b19d6416bf7e99fbca25c9510a3d96c/model.safetensors
- README del modelo base (versión fijada): https://huggingface.co/timm/resnet18d.ra2_in1k/blob/ad962375b19d6416bf7e99fbca25c9510a3d96c/README.md
