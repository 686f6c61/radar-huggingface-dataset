# anan19990108/resnext50-32x4d-ra-int8

## Resumen

ResNeXt50 32x4d RA INT8 es una version cuantizada a 8 bits del clasificador de imagenes `timm/resnext50_32x4d.ra_in1k`, publicado por el usuario anan19990108. El modelo original es una red convolucional ResNeXt con 32 grupos y ancho 4d, entrenada con recetas de aumento de datos tipo RandAugment sobre ImageNet-1k, y clasifica recortes RGB de 224x224 en 1.000 clases. Esta version empaqueta los pesos y activaciones en INT8 y ofrece tres formatos listos para despliegue en borde: ONNX, TFLite y un contexto QNN para el HTP de Qualcomm.

El artefacto incorpora mejoras de despliegue sobre una cuantizacion W8A8 estandar: E/S en bytes, normalizacion integrada en el modelo, salida de logits pre-Softmax y una correccion de sesgo del clasificador en INT32 ajustada sin etiquetas sobre 400 imagenes de Imagenette. El paquete ocupa unos 0,1 GB y cada formato pesa entre 24 y 25 MiB, lo que lo hace adecuado para inferencia en dispositivos moviles y SoCs Qualcomm.

Es relevante para desarrolladores que necesitan un clasificador de imagenes compacto y cuantizado con perdida de precision inferior a 1 punto porcentual respecto al modelo FP32, con soporte verificado en ONNX Runtime, LiteRT (TFLite) y el acelerador HTP de QCS8550. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 (32x4d) convolucional, backbone `timm/resnext50_32x4d.ra_in1k` |
| Parametros totales | no disponible (el checkpoint cuantizado pesa 24,41 MiB en ONNX, 24,77 MiB en TFLite y 25,12 MiB en QNN) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) con correccion de sesgo del clasificador en INT32 |
| Idiomas soportados | no disponible (clasificacion de imagenes en 1.000 clases de ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), QNN context (binario para HTP) |

## Arquitectura y entrenamiento

La red base es un ResNeXt-50 con cardinalidad 32 y ancho de rama 4d, una CNN residual con bloques de convolucion agrupada. El modelo original `timm/resnext50_32x4d.ra_in1k` se entreno sobre ImageNet-1k con recetas de aumento de datos RandAugment y regularizacion asociadas a la familia `ra_in1k` de timm. No se dispone de detalles adicionales sobre el numero exacto de epocas, tokens o composicion del dataset en la informacion proporcionada.

La cuantizacion se realizo en formato W8A8 (8 bits en pesos y activaciones) y se comparo frente a una referencia reconstruida desde el mismo checkpoint con el flujo por defecto de Qualcomm AI Hub y un conjunto de calibracion de 400 imagenes. Sobre esa base, este artefacto anade E/S en bytes, normalizacion interna, salida de logits y una correccion de sesgo del clasificador en INT32 ajustada a partir de pares de logits FP32/HTP sobre 400 imagenes de entrenamiento de Imagenette, sin usar etiquetas. Los codigos de pesos INT8 y las codificaciones internas de activacion no se modifican.

## Capacidades

- Clasificacion de imagenes RGB de 224x224 en 1.000 clases de ImageNet-1k.
- Inferencia cuantizada INT8 con salida de logits pre-Softmax (no probabilidades).
- Normalizacion integrada en el modelo: se alimentan bytes RGB en bruto (NCHW para ONNX/nativo, NHWC con signo para TFLite).
- Ejecucion en CPU mediante ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm mediante QNN.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en dispositivos moviles: el modelo cabe en 24-25 MiB y se ejecuta en CPU o en el HTP de Qualcomm, por lo que puede integrarse en aplicaciones Android o Linux embebido para etiquetar fotos localmente sin conexion.
- Moderacion de contenido visual en el borde: al clasificar en 1.000 clases de ImageNet, puede filtrar categorias sensibles en camaras o gateways antes de enviar imagenes a la nube, reduciendo ancho de banda y latencia.
- Automatizacion de inventario y retail: clasificacion de productos o categorias visuales en lineas de produccion o terminales de tienda usando el formato QNN sobre SoCs Qualcomm con HTP.
- Pipelines de vision en robotica y drones: el bajo coste computacional (p95 de 1,3-2,9 ms en QCS8550 segun runtime) permite clasificacion por fotograma en tiempo real sobre hardware embebido.
- Etiquetado previo en datasets: uso como clasificador rapido para pre-anotar grandes volumenes de imagenes antes de revision humana, aprovechando la salida de logits para umbralizar confianza.
- Prototipado en CPU con ONNX Runtime o LiteRT: el paquete incluye scripts de ejemplo (`examples/infer.py`) para validar el modelo en un host Linux con Python 3.12 antes de desplegarlo en el dispositivo objetivo.
- Aceleracion en SoCs Qualcomm: el contexto QNN precompilado para QCS8550 HTP con QAIRT 2.47.0 permite desplegar inferencia nativa sin recompilar el grafo.

