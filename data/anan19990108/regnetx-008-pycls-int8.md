# anan19990108/regnetx-008-pycls-int8

## Resumen

RegNetX-008-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes RegNetX-008 entrenado por el equipo de PyTorch/timm sobre ImageNet-1k (`timm/regnetx_008.pycls_in1k`). Lo publica el usuario `anan19990108` en Hugging Face y su objetivo es ofrecer el mismo clasificador en formatos ligeros listos para despliegue en dispositivos edge y aceleradores Qualcomm Hexagon (HTP), con pesos y activaciones en int8.

El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet. Se distribuye en tres formatos: ONNX (7,24 MiB), TFLite (7,44 MiB) y un contexto QNN para Linux aarch64 sobre QCS8550 (8,06 MiB). La model card reporta métricas de precisión sobre ImageNetV2 y latencias p95 medidas en el HTP del QCS8550, con reducciones del 21-28 % frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub.

Es relevante porque demuestra un flujo de cuantización int8 con I/O en bytes que mantiene la precisión prácticamente intacta (diferencias inferiores a 1 punto porcentual frente a FP32) y mejora la latencia en NPUs Qualcomm, un caso de uso habitual en visión por computador embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-008 (red convolucional de la familia RegNet, diseño de "design space" de Facebook AI) |
| Parametros totales | no disponible (el checkpoint base RegNetX-008 tiene del orden de 8M parámetros, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | int8 (pesos y activaciones, W8A8) en ONNX, TFLite y QNN |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (binario para HTP de Qualcomm) |

## Arquitectura y entrenamiento

RegNetX-008 es una red neuronal convolucional de la familia RegNet, obtenida mediante búsqueda de diseño sobre un espacio de configuraciones de bloques residuales (ancho, profundidad y grupos). El checkpoint original `timm/regnetx_008.pycls_in1k` está entrenado sobre ImageNet-1k con el pipeline de `timm` y la receta de entrenamiento "pycls" (preentrenamiento en ImageNet-1k con aumentos estándar y clasificador de 1.000 clases).

La versión publicada aquí es una cuantización post-entrenamiento a int8 (W8A8) de ese checkpoint. La model card indica que la calibración de la referencia usó un conjunto de 400 imágenes, y que la cuantización de este paquete usa I/O en bytes (píxeles RGB crudos) en lugar de I/O en float. La normalización está integrada dentro del grafo del modelo, de modo que la entrada es directamente un tensor de píxeles en formato NCHW (ONNX/nativo) o NHWC con signo (TFLite). No se detalla en la información disponible si hubo QAT (quantization-aware training) ni cuántos tokens o épocas de entrenamiento se emplearon en el modelo base.

## Capacidades

- Clasificación de imágenes: una imagen RGB 224x224 se mapea a 1.000 clases de ImageNet-1k.
- Salida de Top-5 con identificadores de clase, etiquetas y probabilidades cuantizadas (según los ejemplos de la model card).
- Inferencia en tres backends: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y QNN delegate) y runtime nativo QNN sobre HTP.
- Preprocesamiento integrado (normalización dentro del grafo), entrada en bytes crudos.
- Inferencia en dispositivos edge con NPU Qualcomm (QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el paquete QNN permite ejecutar el modelo sobre el HTP del QCS8550 con latencia p95 de 0,884-2,148 ms según backend, adecuado para cámaras o sensores que deben etiquetar fotogramas en tiempo real sin GPU.
- Etiquetado automático de catálogos de producto: un pipeline que recorta cada imagen a 224x224 y obtiene las Top-5 clases de ImageNet puede usarse para preetiquetar grandes volúmenes antes de revisión humana, con 7,24 MiB de modelo ONNX y ejecución en CPU.
- Filtrado previo en pipelines de visión: usar el clasificador como etapa rápida de descarte (por ejemplo, distinguir escenas o categorías gruesas) antes de pasar a modelos más pesados, aprovechando la latencia sub-milisegundo en HTP.
- Prototipado en móvil y Linux embebido: al distribuirse en TFLite y ONNX, se integra en apps Android/Linux y en entornos LiteRT sin necesidad de reexportar el modelo.
- Benchmarking de cuantización: sirve como referencia reproducible para comparar estrategias de cuantización int8 (W8A8 con I/O en bytes frente a I/O en float) en tareas de clasificación, dado que la model card publica métricas de precisión y latencia detalladas.
- Investigación en eficiencia de modelos: el paquete incluye contratos de tensor, etiquetas y checksums, lo que facilita reproducir experimentos de cuantización y medir el impacto en precisión sobre ImageNetV2.
- Clasificación de imágenes en entornos con recursos muy limitados: el tamaño de 7-8 MiB por formato permite desplegar el modelo en dispositivos con poca memoria y sin acelerador dedicado.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles, misma entrada para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 61,10 % / 82,79 % | 61,26 % / 82,23 % | 61,26 % / 82,23 % | 61,26 % / 82,23 % |
| disjoint | 3.902 | 69,63 % / 90,21 % | 69,63 % / 89,75 % | 69,63 % / 89,75 % | 69,63 % / 89,75 % |
| topimages-confirm | 3.869 | 79,71 % / 95,43 % | 79,74 % / 95,30 % | 79,74 % / 95,30 % | 79,74 % / 95,30 % |

La model card indica que la pérdida relativa es inferior a 1 punto porcentual en todos los casos, que el preprocesamiento difiere de los benchmarks del paper/publicador y que no se midió la validación completa de ImageNet-1k.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye I/O de fichero, carga y creación de contexto; 10 calentamientos y 500 imágenes por ejecución):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,324 | 0,950 | 28,2 % |
| tflite | 1,122 | 0,884 | 21,2 % |
| nativo | 2,771 | 2,148 | 22,5 % |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación es entre artefactos desplegables con presupuestos de optimización distintos, no entre algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM/RAM: el paquete completo ocupa 7,24 MiB (ONNX), 7,44 MiB (TFLite) y 8,06 MiB (QNN context); la memoria de trabajo en inferencia es muy reducida y cabe en cualquier dispositivo con unos pocos cientos de MiB libres.
- GPU recomendadas: no requiere GPU; el caso objetivo es CPU (ONNX Runtime, LiteRT) o NPU Qualcomm HTP (QCS8550). No hay datos de rendimiento en GPU en la información disponible.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en CPU de portátil, aunque el modelo está pensado para edge.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y QNN delegate), runtime nativo QNN (`qnn-net-run` + `libQnnHtp.so`) en Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia y throughput: p95 de 0,884 ms (TFLite), 0,950 ms (ONNX) y 2,148 ms (nativo) en QCS8550 HTP según la model card; no se reporta throughput en CPU.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; para inferencia nativa se necesita un directorio `RUNTIME_DIR` con `qnn-net-run`, `lib/libQnnHtp.so` y librerías de runtime/DSP del target, suministradas aparte.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetX-008-pycls INT8 (este) | no disponible (base RegNetX-008) | 224x224 RGB | ImageNetV2 mf 61,26 % Top-1; disjoint 69,63 %; topimages-confirm 79,74 % | MIT | ONNX, TFLite, QNN en Hugging Face |
| timm/regnetx_008.pycls_in1k (FP32) | no disponible | 224x224 RGB | referencia FP32 de la model card: 61,10 % / 69,63 % / 79,71 % Top-1 | MIT (según el repo base) | safetensors en Hugging Face |
| Otras variantes RegNetX (p. ej. RegNetX-016, RegNetX-032) | no disponible | 224x224 RGB | no disponible en la información proporcionada | MIT (según timm) | Hugging Face / timm |
| Clasificadores ImageNet int8 de Qualcomm AI Hub (referencia reconstruida) | no disponible | 224x224 RGB | no detallada en la model card | no disponible | artefactos de Qualcomm AI Hub |

