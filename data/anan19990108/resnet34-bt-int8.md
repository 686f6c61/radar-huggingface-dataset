# anan19990108/resnet34-bt-int8

## Resumen

ResNet34-bt INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/resnet34.bt_in1k, publicado por el usuario anan19990108. Se trata de una red convolucional ResNet-34 entrenada originalmente sobre ImageNet-1k (1.000 clases) y reempaquetada en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm (QCS8550). El objetivo es ofrecer un clasificador de imágenes ligero (alrededor de 21 MiB por artefacto) con pesos y activaciones de 8 bits, pensado para inferencia en el borde y en dispositivos con NPU.

El modelo procesa un recorte RGB de 224x224 píxeles y devuelve las cinco clases más probables con sus probabilidades cuantizadas. La cuantización es W8A8 (8 bits en pesos y activaciones) y la normalización está integrada en el propio grafo, de modo que la entrada son bytes RGB crudos. Es relevante ahora porque demuestra un flujo de cuantización reproducible con pérdida mínima de precisión (menos de 1 punto porcentual en Top-1 y Top-5 frente a FP32) y con mejoras de latencia del 19,8% al 23,6% frente a una referencia reconstruida con la receta por defecto de Qualcomm AI Hub.

El repositorio ocupa 0,1 GB, tiene 65 descargas y 0 likes, y se publicó en diciembre de 2026. La licencia es Apache-2.0, heredada del checkpoint base de timm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN con conexiones residuales), variante "bt" de timm |
| Parámetros totales | no disponible (el checkpoint FP32 de referencia de ResNet-34 ronda los 21,8 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantización | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (20,95 MiB), TFLite (21,05 MiB), QNN context bin (20,95 MiB) |
| Modelo base | timm/resnet34.bt_in1k |
| Número de clases | 1.000 (ImageNet-1k) |
| Entrada | RGB 224x224; NCHW para ONNX/nativo, NHWC con signo para TFLite; bytes crudos, normalización incluida en el grafo |
| Salida | Top-5 de IDs de clase, etiquetas y probabilidades cuantizadas |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-34 estándar, una red convolucional con bloques residuales de dos capas y atajos de identidad, en la variante "bt" de timm (entrenada con receta de aumento de datos y regularización de la librería timm sobre ImageNet-1k). El modelo original se entrenó sobre las 1.000 clases de ImageNet-1k; el número exacto de tokens o épocas de entrenamiento no está disponible en la información proporcionada, ni si hubo fases de ajuste fino adicionales.

La innovación técnica de esta versión es la cuantización W8A8 con normalización fusionada en el grafo y entrada/salida en bytes, lo que elimina conversiones de frontera en float y reduce la latencia. Los tres artefactos (ONNX, TFLite y QNN) se ejecutaron de forma independiente sobre el HTP de un QCS8550 con QAIRT 2.47.0.260601114230, y todos producen exactamente las mismas métricas de precisión, lo que indica una cuantización consistente entre formatos. La calibración se realizó con un conjunto de 400 imágenes y la referencia comparativa se reconstruyó con la receta W8A8 por defecto de Qualcomm AI Hub sobre el mismo checkpoint.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k a partir de recortes RGB de 224x224.
- Inferencia cuantizada INT8 con pesos y activaciones de 8 bits, con normalización integrada en el grafo.
- Ejecución en CPU mediante ONNX Runtime y LiteRT (CPU), y en NPU mediante el QNN EP de Linux y el delegate QNN de TFLite.
- Ejecución nativa en el HTP de Qualcomm (QCS8550) mediante qnn-net-run y las librerías HTP correspondientes.
- Salida Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, capacidades de agente ni multilingüismo: es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo se despliega en dispositivos con NPU Qualcomm (por ejemplo, QCS8550) para etiquetar imágenes localmente con latencias p95 de 1,1 a 2,4 ms según el runtime, sin depender de la nube.
- Filtrado y moderación de contenido en cámaras o dispositivos IoT: al ocupar unos 21 MiB y ejecutarse en CPU o NPU, permite descartar o etiquetar imágenes en el propio dispositivo antes de enviarlas a un servidor.
- Prototipado rápido de pipelines de visión: los artefactos ONNX y TFLite se cargan directamente en Python 3.12 sobre Linux con ONNX Runtime o LiteRT, lo que facilita integrar el clasificador en notebooks y scripts de evaluación sin reentrenar.
- Clasificación por lotes en servidores CPU: la versión ONNX con entrada NCHW y normalización incluida simplifica el preprocesado y permite procesar grandes volúmenes de imágenes en CPU sin GPU.
- Benchmarking de cuantización y comparación de runtimes: el repositorio incluye resultados de precisión y latencia para ONNX, TFLite y nativo, lo que lo convierte en una referencia útil para medir el impacto de W8A8 en un ResNet-34.
- Integración en aplicaciones móviles o embebidas con LiteRT: el artefacto TFLite (NHWC con signo) está pensado para el delegate QNN en Linux y para ejecución en CPU, adecuado para apps que necesitan clasificación de imágenes sin conexión.
- Validación de despliegue en NPU Qualcomm: el contexto QNN precompilado para QCS8550 HTP permite verificar el flujo completo (empaquetado RGB, inferencia nativa y decodificación de resultados) en un target Linux aarch64.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles, misma preprocesado para FP32 y los tres caminos HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 62,16% / 83,25% | 62,09% / 83,32% | 62,09% / 83,32% | 62,09% / 83,32% |
| disjoint | 3.902 | 70,53% / 91,36% | 70,48% / 91,34% | 70,48% / 91,34% | 70,48% / 91,34% |
| topimages-confirm | 3.869 | 80,77% / 95,97% | 80,72% / 96,07% | 80,72% / 96,07% | 80,72% / 96,07% |

La pérdida relativa de cada formato frente a FP32 es inferior a 1 punto porcentual. No se midió la validación completa de ImageNet-1k y se desconoce el solapamiento con el conjunto de preentrenamiento.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; p95 en milisegundos, incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto; 10 warmups y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,559 | 1,191 | 23,6% |
| tflite | 1,403 | 1,125 | 19,8% |
| nativo | 3,024 | 2,367 | 21,7% |

La referencia se reconstruyó desde el mismo checkpoint con la receta W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración existente de 400 imágenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S en float en la frontera, mientras que este modelo usa E/S en bytes. La comparación mide artefactos desplegables con presupuestos de optimización local distintos, no algoritmos de cuantización aislados. La precisión de la referencia se comprobó sobre 500 imágenes de diagnóstico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; los artefactos pesan entre 20,95 y 21,05 MiB y pueden ejecutarse en CPU o en NPU. En una GPU, el consumo de memoria sería mínimo (del orden de decenas de MiB), pero no hay datos publicados de inferencia en GPU.
- GPU recomendadas: no disponible. El modelo está orientado a CPU (ONNX Runtime, LiteRT) y a NPU Qualcomm HTP (QCS8550); no se proporcionan datos para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? Sí, por tamaño (unos 21 MiB), pero no hay benchmarks publicados en GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegate QNN en Linux), y ejecución nativa con qnn-net-run sobre HTP de Qualcomm (QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230). El repositorio incluye scripts de ejemplo en Python 3.12 para Linux.
- Latencia y throughput: p95 de 1,191 ms (ONNX), 1,125 ms (TFLite) y 2,367 ms (nativo) en QCS8550 HTP, con el protocolo de medición descrito en la sección de benchmarks. No hay datos de throughput en CPU ni en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/resnet34-bt-int8 | no disponible (ResNet-34) | imagen 224x224 RGB | ImageNetV2 mf: 62,09% Top-1 / 83,32% Top-5 (INT8) | Apache-2.0 | ONNX, TFLite, QNN en Hugging Face |
| timm/resnet34.bt_in1k (FP32) | no disponible (ResNet-34) | imagen 224x224 RGB | ImageNetV2 mf: 62,16% Top-1 / 83,25% Top-5 (FP32) | Apache-2.0 | safetensors en Hugging Face |
| Referencia W8A8 de Qualcomm AI Hub (reconstruida) | no disponible (ResNet-34) | imagen 224x224 RGB | no disponible (comprobada en 500 imágenes de diagnóstico) | no disponible | artefacto local, no publicado |

