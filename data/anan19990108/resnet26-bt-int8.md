# anan19990108/resnet26-bt-int8

## Resumen

ResNet26-bt INT8 es una versión cuantizada a 8 bits de `timm/resnet26.bt_in1k`, un clasificador de imágenes basado en ResNet-26 con entrenamiento "Bag of Tricks" sobre ImageNet-1k. Lo publica el usuario `anan19990108` en Hugging Face y distribuye el modelo en tres formatos de despliegue: ONNX, TFLite y QNN (Qualcomm Neural Network) para aceleración en el HTP de la NPU Hexagon de QCS8550.

El modelo resuelve la clasificación de un recorte RGB de 224x224 píxeles en 1.000 clases de ImageNet, con pesos y activaciones cuantizados a 8 bits (W8A8) y la normalización integrada en el grafo, de modo que la entrada son bytes RGB crudos. Su relevancia radica en que ofrece un artefacto desplegable y medido en hardware móvil/embebido (Linux aarch64 con NPU Qualcomm) con pérdida de precisión inferior a 1 punto porcentual respecto a FP32 y reducciones de latencia p95 del 19,6 % al 23,8 % frente a una referencia W8A8 reconstruida con Qualcomm AI Hub.

El repositorio ocupa 0,0 GB (los artefactos pesan entre 15,49 y 15,68 MiB cada uno), tiene 69 descargas y 0 likes, y se publicó en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-26 (CNN residual), variante "Bag of Tricks" de timm |
| Parametros totales | no disponible (el checkpoint base `timm/resnet26.bt_in1k` es una ResNet-26; no se indica el recuento exacto en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) en ONNX, TFLite y QNN |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de ImageNet en inglés vía WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (15,51 MiB), TFLite (15,68 MiB), QNN context.bin (15,49 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-26 de la librería `timm`, entrenada con la receta "Bag of Tricks" (`bt_in1k`) sobre ImageNet-1k. El modelo original se publica en FP32 en `timm/resnet26.bt_in1k`; esta versión es una cuantización post-entrenamiento a INT8 con cuantización de pesos y activaciones (W8A8) y con la normalización incorporada en el propio grafo, de forma que la entrada es directamente bytes RGB (NCHW para ONNX/nativo, NHWC con signo para TFLite).

No se detallan en la información disponible el número de tokens de entrenamiento (no aplica, es visión), la composición del dataset más allá de ImageNet-1k, ni si hubo técnicas de ajuste como QAT, RLHF o DPO. La cuantización se validó de forma independiente en tres rutas de ejecución sobre el HTP de QCS8550 (ONNX, TFLite y nativo con QAIRT 2.47.0.260601114230), comparando cada una contra FP32 con el mismo recorte bilineal de 224 píxeles.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 con normalización integrada (entrada de bytes RGB crudos).
- Despliegue multiplataforma: ONNX Runtime en CPU y EP QNN en Linux; LiteRT/TFLite en CPU y delegado QNN; ejecución nativa en NPU Hexagon HTP.
- Salida de Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación en dispositivos móviles y embebidos: el artefacto TFLite de 15,68 MiB cabe en memoria de un SoC móvil y se ejecuta con el delegado QNN en la NPU, adecuado para apps de reconocimiento de objetos en tiempo real.
- Procesamiento en el borde con NPU Qualcomm: el paquete QNN para QCS8550 HTP permite latencias p95 de 1,034 ms (TFLite) a 2,351 ms (nativo) por imagen en el conjunto de prueba, útil en cámaras inteligentes y robótica.
- Filtrado y etiquetado masivo de imágenes: el modelo ONNX de 15,51 MiB se integra en pipelines de CPU con ONNX Runtime para preetiquetar datasets antes de un entrenamiento supervisado.
- Moderación y triaje visual: clasificación rápida de contenido en servidores Linux aarch64 para descartar o enrutar imágenes antes de modelos más costosos.
- Prototipado de visión en CI/CD: al ser un artefacto pequeño y con licencia Apache-2.0, se puede incluir en pruebas de regresión de pipelines de visión sin dependencias pesadas.
- Benchmarking de cuantización: sirve como referencia reproducible para comparar presupuestos de optimización (W8A8 de Qualcomm AI Hub frente a esta versión con E/S de bytes) en el mismo checkpoint.
- Aplicaciones de bajo consumo en edge con requisitos de latencia sub-3 ms: adecuado para inspección industrial o conteo de objetos donde el presupuesto de cómputo es limitado.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles; FP32 frente a las tres rutas INT8):