No se dispone de datos comparativos de benchmarks frente a otros clasificadores int8 en la información proporcionada; la única comparación cuantitativa es la del propio modelo frente a su versión FP32 y frente a la referencia reconstruida con W8A8 por defecto.

## Limitaciones y advertencias

- Precisión medida solo sobre subconjuntos de ImageNetV2 (mf, disjoint, topimages-confirm); no se midió la validación completa de ImageNet-1k.
- El preprocesamiento usado en las métricas difiere de los benchmarks del paper/publicador, por lo que los números no son directamente comparables con los publicados en la literatura.
- Se desconoce si existe solapamiento entre el conjunto de preentrenamiento y los datos de evaluación ("pretraining overlap is unknown").
- La comparación de latencia se hace contra una referencia reconstruida por el autor, no contra un modelo publicado por Qualcomm; los presupuestos de optimización locales difieren.
- Es un clasificador cerrado de 1.000 clases de ImageNet: no generaliza a categorías fuera de ese vocabulario y no ofrece detección de objetos ni segmentación.
- La inferencia nativa QNN requiere el runtime y las librerías DSP de Qualcomm suministrados por separado, además de un target Linux aarch64 con QCS8550.
- El repo de Hugging Face aparece con tamaño 0,0 GB y 64 descargas; el paquete de artefactos se distribuye en el repositorio `anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn`, no en el repo principal.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado sobre ImageNet, hereda los sesgos de ese dataset (clases desbalanceadas, etiquetas culturalmente sesgadas).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de dominio o con condiciones de iluminación/recorte distintas a las de entrenamiento.
- Licencia MIT: permite uso comercial con atribución; deben respetarse los ficheros `NOTICE`, `THIRD_PARTY_LICENSES.txt` y `SHA256SUMS` incluidos en el paquete.

## Enlaces

- Repo principal en Hugging Face: https://huggingface.co/anan19990108/regnetx-008-pycls-int8
- Repo de artefactos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnetx_008.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_008.pycls_in1k/resolve/8b159eee8664b5271d0a327def42232e8a1a65a6/model.safetensors
- README del modelo base (pinneado): https://huggingface.co/timm/regnetx_008.pycls_in1k/blob/8b159eee8664b5271d0a327def42232e8a1a65a6/README.md
- Descarga ONNX (7,24 MiB): https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite (7,44 MiB): https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context (8,06 MiB): https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
