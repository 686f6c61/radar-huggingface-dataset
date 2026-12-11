# anan19990108/resnet50d-ra2-int8

## Resumen

resnet50d-ra2-int8 es una versión cuantizada a INT8 del modelo de clasificación de imágenes timm/resnet50d.ra2_in1k, publicada por el usuario anan19990108. El modelo original es una ResNet-50-D (variante "deep stem" con stem de tres convoluciones) entrenada con el esquema de aumentación RandAugment2 y preentrenada en ImageNet-1k, que clasifica un recorte RGB de 224x224 píxeles en 1.000 clases. Esta ficha distribuye únicamente los artefactos cuantizados, no el modelo base.

El interés de esta publicación es práctico: ofrece tres formatos de despliegue (ONNX, TFLite y contexto QNN para el acelerador HTP de Qualcomm) con pesos y activaciones de 8 bits, pensados para inferencia en CPU y en hardware edge con NPU. El autor documenta una pérdida de precisión inferior a un punto porcentual frente al modelo FP32 en tres particiones de ImageNetV2, y una reducción de latencia p95 de entre el 18% y el 19% frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub.

La relevancia actual reside en la combinación de un backbone clásico y bien conocido con un pipeline de cuantización reproducible y medido sobre hardware concreto (QCS8550), algo poco habitual en repositorios de este tipo. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y su validación se limita a ImageNetV2, sin medición completa sobre el conjunto de validación de ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50-D (CNN residual, variante deep stem), base timm/resnet50d.ra2_in1k |
| Parametros totales | no disponible (el modelo base ResNet-50-D ronda los 25,6 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8); se distribuyen artefactos ONNX, TFLite y contexto QNN |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés, 1.000 clases ImageNet) |
| Licencia | Apache-2.0 (con licencia adicional de etiquetas WordNet en THIRD_PARTY_LICENSES.txt) |
| Formato de pesos | ONNX (.onnx), TFLite (.tflite), contexto QNN (.bin para HTP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-50-D, es decir, una red residual convolucional de 50 capas con un stem "deep" de tres convoluciones en lugar del stem de una sola convolución de la ResNet original. El checkpoint base, timm/resnet50d.ra2_in1k, fue entrenado con el esquema de aumentación RandAugment2 sobre ImageNet-1k. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de preentrenamiento ni uso de RLHF/DPO, ya que no aplica a un clasificador de imágenes supervisado.

La innovación técnica de esta publicación no está en la arquitectura, sino en el proceso de cuantización. El autor genera tres artefactos INT8 independientes con pesos y activaciones de 8 bits, y añade la normalización dentro del propio modelo: la entrada son bytes RGB crudos, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. Además, el modelo usa E/S de tipo byte en lugar de mantener fronteras en coma flotante, lo que reduce el coste de conversión en el pipeline. El contexto QNN está compilado para el HTP de QCS8550 con QAIRT 2.47.0.260601114230 sobre Linux aarch64.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Devuelve los cinco identificadores de clase, etiquetas y probabilidades cuantizadas de clase.
- Normalización integrada: acepta píxeles RGB crudos sin preprocesado externo de normalización.
- Inferencia en CPU mediante ONNX Runtime (con soporte de QNN Execution Provider en Linux) y LiteRT (con delegado QNN en Linux).
- Inferencia nativa en el acelerador HTP de Qualcomm (QCS8550) mediante qnn-net-run y librerías de runtime QNN.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio: es un clasificador discriminativo puro.
- Capacidades multilingües: no aplica; las etiquetas de salida son las 1.000 clases de ImageNet en inglés.

## Casos de uso

- Clasificación de imágenes en el edge con NPU: el contexto QNN compilado para el HTP de QCS8550 permite ejecutar la inferencia en el acelerador neuronal de dispositivos con ese SoC, con una latencia p95 de 2,685 ms por imagen (medida end-to-end incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5). Es adecuado para aplicaciones de cámara o visión embebida con requisitos de latencia estrictos.
- Etiquetado automático de datasets: al clasificar recortes de 224x224 en 1.000 clases con una pérdida inferior a un punto porcentual frente a FP32, puede usarse para preetiquetar grandes volúmenes de imágenes y reducir el trabajo de anotación manual, con revisión humana posterior.
- Filtrado y moderación de contenido visual: la clasificación en clases ImageNet permite descartar o marcar categorías concretas (por ejemplo, contenido no deseado) en pipelines de subida de imágenes, con la ventaja de que el modelo INT8 cabe en CPU y no requiere GPU.
- Preprocesado en pipelines de visión por computador: como extractor de etiquetas barato y rápido en la primera etapa de un sistema mayor, por ejemplo para enrutar imágenes hacia modelos más pesados según su clase predicha.
- Despliegue en dispositivos con recursos limitados: los formatos TFLite y ONNX con E/S de bytes permiten integrar el modelo en aplicaciones móviles o de borde sin dependencias de coma flotante en la frontera del grafo, reduciendo el consumo de memoria y el coste de conversión.
- Benchmarking de cuantización en hardware Qualcomm: el repositorio incluye scripts de evaluación y resultados detallados (evaluation/results.json), por lo que sirve como referencia reproducible para comparar pipelines de cuantización W8A8 en HTP frente a una línea base reconstruida con los valores por defecto de Qualcomm AI Hub.
- Búsqueda visual y organización de fototecas: la salida Top-5 con probabilidades cuantizadas permite agrupar imágenes por clase dominante en aplicaciones de gestión de archivos o catálogos, ejecutándose en CPU sin acelerador dedicado.

## Benchmarks y rendimiento

El autor publica resultados de precisión sobre tres particiones de ImageNetV2, comparando FP32 con los tres caminos INT8 (ONNX, TFLite y nativo), todos ejecutados de forma independiente en Linux HTP y con el mismo recorte bilineal de 224 píxeles.

| Particion ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX Top-1 / Top-5 | TFLite Top-1 / Top-5 | Nativo Top-1 / Top-5 |
|---|---:|---|---|---|---|
| mf | 10.000 | 68,73% / 88,09% | 68,72% / 87,63% | 68,72% / 87,63% | 68,72% / 87,63% |
| disjoint | 3.902 | 76,76% / 94,23% | 76,65% / 94,13% | 76,65% / 94,13% | 76,65% / 94,13% |
| topimages-confirm | 3.869 | 84,52% / 97,39% | 84,29% / 97,29% | 84,29% / 97,29% | 84,29% / 97,29% |

La pérdida relativa es inferior a un punto porcentual en todos los casos. El autor advierte que el preprocesado difiere de los benchmarks del publicador y del paper, que se desconoce el solapamiento con el preentrenamiento y que no se midió el conjunto completo de validación de ImageNet-1k.

En latencia, medida sobre QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230 (diez calentamientos, 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,836 | 1,483 | 19,3% |
| tflite | 1,546 | 1,262 | 18,4% |
| nativo | 3,308 | 2,685 | 18,8% |

La referencia se reconstruye desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes existente; no es un modelo publicado por Qualcomm. La comparación mide artefactos desplegables con presupuestos de optimización local distintos, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo está pensado para CPU y NPU; el tamaño del repositorio es de 0,1 GB, por lo que el peso de los artefactos es muy reducido.
- GPU recomendadas: no se documenta uso de GPU; el pipeline de referencia es CPU (ONNX Runtime, LiteRT) y NPU (HTP de QCS8550).
- ¿Cabe en GPU de consumo? No se proporcionan datos de despliegue en GPU de consumo; el modelo está orientado a CPU y a hardware edge con Qualcomm.
- Opciones de despliegue: ONNX Runtime (CPU y QNN Execution Provider en Linux), LiteRT (CPU y delegado QNN en Linux), y ejecución nativa con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.260601114230. Los ejemplos requieren Python 3.12 en un host Linux.
- Latencia y throughput: p95 de 1,483 ms (ONNX), 1,262 ms (TFLite) y 2,685 ms (nativo) sobre QCS8550 HTP, incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto.
- Para la ejecución nativa, RUNTIME_DIR debe contener qnn-net-run, lib/libQnnHtp.so y las librerías de runtime y DSP del target correspondientes, que se suministran por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50d-ra2-int8 (este) | no disponible (base ResNet-50-D) | 224x224 RGB | Top-1 68,72% en ImageNetV2 mf (INT8) | Apache-2.0 | Hugging Face, 0 descargas |
| timm/resnet50d.ra2_in1k (base) | no disponible | 224x224 RGB | Top-1 68,73% en ImageNetV2 mf (FP32) | Apache-2.0 | Hugging Face (timm) |
| Referencia Qualcomm AI Hub W8A8 | no disponible | 224x224 RGB | comprobada en 500 imágenes de diagnóstico, sin cifra publicada en la información disponible | no disponible | reconstruida por el autor, no publicada por Qualcomm |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (por ejemplo, otras ResNet cuantizadas o clasificadores edge) para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet; no es un modelo generativo ni un detector de objetos, y no ofrece cajas delimitadoras.
- Riesgo de sesgo heredado del dataset ImageNet-1k: las clases y su distribución reflejan los sesgos de la recolección original de imágenes y etiquetas WordNet.
- La validación se realizó únicamente sobre ImageNetV2 (tres particiones), no sobre el conjunto completo de validación de ImageNet-1k; el propio autor lo señala como limitación.
- El preprocesado usado en la evaluación difiere del de los benchmarks del publicador y del paper, y se desconoce el solapamiento con el preentrenamiento, por lo que las cifras no son directamente comparables con las publicadas para el modelo base.
- La comparación de latencia se hace contra una referencia reconstruida por el autor con la cuantización por defecto de Qualcomm AI Hub, no contra un modelo oficial de Qualcomm; mide artefactos con distintos presupuestos de optimización.
- El contexto QNN está compilado para un hardware concreto (QCS8550 HTP) y una versión concreta de QAIRT (2.47.0.260601114230); no es portable a otros SoC o versiones de runtime sin recompilación.
- La ejecución nativa requiere librerías de runtime y DSP suministradas por separado, lo que añade complejidad de despliegue.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni validación independiente por parte de la comunidad.
- Licencia Apache-2.0 para el modelo, pero las etiquetas WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt, que debe revisarse antes de un uso comercial de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet50d-ra2-int8
- Modelo base (timm/resnet50d.ra2_in1k): https://huggingface.co/timm/resnet50d.ra2_in1k
- README del checkpoint base fijado: https://huggingface.co/timm/resnet50d.ra2_in1k/blob/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b/README.md
- Checkpoint original: https://huggingface.co/timm/resnet50d.ra2_in1k/resolve/ea1a9b5ed97c7ca1b1401a81bbf9a19c9044797b/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/evaluation/results.json
- Artefacto ONNX: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/onnx/model.onnx
- Artefacto TFLite: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/resnet50d-ra2-int8/blob/main/qnn/linux-aarch64-htp/context.bin