| Split | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 62,15 % / 83,63 % | 61,88 % / 83,47 % | 61,88 % / 83,47 % | 61,88 % / 83,47 % |
| disjoint | 3.902 | 70,84 % / 90,85 % | 70,58 % / 90,47 % | 70,58 % / 90,47 % | 70,58 % / 90,47 % |
| topimages-confirm | 3.869 | 80,87 % / 95,81 % | 81,03 % / 95,74 % | 81,03 % / 95,74 % | 81,03 % / 95,74 % |

La pérdida relativa de cada ruta INT8 respecto a FP32 es inferior a 1 punto porcentual. No se midió la validación completa de ImageNet-1k y se desconoce el solapamiento con el pretraining.

Latencia p95 medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto (10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,504 | 1,147 | 23,8 % |
| tflite | 1,287 | 1,034 | 19,6 % |
| nativo | 2,989 | 2,351 | 21,3 % |

La referencia se reconstruyó desde el mismo checkpoint con el W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación es entre artefactos desplegables con presupuestos de optimización distintos, no entre algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM/memoria estimada: los artefactos pesan entre 15,49 y 15,68 MiB, por lo que la huella de memoria es mínima (del orden de decenas de MiB incluyendo runtime y buffers de activación); no se publican cifras exactas de VRAM.
- GPU recomendadas: no aplica GPU; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y a la NPU Hexagon HTP de Qualcomm (QCS8550).
- Cabe en cualquier GPU consumer y en dispositivos móviles/embebidos; no requiere acelerador gráfico.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT/TFLite (CPU y delegado QNN), ejecución nativa con `qnn-net-run` y librerías `libQnnHtp.so` más runtime/DSP del objetivo. Requiere Python 3.12 en host Linux para los ejemplos de inferencia.
- Latencia y throughput: p95 de 1,034 ms (TFLite) a 2,351 ms (nativo) por imagen en QCS8550 HTP; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet26-bt INT8 (este) | ResNet-26 (recuento no disponible) | Imagen 224x224 | ImageNetV2 mf Top-1 61,88 % (INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| `timm/resnet26.bt_in1k` (FP32) | ResNet-26 (recuento no disponible) | Imagen 224x224 | ImageNetV2 mf Top-1 62,15 % (FP32) | Apache-2.0 | Hugging Face, safetensors |
| Referencia W8A8 Qualcomm AI Hub | ResNet-26 (recuento no disponible) | Imagen 224x224 | Precisión no publicada en detalle; latencia p95 superior a este modelo | no disponible | Reconstruida localmente, no publicada |

No se dispone de comparativas con otras familias (por ejemplo, MobileNet o EfficientNet) en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no es un modelo de propósito general ni genera texto.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: la precisión Top-1 en ImageNetV2 mf es del 61,88 %, por lo que en producción conviene combinarlo con umbrales de confianza o modelos de verificación.
- El preprocesado difiere de los benchmarks del paper/publicador y se desconoce el solapamiento con el pretraining; los resultados no son directamente comparables con cifras oficiales de ImageNet-1k.
- No se midió la validación completa de ImageNet-1k.
- La ruta nativa QNN requiere runtime/DSP de Qualcomm suministrados por separado y versiones concretas (QAIRT 2.47.0.260601114230, QCS8550 HTP, Linux aarch64); no es portable a otras NPU sin recompilación.
- Las etiquetas de ImageNet están sujetas a la licencia de WordNet (`THIRD_PARTY_LICENSES.txt`), además de la Apache-2.0 del modelo.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución (`NOTICE`).
- No hay datos sobre sesgos específicos del modelo más allá de los inherentes al dataset ImageNet-1k.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet26-bt-int8
- Modelo base: https://huggingface.co/timm/resnet26.bt_in1k
- Checkpoint original: https://huggingface.co/timm/resnet26.bt_in1k/resolve/76ee10a47c8d677cfce096a8ff2c813d0c29b739/model.safetensors
- ONNX: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN: https://huggingface.co/anan19990108/resnet26-bt-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
