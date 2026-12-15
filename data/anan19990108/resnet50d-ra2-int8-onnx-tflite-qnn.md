# anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn

## Resumen

ResNet50d-ra2 INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/resnet50d.ra2_in1k, publicada por el usuario anan19990108. El modelo original es una ResNet-50 con arquitectura ResNet-D y entrenamiento con el esquema de aumento de datos RA2 (Revisited Augmentation 2), preentrenada en ImageNet-1k y capaz de clasificar recortes RGB de 224x224 píxeles en 1.000 clases.

La aportación de esta ficha no es un modelo nuevo, sino un paquete de despliegue optimizado: el mismo checkpoint convertido a tres formatos con pesos y activaciones de 8 bits (W8A8), pensados para entornos de borde y aceleradores Qualcomm. Incluye un modelo ONNX (24,83 MiB), un modelo TFLite (25,11 MiB) y un contexto nativo QNN para el HTP de la plataforma QCS8550 (24,71 MiB), con contrato de entrada documentado y scripts de inferencia.

Es relevante porque demuestra un flujo de cuantización reproducible con pérdida de precisión inferior a 1 punto porcentual frente a FP32 en ImageNetV2, y porque reduce la latencia p95 entre un 18% y un 19% respecto a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con variante ResNet-D (timm resnet50d), aumento RA2 |
| Parametros totales | No disponible en la model card (el checkpoint FP32 de referencia es ResNet-50d, en torno a 25,6 M de parámetros; dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) en ONNX, TFLite y QNN |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes; las etiquetas están en inglés vía WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (24,83 MiB), TFLite (25,11 MiB), QNN context.bin (24,71 MiB) |

## Arquitectura y entrenamiento

El modelo base es timm/resnet50d.ra2_in1k: una ResNet-50 con el bloque ResNet-D (que modifica el camino descendente de la conexión residual) entrenada con el esquema de aumento de datos RA2 sobre ImageNet-1k. La model card no proporciona el número de tokens ni detalles del dataset de preentrenamiento más allá de ImageNet-1k, ni indica si hubo fases de ajuste fino adicionales.

Sobre ese checkpoint se aplica una cuantización post-entrenamiento a INT8 con pesos y activaciones de 8 bits. La model card indica que el modelo incorpora la normalización en su interior y que la entrada es RGB en bruto: NCHW para ONNX y nativo, y NHWC con signo para TFLite. Se proporcionan tres artefactos ejecutables independientemente (ONNX Runtime en CPU y EP QNN en Linux, LiteRT en CPU y delegado QNN en Linux, y contexto QNN nativo para HTP). La calibración de la referencia se realizó con un conjunto de 400 imágenes, y la comparación de latencia se hizo con 10 calentamientos y 500 imágenes por ejecución en orden ABBABAAB, reportando la mediana de cuatro valores p95 por brazo.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Devuelve las cinco clases principales con identificadores, etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm mediante QNN.
- Preprocesado integrado: normalización incluida en el grafo, entrada en bytes RGB en bruto.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües; es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo ONNX o TFLite de ~25 MiB cabe en memoria de dispositivos con recursos limitados y permite etiquetar imágenes localmente sin conexión, gracias a su cuantización INT8 y a la normalización integrada.
- Aceleración en plataformas Qualcomm: el contexto QNN nativo está probado en el HTP de QCS8550 con QAIRT 2.47.0.260601114230, lo que permite integrar la clasificación en cámaras o dispositivos IoT con ese SoC y reducir la latencia p95 a 2,685 ms en la medición end-to-end.
- Filtrado y organización de catálogos de imágenes: con 68,72% de Top-1 en ImageNetV2 mf, el modelo es adecuado para preetiquetar grandes volúmenes de imágenes antes de una revisión humana o de un ajuste fino posterior.
- Moderación y triaje visual en pipelines de contenido: la inferencia en CPU con ONNX Runtime permite clasificar imágenes en servidores sin GPU, con un coste de memoria bajo (modelo de 24,83 MiB) y latencia predecible.
- Prototipado de aplicaciones móviles con LiteRT: el artefacto TFLite de 25,11 MiB se integra en aplicaciones Android o Linux con el delegado QNN, facilitando pruebas de clasificación en dispositivo.
- Evaluación comparativa de cuantización: el paquete incluye resultados de precisión y latencia frente a FP32 y frente a una referencia W8A8, lo que lo convierte en un caso reproducible para estudiar el impacto de la cuantización en modelos de visión.
- Despliegue en entornos aarch64 Linux: los scripts de inferencia y el contrato de tensor documentado permiten reproducir el flujo completo (empaquetado, ejecución nativa y decodificación de resultados) en hosts Linux aarch64.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma entrada para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 68,73% / 88,09% | 68,72% / 87,63% | 68,72% / 87,63% | 68,72% / 87,63% |
| disjoint | 3.902 | 76,76% / 94,23% | 76,65% / 94,13% | 76,65% / 94,13% | 76,65% / 94,13% |
| topimages-confirm | 3.869 | 84,52% / 97,39% | 84,29% / 97,29% | 84,29% / 97,29% | 84,29% / 97,29% |

