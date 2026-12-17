# fastforks/convnext-tiny-fb-in22k-ft-in1k-384-fp16

## Resumen

`fastforks/convnext-tiny-fb-in22k-ft-in1k-384-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_tiny.fb_in22k_ft_in1k_384`, una red neuronal convolucional ConvNeXt-Tiny para clasificacion de imagenes en ImageNet-1k a 384x384 pixeles, preentrenada en ImageNet-22k y afinada en ImageNet-1k. El modelo original lo desarrollan los autores de ConvNeXt (Liu et al., Facebook AI Research y UC Berkeley) y lo distribuye la libreria `timm` bajo licencia Apache-2.0; esta version la publica el usuario `fastforks`.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un afinado adicional, sino una reempaquetado de pesos que reduce el tamano del checkpoint de 114,37 MB a 84,74 MB (un 25,9 % menos) sin reentrenamiento, pensado para descargas mas ligeras y para inferencia CUDA en FP16. Los tensores sensibles a precision (pesos de salida de las MLP, `stages.*.blocks.*.mlp.fc2.*`, y la cabeza de clasificacion `head.fc`) se mantienen en FP32.

El modelo tiene 28,6 millones de parametros aproximadamente (ConvNeXt-Tiny), una ventana de contexto no aplica al ser una CNN de vision, y su uso previsto es la clasificacion de imagenes y el extractor de caracteristicas visuales en pipelines de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con bloques estilo transformer: depthwise conv 7x7, LayerNorm, GELU, LayerScale) |
| Parametros totales | ~28,6 M (ConvNeXt-Tiny; dato no explicito en la ficha, derivado de la arquitectura base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 384x384 px) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precision mixta); el checkpoint original esta en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors (FP16, ~84,74 MB) |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una red convolucional pura disenada para competir con Vision Transformers modernos. Cada bloque aplica una convolucion depthwise de 7x7, normalizacion LayerNorm, una MLP invertida con activacion GELU y un modulo LayerScale, con downsampleo entre etapas mediante convoluciones 2x2. La entrada de esta variante es de 384x384 pixeles, lo que permite clasificar imagenes con mayor resolucion que la version 224.

