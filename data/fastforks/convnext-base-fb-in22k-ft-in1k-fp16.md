# fastforks/convnext-base-fb-in22k-ft-in1k-fp16

## Resumen

`fastforks/convnext-base-fb-in22k-ft-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_base.fb_in22k_ft_in1k`, un modelo de vision por computador de la familia ConvNeXt en su variante base, preentrenado en ImageNet-22k y afinado posteriormente en ImageNet-1k. Lo publica el usuario `fastforks` el 17 de diciembre de 2026 como parte de un conjunto de conversiones de checkpoints de timm a FP16 para inferencia en CUDA.

El modelo original es un backbone convolucional puro (sin atencion) desarrollado por el equipo de ConvNeXt (Liu et al., FAIR/Meta) y distribuido por `timm` bajo licencia Apache-2.0. Esta copia no reentrena nada: unicamente convierte pesos a FP16, manteniendo en FP32 los tensores sensibles a la precision (salidas de MLP `fc2` y cabezas de clasificacion) y reduciendo el tamano del fichero de 354,40 MB a 263,36 MB.

Su relevancia es practica: permite desplegar un backbone de clasificacion de imagenes de ~89 millones de parametros con menor huella de disco y memoria, con salidas verificadas como identicas a las del checkpoint original en inferencia CUDA FP16 sobre una RTX 5060 Ti. No es un modelo generativo ni multimodal: es un clasificador de imagenes de proposito general y un extractor de caracteristicas visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con bloques residuales invertidos, depthwise conv 7x7, LayerNorm y LayerScale) |
| Parametros totales | ~89 millones (variante base de ConvNeXt; dato no explicitado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (vectores y `mlp.fc2` de todos los bloques, mas cabezas de clasificacion) |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (checkpoint timm); aviso MIT del proyecto ConvNeXt original incluido en NOTICE |
| Formato de pesos | safetensors (un unico fichero `convnext_base.fb_in22k_ft_in1k-fp16.safetensors`, 263,36 MB) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional disenada para competir con Vision Transformers modernos. Su bloque base sigue el patron de un transformer: convolucion depthwise 7x7, normalizacion LayerNorm, MLP invertido con expansion 4x (dos capas lineales y activacion GELU) y conexiones residuales con LayerScale. La variante `base` tiene cuatro etapas con relaciones de canales 1:1:3:1 y profundidades 3-3-27-3, lo que da 36 bloques en total. No usa atencion ni mecanismos de estado recurrente.

El entrenamiento del checkpoint original (no reproducido en esta conversion) consistio en preentrenamiento supervisado en ImageNet-22k y afinado en ImageNet-1k, segun la nomenclatura `fb_in22k_ft_in1k` de timm. No se documenta en la informacion disponible el numero de tokens/imagenes, la composicion del dataset ni si hubo tecnicas de regularizacion como mixup, cutmix o label smoothing.

La innovacion de esta ficha concreta es la conversion de precision: se convierten a FP16 la mayoria de tensores, pero se preservan en FP32 los pesos de salida de los MLP (`stages.*.blocks.*.mlp.fc2.*`) porque el trunk CUDA los multiplica por LayerScale antes del redondeo, y las cabezas de clasificacion (`head.fc.*`). La conversion es reproducible mediante las herramientas `convert_fp16.py` del repositorio `kleinicke/fastforks`, con SHA-256 esperado del fichero resultante `421c922a82244119a7b10c96705621c7cfc49560f6daefdaf4f9b051631171a2`.

## Capacidades

- Clasificacion de imagenes en ImageNet-1k (1000 clases) mediante la cabeza `head.fc`.
- Extraccion de caracteristicas visuales: los mapas de activacion de las cuatro etapas sirven como backbone para deteccion, segmentacion y tareas densas aguas abajo.
- Aprendizaje por transferencia: fine-tuning sobre datasets propios de clasificacion o como encoder congelado.
- Inferencia en CUDA FP16 con salidas identicas al checkpoint original (verificado en RTX 5060 Ti: 344 tensores y 1 llamada golden en modo portable; 381 tensores y 1 llamada golden en modo kernels).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni capacidades multilingues.
- No tiene modo thinking, vision generativa, audio ni ninguna otra modalidad: es exclusivamente vision por computador discriminativa.

## Casos de uso

- Clasificacion de imagenes en produccion: sustituir el checkpoint FP32 por esta version FP16 para reducir el peso en disco (de 354,40 MB a 263,36 MB) y el ancho de banda de memoria en GPU, manteniendo salidas identicas en CUDA FP16.
- Backbone de deteccion de objetos: congelar las cuatro etapas y anadir una cabeza tipo FPN + detector (por ejemplo, con `timm` como feature extractor) para tareas de deteccion en imagenes aereas, industriales o medicas.
- Segmentacion semantica: usar los mapas de caracteristicas de las etapas 2 y 3 como entrada de un decoder ligero (U-Net o DeepLab) en escenarios de control de calidad o analisis de imagenes satelitales.
- Filtrado y moderacion de contenido visual: clasificador rapido de imagenes en pipelines de subida de contenido, aprovechando que el modelo cabe en GPUs consumer y tiene latencia baja.
- Recuperacion de imagenes por similitud: extraer embeddings de la penultima capa y construir un indice vectorial (FAISS, Milvus) para busqueda visual en catalogos de producto o archivos fotograficos.
- Fine-tuning con recursos limitados: partir de esta copia FP16 en GPUs de 8-16 GB para adaptar el clasificador a dominios especificos (radiologia, agricultura, inspeccion industrial) con menos memoria de entrenamiento.
- Validacion de pipelines de inferencia: usar el modo portable o kernels de FastForks como referencia de regresion numerica frente al checkpoint original en despliegues CUDA FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia numerica frente al checkpoint original en una RTX 5060 Ti:

| Modo | Tensores comparados | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 344 | 1 | tensores y salidas identicos al original en CUDA FP16 |
| kernels | 381 | 1 | tensores y salidas identicos al original en CUDA FP16 |

No se proporcionan metricas de precision (top-1, top-5) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB en FP16 para el modelo y activaciones con batch pequeno (263,36 MB de pesos en FP16, mas buffers de activacion); el checkpoint original FP32 ocupa 354,40 MB en disco.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16, desde consumer (RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti) hasta datacenter (A100, H100). La validacion del autor se hizo en una RTX 5060 Ti.
- Cabe en GPU consumer: si, con amplio margen; tambien es viable en CPU con `timm`/PyTorch, aunque mas lento.
- Opciones de despliegue: `timm` + PyTorch (carga directa del safetensors), herramientas FastForks (`convert_fp16.py` para reproducir la conversion), exportacion a ONNX o TorchScript para servidores de inferencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `fastforks/convnext-base-fb-in22k-ft-in1k-fp16` (este) | ~89 M | imagen 224x224 (estandar ConvNeXt) | Apache-2.0 (MIT en NOTICE) | Hugging Face, repo de 0.3 GB |
| `timm/convnext_base.fb_in22k_ft_in1k` (original) | ~89 M | imagen 224x224 | Apache-2.0 | Hugging Face, checkpoint FP32 de 354,40 MB |
| `timm/convnext_large.fb_in22k_ft_in1k` | ~198 M | imagen 224x224 | Apache-2.0 | Hugging Face |
| `timm/resnet50.a1_in1k` | ~25 M | imagen 224x224 | Apache-2.0 | Hugging Face |

La comparativa se limita a tamano, licencia y disponibilidad: no hay datos de precision publicados en la informacion proporcionada para comparar rendimiento entre estos modelos. Frente al original, la unica diferencia es la precision de los pesos (FP16 con tensores FP32 preservados) y el tamano en disco (263,36 MB frente a 354,40 MB), con salidas identicas verificadas en CUDA FP16.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del preentrenamiento en ImageNet-22k/1k; no se documenta analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificacion erronea con confianza alta en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica ventana de contexto textual; el modelo no procesa texto ni otros idiomas. La resolucion de entrada esperada es la estandar de ConvNeXt (224x224), aunque la arquitectura es convolucional y admite otras resoluciones con reentrenamiento de la cabeza.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el aviso MIT del proyecto ConvNeXt original debe conservarse (incluido en NOTICE). Las imagenes de entrenamiento quedan excluidas del repositorio.
- Caveats para produccion: la conversion no reentrena, por lo que cualquier degradacion numerica respecto al original debe validarse en el hardware destino; el autor solo verifico equivalencia en CUDA FP16 sobre una RTX 5060 Ti y en los modos portable y kernels de FastForks. Usar el checkpoint original si se necesita precision completa (FP32). La libreria `fastforks` es un runtime especifico del autor; para otros frameworks hay que cargar el safetensors con `timm`/PyTorch. El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-base-fb-in22k-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k
- Model card del base: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k/blob/67758fcbcf9f007ec7630bf8636b74a8f24e52a0/README.md
- Checkpoint original: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k/resolve/67758fcbcf9f007ec7630bf8636b74a8f24e52a0/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/cae8bce0c26dc834e68cc19e595fc15a5a434b0f/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