La comparativa se limita al checkpoint base y a la referencia reconstruida, que son los únicos datos disponibles en la información proporcionada. No se dispone de comparaciones con otros clasificadores cuantizados de la misma categoría.

## Limitaciones y advertencias

- La validación completa de ImageNet-1k no se midió; las métricas proceden de tres splits de ImageNetV2 y el solapamiento con el conjunto de preentrenamiento es desconocido.
- El preprocesado usado en la evaluación difiere del de los benchmarks del publicador y del paper original, por lo que las cifras no son directamente comparables con las publicadas para timm/resnet34.bt_in1k.
- La comparación de latencia frente a la referencia de Qualcomm AI Hub mide artefactos con presupuestos de optimización local distintos y E/S diferentes (float frente a bytes), no algoritmos de cuantización aislados.
- El modelo solo clasifica imágenes en 1.000 clases de ImageNet-1k; no genera texto, no razona y no admite otros idiomas ni modalidades.
- La salida es Top-5 con probabilidades cuantizadas; no se documenta calibración de confianza ni umbrales de rechazo.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen su propia licencia (THIRD_PARTY_LICENSES.txt) que debe revisarse antes de uso comercial.
- El despliegue nativo QNN requiere RUNTIME_DIR con qnn-net-run, libQnnHtp.so y librerías de runtime/DSP del target suministradas por separado, además de QAIRT 2.47.0.260601114230 en Linux aarch64.
- Los artefactos están probados en Linux (Python 3.12 para los ejemplos); no se documenta compatibilidad con Windows, macOS ni otras versiones de QAIRT.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios fuera de ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet34-bt-int8
- Modelo base: https://huggingface.co/timm/resnet34.bt_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet34.bt_in1k/resolve/d8ef89ebcdbfdf4ce555688d810f034f783ded3f/model.safetensors
- README fijado del modelo base: https://huggingface.co/timm/resnet34.bt_in1k/blob/d8ef89ebcdbfdf4ce555688d810f034f783ded3f/README.md
- Artefacto ONNX: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Artefacto TFLite: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet34-bt-int8/blob/main/evaluation/results.json