## Benchmarks y rendimiento

Resultados de precision sobre subconjuntos de ImageNetV2 (recorte bilineal de 224 pixeles, subconjuntos congelados):

| Subconjunto ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| MatchedFrequency | 10000 | 67,77% / 87,27% | 67,66% / 87,18% | 67,66% / 87,18% | 67,66% / 87,18% |
| Threshold0.7 (subconjunto disjunto) | 3902 | 75,96% / 93,34% | 75,68% / 93,29% | 75,68% / 93,29% | 75,68% / 93,29% |
| TopImages (subconjunto de confirmacion) | 3869 | 84,05% / 97,26% | 83,77% / 97,21% | 83,77% / 97,21% | 83,77% / 97,21% |

La perdida relativa de Top-1 y Top-5 respecto a FP32 es inferior a 1 punto porcentual en todos los subconjuntos. No se midio la validacion oficial completa de ImageNet-1k ni el solapamiento con el pretraining.

Latencia end-to-end en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto. Diez calentamientos y 500 imagenes por ejecucion, orden ABBABAAB, mediana de cuatro valores p95 por brazo:

| Runtime | p95 referencia por defecto (ms) | p95 este modelo (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,994 | 1,581 | 20,7% |
| tflite | 1,582 | 1,301 | 17,7% |
| nativo | 3,533 | 2,925 | 17,2% |

La referencia se reconstruyo desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La comparacion mide despliegues completos, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo pesa entre 24,41 y 25,12 MiB por formato, por lo que cabe holgadamente en memoria de dispositivos moviles y embebidos; no se especifica un requisito minimo de VRAM.
- GPU recomendadas: no aplica GPU de escritorio; el objetivo principal es el HTP de Qualcomm (probado en QCS8550) y CPU para ONNX Runtime y LiteRT.
- Cabe en hardware consumer: si, en cualquier dispositivo con al menos ~30 MiB libres para pesos y buffers de activacion; se ha probado en QCS8550 HTP y en CPU Linux.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecucion nativa con `qnn-net-run` y `libQnnHtp.so` en el objetivo (QAIRT 2.47.0.260601114230).
- Latencia y throughput: p95 de 1,581 ms (ONNX), 1,301 ms (TFLite) y 2,925 ms (nativo) en QCS8550 HTP con el pipeline completo de decodificacion y Top-5. El throughput no se reporta de forma explicita, pero la latencia por imagen es compatible con decenas o cientos de imagenes por segundo en ese SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNeXt50 32x4d RA INT8 (este) | no disponible (24-25 MiB cuantizado) | 224x224 RGB, 1.000 clases | no aplica | Apache-2.0 | ONNX, TFLite, QNN |
| `timm/resnext50_32x4d.ra_in1k` (FP32) | no disponible | 224x224 RGB, 1.000 clases | no aplica | Apache-2.0 | safetensors via timm |
| Otras CNN cuantizadas INT8 de ImageNet (p. ej. MobileNetV3, EfficientNet-Lite) | no disponible en la informacion proporcionada | 224x224 RGB, 1.000 clases | no aplica | variable | variable |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de vision puro: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La salida son logits pre-Softmax, no probabilidades; es necesario aplicar Softmax o un umbral adecuado en el pipeline.
- La evaluacion se realizo sobre subconjuntos de ImageNetV2, no sobre la validacion oficial completa de ImageNet-1k; los numeros pueden no ser directamente comparables con los reportados por timm para el modelo FP32.
- La correccion de sesgo del clasificador se ajusto sobre 400 imagenes de Imagenette sin etiquetas; puede introducir sesgos especificos de ese dominio.
- El contexto QNN esta compilado para QCS8550 HTP con QAIRT 2.47.0.260601114230 y Linux aarch64; no es portable a otros SoCs o versiones de runtime sin recompilacion.
- La inferencia nativa requiere `RUNTIME_DIR` con `qnn-net-run`, `libQnnHtp.so` y las librerias de runtime/DSP del objetivo, que se suministran por separado.
- El modelo hereda los sesgos del checkpoint original `timm/resnext50_32x4d.ra_in1k` entrenado sobre ImageNet-1k; no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar las atribuciones y licencias de terceros incluidas en `NOTICE` y `THIRD_PARTY_LICENSES.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8
- Paquete de descargas (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnext50_32x4d.ra_in1k
- Checkpoint original: https://huggingface.co/timm/resnext50_32x4d.ra_in1k/resolve/5f3db49db76b4ccb53aa11ad65f41647e8063426/model.safetensors
- Dataset ImageNetV2 MatchedFrequency: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-matched-frequency.tar.gz
- Dataset ImageNetV2 Threshold0.7: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-threshold0.7.tar.gz
- Dataset ImageNetV2 TopImages: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-top-images.tar.gz
