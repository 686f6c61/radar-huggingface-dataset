# anan19990108/resnet26t-ra2-int8

## Resumen

resnet26t-ra2-int8 es una versión cuantizada a INT8 del modelo de clasificación de imágenes timm/resnet26t.ra2_in1k, publicada por el usuario anan19990108. Se trata de una red neuronal convolucional ResNet con cuello de botella (bottleneck) y 26 capas troncales, entrenada originalmente sobre ImageNet-1k con recetas de aumento de datos RandAugment y técnicas de "resnet-t" (variante con capas convolucionales separables en profundidad en el stem). El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet.

La relevancia de esta ficha no está en la arquitectura en sí, sino en el empaquetado: el autor distribuye tres artefactos cuantizados de forma independiente (ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm) con pesos y activaciones de 8 bits, pensados para despliegue en dispositivos edge con NPU. El modelo incorpora la normalización dentro del grafo y acepta píxeles RGB en bruto como entrada, lo que simplifica la integración en pipelines de producción.

El repositorio es de tamaño mínimo (0.0 GB reportados en la API, aunque contiene los tres artefactos), tiene cero descargas y cero likes en el momento de la consulta, y se publicó el 11 de diciembre de 2026. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con bottleneck, variante "resnet26t" (timm), stem con convolución separable en profundidad |
| Parametros totales | no disponible (el modelo base timm/resnet26t.ra2_in1k ronda los 16 M, pero no se confirma en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (context.bin para HTP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet de 26 capas troncales en la variante "t" de la familia timm, que introduce convoluciones separables en profundidad en el stem para reducir el coste computacional manteniendo la capacidad representativa. El modelo base timm/resnet26t.ra2_in1k fue entrenado sobre ImageNet-1k con la receta "ra2" (RandAugment v2) y resolución de 224 píxeles. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento (equivalentes a épocas), de la composición del dataset más allá de ImageNet-1k, ni de si hubo fases de ajuste fino con RLHF o DPO (no aplicable en clasificación de imágenes).

La innovación técnica de esta publicación es la cuantización post-entrenamiento a INT8 de pesos y activaciones, con tres backends independientes validados. El autor reporta que la normalización está embebida en el grafo y que la entrada es de píxeles RGB en bruto (NCHW para ONNX y nativo, NHWC con signo para TFLite). La cuantización se calibró con un conjunto de 400 imágenes y se comparó contra una referencia reconstruida con los valores por defecto W8A8 de Qualcomm AI Hub, manteniendo E/S en coma flotante en la referencia y E/S en bytes en este modelo. El autor advierte explícitamente que la comparación mide artefactos desplegables con distintos presupuestos de optimización, no algoritmos de cuantización aislados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Inferencia cuantizada INT8 en CPU (ONNX Runtime, LiteRT) y en NPU (delegado QNN de Qualcomm, HTP).
- Tres formatos de despliegue intercambiables con el mismo contrato de entrada/salida: ONNX, TFLite y contexto QNN nativo.
- Normalización incorporada en el grafo: no requiere preprocesado externo de media/desviación típica.
- Salida de cinco identificadores de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el contexto QNN para HTP permite ejecutar la inferencia en el acelerador Hexagon de un QCS8550 con latencias p95 de 2,343 ms en la ruta nativa, adecuado para aplicaciones de cámara en tiempo real.
- Etiquetado automático de lotes de imágenes en pipelines de datos: al aceptar píxeles RGB en bruto y devolver las cinco clases principales con probabilidades, se puede integrar en scripts de curación de datasets sin preprocesado adicional.
- Moderación de contenido visual en servidores sin GPU: la variante ONNX se ejecuta en CPU con ONNX Runtime y ofrece p95 de 1,165 ms, suficiente para clasificar flujos moderados de imágenes en un servidor convencional.
- Aplicaciones móviles Android con LiteRT: la variante TFLite con entrada NHWC con signo se integra en el runtime LiteRT de Android y permite clasificación en dispositivo sin conexión, con p95 de 1,058 ms en el hardware medido.
- Prototipado rápido de sistemas de visión: al ser un modelo pequeño y con licencia Apache-2.0, sirve como baseline de clasificación para comparar contra modelos más grandes antes de invertir en infraestructura.
- Filtrado previo en pipelines de visión más complejos: usar la clasificación ImageNet como etapa de enrutamiento (por ejemplo, descartar imágenes que no pertenecen a categorías de interés) antes de pasar a un modelo mayor, reduciendo el coste computacional global.
- Validación de pipelines de cuantización: los tres artefactos y el informe de precisión (evaluation/results.json) permiten reproducir y comparar el impacto de la cuantización INT8 frente a FP32 en un modelo convolucional estándar.

## Benchmarks y rendimiento

El autor reporta precisión Top-1 / Top-5 sobre tres particiones de ImageNetV2, comparando FP32 con las tres rutas INT8 (ONNX, TFLite y nativa). No se midió la validación completa de ImageNet-1k.

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 64,24% / 84,59% | 64,00% / 84,48% | 64,00% / 84,48% | 64,00% / 84,48% |
| disjoint | 3.902 | 72,40% / 91,88% | 72,32% / 91,44% | 72,32% / 91,44% | 72,32% / 91,44% |
| topimages-confirm | 3.869 | 81,99% / 96,15% | 82,14% / 96,28% | 82,14% / 96,28% | 82,14% / 96,28% |

La pérdida relativa de cada ruta INT8 respecto a FP32 es inferior a 1 punto porcentual en todas las particiones. El autor advierte que el preprocesado difiere de los benchmarks del publicador y del paper, y que se desconoce el solapamiento con el conjunto de preentrenamiento.

En latencia, medido sobre QCS8550 HTP con QAIRT 2.47.0.260601114230 (tiempo extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,511 | 1,165 | 22,9% |
| tflite | 1,304 | 1,058 | 18,9% |
| native | 2,977 | 2,343 | 21,3% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es de visión y se despliega en CPU o NPU. El peso INT8 de una ResNet26t ronda los pocos megabytes, pero el tamaño exacto del artefacto no se detalla en la información proporcionada.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y a NPU Qualcomm Hexagon HTP (QCS8550). No se reportan mediciones en GPU.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo podría ejecutar la variante ONNX, aunque no se aportan cifras de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT (CPU y delegado QNN en Linux), y ejecución nativa mediante qnn-net-run con libQnnHtp.so y librerías DSP del runtime de Qualcomm (QAIRT 2.47.0.260601114230).
- Latencia y throughput: p95 de 1,165 ms (ONNX), 1,058 ms (TFLite) y 2,343 ms (nativo) en QCS8550 HTP, según la metodología descrita. No se reporta throughput agregado ni latencia en otras plataformas.
- Requisitos de entorno: Python 3.12 en host Linux; el despliegue nativo requiere mantener el layout del paquete en el target Linux aarch64 y disponer por separado de RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y las librerías de runtime/DSP correspondientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/resnet26t-ra2-int8 | no disponible (base ~16 M, sin confirmar) | 224x224 RGB | Top-1 64,00% en ImageNetV2 mf (INT8) | Apache-2.0 | Hugging Face, 0 descargas |
| timm/resnet26t.ra2_in1k (FP32) | ~16 M (no confirmado) | 224x224 RGB | Top-1 64,24% en ImageNetV2 mf (FP32) | Apache-2.0 | Hugging Face (timm) |
| Referencia W8A8 Qualcomm AI Hub (reconstruida por el autor) | mismo checkpoint | 224x224 RGB | comprobada en 500 imágenes de diagnóstico, sin cifra publicada | Apache-2.0 (derivada) | no publicada como artefacto independiente |

La comparación con otros modelos de clasificación de la misma categoría (por ejemplo, MobileNetV3 o EfficientNet-B0 en variantes INT8) no está disponible en la información proporcionada, por lo que no se incluyen cifras que no se puedan respaldar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al entrenarse sobre ImageNet-1k, hereda los sesgos de etiquetado y representación de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: el modelo solo procesa imágenes de 224x224 RGB; no maneja texto ni otros idiomas. El preprocesado debe respetar el contrato de entrada (NCHW para ONNX/nativo, NHWC con signo para TFLite) y la normalización ya está embebida.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar la atribución (NOTICE) y cumplir la licencia de las etiquetas WordNet (THIRD_PARTY_LICENSES.txt).
- Caveats para producción: el autor no midió la validación completa de ImageNet-1k; el preprocesado difiere del usado en los benchmarks del publicador y se desconoce el solapamiento con el conjunto de preentrenamiento. La comparación de latencia mide artefactos con distintos presupuestos de optimización, no algoritmos de cuantización aislados. El despliegue nativo requiere librerías de runtime Qualcomm suministradas por separado. El repositorio tiene cero descargas y cero likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet26t-ra2-int8
- Modelo base (timm/resnet26t.ra2_in1k): https://huggingface.co/timm/resnet26t.ra2_in1k
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet26t.ra2_in1k/blob/3dbfc891fe1d40740d8d5586227bd64c3664383c/README.md
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet26t.ra2_in1k/resolve/3dbfc891fe1d40740d8d5586227bd64c3664383c/model.safetensors
- Licencia Apache-2.0 del repositorio: https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/assets/labels.json
- Detalles de evaluación y artefactos: https://huggingface.co/anan19990108/resnet26t-ra2-int8/blob/main/evaluation/results.json
