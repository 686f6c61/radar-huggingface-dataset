# anan19990108/resnet10t-c3-int8

## Resumen

resnet10t-c3-int8 es una versión cuantizada a INT8 del modelo de clasificación de imágenes timm/resnet10t.c3_in1k, publicada por el usuario anan19990108. Se trata de una ResNet de 10 capas (variante "t" de timm, con configuración c3) entrenada originalmente sobre ImageNet-1k para clasificar recortes RGB de 224x224 píxeles en 1.000 clases. El autor distribuye tres artefactos de despliegue equivalentes: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un entrenamiento propio, sino un paquete de cuantización orientado a inferencia en el borde (edge), con pesos y activaciones de 8 bits. El interés técnico está en la ingeniería de despliegue: normalización embebida en el grafo, E/S en bytes en lugar de float, y métricas de latencia medidas sobre un SoC QCS8550 con QAIRT 2.47.0.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB según Hugging Face (probablemente redondeado). La licencia es Apache-2.0, heredada del checkpoint base de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (CNN convolucional), variante resnet10t con configuración c3 de timm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (context.bin para HTP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet de 10 capas en la variante "t" de timm, con la configuración c3, entrenada sobre ImageNet-1k. El modelo original (timm/resnet10t.c3_in1k) se distribuye en safetensors y esta versión lo reempaqueta en tres formatos cuantizados a INT8. No se documenta en la información disponible el número exacto de parámetros, el número de tokens de entrenamiento (no aplica en el sentido de LLM) ni detalles del dataset más allá de ImageNet-1k.

La innovación técnica de esta versión no está en el entrenamiento sino en el pipeline de cuantización y despliegue: el modelo incorpora la normalización dentro del grafo, acepta píxeles RGB en bruto como bytes (NCHW para ONNX y nativo, NHWC con signo para TFLite) y produce probabilidades de clase cuantizadas. El contexto QNN está compilado para el HTP de Qualcomm (QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230). No se especifica si hubo destilación, QAT (quantization-aware training) o únicamente PTQ (post-training quantization); el autor indica que la referencia se reconstruyó con el calibrador W8A8 por defecto de Qualcomm AI Hub sobre un conjunto de 400 imágenes.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a partir de un recorte RGB de 224x224.
- Inferencia cuantizada a INT8 con pesos y activaciones de 8 bits.
- Tres backends de ejecución: ONNX Runtime (CPU), LiteRT/TFLite (CPU) y QNN HTP (acelerador Qualcomm).
- Normalización de entrada embebida en el modelo (no requiere preprocesado float externo).
- Salida de Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: el artefacto TFLite permite ejecutar la inferencia en CPU LiteRT o mediante el delegado QNN en dispositivos con acelerador Qualcomm, con un coste de latencia p95 medido de 0,752 ms en el QCS8550.
- Preprocesado en pipelines de visión por computador: usar el modelo como extractor de clase rápida (0,8 ms p95 en ONNX) para filtrar o enrutar imágenes antes de modelos más pesados.
- Despliegue en el borde con requisitos de memoria estrictos: al ser INT8 y un modelo de 10 capas, encaja en SoCs con poca memoria y sin GPU dedicada.
- Prototipado rápido de clasificadores de imagen: los ejemplos en Python 3.12 sobre Linux permiten validar el pipeline ONNX o TFLite sin infraestructura adicional.
- Benchmarking de cuantización: sirve como referencia para comparar latencia y precisión entre FP32, ONNX INT8, TFLite INT8 y QNN nativo sobre el mismo hardware.
- Integración en aplicaciones de cámara o IoT con Qualcomm: el contexto QNN precompilado evita el coste de compilación en el dispositivo y reduce el tiempo de arranque.
- Evaluación de pérdida de precisión por cuantización: los conjuntos ImageNetV2 (mf, disjoint, topimages-confirm) permiten medir la degradación respecto a FP32 (pérdida relativa inferior a 1 punto porcentual según el autor).

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5), según la model card:

| Split | Imágenes | FP32 Top-1 / Top-5 | ONNX INT8 | TFLite INT8 | Nativo QNN |
|---|---:|---|---|---|---|
| mf | 10.000 | 54,80% / 77,77% | 54,57% / 77,33% | 54,57% / 77,33% | 54,57% / 77,33% |
| disjoint | 3.902 | 63,51% / 86,03% | 63,76% / 85,73% | 63,76% / 85,73% | 63,76% / 85,73% |
| topimages-confirm | 3.869 | 74,83% / 93,05% | 74,41% / 93,05% | 74,41% / 93,05% | 74,41% / 93,05% |

