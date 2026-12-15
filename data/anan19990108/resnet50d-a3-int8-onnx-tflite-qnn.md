# anan19990108/resnet50d-a3-int8-onnx-tflite-qnn

## Resumen

ResNet50d-a3 INT8 es una versión cuantizada a 8 bits del clasificador de imágenes timm/resnet50d.a3_in1k, publicada por el usuario anan19990108. El artefacto distribuye el mismo modelo en tres formatos de despliegue en el borde: ONNX, TFLite y un contexto nativo QNN para el Hexagon Tensor Processor (HTP) de Qualcomm. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet.

La relevancia de esta ficha está en que no se trata de un modelo nuevo, sino de un paquete de inferencia optimizado y verificado: incluye cuantización W8A8 (pesos y activaciones de 8 bits), normalización embebida en el grafo, entrada en bytes RGB sin preprocesado externo y mediciones de latencia y precisión comparadas con el modelo FP32 original y con una referencia reconstruida con la herramienta por defecto de Qualcomm AI Hub. El repositorio ocupa 0,1 GB y cada artefacto pesa entre 24,7 y 25,1 MiB.

El modelo base es una ResNet50d (variante con capa de "deep stem" y bloque de downsample mejorado) entrenada con la receta a3 de timm sobre ImageNet-1k. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales más allá de la atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50d (CNN residual, variante "d" de timm) |
| Parametros totales | no disponible en la informacion proporcionada (modelo base ResNet50d, del orden de 25 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (24,83 MiB), TFLite (25,11 MiB), QNN context (24,71 MiB) |
| Entrada | RGB crudo 224x224; NCHW para ONNX/nativo, NHWC con signo para TFLite |
| Salida | 1.000 clases ImageNet con probabilidades cuantizadas |
| Normalizacion | incluida en el grafo del modelo |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es una ResNet50d, una red neuronal convolucional residual de 50 capas en la que el "stem" inicial usa tres convoluciones (en lugar de las dos de la ResNet50 estándar) y el bloque de downsample emplea un diseño mejorado. El checkpoint base, timm/resnet50d.a3_in1k, fue entrenado con la receta a3 de timm sobre ImageNet-1k con resolución de 224x224 píxeles. No se dispone de datos sobre el número exacto de épocas, composición del dataset ni si hubo aumentos de datos específicos más allá de la receta estándar de timm.

La innovación de esta publicación no está en el entrenamiento sino en el pipeline de cuantización y empaquetado. Los tres formatos usan cuantización W8A8 con calibración sobre un conjunto de 400 imágenes, y la normalización se ha fusionado dentro del grafo para aceptar bytes RGB crudos como entrada. El contexto QNN está compilado para el HTP de QCS8550 con QAIRT 2.47.0.260601114230 en Linux aarch64. La model card indica que la referencia de comparación se reconstruyó desde el mismo checkpoint con la configuración W8A8 por defecto de Qualcomm AI Hub y el mismo conjunto de calibración, manteniendo I/O en punto flotante, mientras que este modelo usa I/O en bytes; por tanto, la comparación de latencia mide artefactos desplegables con distintos presupuestos de optimización local, no algoritmos de cuantización aislados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en el HTP de Qualcomm mediante el contexto QNN nativo.
- Preprocesado integrado: acepta bytes RGB crudos y aplica la normalización internamente.
- Devuelve las cinco clases principales con sus etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el artefacto TFLite de 25,11 MiB y el contexto QNN de 24,71 MiB permiten ejecutar la clasificación en un smartphone o en un SoC Qualcomm sin conexión a la nube, con latencias p95 de 1,275 ms (TFLite) y 2,685 ms (nativo) medidas en QCS8550 HTP.
- Moderación de contenido en el borde: el modelo puede filtrar categorías de ImageNet en tiempo real dentro de una cámara o un dispositivo IoT, reduciendo el ancho de banda al no enviar las imágenes a un servidor.
- Etiquetado automático de catálogos de imagen: en un pipeline de procesamiento por lotes, ONNX Runtime en CPU permite clasificar grandes volúmenes de recortes 224x224 con un modelo de 24,83 MiB y sin dependencias de GPU.
- Prototipado de visión en aplicaciones de robótica o drones: la variante QNN nativa está pensada para SoCs con HTP, de modo que un dron con QCS8550 puede clasificar escenas a bordo con latencia sub-3 ms.
- Clasificación previa en pipelines de visión más complejos: el modelo sirve como etapa rápida de filtrado o enrutamiento antes de un modelo mayor, aprovechando su bajo coste de cómputo y su tamaño reducido.
- Validación de pipelines de cuantización: al incluir métricas de precisión frente a FP32 en tres splits de ImageNetV2 y mediciones de latencia frente a una referencia reconstruida, el paquete es útil como caso de estudio reproducible para ingenieros que calibran modelos W8A8 para Qualcomm.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma entrada para FP32 y las tres rutas HTP de Linux):

