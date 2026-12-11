# anan19990108/resnet14t-c3-int8

## Resumen

`anan19990108/resnet14t-c3-int8` es una versión cuantizada a INT8 del modelo de clasificación de imágenes `timm/resnet14t.c3_in1k`, una ResNet de la familia "tiered" (ResNet-T) con aproximadamente 14 millones de parámetros, entrenada sobre ImageNet-1k para clasificar recortes RGB de 224x224 píxeles en 1.000 clases. El autor, anan19990108, publica el modelo en tres formatos de despliegue (ONNX, TFLite y un contexto QNN para el acelerador HTP de Qualcomm) con pesos y activaciones de 8 bits, orientados a inferencia en el borde.

La relevancia de esta ficha no está en la arquitectura, heredada íntegramente del checkpoint original de timm, sino en el trabajo de cuantización y empaquetado: el autor documenta la pérdida de precisión respecto a FP32 (por debajo de 1 punto porcentual en Top-1 y Top-5 sobre tres particiones de ImageNetV2) y compara la latencia frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub, con reducciones de p95 de entre el 21% y el 28,6% según el runtime.

Se trata de un artefacto muy específico, pensado para desarrolladores que despliegan clasificación de imágenes en dispositivos con SoC Qualcomm (el modelo se midió en un QCS8550) o en CPU mediante ONNX Runtime o LiteRT. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque la model card advierte de que no se ha medido la validación completa de ImageNet-1k y de que se desconoce el solapamiento con los datos de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-T (tiered ResNet), variante c3, transformer no aplicable; red convolucional |
| Parametros totales | no disponible (modelo base `timm/resnet14t.c3_in1k`, aproximadamente 14 M por el nombre del checkpoint; la model card no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés, WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto QNN (`qnn/linux-aarch64-htp/context.bin`) |

## Arquitectura y entrenamiento

El modelo base es `timm/resnet14t.c3_in1k`, una ResNet "tiered" de la colección de timm entrenada sobre ImageNet-1k a resolución 224. La variante `c3` hace referencia a la configuración de canales del bloque, y el sufijo `in1k` indica el conjunto de entrenamiento (ImageNet-1k, 1.000 clases). No se dispone de información sobre el número exacto de tokens o épocas de entrenamiento, la composición del dataset más allá de ImageNet-1k ni sobre si se aplicaron técnicas de ajuste fino adicionales; la model card remite al checkpoint original de timm para esos detalles.

El trabajo propio de este repositorio es la cuantización a INT8 de pesos y activaciones y la exportación a tres artefactos desplegables. El modelo incorpora la normalización dentro del grafo: la entrada es RGB en bruto (bytes), en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. La calibración se realizó con un conjunto de 400 imágenes, y la model card indica que el artefacto de referencia con el que se compara mantiene E/S en coma flotante, mientras que este modelo usa E/S de bytes, lo que forma parte de la ganancia de latencia medida.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a partir de un recorte RGB de 224x224.
- Salida de las cinco clases más probables con sus etiquetas y probabilidades cuantizadas (según los ejemplos de inferencia de la model card).
- Inferencia en CPU mediante ONNX Runtime y LiteRT (CPU), y en el acelerador HTP de Qualcomm mediante el QNN EP de ONNX Runtime, el delegado QNN de TFLite o el runtime nativo `qnn-net-run`.
- Preprocesamiento integrado: normalización incluida en el grafo, con contrato de tensor documentado en `config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general (detección, segmentación) ni capacidades multilingües; es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en el borde con SoC Qualcomm: el contexto QNN para HTP permite ejecutar la inferencia en el DSP del QCS8550 con latencias p95 de 0,882 ms (TFLite) a 2,166 ms (nativo), adecuado para aplicaciones de cámara o IoT con requisitos de tiempo real.
- Etiquetado automático de lotes de imágenes en servidores sin GPU: el artefacto ONNX con E/S de bytes se ejecuta en CPU con ONNX Runtime y evita conversiones de tipo en el pipeline.
- Filtrado y triaje previo en pipelines de visión: al ser un modelo de 14 M de parámetros, puede usarse como primera etapa para descartar imágenes irrelevantes antes de modelos más grandes y costosos.
- Aplicaciones móviles y embebidas con LiteRT: el `.tflite` cuantizado a INT8 reduce el tamaño y el consumo energético frente a FP32, lo que encaja en dispositivos con memoria limitada.
- Prototipado y validación de pipelines de cuantización: sirve como referencia reproducible para comparar la precisión y la latencia de ONNX, TFLite y QNN sobre el mismo checkpoint y el mismo preprocesamiento.
- Demos y pruebas de integración de QAIRT: el paquete incluye scripts de empaquetado y decodificación (`examples/infer.py pack`, `run-native.sh`, `decode`) que facilitan verificar el despliegue nativo en Linux aarch64.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesamiento en FP32 y en las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX INT8 | TFLite INT8 | Nativo INT8 |
|---|---:|---|---|---|---|
| mf | 10.000 | 57,89% / 79,74% | 57,63% / 79,56% | 57,63% / 79,56% | 57,63% / 79,56% |
| disjoint | 3.902 | 66,74% / 88,13% | 66,22% / 87,72% | 66,22% / 87,72% | 66,22% / 87,72% |
| topimages-confirm | 3.869 | 77,75% / 93,82% | 77,38% / 93,38% | 77,38% / 93,38% | 77,38% / 93,38% |

Latencia p95 medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto (10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,324 | 0,945 | 28,6% |
| tflite | 1,149 | 0,882 | 23,3% |
| native | 2,743 | 2,166 | 21,0% |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. No se ha medido la validación completa de ImageNet-1k y se desconoce el solapamiento con los datos de preentrenamiento.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de despliegue en el borde; para ejecución en GPU no se proporcionan datos. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere artefactos muy pequeños (coherente con un modelo de ~14 M de parámetros en INT8, del orden de decenas de MB).
- GPU recomendadas: no se documentan; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y al acelerador HTP de Qualcomm (QCS8550).
- Compatibilidad con GPU de consumo: no se ha validado ni documentado.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y runtime nativo `qnn-net-run` con las librerías de QAIRT 2.47.0.260601114230.
- Latencia: p95 de 0,882 ms (TFLite), 0,945 ms (ONNX) y 2,166 ms (nativo) en QCS8550 HTP con el pipeline de extremo a extremo descrito. No se proporcionan datos de throughput ni latencias en CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/resnet14t-c3-int8` | ~14 M (según nombre del checkpoint base) | 224x224 RGB | INT8 (W8A8) | Apache-2.0 | ONNX, TFLite, QNN |
| `timm/resnet14t.c3_in1k` (modelo base) | ~14 M | 224x224 RGB | FP32 | Apache-2.0 | safetensors en Hugging Face |
| Referencia Qualcomm AI Hub W8A8 | mismo checkpoint | 224x224 RGB | INT8 con E/S float | no disponible en esta ficha | reconstruida por el autor |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no detecta objetos, no segmenta y no genera texto.
- Precisión medida únicamente sobre ImageNetV2 (tres particiones); no se ha evaluado la validación completa de ImageNet-1k.
- Se desconoce el solapamiento entre los datos de preentrenamiento y los conjuntos de evaluación, lo que puede inflar las cifras reportadas.
- La comparación de latencia se hace contra una referencia reconstruida por el autor con distinto presupuesto de optimización y distinto tipo de E/S (float frente a bytes), por lo que no aísla el efecto del algoritmo de cuantización.
- El contexto QNN está validado solo para QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230; otras versiones de runtime o hardware pueden no ser compatibles.
- El despliegue nativo requiere `qnn-net-run`, `lib/libQnnHtp.so` y las librerías de runtime y DSP del objetivo, que se suministran por separado y no forman parte del repositorio.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen su propia licencia recogida en `THIRD_PARTY_LICENSES.txt`; conviene revisarla antes de uso comercial.
- Riesgo de sesgo y alucinación: como todo clasificador entrenado con ImageNet, puede mostrar sesgos en las etiquetas y clases poco representadas; no se documentan análisis de sesgo.
- No se documentan requisitos de hardware ni rendimiento en GPU, por lo que no se recomienda asumir compatibilidad con CUDA o ROCm sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet14t-c3-int8
- Modelo base: https://huggingface.co/timm/resnet14t.c3_in1k
- Checkpoint original (revisión fijada): https://huggingface.co/timm/resnet14t.c3_in1k/resolve/15ea3e684c1f0556386e3164b03eb789d0e856f2/model.safetensors
- README del modelo base (revisión fijada): https://huggingface.co/timm/resnet14t.c3_in1k/blob/15ea3e684c1f0556386e3164b03eb789d0e856f2/README.md
- Licencia: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/SHA256SUMS
- Contrato de tensor: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet14t-c3-int8/blob/main/evaluation/results.json
