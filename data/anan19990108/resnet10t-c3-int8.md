# anan19990108/resnet10t-c3-int8

## Resumen

`anan19990108/resnet10t-c3-int8` es una versión cuantizada a INT8 del modelo de clasificación de imágenes `timm/resnet10t.c3_in1k`, una ResNet-10 con configuración de canales `c3` entrenada sobre ImageNet-1k (1.000 clases). El autor, `anan19990108`, publica el artefacto en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm. La cuantización aplica pesos y activaciones de 8 bits, con entrada y salida en bytes (sin capa float de frontera), y el modelo incorpora internamente la normalización, de modo que acepta píxeles RGB en bruto.

El modelo está pensado para inferencia en el borde: los tres artefactos ocupan entre 5,25 y 5,29 MiB, lo que permite ejecutarlo en dispositivos con recursos muy limitados. La model card reporta evaluaciones sobre tres particiones de ImageNetV2 (mf, disjoint y topimages-confirm) comparando FP32 frente a las tres rutas INT8, con pérdidas relativas inferiores a 1 punto porcentual en Top-1 y Top-5, y mediciones de latencia en un QCS8550 con QAIRT 2.47.0.260601114230.

Su relevancia actual es práctica: demuestra un flujo de cuantización reproducible con artefactos listos para ONNX Runtime, LiteRT/TFLite y el HTP de Qualcomm, con contratos de tensor y etiquetas incluidos en el repositorio. No es un modelo de propósito general ni generativo: es un clasificador de ImageNet de 1.000 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-10 (variante `c3` de timm), red convolucional residual |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; los artefactos INT8 pesan 5,25-5,29 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits, W8A8) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (5,25 MiB), TFLite (5,29 MiB), QNN context.bin (5,29 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-10 en la configuración `c3` de la librería `timm`, un backbone convolucional residual de 10 capas con canales base reducidos respecto a las ResNet estándar. El modelo base `timm/resnet10t.c3_in1k` está entrenado para clasificación en ImageNet-1k (1.000 clases) con recortes de 224x224 píxeles. La model card no detalla el número exacto de tokens ni la composición del dataset de preentrenamiento más allá de ImageNet-1k, ni indica si hubo fases de ajuste adicionales.

La innovación técnica de esta versión es la cuantización INT8 completa con entrada y salida en bytes: el modelo incluye la normalización internamente y acepta píxeles RGB en bruto, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. Los tres artefactos se generaron de forma independiente y se validaron en rutas Linux HTP, con contratos de tensor y fichero de etiquetas (`assets/labels.json`) publicados en el repositorio. La model card indica que el conjunto de calibración usado por la referencia de Qualcomm AI Hub es de 400 imágenes, aunque no especifica el conjunto de calibración propio de este artefacto.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Inferencia en CPU mediante ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm mediante el contexto QNN nativo.
- Entrada de píxeles RGB en bruto con normalización integrada en el grafo (sin preprocesado float externo).
- Salida de cinco clases con identificadores, etiquetas y probabilidades cuantizadas (según los ejemplos de la model card).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: el artefacto TFLite de 5,29 MiB se ejecuta con LiteRT en CPU o con el delegado QNN en Linux, adecuado para apps de reconocimiento de objetos con presupuesto de memoria muy ajustado.
- Inferencia en el borde con aceleración Qualcomm: el contexto QNN para QCS8550 HTP permite latencias p95 de 0,752 ms (TFLite) a 1,960 ms (nativo) en el entorno medido, útil para pipelines de visión en tiempo real.
- Filtrado y etiquetado previo en cámaras y sistemas de vigilancia: clasificar recortes de 224x224 antes de enviar solo las imágenes relevantes a un modelo mayor en la nube reduce ancho de banda y coste.
- Clasificación en servidores sin GPU: la variante ONNX de 5,25 MiB se ejecuta en CPU con ONNX Runtime, adecuada para microservicios de clasificación de bajo coste.
- Prototipado y validación de pipelines de cuantización: el repositorio incluye scripts de inferencia, contrato de tensor, etiquetas y evaluación, lo que lo convierte en una referencia reproducible para comparar rutas ONNX, TFLite y QNN.
- Automatización de inventario o control de calidad industrial: clasificar recortes de producto en cadenas de montaje con hardware embebido aarch64 y acelerador HTP.
- Evaluación comparativa de artefactos cuantizados: usar las particiones de ImageNetV2 publicadas (mf, disjoint, topimages-confirm) para medir la degradación de Top-1/Top-5 frente a FP32 en un despliegue concreto.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y las tres rutas INT8):