Latencia end-to-end en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,836 | 1,483 | 19,3% |
| tflite | 1,546 | 1,262 | 18,4% |
| nativo | 3,308 | 2,685 | 18,8% |

La model card advierte de que la referencia se reconstruyó con la cuantización W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes, que no es un modelo publicado por Qualcomm, y que la comparación mide artefactos desplegables con presupuestos de optimización distintos. Tampoco se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo pesa ~25 MiB en cualquiera de los tres formatos y puede ejecutarse en CPU o en el HTP de Qualcomm. No se proporcionan cifras de memoria en GPU.
- GPU recomendadas: no disponible; la model card no menciona GPU. Las rutas probadas son CPU (ONNX Runtime, LiteRT) y HTP de QCS8550.
- Cabe en GPU de consumo: no hay datos al respecto; por tamaño (~25 MiB) sería viable en cualquier GPU, pero no se ha documentado.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), QNN nativo con qnn-net-run y libQnnHtp.so (QAIRT 2.47.0.260601114230, Linux aarch64). Se requiere Python 3.12 en host Linux para los scripts de ejemplo.
- Latencia y throughput: p95 de 1,483 ms (ONNX), 1,262 ms (TFLite) y 2,685 ms (nativo) en QCS8550 HTP, con 500 imágenes por ejecución y 10 calentamientos. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50d-ra2 INT8 (este) | No disponible (base ResNet-50d) | No aplica (imagen 224x224) | Top-1 68,72% en ImageNetV2 mf (INT8); 68,73% FP32 | Apache-2.0 | Hugging Face, 67 descargas |
| timm/resnet50d.ra2_in1k (FP32) | No disponible | No aplica | Top-1 68,73% en ImageNetV2 mf | Apache-2.0 | Hugging Face (modelo base) |
| Referencia W8A8 Qualcomm AI Hub | No disponible | No aplica | Precisión comprobada en 500 imágenes de diagnóstico; latencia p95 1,836/1,546/3,308 ms | No disponible | Reconstruida localmente, no publicada por Qualcomm |

No se han proporcionado comparativas con otros clasificadores de la misma categoría (por ejemplo, otras ResNet o EfficientNet cuantizadas); los únicos puntos de comparación son el checkpoint FP32 y la referencia W8A8 descrita en la model card.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet; no es un modelo generativo ni multilingüe.
- La validación completa de ImageNet-1k no se midió; los resultados proceden de tres splits de ImageNetV2 y el solapamiento con el preentrenamiento es desconocido.
- El preprocesado difiere de los benchmarks del publicador o del paper, por lo que las cifras no son directamente comparables con las publicadas para el modelo original.
- La comparación de latencia frente a la referencia W8A8 mide artefactos con presupuestos de optimización distintos y no aísla algoritmos de cuantización.
- La ruta nativa QNN requiere el runtime y las librerías DSP de Qualcomm (qnn-net-run, libQnnHtp.so) suministradas por separado, y está probada únicamente en QCS8550 con una versión concreta de QAIRT.
- Los ejemplos requieren Python 3.12 en host Linux; no se documenta compatibilidad con Windows ni macOS.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas de WordNet tienen su propia licencia (THIRD_PARTY_LICENSES.txt) que debe revisarse para uso comercial.
- Riesgo de sesgo y alucinación: no se documentan sesgos; al ser un clasificador, no hay alucinación en el sentido generativo, pero sí errores de clasificación propios de un Top-1 de ~68-84% según el split.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet50d.ra2_in1k
- Checkpoint original: https://huggingface.co/timm/resnet50d.ra2_in1k/resolve/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/resnet50d-ra2-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
