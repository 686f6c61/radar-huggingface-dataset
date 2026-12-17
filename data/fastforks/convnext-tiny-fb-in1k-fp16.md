# fastforks/convnext-tiny-fb-in1k-fp16

## Resumen

`fastforks/convnext-tiny-fb-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_tiny.fb_in1k`, una red neuronal convolucional ConvNeXt de tamano "tiny" entrenada por los autores de ConvNeXt y distribuida por la libreria timm para clasificacion de imagenes en ImageNet-1k. El modelo original se publica bajo licencia Apache-2.0 y esta pensado para tareas de vision por computador, fundamentalmente clasificacion de imagenes.

La aportacion concreta de esta variante es el reempaquetado del checkpoint: el peso pasa de 114,37 MB a 84,74 MB manteniendo en FP32 los tensores sensibles a la precision (vectores y los pesos de salida de las MLP, que se multiplican por LayerScale antes del redondeo) y la cabeza de clasificacion. No hay reentrenamiento ni ajuste fino: es una conversion de formato y precision verificada contra el original en CUDA FP16 sobre una RTX 5060 Ti, con salidas identicas en los modos "portable" y "kernels".

Su relevancia es practica: reduce el coste de descarga y almacenamiento del checkpoint para inferencia en FP16 en CUDA, manteniendo el comportamiento numerico del modelo de referencia. No es un modelo de lenguaje ni un modelo generativo: es un backbone de vision preentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con bloques tipo transformer, kernel 7x7 y LayerScale) |
| Parametros totales | no disponible en la informacion proporcionada (variante "tiny" de ConvNeXt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | FP16 con seleccion de tensores en FP32 (precision mixta); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (checkpoint timm); aviso MIT del proyecto ConvNeXt original conservado en NOTICE |
| Formato de pesos | safetensors (84,74 MB; el original pesa 114,37 MB) |
| Libreria | fastforks |
| Modelo base | timm/convnext_tiny.fb_in1k |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional disenada para competir con Vision Transformers modernos: utiliza convoluciones con kernel grande (7x7) en profundidad, normalizacion LayerNorm, activacion GELU, LayerScale por bloque y una estructura de "stages" con resoluciones decrecientes. La variante "tiny" es la mas pequena de la familia ConvNeXt y actua como backbone de clasificacion de imagenes.

El checkpoint base `fb_in1k` proviene del entrenamiento de los autores de ConvNeXt sobre ImageNet-1k. Esta variante no introduce cambios de arquitectura ni reentrenamiento: es una conversion de precision realizada el 2026-12-17 por FastForks. Los tensores de las MLP de salida (`mlp.fc2` de cada bloque) y la cabeza de clasificacion (`head.fc`) se mantienen en FP32 porque el "trunk" CUDA los multiplica por LayerScale antes del redondeo; el resto se almacena en FP16. La conversion es reproducible con las herramientas de FastForks y el SHA-256 del fichero resultante esta documentado.

## Capacidades

- Clasificacion de imagenes: salida de logits sobre las clases de ImageNet-1k (cabeza `head.fc` preservada en FP32).
- Extraccion de caracteristicas visuales: al ser un backbone ConvNeXt, puede usarse como extractor para tareas posteriores (deteccion, segmentacion, retrieval) tras eliminar la cabeza.
- Inferencia en FP16 en CUDA con comportamiento numerico identico al checkpoint original segun la validacion del autor.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision-lenguaje (no es un VLM).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo devuelve logits sobre las 1000 clases de ImageNet-1k; es adecuado como clasificador rapido y ligero en pipelines de vision con GPU CUDA en FP16, aprovechando el menor tamano del checkpoint (84,74 MB).
- Extraccion de embeddings visuales: eliminando `head.fc`, el backbone genera representaciones utiles para busqueda por similitud, clustering de imagenes o recuperacion visual en sistemas de catalogo.
- Preentrenamiento y fine-tuning como backbone: al estar bajo Apache-2.0 y distribuido por timm, sirve como punto de partida para ajuste fino en tareas de clasificacion especificas (defectos industriales, especies, documentos) con un coste de adaptacion bajo.
- Clasificacion en el borde o en estaciones de trabajo con GPU de consumo: el modelo "tiny" y su version FP16 caben holgadamente en GPUs consumer como la RTX 5060 Ti usada en la validacion, lo que permite prototipado y despliegue local.
- Filtrado y moderacion de contenido visual: como primera etapa de un pipeline que descarta o etiqueta imagenes antes de pasar a modelos mas costosos, reduciendo el computo total.
- Validacion de pipelines de inferencia: al documentar tensores y salidas "golden" identicas al original en los modos portable y kernels, sirve como referencia para comprobar que una infraestructura CUDA FP16 reproduce resultados del checkpoint de timm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia numerica: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden identicas en cada modo (modo portable: 182 tensores, 1 llamada golden; modo kernels: 201 tensores, 1 llamada golden).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 84,74 MB en FP16, por lo que el modelo cabe en cualquier GPU con unos pocos cientos de MB libres para pesos y activaciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; la validacion se realizo en una RTX 5060 Ti.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja con CUDA.
- Opciones de despliegue: la model card menciona inferencia CUDA FP16 mediante el runner de FastForks (modos portable y kernels); al derivar de timm, el checkpoint es compatible con el ecosistema timm/PyTorch. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastforks/convnext-tiny-fb-in1k-fp16 | variante tiny de ConvNeXt (cifra no disponible) | no aplica | Apache-2.0 | Hugging Face (repo fastforks) | Conversion FP16 de timm/convnext_tiny.fb_in1k; 84,74 MB |
| timm/convnext_tiny.fb_in1k | variante tiny de ConvNeXt (cifra no disponible) | no aplica | Apache-2.0 | Hugging Face (timm) | Checkpoint original en precision completa; 114,37 MB |
| Otras variantes ConvNeXt (small, base, large) | no disponible | no aplica | Apache-2.0 | Hugging Face (timm) | Misma familia y arquitectura; mayor capacidad y coste |

## Limitaciones y advertencias

- Es un modelo de clasificacion de imagenes: no genera texto ni responde instrucciones; usarlo fuera de tareas visuales no tiene sentido.
- La precision FP16 puede degradar resultados en casos extremos; la model card recomienda usar el checkpoint original para precision completa.
- Los pesos de `mlp.fc2` y de la cabeza se mantienen en FP32 de forma deliberada; convertir todo a FP16 rompe la equivalencia numerica documentada.
- No se documentan sesgos especificos del checkpoint, pero al estar entrenado sobre ImageNet-1k hereda los sesgos de ese dataset (clases desbalanceadas, sesgos culturales y de representacion).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de predicciones erroneas de clase con alta confianza en imagenes fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial; el aviso MIT del proyecto ConvNeXt original debe conservarse (NOTICE).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-17: es una publicacion muy reciente y sin validacion externa conocida.
- No se documentan idiomas ni capacidades multilingues porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-tiny-fb-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/convnext_tiny.fb_in1k
- Model card del base (version referenciada): https://huggingface.co/timm/convnext_tiny.fb_in1k/blob/b43a6303c9fcf176d2d707478a128c2c91e93528/README.md
- Checkpoint original: https://huggingface.co/timm/convnext_tiny.fb_in1k/resolve/b43a6303c9fcf176d2d707478a128c2c91e93528/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
