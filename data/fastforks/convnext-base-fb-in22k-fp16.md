# fastforks/convnext-base-fb-in22k-fp16

## Resumen

`fastforks/convnext-base-fb-in22k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_base.fb_in22k`, un modelo de vision por computador de la familia ConvNeXt en su variante base, preentrenado por los autores de ConvNeXt sobre ImageNet-22k y distribuido por la libreria `timm`. El modelo original es una red neuronal convolucional pura de tipo transformerizado que resuelve tareas de clasificacion y extraccion de caracteristicas visuales, y esta version concreta no introduce cambios arquitectonicos ni reentrenamiento: solo reduce el peso de los tensores a FP16 manteniendo en FP32 aquellos sensibles a la precision.

La relevancia de esta ficha es acotada: se trata de un artefacto derivado, publicado por el usuario `fastforks` el 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta. Su interes practico es la reduccion del tamano del checkpoint de 439,85 MB a 348,81 MB (aproximadamente un 20,7 % menos), lo que facilita la descarga y el almacenamiento en pipelines de inferencia CUDA en FP16. No es un modelo de lenguaje: no genera texto, no soporta tool calling y no tiene ventana de contexto.

El modelo base ConvNeXt-Base tiene del orden de 88,6 millones de parametros (dato del modelo original, no confirmado en la informacion proporcionada) y una resolucion de entrada tipica de 224x224 pixeles, con 22.000 clases en la fase de preentrenamiento ImageNet-22k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con bloques tipo transformer), variante Base |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base ConvNeXt-Base ronda los 88,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (MLP output weights, LayerScale y cabeza de clasificacion) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (checkpoint y conversion); el proyecto ConvNeXt original conserva su aviso MIT en NOTICE |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Tamano del checkpoint | 348,81 MB (frente a 439,85 MB del original) |
| Modelo base | timm/convnext_base.fb_in22k |
| Libreria | fastforks |
| SHA-256 esperado del checkpoint | b909968e87d2af32d711a520a35f7c3ba81fa56e80685694339ad341edb295a1 |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional disenada por Facebook AI Research (Liu et al., 2022) que moderniza la CNN clasica adoptando decisiones de diseno propias de los Vision Transformers: kernels grandes de 7x7 en depthwise convolution, normalizacion LayerNorm en lugar de BatchNorm, funcion de activacion GELU, menos capas de normalizacion y una estructura de macro-bloques similar a la de Swin. La variante Base emplea una etapa inicial de patchify con convolucion de 4x4 y cuatro etapas con relaciones de canales 1:1:2:4, con bloques repetidos en proporcion 3:3:27:3.

El checkpoint `convnext_base.fb_in22k` fue preentrenado sobre ImageNet-22k (aproximadamente 14 millones de imagenes y 22.000 clases) y es la base que `timm` distribuye para fine-tuning posterior. Esta copia concreta no ha sido reentrenada: es una conversion de precision realizada con las herramientas `convert_fp16.py` del proyecto FastForks, que deja en FP16 la mayoria de tensores y conserva en FP32 los pesos de salida de las capas MLP (`stages.X.blocks.Y.mlp.fc2`), la cabeza de clasificacion (`head.fc`) y otros tensores sensibles a la precision, porque el tronco CUDA los multiplica por LayerScale antes del redondeo. La validacion publicada en la model card indica que, en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden identicos en los modos "portable" (342 tensores, 1 llamada golden) y "kernels" (379 tensores, 1 llamada golden).

## Capacidades