| Split de ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 66,61% / 86,16% | 66,48% / 86,05% | 66,48% / 86,05% | 66,48% / 86,05% |
| disjoint | 3.902 | 74,47% / 92,31% | 74,45% / 92,08% | 74,45% / 92,08% | 74,45% / 92,08% |
| topimages-confirm | 3.869 | 82,61% / 96,30% | 82,40% / 96,25% | 82,40% / 96,25% | 82,40% / 96,25% |

La pérdida relativa de cada ruta cuantizada frente a FP32 es inferior a 1 punto porcentual. La model card advierte de que el preprocesado difiere de los benchmarks del editor y del paper, que se desconoce el solapamiento con el preentrenamiento y que no se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; tiempo extremo a extremo con decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,854 | 1,489 | 19,7% |
| tflite | 1,557 | 1,275 | 18,1% |
| nativo | 3,315 | 2,685 | 19,0% |

## Requisitos de hardware

- VRAM/RAM: al estar cuantizado a INT8, cada artefacto pesa entre 24,71 y 25,11 MiB, por lo que la huella en memoria es mínima y cabe en cualquier dispositivo con unas decenas de MiB libres.
- GPU recomendadas: no aplica; el modelo está pensado para CPU (ONNX Runtime, LiteRT) y para el Hexagon Tensor Processor de Qualcomm. No se documenta ejecución en GPU NVIDIA.
- GPU de consumo: no aplica; el modelo no está orientado a GPU de escritorio.
- Despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y QNN delegate en Linux) y ejecución nativa con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia medida: p95 de 1,489 ms (ONNX), 1,275 ms (TFLite) y 2,685 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5, sin I/O de archivos ni carga de contexto.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; el paquete nativo requiere qnn-net-run, lib/libQnnHtp.so y las librerías de runtime/DSP del objetivo, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50d-a3 INT8 (este) | ResNet50d (orden de 25 M, no detallado) | Imagen 224x224 RGB | ImageNetV2 mf: 66,48% Top-1 | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| timm/resnet50d.a3_in1k (FP32) | ResNet50d | Imagen 224x224 RGB | ImageNetV2 mf: 66,61% Top-1 | Apache-2.0 | Hugging Face, safetensors |
| Referencia Qualcomm AI Hub W8A8 | ResNet50d | Imagen 224x224 RGB | No publicada en la ficha (verificada en 500 imágenes de diagnóstico) | Apache-2.0 (derivada) | No publicada como artefacto |
| Otras ResNet50 cuantizadas INT8 | ResNet50 (orden de 25 M) | Imagen 224x224 RGB | No disponible | Variable | Hugging Face, ONNX/TFLite |

La comparativa con modelos de la misma categoría fuera del ecosistema timm/Qualcomm no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y de representación de ese dataset; no se documenta un análisis específico de sesgos.
- Alucinación: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta ante imágenes fuera de distribución o recortes mal encuadrados.
- Contexto e idioma: no aplica; es un clasificador de visión con entrada fija de 224x224 píxeles y sin capacidades lingüísticas.
- Preprocesado: la model card advierte de que el preprocesado usado en las mediciones difiere de los benchmarks del editor y del paper, y que se desconoce el solapamiento con el preentrenamiento; los números de precisión no son directamente comparables con los publicados por timm.
- Cobertura de evaluación: no se midió la validación completa de ImageNet-1k; las cifras provienen de tres splits de ImageNetV2.
- Latencia: las mediciones son específicas de QCS8550 HTP con QAIRT 2.47.0.260601114230; no deben extrapolarse a otros SoCs ni a otras versiones de QAIRT.
- Dependencias nativas: la ruta QNN requiere librerías de runtime y DSP suministradas por separado y no incluidas en el repositorio.
- Licencia: Apache-2.0 permite uso comercial, pero las etiquetas de WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt, que debe revisarse antes de redistribuir.
- Repositorio con muy poca tracción (74 descargas, 0 likes) y sin resultados de terceros que validen las cifras de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet50d.a3_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet50d.a3_in1k/resolve/ec3a00f2c039542078d2d103e6bb5852e9865923/model.safetensors
- README fijado del modelo base: https://huggingface.co/timm/resnet50d.a3_in1k/blob/ec3a00f2c039542078d2d103e6bb5852e9865923/README.md
- Artefacto ONNX: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Artefacto TFLite: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Contrato de tensores: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet50d-a3-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
