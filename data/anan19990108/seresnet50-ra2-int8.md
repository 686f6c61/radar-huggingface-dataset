# anan19990108/seresnet50-ra2-int8

## Resumen

SE-ResNet50-ra2 INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/seresnet50.ra2_in1k, publicado por el usuario anan19990108. Se distribuye en tres formatos de despliegue (ONNX, TFLite y contexto QNN para el HTP de Qualcomm) y clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet. La cuantización es completamente entera (pesos y activaciones a 8 bits) y el modelo incorpora la normalización en su interior, aceptando píxeles RGB en bruto como entrada.

El interés de esta ficha radica en que ofrece artefactos listos para ejecución en dispositivos con NPU Qualcomm (QCS8550 HTP) y en CPU mediante ONNX Runtime o LiteRT, con una pérdida de precisión inferior a 1 punto porcentual respecto al modelo FP32 de referencia. El repositorio ocupa 0,1 GB y cada artefacto pesa entre 27,26 y 27,93 MiB, lo que lo hace apto para despliegues en el borde.

Al tratarse de un modelo de visión por computador y no de un modelo de lenguaje, no dispone de ventana de contexto, capacidades de generación de texto ni soporte multilingüe; su única tarea es la clasificación de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SE-ResNet50 (ResNet-50 con bloques Squeeze-and-Excitation), variante ra2 del catálogo timm |
| Parámetros totales | no disponible (el checkpoint base timm/seresnet50.ra2_in1k no detalla el recuento en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (no aplica; salida de 1.000 clases ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (27,49 MiB), TFLite (27,93 MiB), QNN context bin para HTP Linux aarch64 (27,26 MiB) |

## Arquitectura y entrenamiento

El modelo base es timm/seresnet50.ra2_in1k, una ResNet-50 con módulos Squeeze-and-Excitation entrenada con la receta ra2 de timm sobre ImageNet-1k. La información proporcionada no detalla el número de tokens ni la composición del dataset de entrenamiento, ni si hubo técnicas de ajuste fino adicionales; solo se indica que el checkpoint original está fijado en el commit 8118272381463a53463a4f6e34af166bffc83555 del repositorio de timm.

La innovación técnica de esta versión es la cuantización W8A8 con E/S de bytes: el modelo acepta píxeles RGB en bruto (NCHW para ONNX y nativo, NHWC con signo para TFLite) e incorpora internamente la normalización, lo que elimina capas de preprocesado en flotante en el dispositivo. Los tres artefactos se calibraron con un conjunto de 400 imágenes y se validaron de forma independiente en Linux sobre el HTP de Qualcomm (QAIRT 2.47.0.260601114230). El contexto QNN nativo se ejecuta mediante qnn-net-run con las librerías libQnnHtp.so y el runtime/DSP correspondiente, que el usuario debe aportar por separado.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Inferencia cuantizada a 8 bits en CPU (ONNX Runtime, LiteRT) y en NPU Qualcomm HTP (contexto QNN nativo).
- Normalización integrada: acepta píxeles RGB en bruto sin preprocesado en flotante.
- Salida de Top-5 con identificadores de clase, etiquetas y probabilidades cuantizadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en el borde con NPU Qualcomm: el contexto QNN está pensado para ejecutarse en el HTP de un QCS8550 con Linux aarch64, con una latencia p95 de 3,173 ms por imagen (incluyendo decodificación JPEG, recorte, empaquetado e inferencia), lo que permite procesar vídeo o lotes de fotos en tiempo real sin GPU.
- Servicio de clasificación en CPU con ONNX Runtime: el artefacto ONNX de 27,49 MiB se ejecuta en CPU estándar con una latencia p95 de 1,896 ms en el entorno de referencia medido, adecuado para microservicios de etiquetado de imágenes en servidores sin acelerador.
- Aplicaciones móviles y embebidas con LiteRT: el modelo TFLite de 27,93 MiB se integra en apps Android o Linux embebido mediante el delegado QNN, con una latencia p95 de 1,433 ms en el HTP de referencia.
- Filtrado y moderación de contenido en pipelines de ingestión: al clasificar en las 1.000 clases de ImageNet con E/S de bytes y sin preprocesado en flotante, se puede encadenar directamente tras el decodificador de imagen para descartar o etiquetar lotes masivos.
- Etiquetado automático de catálogos y activos digitales: el modelo asigna Top-5 con probabilidades cuantizadas, suficiente para generar metadatos preliminares en bibliotecas de imágenes antes de una revisión humana.
- Validación de calidad de imagen en cámaras industriales: la inferencia de milisegundos en el HTP permite clasificar cada captura en línea y detectar categorías inesperadas en la línea de producción.
- Benchmark de cuantización en dispositivos Qualcomm: el paquete incluye scripts de inferencia para ONNX, TFLite y nativo, útil para comparar precisión y latencia entre rutas de ejecución antes de desplegar un modelo propio cuantizado.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 68,27% / 88,46% | 68,16% / 88,11% | 68,16% / 88,11% | 68,16% / 88,11% |
| disjoint | 3.902 | 76,55% / 94,64% | 76,73% / 94,49% | 76,73% / 94,49% | 76,73% / 94,49% |
| topimages-confirm | 3.869 | 84,65% / 97,52% | 84,67% / 97,57% | 84,67% / 97,57% | 84,67% / 97,57% |

Cada pérdida relativa queda dentro de 1 punto porcentual respecto a FP32. No se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (mediana de cuatro valores p95 por brazo, 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluye E/S de fichero, carga y creación de contexto):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 2,288 | 1,896 | 17,1% |
| tflite | 1,704 | 1,433 | 15,9% |
| nativo | 4,966 | 3,173 | 36,1% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU o NPU; cada artefacto ocupa entre 27,26 y 27,93 MiB en disco y un espacio similar en memoria.
- GPU recomendadas: no se documenta ejecución en GPU; las rutas validadas son CPU (ONNX Runtime, LiteRT) y NPU Qualcomm HTP (QCS8550).
- GPU de consumo: no disponible; el modelo está pensado para CPU y NPU, no para tarjetas gráficas de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT (CPU y delegado QNN), y ejecución nativa con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia y throughput: p95 de 1,896 ms (ONNX), 1,433 ms (TFLite) y 3,173 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG, recorte, empaquetado e inferencia.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; en el objetivo nativo se necesitan qnn-net-run, lib/libQnnHtp.so y las librerías de runtime/DSP correspondientes, aportadas por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seresnet50-ra2-int8 (este) | no disponible | 224x224 RGB, E/S de bytes | ImageNetV2 mf: 68,16% Top-1 (INT8) | Apache-2.0 | Hugging Face, 3 formatos |
| timm/seresnet50.ra2_in1k (FP32) | no disponible | 224x224 RGB, flotante | ImageNetV2 mf: 68,27% Top-1 (FP32) | Apache-2.0 | Hugging Face (checkpoint base) |
| Referencia W8A8 de Qualcomm AI Hub | no disponible | 224x224 RGB, E/S flotante | no disponible (verificada en 500 imágenes diagnósticas) | no disponible | Reconstruida localmente, no publicada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera descripciones.
- El preprocesado difiere del usado en benchmarks de paper o editor; el solapamiento con el conjunto de preentrenamiento es desconocido y no se midió la validación completa de ImageNet-1k.
- La precisión reportada corresponde a ImageNetV2, no a ImageNet-1k; los valores no son directamente comparables con las cifras habituales de la literatura.
- El contexto QNN nativo está validado únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras plataformas o versiones de QAIRT no están verificadas.
- La ejecución nativa requiere que el usuario aporte qnn-net-run, libQnnHtp.so y las librerías de runtime/DSP, que no se incluyen en el paquete.
- La comparación de latencia frente a la referencia W8A8 de Qualcomm AI Hub no aísla algoritmos de cuantización: ambos artefactos difieren en el presupuesto de optimización local y en el tipo de E/S (bytes frente a flotante).
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt; conviene revisarla antes de uso comercial.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios distintos de ImageNet.
- El repositorio tiene 61 descargas y 0 likes; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/seresnet50-ra2-int8
- Paquete de descarga (ONNX, TFLite, QNN): https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn
- Modelo base timm/seresnet50.ra2_in1k: https://huggingface.co/timm/seresnet50.ra2_in1k
- Checkpoint original (commit fijado): https://huggingface.co/timm/seresnet50.ra2_in1k/resolve/8118272381463a53463a4f6e34af166bffc83555/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/seresnet50.ra2_in1k/blob/8118272381463a53463a4f6e34af166bffc83555/README.md