- Extraccion de caracteristicas visuales y clasificacion de imagenes (el checkpoint base esta preentrenado en ImageNet-22k y requiere fine-tuning o una cabeza de clasificacion para tareas concretas).
- Backbone para deteccion de objetos, segmentacion semantica e instancia, y estimacion de profundidad cuando se combina con cabezas especificas (uso habitual de ConvNeXt en frameworks como mmdetection o Detectron2).
- Aprendizaje por transferencia en dominios con pocos datos, gracias al preentrenamiento en ImageNet-22k.
- Inferencia en FP16 en GPU CUDA con reduccion de huella de memoria y de ancho de banda de descarga.
- No soporta generacion de texto, razonamiento linguistico, codigo, tool calling, agentes, modo thinking, audio ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Clasificacion de imagenes en produccion: usar el checkpoint como inicializacion y anadir una cabeza lineal entrenada sobre el dominio objetivo; la version FP16 reduce el coste de almacenamiento y de carga en nodos de inferencia CUDA.
- Backbone para deteccion de objetos: integrarlo como columna vertebral en frameworks como mmdetection o Detectron2, sustituyendo el backbone ResNet por ConvNeXt-Base para mejorar la precision en tareas de localizacion.
- Segmentacion semantica en imagenes medicas o industriales: fine-tuning con cabezas tipo UPerNet o Mask R-CNN sobre datasets pequenos, aprovechando el preentrenamiento en ImageNet-22k.
- Sistemas de moderacion de contenido visual: clasificador de imagenes en un pipeline de revision automatica, donde la inferencia FP16 permite mayor throughput por GPU.
- Extraccion de embeddings para busqueda visual o recuperacion por similitud: usar las activaciones de la penultima capa como representacion y construir un indice vectorial para busqueda de imagenes.
- Control de calidad en lineas de fabricacion: clasificacion de defectos en imagenes industriales con fine-tuning sobre un conjunto reducido de muestras etiquetadas.
- Clasificacion de fauna, flora o documentos escaneados: tareas de vision clasica donde ConvNeXt-Base ofrece un equilibrio razonable entre precision y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion de equivalencia numerica frente al checkpoint original (tensores de runner y salidas golden identicos en RTX 5060 Ti en los modos portable y kernels), no metricas de precision como ImageNet top-1, COCO mAP o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; para un ConvNeXt-Base de ~88,6 M de parametros en FP16, el peso ocupa unos 350 MB y la activacion depende del tamano de lote y de la resolucion de entrada (tipicamente 224x224).
- GPU recomendadas: la model card cita una RTX 5060 Ti como plataforma de validacion; por tamano, el modelo cabe en cualquier GPU consumer moderna con al menos 4-6 GB de VRAM para lotes pequenos.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: el checkpoint esta pensado para el runtime FastForks (libreria `fastforks`) en CUDA FP16; tambien puede cargarse con `timm` o PyTorch estandar si se respeta el formato safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/convnext-base-fb-in22k-fp16 | ~88,6 M (no confirmado en la ficha) | Imagen 224x224 (tipico) | Apache-2.0 | Hugging Face, repo de 0,3 GB |
| timm/convnext_base.fb_in22k (original) | ~88,6 M | Imagen 224x224 (tipico) | Apache-2.0 | Hugging Face, checkpoint de 439,85 MB |
| ConvNeXt-Base (pesos oficiales FAIR) | ~88,6 M | Imagen 224x224 (tipico) | MIT (proyecto original) | GitHub de Facebook Research |
| ResNet-50 (referencia CNN clasica) | ~25,6 M | Imagen 224x224 | Apache-2.0 (via timm) | Hugging Face / timm |

La comparativa se limita a variantes del mismo modelo y a una referencia CNN clasica; no se dispone de datos de benchmarks en la informacion proporcionada para comparar precision entre ellos.

## Limitaciones y advertencias

- Es un checkpoint base preentrenado en ImageNet-22k: sin fine-tuning no resuelve tareas concretas de clasificacion con etiquetas de dominio.
- La conversion a FP16 puede introducir diferencias numericas minimas frente al original; la model card solo valida equivalencia en una RTX 5060 Ti y en dos modos concretos, no en todo el espacio de hardware.
- Los pesos de salida de las capas MLP y la cabeza de clasificacion se mantienen en FP32 de forma deliberada; modificar esa decision puede degradar la precision.
- Licencia Apache-2.0 para el checkpoint y la conversion, con aviso MIT del proyecto ConvNeXt original en NOTICE; es necesario conservar ambos avisos en redistribuciones.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni multilingues, y no debe evaluarse con benchmarks de LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay historial de uso comunitario ni validacion independiente.
- El pipeline no esta declarado en la ficha de Hugging Face, por lo que la integracion automatica con `transformers` no esta garantizada.
- Riesgo de sesgo heredado del dataset ImageNet-22k (clases desbalanceadas, sesgos geograficos y culturales en las anotaciones), no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/convnext-base-fb-in22k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/convnext_base.fb_in22k
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_base.fb_in22k/resolve/9afd4146adabf1b6e861d0f1ac2e7baa7c8dd1b7/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/cae8bce0c26dc834e68cc19e595fc15a5a434b0f/tools
- Paper de ConvNeXt (referencia del modelo base): no disponible como enlace en la informacion proporcionada.