Latencia p95 sobre QCS8550 HTP (Linux aarch64, QAIRT 2.47.0), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,158 | 0,808 | 30,3% |
| tflite | 1,015 | 0,752 | 25,9% |
| nativo | 2,564 | 1,960 | 23,6% |

El autor advierte que la referencia se reconstruyó con W8A8 por defecto de Qualcomm AI Hub sobre 400 imágenes y no es un modelo publicado por Qualcomm; además, la referencia mantiene E/S float mientras este modelo usa E/S en bytes. No se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo de 10 capas en INT8, la huella es reducida (del orden de decenas de MB, aunque el autor no publica la cifra exacta).
- GPU recomendadas: no aplica para el despliegue objetivo; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y al acelerador HTP de Qualcomm (QCS8550).
- ¿Cabe en GPU consumer? No es el caso de uso; el artefacto QNN es específico de Qualcomm y los artefactos ONNX/TFLite están pensados para CPU. No se documenta soporte CUDA.
- Opciones de despliegue: ONNX Runtime (CPU), LiteRT/TFLite (CPU y delegado QNN), QNN nativo (qnn-net-run con libQnnHtp.so y librerías DSP del target, suministradas aparte).
- Latencia: p95 de 0,808 ms (ONNX), 0,752 ms (TFLite) y 1,960 ms (nativo) sobre QCS8550 HTP, con 10 calentamientos y 500 imágenes por ejecución en orden ABBABAAB.
- Throughput: no disponible de forma explícita; puede derivarse aproximadamente de la latencia p95, pero el autor no publica imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet10t-c3-int8 (este) | no disponible | 224x224 RGB | Top-1 54,57% en ImageNetV2 mf (INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| timm/resnet10t.c3_in1k (base) | no disponible | 224x224 RGB | Top-1 54,80% en ImageNetV2 mf (FP32) | Apache-2.0 | Hugging Face, safetensors |
| Referencia W8A8 Qualcomm AI Hub | no disponible | 224x224 RGB | no disponible en la información | no disponible | Reconstruida por el autor, no publicada por Qualcomm |
| Otras ResNet de timm (p. ej. resnet18, resnet34) | no disponible | 224x224 RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría (otras CNN ligeras cuantizadas para edge) no está disponible en la información proporcionada; el autor solo compara contra el checkpoint base FP32 y contra su propia reconstrucción de referencia.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes, no un modelo de lenguaje: no soporta generación de texto, razonamiento, código ni tool calling.
- Solo reconoce las 1.000 clases de ImageNet-1k; cualquier imagen fuera de ese vocabulario se clasificará erróneamente.
- No se ha medido la validación completa de ImageNet-1k; las cifras publicadas corresponden a ImageNetV2 y a subconjuntos, y el solapamiento con el preentrenamiento es desconocido según el autor.
- El preprocesado difiere del usado en los benchmarks del paper/publicador, lo que limita la comparabilidad directa.
- El artefacto QNN está compilado para un hardware y una versión concretos (QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230); no es portable a otros SoC ni a otras versiones del runtime sin recompilar.
- El autor advierte que la comparación de latencia enfrenta artefactos con distinto presupuesto de optimización local y no aísla algoritmos de cuantización.
- Riesgo de sesgos heredados de ImageNet-1k (clases desequilibradas, etiquetas WordNet con su propia licencia, sesgos de representación).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes ambiguas o fuera de dominio.
- Licencia Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen licencia aparte (THIRD_PARTY_LICENSES.txt) que debe revisarse.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente.
- El tamaño del repo aparece como 0.0 GB en Hugging Face, lo que puede indicar que los artefactos no están subidos o que el redondeo oculta su tamaño real; conviene verificar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet10t-c3-int8
- Modelo base: https://huggingface.co/timm/resnet10t.c3_in1k
- README del checkpoint base (pinneado): https://huggingface.co/timm/resnet10t.c3_in1k/blob/fef8ff3dffd046f1951abf71d0a48ec16a7d52d3/README.md
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet10t.c3_in1k/resolve/fef8ff3dffd046f1951abf71d0a48ec16a7d52d3/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet10t-c3-int8/blob/main/evaluation/results.json
