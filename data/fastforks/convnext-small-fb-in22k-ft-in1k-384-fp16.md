# fastforks/convnext-small-fb-in22k-ft-in1k-384-fp16

## Resumen

`fastforks/convnext-small-fb-in22k-ft-in1k-384-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_small.fb_in22k_ft_in1k_384`, un modelo de vision por computador de la familia ConvNeXt-Small entrenado por los autores de ConvNeXt y distribuido por la libreria `timm`. El modelo original fue preentrenado en ImageNet-22k y ajustado finamente en ImageNet-1k a resolucion 384x384, lo que lo convierte en un backbone de clasificacion de imagenes y extraccion de caracteristicas de proposito general.

La aportacion de esta ficha no es un modelo nuevo, sino un artefacto optimizado para inferencia en CUDA con FP16: reduce el peso del checkpoint de 200,93 MB a 149,39 MB sin reentrenamiento, manteniendo en FP32 los tensores sensibles a la precision (pesos de salida de las MLP, que se multiplican por LayerScale antes del redondeo, y la cabeza de clasificacion). Es relevante para desarrolladores que despliegan ConvNeXt-Small en produccion y quieren ahorrar ancho de banda y almacenamiento sin cambiar el comportamiento numerico del modelo.

El modelo es una red convolucional pura (no transformer), con unos 50 millones de parametros, licencia Apache-2.0 y formato de pesos safetensors. No es un modelo de lenguaje: no genera texto ni soporta tool calling; su ambito es la vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con bloques tipo transformer: depthwise conv 7x7, LayerNorm, GELU, LayerScale) |
| Parametros totales | Aproximadamente 50 millones (ConvNeXt-Small, segun timm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 384x384) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (pesos `mlp.fc2` y cabeza de clasificacion); el checkpoint original esta en FP32 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (checkpoint original de timm); aviso MIT del proyecto ConvNeXt en NOTICE |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ConvNeXt-Small es una red neuronal convolucional disenada por los autores de ConvNeXt (Liu et al., 2022) que moderniza ResNet adoptando decisiones de diseno propias de los transformers: kernel depthwise de 7x7, normalizacion LayerNorm en lugar de BatchNorm, funcion de activacion GELU, LayerScale en cada bloque y una estructura de "stages" con relaciones de reduccion 4:1:1:1. El checkpoint base `fb_in22k_ft_in1k_384` fue preentrenado por Facebook/Meta en ImageNet-22k y posteriormente ajustado finamente en ImageNet-1k a 384x384 pixeles.

Esta variante concreta no implica reentrenamiento alguno: es una conversion de precision realizada por FastForks el 17 de diciembre de 2026 con sus herramientas de conversion (publicadas en GitHub bajo Apache-2.0). La conversion mantiene en FP32 los pesos de salida de las MLP (`mlp.fc2` de todos los bloques) porque el trunk CUDA los multiplica por LayerScale antes del redondeo, y preserva la cabeza de clasificacion donde existe. El resultado se valido en una RTX 5060 Ti comparando el checkpoint original cargado en CUDA FP16 con esta copia: ambos producen tensores de runner y salidas golden identicos en los modos "portable" (344 tensores, 1 llamada golden) y "kernels" (381 tensores, 1 llamada golden). El SHA-256 esperado del archivo convertido es `d5b6b20bed921039c509f4080cf4aebaf06ed86abfdf6b95afaae56498e5fd8f`.

## Capacidades

