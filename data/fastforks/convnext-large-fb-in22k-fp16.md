# fastforks/convnext-large-fb-in22k-fp16

## Resumen

`fastforks/convnext-large-fb-in22k-fp16` es una conversion a precision mixta (FP16 con tensores sensibles en FP32) del checkpoint `timm/convnext_large.fb_in22k`, la variante Large de la familia ConvNeXt entrenada por los autores de ConvNeXt y distribuida por la libreria `timm` bajo licencia Apache-2.0. El modelo original es una red neuronal convolucional pura para vision por computador, preentrenada sobre ImageNet-22k (aproximadamente 22.000 clases), lo que la convierte en una base solida para tareas de clasificacion, deteccion y segmentacion mediante fine-tuning.

La aportacion de esta ficha no es un modelo nuevo sino una redistribucion optimizada para inferencia: el checkpoint pasa de 919,23 MB a 715,73 MB sin reentrenamiento, manteniendo en FP32 los pesos de salida de los bloques MLP (porque el trunk de CUDA los multiplica por LayerScale antes de redondear) y la cabeza de clasificacion cuando esta presente. El autor valida en una RTX 5060 Ti que la copia produce tensores y salidas doradas identicos al original cuando ambos se cargan en CUDA FP16.

Es relevante para desarrolladores que despliegan modelos de vision en produccion con `timm` o `fastforks`: reduce el peso en disco y el ancho de banda de descarga sin degradar la salida numerica, y ofrece un script de reproduccion reproducible con verificacion SHA-256. No es un modelo de lenguaje ni tiene capacidades de generacion de texto; es exclusivamente un backbone de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Large (red convolucional pura con bloques residuales, depthwise convolution 7x7, LayerScale y LayerNorm) |
| Parametros totales | no disponible (el repo ocupa 0,7 GB en FP16; el checkpoint original 919,23 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con precision mixta: vectores y tensores sensibles en FP32; el resto en FP16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (checkpoint); aviso MIT del proyecto ConvNeXt original retenido en NOTICE |
| Formato de pesos | safetensors (`convnext_large.fb_in22k-fp16.safetensors`) |
| Libreria | fastforks |
| Modelo base | `timm/convnext_large.fb_in22k` |
| Tamano del repo | 0,7 GB |
| SHA-256 del checkpoint | `10655f377709bd5a0764bd45da9ced2d73aadced1c42cf73147ae173032749db` |

## Arquitectura y entrenamiento

ConvNeXt Large es una red neuronal convolucional disenada para competir con Vision Transformers manteniendo la simplicidad de las CNN. Su arquitectura se inspira en el diseno de Swin Transformer: usa kernels grandes (7x7) en convoluciones depthwise, normalizacion LayerNorm en lugar de BatchNorm, activacion GELU, menos capas de normalizacion y una estructura de etapas con ratios de downsampling 4:1:1:1. Cada bloque incorpora LayerScale, un factor escalar aprendible por canal que estabiliza el entrenamiento profundo.

El checkpoint `fb_in22k` corresponde al preentrenamiento de los autores de ConvNeXt sobre ImageNet-22k (aproximadamente 22.000 clases, ~14 millones de imagenes), seguido de un fine-tuning sobre ImageNet-1k en el caso de la variante final. No se dispone en la informacion proporcionada del numero exacto de tokens o imagenes vistas, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision supervisado). La conversion realizada por fastforks no implica reentrenamiento: es una transformacion de precision de los pesos originales.

La innovacion tecnica de esta ficha concreta es la preservacion selectiva de precision: los pesos `mlp.fc2` de todos los bloques se mantienen en FP32 porque el trunk de CUDA los multiplica por LayerScale antes de redondear, de modo que cuantizarlos a FP16 introduciria error numerico. La cabeza de clasificacion (`head.fc`) tambien se conserva en FP32 cuando existe. El resultado son 342 tensores en modo portable y 379 en modo kernels, con salidas identicas al checkpoint original en CUDA FP16.

## Capacidades

- Clasificacion de imagenes: backbone preentrenado en ImageNet-22k, adecuado para fine-tuning en tareas de clasificacion con miles de clases.
- Extraccion de caracteristicas visuales: representaciones de alta calidad para tareas downstream (deteccion, segmentacion, retrieval, metric learning).
- Fine-tuning supervisado: base solida para transfer learning en dominios especificos (medico, industrial, satelital, etc.).
- Inferencia en precision mixta: compatible con CUDA FP16, con salidas numericamente equivalentes al checkpoint original.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo thinking, vision-language, audio ni ninguna capacidad multimodal mas alla de la vision por computador clasica.

## Casos de uso