| Partición | Imágenes | FP32 Top-1 / Top-5 | ONNX Top-1 / Top-5 | TFLite Top-1 / Top-5 | Nativo Top-1 / Top-5 |
|---|---:|---|---|---|---|
| mf | 10.000 | 54,80% / 77,77% | 54,57% / 77,33% | 54,57% / 77,33% | 54,57% / 77,33% |
| disjoint | 3.902 | 63,51% / 86,03% | 63,76% / 85,73% | 63,76% / 85,73% | 63,76% / 85,73% |
| topimages-confirm | 3.869 | 74,83% / 93,05% | 74,41% / 93,05% | 74,41% / 93,05% | 74,41% / 93,05% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,158 | 0,808 | 30,3% |
| tflite | 1,015 | 0,752 | 25,9% |
| nativo | 2,564 | 1,960 | 23,6% |

La referencia se reconstruyó desde el mismo checkpoint con el W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; conserva E/S float en la frontera, mientras que este modelo usa E/S en bytes. La model card advierte de que la validación completa de ImageNet-1k no se midió y que el solapamiento con el preentrenamiento es desconocido.

## Requisitos de hardware

- VRAM: el modelo es de 5,25-5,29 MiB en INT8; cabe en cualquier dispositivo con unos pocos megabytes de memoria disponible.
- GPU recomendadas: no requiere GPU; está orientado a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm (QCS8550).
- Cabe en GPU de consumo: no aplica como requisito; al ser un clasificador de 5 MiB podría ejecutarse en cualquier GPU, pero el diseño apunta a dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU y Linux QNN EP), LiteRT/TFLite (CPU y delegado QNN), QNN nativo con `qnn-net-run` y librerías `libQnnHtp.so` en Linux aarch64 (QAIRT 2.47.0.260601114230).
- Latencia y throughput estimados: p95 de 0,752-1,960 ms en QCS8550 HTP según runtime (ver tabla de latencia); no se publican cifras para CPU de escritorio.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; el despliegue nativo requiere `RUNTIME_DIR` con `qnn-net-run`, `lib/libQnnHtp.so` y librerías de runtime/DSP del objetivo, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formatos | Precisión reportada |
|---|---|---|---|---|---|
| `anan19990108/resnet10t-c3-int8` | no disponible (INT8 5,25-5,29 MiB) | 224x224 RGB | Apache-2.0 | ONNX, TFLite, QNN | ImageNetV2 mf 54,57% Top-1 (INT8) |
| `timm/resnet10t.c3_in1k` (modelo base) | no disponible | 224x224 RGB | Apache-2.0 | safetensors | FP32 ImageNetV2 mf 54,80% Top-1 |
| Referencia Qualcomm AI Hub W8A8 del mismo checkpoint | no disponible | 224x224 RGB | no disponible | ONNX/TFLite/QNN | no disponible (solo se reporta latencia p95) |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni multilingüe.
- La validación completa de ImageNet-1k no se midió; las cifras proceden de tres particiones de ImageNetV2 y el solapamiento con el preentrenamiento es desconocido.
- El preprocesado difiere de los benchmarks del publicador y del paper, por lo que las cifras no son directamente comparables con las publicadas para el modelo base.
- La cuantización INT8 introduce una pérdida relativa de hasta 1 punto porcentual en Top-1/Top-5 según la model card.
- La comparación de latencia se hace contra una referencia reconstruida localmente con distinto presupuesto de optimización y distinta frontera de E/S (float frente a bytes), no contra un modelo publicado por Qualcomm.
- Los artefactos nativos requieren runtime y librerías DSP de Qualcomm suministrados aparte, y están probados solo en QCS8550 con QAIRT 2.47.0.260601114230 y Linux aarch64.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas de WordNet tienen su propia licencia (`THIRD_PARTY_LICENSES.txt`), que debe revisarse antes de uso comercial.
- Riesgo de sesgos y alucinación: al ser un clasificador, el riesgo relevante es el sesgo de las clases de ImageNet y los errores de clasificación en dominios fuera de distribución; no se documentan análisis de sesgo.
- El repositorio figura con 0.0 GB de tamaño y 53 descargas; la disponibilidad y el mantenimiento de los artefactos no están garantizados a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet10t-c3-int8
- Paquete de descarga (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet10t.c3_in1k
- Checkpoint original: https://huggingface.co/timm/resnet10t.c3_in1k/resolve/fef8ff3dffd046f1951abf71d0a48ec16a7d52d3/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet10t.c3_in1k/blob/fef8ff3dffd046f1951abf71d0a48ec16a7d52d3/README.md
- Contrato de tensor: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/SHA256SUMS