- Clasificacion de imagenes en ImageNet-1k (1000 clases) a resolucion 384x384.
- Extraccion de caracteristicas visuales (embeddings) para tareas descendentes: deteccion, segmentacion, recuperacion de imagenes, clasificacion de dominio especifico.
- Aprendizaje por transferencia: fine-tuning sobre datasets propios con la cabeza de clasificacion reemplazada.
- Inferencia en precision mixta FP16 en CUDA con comportamiento numerico equivalente al checkpoint original (validado por el autor).
- Reduccion de huella en disco y en descarga (25,7 % menos que el original).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede servir como clasificador directo de 1000 clases o, tras reemplazar la cabeza, de un conjunto propio; su tamano de ~50 M de parametros y 149 MB en FP16 permite desplegarlo en una GPU consumer con latencia baja.
- Extraccion de embeddings para busqueda visual: usar la salida del penultimo bloque como vector de caracteristicas para indexar un catalogo de imagenes y recuperar similares por distancia coseno o producto escalar.
- Filtrado y moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias predefinidas antes de publicarlas, aprovechando la resolucion 384x384 para captar detalle fino.
- Control de calidad industrial: fine-tuning sobre imagenes de linea de produccion para detectar defectos; ConvNeXt-Small ofrece un equilibrio entre precision y coste computacional adecuado para inferencia en el borde.
- Backbone para deteccion o segmentacion: sustituir el backbone ResNet de frameworks como Detectron2 o MMDetection por ConvNeXt-Small para tareas de vision densa con requisitos moderados de VRAM.
- Clasificacion medica o cientifica de imagenes: punto de partida preentrenado en ImageNet-22k que generaliza bien con pocos datos etiquetados tras fine-tuning, util en dominios con datasets pequenos.
- Servicio de inferencia en CUDA FP16: desplegar el checkpoint convertido en un servidor con TensorRT o torch.compile para reducir el uso de memoria y el tiempo de carga respecto al original FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada por el autor es de equivalencia numerica entre el checkpoint original y esta conversion (tensores de runner y salidas golden identicos en RTX 5060 Ti, modos "portable" y "kernels"), no de precision sobre ImageNet u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 para pesos (~149 MB) mas activaciones; con batch moderado y entrada 384x384, el consumo tipico se situa en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM; el autor valido la conversion en una RTX 5060 Ti (16 GB).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti, etc.), e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se distribuye para el runner de FastForks (libreria `fastforks`); al ser un checkpoint de `timm` convertido a safetensors, tambien puede cargarse con `timm` o PyTorch si se respeta el mapeo de nombres de tensores, y exportarse a ONNX o TensorRT para produccion.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fastforks/convnext-small-fb-in22k-ft-in1k-384-fp16 | ~50 M | 384x384 | Apache-2.0 | safetensors (FP16 mixto) | Conversion FP16 del checkpoint timm; 149,39 MB |
| timm/convnext_small.fb_in22k_ft_in1k_384 | ~50 M | 384x384 | Apache-2.0 | safetensors (FP32) | Checkpoint original; 200,93 MB |
| ConvNeXt-Tiny (timm) | ~28 M | 224x224 | Apache-2.0 | safetensors | Menor coste, menor precision esperada |
| ConvNeXt-Base (timm) | ~89 M | 224x224 | Apache-2.0 | safetensors | Mayor precision, mayor coste |
| ResNet-50 (timm) | ~25 M | 224x224 | Apache-2.0 | safetensors | Alternativa clasica; arquitectura CNN tradicional |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso en ese sentido es invalido.
- La conversion FP16 puede introducir diferencias numericas minimas frente al checkpoint original en hardware distinto al validado (RTX 5060 Ti); para maxima fidelidad, usar el checkpoint original en FP32.
- El modelo esta entrenado en ImageNet-22k/1k, por lo que hereda los sesgos de esas bases de datos (clases desequilibradas, sesgos de representacion) y puede degradarse en dominios muy distintos.
- La resolucion de entrada fija de 384x384 limita el detalle disponible en imagenes de muy alta resolucion sin tecnicas adicionales de recorte o mosaico.
- La licencia Apache-2.0 permite uso comercial, pero el aviso MIT del proyecto ConvNeXt debe conservarse en las redistribuciones (ver NOTICE).
- La ficha del modelo no documenta el pipeline de inferencia ni los idiomas; no hay datos de benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-small-fb-in22k-ft-in1k-384-fp16
- Modelo base en timm: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k_384
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