- Clasificacion de imagenes a gran escala en produccion: el modelo puede actuar como backbone con fine-tuning sobre un dataset propio de miles de clases, aprovechando el preentrenamiento en ImageNet-22k para reducir el numero de ejemplos necesarios y acelerar la convergencia.
- Sistemas de control de calidad industrial: se usa como extractor de caracteristicas o clasificador fine-tuned para detectar defectos en lineas de fabricacion, donde la reduccion de tamano a 715 MB facilita el despliegue en servidores con GPU de gama media.
- Moderacion de contenido visual: fine-tuning para clasificar imagenes en categorias de politica (violencia, desnudos, marcas) con un backbone robusto y licencia Apache-2.0 permisiva para uso comercial.
- Analisis de imagenes medicas: transfer learning sobre radiografias, dermatoscopias o histopatologia, aprovechando las representaciones de ConvNeXt Large y la posibilidad de reentrenar la cabeza de clasificacion en FP32.
- Deteccion y segmentacion como backbone: integrado en frameworks como Detectron2, MMDetection o YOLO como columna vertebral, extrayendo mapas de caracteristicas multiescala.
- Retrieval y busqueda visual: generacion de embeddings para sistemas de busqueda por similitud de imagenes en catalogos de producto, archivos fotograficos o bases de datos cientificas.
- Prototipado rapido en entornos con VRAM limitada: la version FP16 reduce el consumo de memoria y el tiempo de carga, util para experimentos en GPUs consumer como la RTX 5060 Ti empleada en la validacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada por el autor es la equivalencia numerica entre el checkpoint original y esta copia FP16 en CUDA FP16 sobre una RTX 5060 Ti:

| Modo | Tensores | Llamadas golden |
|---|---:|---:|
| portable | 342 | 1 |
| kernels | 379 | 1 |

En ambos modos, la copia FP16 produjo tensores de runner y salidas golden identicos al original cuando ambos ficheros se cargan en el mismo modo. No se proporcionan metricas de exactitud (top-1, top-5) ni latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 715,73 MB en FP16, por lo que en inferencia con batch pequeno el consumo ronda el gigabyte, mas activaciones segun resolucion de entrada.
- GPU recomendadas: cualquier GPU CUDA con soporte FP16; el autor valida en una RTX 5060 Ti. Para entrenamiento o fine-tuning se recomiendan A100, H100 o RTX 4090 por su mayor memoria y ancho de banda.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti, siempre que el batch y la resolucion de entrada se ajusten a la VRAM disponible.
- Opciones de despliegue: la libreria `fastforks` (seleccion automatica del fichero FP16 al listar el modelo en la model card), `timm` para cargar el checkpoint original, y exportacion a ONNX o TensorRT para produccion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/convnext-large-fb-in22k-fp16` | no disponible (checkpoint 715,73 MB FP16) | no aplica | Equivalencia numerica con el original en CUDA FP16 | Apache-2.0 | Hugging Face, libreria fastforks |
| `timm/convnext_large.fb_in22k` | no disponible (checkpoint 919,23 MB) | no aplica | Referencia original | Apache-2.0 | Hugging Face, timm |
| ConvNeXt Large (original, autores) | no disponible | no aplica | Preentrenado en ImageNet-22k | MIT (aviso retenido en NOTICE) | Repositorio oficial ConvNeXt |
| Otros backbones de vision comparables (p. ej. Swin Large, ViT-Large) | no disponible en la informacion | no aplica | no disponible | variable | Hugging Face, timm |

La comparativa se limita a variantes del mismo modelo y a la familia ConvNeXt; no se dispone de datos de benchmarks para contrastar con Swin o ViT en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del preentrenamiento en ImageNet-22k, que puede infrarrepresentar ciertas culturas, demografias y dominios visuales; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en clasificacion erronea con alta confianza en dominios fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache-2.0 en el checkpoint, con aviso MIT del proyecto ConvNeXt original retenido en NOTICE; el uso comercial esta permitido siempre que se conserven las atribuciones. Las imagenes de entrenamiento quedan excluidas de la distribucion.
- Caveats para produccion: la copia FP16 solo es equivalente al original cuando ambos se cargan en el mismo modo (CUDA FP16); para precision completa debe usarse el checkpoint original. Los tensores `mlp.fc2` y `head.fc` permanecen en FP32 por diseno y no deben cuantizarse a FP16 sin validar el impacto numerico. El modelo no incluye pipeline declarado en Hugging Face (`pipeline: no disponible`) y su uso requiere la libreria `fastforks` o `timm`.
- La validacion se realizo en una unica GPU (RTX 5060 Ti); no se documenta comportamiento en otras arquitecturas o versiones de CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/convnext-large-fb-in22k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/convnext_large.fb_in22k
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_large.fb_in22k/resolve/be6de86d9928c6cc2a8986963243142f403f382d/model.safetensors
- README del modelo base: https://huggingface.co/timm/convnext_large.fb_in22k/blob/be6de86d9928c6cc2a8986963243142f403f382d/README.md