El entrenamiento original consta de dos fases: preentrenamiento en ImageNet-22k (14,2 millones de imagenes, ~21.800 clases) y afinado en ImageNet-1k (1,28 millones de imagenes, 1.000 clases). No se ha realizado ningun reentrenamiento en esta conversion: `fastforks` aplica unicamente una conversion de precision el 2026-12-17, manteniendo en FP32 los tensores `stages.*.blocks.*.mlp.fc2.*` (pesos de salida de las MLP, porque el trunk CUDA los multiplica por LayerScale antes de redondear) y `head.fc` (cabeza de clasificacion). La validacion se realizo en una RTX 5060 Ti comparando tensores y salidas golden en modos `portable` (182 tensores, 1 llamada golden) y `kernels` (201 tensores, 1 llamada golden), con resultados identicos al checkpoint original cargado en CUDA FP16.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (etiquetas estandar de ImageNet).
- Extraccion de caracteristicas visuales (embeddings) desde las etapas intermedias o la salida del pooling global, util para transfer learning y recuperacion de imagenes.
- Backbone para tareas de vision descendentes (deteccion, segmentacion, clasificacion de dominio especifico) tras afinado.
- Inferencia en FP16 en CUDA con reduccion de memoria y de ancho de banda de descarga respecto al checkpoint FP32.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision generativa, audio ni capacidades multilingues: es un clasificador de imagenes puro.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1.000 categorias con una sola pasada directa, adecuado para moderacion de contenido, catalogacion de productos o filtrado de imagenes en pipelines de ingesta.
- Extraccion de embeddings para busqueda visual: usando la salida del pooling global como vector de 768 dimensiones, se puede construir un indice vectorial para recuperacion de imagenes similares o deduplicacion de un catalogo.
- Backbone para transfer learning en dominios especificos: al ser un checkpoint afinado en ImageNet-1k a 384x384, sirve como inicializacion para reentrenar la cabeza en datasets propios (medicina, industria, satelite) con menos datos que entrenar desde cero.
- Clasificacion de alta resolucion: la variante 384x384 conserva mas detalle que la 224x224, util en inspeccion de defectos industriales, lectura de placas o analisis de documentos donde el detalle fino importa.
- Prototipado rapido en equipos con GPU de consumo: al ocupar ~85 MB en FP16, cabe en cualquier GPU consumer y permite iterar rapido en cuadernos o scripts de evaluacion.
- Servicio de inferencia ligero en CPU/GPU: el modelo es lo bastante pequeno para desplegarse en contenedores pequenos o en el borde (edge) con latencias de milisegundos, sin necesidad de aceleradores de gran formato.
- Etiquetado automatico previo a anotacion humana: generar pseudo-etiquetas sobre grandes volumenes de imagenes para acelerar la creacion de datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia numerica frente al checkpoint original (tensores y salidas golden identicos en RTX 5060 Ti, modos `portable` y `kernels`), no metricas de precision como top-1/top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: ~85 MB de pesos en FP16 mas activaciones; con batch 1 y entrada 384x384, el pico de memoria ronda unos cientos de MB, muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16 (RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti, A100, H100). El modelo es tan pequeno que no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con soporte FP16.
- Opciones de despliegue: inferencia via `timm`/PyTorch con CUDA FP16 (modo previsto por el autor), exportacion a ONNX Runtime, TensorRT o TorchScript; tambien es viable en CPU con PyTorch u ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (~28,6 M de parametros), se espera latencia de pocos milisegundos por imagen en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-Tiny (este, FP16) | ~28,6 M | 384x384 | IN-22k -> IN-1k | Apache-2.0 | Hugging Face (fastforks) |
| ConvNeXt-Tiny original (timm, FP32) | ~28,6 M | 384x384 | IN-22k -> IN-1k | Apache-2.0 | Hugging Face (timm) |
| ResNet-50 (timm) | ~25,6 M | 224x224 | IN-1k | Apache-2.0 | Hugging Face (timm) |
| DeiT-Small (timm) | ~22,1 M | 224x224 | IN-1k | Apache-2.0 | Hugging Face (timm) |

La diferencia frente al original de `timm` es exclusivamente de formato: misma arquitectura, mismos pesos, pero 84,74 MB en FP16 frente a 114,37 MB en FP32, con tensores sensibles mantenidos en FP32. Frente a ResNet-50 y DeiT-Small, ConvNeXt-Tiny a 384x384 ofrece mayor resolucion de entrada y un preentrenamiento en ImageNet-22k, a costa de un coste computacional algo mayor por imagen.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no genera texto, no responde preguntas y no admite prompts; cualquier uso fuera de clasificacion o extraccion de caracteristicas requiere afinado.
- Riesgo de sesgo: hereda los sesgos de ImageNet-22k/1k (representacion desigual de paises, culturas y demografias), lo que puede degradar la precision en dominios no representados.
- La conversion FP16 puede introducir diferencias numericas minimas frente al checkpoint FP32 en entradas fuera de la distribucion de validacion; el autor solo valido con salidas golden en una RTX 5060 Ti.
- La licencia Apache-2.0 permite uso comercial, pero el NOTICE conserva el aviso MIT del proyecto ConvNeXt original; hay que mantener esas atribuciones al redistribuir.
- No se han publicado metricas de precision ni latencias en la ficha; cualquier decision de produccion deberia validarse con un conjunto de evaluacion propio.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni soporte.
- No es un modelo de lenguaje: no aplica la etiqueta de "longitud de contexto" ni capacidades multilingues.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/convnext-tiny-fb-in22k-ft-in1k-384-fp16
- Modelo base en timm: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k_384
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k_384/resolve/32c741ba106f9e062174ef829354a16719c3dcac/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
- Repositorio ConvNeXt (Facebook Research): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt (arXiv): https://arxiv.org/abs/2201.03545
