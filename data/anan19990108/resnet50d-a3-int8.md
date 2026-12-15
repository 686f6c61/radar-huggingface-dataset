# anan19990108/resnet50d-a3-int8

## Resumen

ResNet50d-a3 INT8 es una versión cuantizada a 8 bits del clasificador de imágenes ResNet50d-a3 (base `timm/resnet50d.a3_in1k`), publicada por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm (SoC QCS8550). El modelo integra la normalización en su grafo, de modo que la entrada son bytes RGB en crudo (NCHW para ONNX/nativo y NHWC con signo para TFLite).

Su relevancia radica en que demuestra una cuantización W8A8 (pesos y activaciones de 8 bits) que reduce la latencia de inferencia entre un 18% y un 20% frente a una referencia reconstruida con el flujo por defecto de Qualcomm AI Hub, manteniendo la precisión Top-1/Top-5 dentro de 1 punto porcentual respecto al modelo FP32 en los conjuntos de ImageNetV2 evaluados. El paquete completo ocupa aproximadamente 0,1 GB, con artefactos individuales de unos 25 MiB, lo que lo hace adecuado para despliegue en el borde (edge) y dispositivos móviles con aceleradores NPU.

El modelo se publica bajo licencia Apache-2.0, con atribución adicional para las etiquetas de WordNet. No es un modelo generativo ni multimodal: es un clasificador de imagen supervisado, derivado directamente de un checkpoint de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50d (CNN residual, variante d de timm) |
| Parametros totales | no disponible (checkpoint base `timm/resnet50d.a3_in1k`; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8, pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (tarea de vision; etiquetas en ingles via WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (24,83 MiB), TFLite (25,11 MiB), QNN context binario (24,71 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet50d, una red neuronal convolucional residual de la familia ResNet-50 con el ajuste "d" de `timm` (que modifica el bloque inicial y la configuración de canales respecto al ResNet-50 estándar). El modelo base `timm/resnet50d.a3_in1k` fue preentrenado en ImageNet-1k; no se dispone de detalles adicionales sobre el número de tokens, composición del dataset o si hubo etapas de ajuste fino específicas en la información proporcionada.

La innovación técnica de esta ficha es la cuantización: se generan tres artefactos INT8 independientes (ONNX, TFLite y QNN) con pesos y activaciones de 8 bits, normalización embebida en el grafo y entrada/salida en bytes en lugar de tensores float. La calibración se realizó, según la model card, con el conjunto de calibración de 400 imágenes existente en el flujo de Qualcomm AI Hub. La evaluación compara cada ruta de ejecución (ONNX Runtime CPU, LiteRT CPU, QNN HTP nativo) contra el modelo FP32 usando el mismo recorte bilineal de 224 píxeles.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 con normalización integrada (entrada en bytes crudos).
- Tres formatos de despliegue: ONNX (CPU ONNX Runtime y QNN EP en Linux), TFLite (CPU LiteRT y QNN delegate en Linux) y QNN context nativo para el HTP de QCS8550.
- Devuelve las cinco clases principales con etiquetas y probabilidades cuantizadas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el modelo en formato TFLite o QNN se integra en aplicaciones Android o Linux embebido para etiquetar fotos en local sin conexión, aprovechando su tamaño de ~25 MiB y la aceleración por NPU.
- Moderación de contenido visual en tiempo real: con una latencia p95 de ~1,3-2,7 ms en QCS8550, puede procesar flujos de vídeo o cámaras y filtrar categorías no deseadas antes de subir contenido a un servidor.
- Clasificación en pipelines de visión por computador en servidor: la variante ONNX se ejecuta en ONNX Runtime CPU para preetiquetar grandes lotes de imágenes en tareas de indexación o búsqueda visual.
- Automatización de inventario y control de calidad industrial: se usa como clasificador de recortes de producto o defectos en cámaras industriales conectadas a un SoC con NPU, reduciendo el coste de inferencia frente a modelos en FP32.
- Prototipado rápido de sistemas de reconocimiento de imagen: al ser un modelo pequeño y con licencia permisiva, sirve como línea base para comparar cuantizaciones o para validar un pipeline antes de escalar a modelos mayores.
- Evaluación de herramientas de cuantización y despliegue: el repositorio incluye scripts de inferencia ONNX/TFLite y un flujo nativo QNN, por lo que es útil como referencia reproducible para medir precisión y latencia de artefactos INT8 en hardware Qualcomm.
- Clasificación offline en entornos con recursos limitados: al caber en ~25 MiB por formato, puede embeberse en firmware o contenedores pequeños donde no es viable cargar modelos de cientos de MB.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, comparación FP32 frente a las tres rutas INT8):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 66,61% / 86,16% | 66,48% / 86,05% | 66,48% / 86,05% | 66,48% / 86,05% |
| disjoint | 3.902 | 74,47% / 92,31% | 74,45% / 92,08% | 74,45% / 92,08% | 74,45% / 92,08% |
| topimages-confirm | 3.869 | 82,61% / 96,30% | 82,40% / 96,25% | 82,40% / 96,25% | 82,40% / 96,25% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto; 10 warmups y 500 imágenes por ejecución):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,854 | 1,489 | 19,7% |
| tflite | 1,557 | 1,275 | 18,1% |
| nativo | 3,315 | 2,685 | 19,0% |

La referencia se reconstruyó desde el mismo checkpoint con el flujo W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. No se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; los artefactos pesan entre 24,71 y 25,11 MiB, por lo que el consumo de memoria es muy reducido (del orden de decenas de MiB más los buffers de ejecución del runtime).
- GPU recomendadas: no se especifican GPU de escritorio; el despliegue está orientado a CPU (ONNX Runtime, LiteRT) y a la NPU HTP de Qualcomm (QCS8550).
- Cabe en GPU de consumo: no disponible (no se han publicado pruebas en GPU de consumo).
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT (CPU y QNN delegate en Linux), y ejecución nativa QNN con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64.
- Latencia y throughput estimados: p95 entre 1,275 ms (TFLite) y 2,685 ms (nativo) en QCS8550 HTP; no se proporciona throughput en imágenes por segundo ni latencias en CPU de escritorio.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; para la ruta nativa se necesita QAIRT 2.47.0.260601114230 y las librerías de runtime/DSP del objetivo, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/resnet50d-a3-int8 | no disponible (base ResNet50d) | imagen 224x224 RGB | Top-1 66,48% (ImageNetV2 mf, INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| timm/resnet50d.a3_in1k (FP32) | no disponible | imagen 224x224 RGB | Top-1 66,61% (ImageNetV2 mf, FP32) | Apache-2.0 | Hugging Face, safetensors |
| Referencia W8A8 de Qualcomm AI Hub (mismo checkpoint) | no disponible | imagen 224x224 RGB | no disponible en la información | no disponible | artefacto local reconstruido, no publicado |

No se han proporcionado datos de otros modelos comparables (por ejemplo, otras variantes de ResNet50 cuantizadas) en la información disponible.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet; no es un modelo generativo ni multimodal y no admite texto, audio ni otras tareas.
- La validación completa de ImageNet-1k no se midió; los resultados de precisión proceden de tres splits de ImageNetV2 y el solapamiento con el preentrenamiento es desconocido.
- El preprocesamiento de la evaluación difiere de los benchmarks del publicador/paper, por lo que los números no son directamente comparables con los publicados para el modelo base.
- La latencia medida corresponde únicamente a QCS8550 HTP con QAIRT 2.47.0.260601114230; no hay datos de latencia en CPU de escritorio ni en otras NPU.
- La ruta nativa QNN requiere librerías de runtime/DSP suministradas por separado y un entorno Linux aarch64 concreto; no es un despliegue portable.
- Riesgo de sesgo y alucinación: al ser un clasificador supervisado, hereda los sesgos de ImageNet-1k y puede asignar etiquetas erróneas con alta confianza en imágenes fuera de dominio; no se han publicado análisis de sesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las etiquetas de WordNet tienen su propia licencia (incluida en `THIRD_PARTY_LICENSES.txt`) que debe revisarse antes de uso comercial.
- La cuantización introduce una pérdida de precisión de hasta 1 punto porcentual frente a FP32; en dominios distintos de ImageNetV2 la degradación podría ser mayor y no está medida.
- El repositorio tiene 74 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet50d-a3-int8
- Paquete ONNX/TFLite/QNN: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet50d.a3_in1k
- Checkpoint original: https://huggingface.co/timm/resnet50d.a3_in1k/resolve/ec3a00f2c039542078d2d103e6bb5852e9865923/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/assets/labels.json
- Resultados de evaluación: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/evaluation/results.json
