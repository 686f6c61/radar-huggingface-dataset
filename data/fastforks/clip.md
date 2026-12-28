# fastforks/clip

## Resumen

fastforks/clip es un repositorio de definiciones (model card) que agrupa las torres de imagen de la familia CLIP original de OpenAI, las variantes OpenCLIP entrenadas con LAION-2B y DataComp-1B, y los modelos DFN de Apple, todas en el formato de pesos de la libreria `timm`. El autor, fastforks, no aloja los pesos: descarga los ficheros originales de los repositorios `timm/*` y los verifica contra hashes SHA-256 registrados en la ficha. El paquete es un adaptador de inferencia (libreria `fastforks`) para extraccion de caracteristicas de imagen, con salida de features densas por parche y un vector agregado de imagen (`pooler_output`).

El modelo resuelve la extraccion de representaciones visuales para tareas descendentes: recuperacion de imagenes, busqueda semantica, clasificacion con poca muestra, segmentacion semantica con cabezales lineales y, en general, cualquier pipeline que necesite embeddings de imagen robustos. La arquitectura subyacente es un Vision Transformer (ViT) en configuraciones B/16, L/14, L/14-336 y H/14 (224 y 378), con atencion por parches y una capa final de normalizacion. El proyecto es relevante para desarrolladores que quieran exponer las torres CLIP de investigacion con un unico API, verificacion de integridad de pesos y soporte de dos backends (`portable` y `kernels`).

La ventana de entrada no esta fijada: el modelo acepta cualquier resolucion H x W >= 1 y redimensiona o rellena internamente, lo que permite procesar imagenes de 3000x4000 con picos de memoria entre 1,7 GiB y 5,0 GiB segun la variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabezal de pooling tipo CLIP; variantes B/16, L/14, L/14-336 y H/14 |
| Parametros totales | No disponible en la ficha; las variantes B/16 se situan en ~86 M, L/14 en ~300 M y H/14 en ~630 M (cifras tipicas de CLIP, no verificadas en los datos aportados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (modelo de vision); acepta cualquier H x W >= 1 |
| Tipos de cuantizacion | No disponible (los pesos se sirven en safetensors; se menciona ejecucion en fp16) |
| Idiomas soportados | No disponibles (modelo de extraccion de imagen, sin cabeza de texto) |
| Licencia | Mixta: `mixed-see-variant-table`. Codigo Apache-2.0; pesos OpenAI, OpenCLIP y addons de `timm` con licencia MIT (uso comercial permitido); pesos Apple DFN con `LicenseRef-Apple-AMLR` (uso comercial no permitido) |
| Formato de pesos | `safetensors` (conservando el nombre original: `model.safetensors` u `open_clip_model.safetensors`) |
| Pipeline | `image-feature-extraction` |
| Libreria | `fastforks` |
| Salidas | `last_hidden_state`, `pooler_output`, `hidden_states` |
| Backends | `portable`, `kernels` |
| Entrada | Una imagen RGB; dimensiones H x W >= 1, con redimensionado o padding internos |

Variantes incluidas en la tabla de descarga:

| Variante | Repositorio de pesos | Licencia | Uso comercial |
|---|---|---|---|
| `clip-b16-laion2b@1` | `timm/vit_base_patch16_clip_224.laion2b` | MIT | Si |
| `clip-b16-openai@1` | `timm/vit_base_patch16_clip_224.openai` | MIT | Si |
| `clip-l14-openai@1` | `timm/vit_large_patch14_clip_224.openai` | MIT | Si |
| `clip-l14-336-openai@1` | `timm/vit_large_patch14_clip_336.openai` | MIT | Si |
| `clip-l14-laion2b@1` | `timm/vit_large_patch14_clip_224.laion2b` | MIT | Si |
| `clip-l14-datacompxl@1` | `timm/vit_large_patch14_clip_224.datacompxl` | MIT | Si |
| `clip-l14-dfn2b@1` | `timm/vit_large_patch14_clip_224.dfn2b` | LicenseRef-Apple-AMLR | No |
| `clip-h14-laion2b@1` | `timm/vit_huge_patch14_clip_224.laion2b` | MIT | Si |
| `clip-h14-dfn5b@1` | `timm/vit_huge_patch14_clip_224.dfn5b` | LicenseRef-Apple-AMLR | No |
| `clip-h14-378-dfn5b@1` | `timm/vit_huge_patch14_clip_378.dfn5b` | LicenseRef-Apple-AMLR | No |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ViT de CLIP (Radford et al. 2021): division en parches (tamano 16 o 14), proyeccion lineal, bloques de atencion multi-cabeza con capas MLP y un token `cls`. La ficha expone la salida de features densas para todos los parches (`last_hidden_state`) y un vector agregado (`pooler_output`) que corresponde al token `cls` tras la normalizacion final de capa y antes de la proyeccion al espacio conjunto imagen-texto. Para los pesos OpenAI y DFN se emplea QuickGELU como funcion de activacion, mientras que las variantes OpenCLIP usan la configuracion estandar de `timm`.

El entrenamiento original no esta documentado en esta ficha mas alla de la referencia a los autores y sus datasets: OpenAI CLIP (2021), LAION-2B y DataComp-1B mediante OpenCLIP, y DFN de Apple (conjuntos DFN-2B y DFN-5B). No consta en los datos disponibles informacion sobre numero de tokens, composicion del dataset, RLHF ni DPO, ya que CLIP es un modelo de alineacion contrastiva imagen-texto, no un modelo generativo de lenguaje. La innovacion principal de esta distribucion es el diseno de integridad: cada variante incluye hash SHA-256 (12 digitos hexadecimales en la ficha, hash completo en `card.toml`), verificacion de integridad al descargar y dos backends de ejecucion, `portable` (referencia) y `kernels` (acelerado mediante librerias de kernel).

## Capacidades

- Extraccion de caracteristicas de imagen a nivel de parche y a nivel global (`pooler_output`).
- Procesamiento de imagenes de cualquier resolucion H x W >= 1 con redimensionado o relleno interno.
- Salida de estados intermedios (`hidden_states`) para analisis de representaciones o cabezales intermedios.
- Compatibilidad con los pesos originales de OpenAI, OpenCLIP (LAION-2B, DataComp-1B) y Apple DFN.
- Uso como backbone de clasificacion, recuperacion por similitud y segmentacion con cabezales lineales.
- Backends intercambiables (`portable` y `kernels`) para ejecucion en PyTorch con CUDA.
- No incluye torre de texto; el modelo no genera texto ni realiza recuperacion texto-imagen de forma autonoma sin una torre de texto complementaria.
- No dispone de modo de pensamiento, tool calling, agentes, vision generativa ni audio.

## Casos de uso

- Recuperacion de imagenes y busqueda visual: usar `pooler_output` como embedding de imagen en un indice vectorial (FAISS, Qdrant, Milvus) y recuperar vecinos cercanos por similitud coseno. Adecuado por la calidad contrastiva de las variantes LAION-2B y DataComp-1B.
- Clasificacion con pocas muestras: congelar el backbone y entrenar un cabezal lineal o un clasificador logistica sobre las features de `last_hidden_state` o `pooler_output`. Util cuando no hay presupuesto para ajuste completo y se necesita una linea base solida.
- Segmentacion semantica con cabezales ligeros: aprovechar la rejilla de features por parche (`last_hidden_state`) como entrada de un cabezal convolucional o de tipo DPT. La variante H/14-378 ofrece parches mas finos que B/16.
- Deteccion de duplicados y deduplicacion de corpus: encoder imagenes de un almacen y agrupar por distancia coseno para detectar copias, variaciones o imagenes sinteticas repetidas en datasets de entrenamiento.
- Moderacion y filtrado de contenido visual: integrar el embedding como senal adicional de un clasificador de seguridad de imagen. La variante con licencia comercial permite desplegarlo en produccion; el modelo no sustituye a clasificadores especificos.
- Integracion en pipelines de descubrimiento visual o recomendacion: indexar imagenes de catalogo y recomendar productos visualmente similares a partir de la imagen de consulta del usuario, con procesamiento de resoluciones altas sin recorte previo gracias al soporte de 3000x4000.
- Analisis de imagenes medicas o cientificas de gran formato: el modelo acepta entradas como 3000x4000 con picos de memoria de 1,7-5,0 GiB segun variante, lo que permite extraer features sin particionado previo (verificar licencia y validacion clinica en cada caso).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha proporciona datos de memoria y tiempo de inferencia para entradas sinteticas de 224x224, pero la tabla fue truncada en el material recibido y no se pueden citar valores numericos de tiempo/velocidad con fiabilidad. Los datos de pico de memoria al procesar 3000x4000 en fp16 con `portable` en una RTX 5060 Ti de 16 GB son:

| Variante | Pico asignado (GiB) | Pico reservado (GiB) |
|---|---|---|
| `clip-b16-laion2b@1` | 1,7 | 1,9 |
| `clip-b16-openai@1` | 1,9 | 2,2 |
| `clip-l14-laion2b@1` | 2,9 | 3,2 |
| `clip-l14-datacompxl@1` | 2,9 | 3,2 |
| `clip-l14-openai@1` | 3,4 | 3,7 |
| `clip-l14-dfn2b@1` | 3,4 | 3,7 |
| `clip-l14-336-openai@1` | 3,4 | 3,6 |
| `clip-h14-laion2b@1` | 3,9 | 4,4 |
| `clip-h14-dfn5b@1` | 4,5 | 5,0 |
| `clip-h14-378-dfn5b@1` | 4,5 | 5,0 |

## Requisitos de hardware

- VRAM estimada en inferencia fp16 con una sola imagen de 224x224: ~0,2-0,5 GiB para B/16, ~0,7-1,2 GiB para L/14 y ~1,5-2,5 GiB para H/14 (estimacion a partir del tamano de parametros; no hay cifras publicadas para 224x224 en la ficha).
- VRAM para resoluciones altas: entre 1,7 y 5,0 GiB de pico asignado para 3000x4000 con `portable`, medido sobre una RTX 5060 Ti 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida de referencia documentada), RTX 4090, A100, H100, L40S; cualquier GPU CUDA con mas de 5 GiB libres puede ejecutar la variante H/14 con resoluciones muy altas.
- Cabe en GPU consumer: si, todas las variantes caben en una sola GPU consumer de 8-16 GB en fp16, incluso con imagenes de varios megapixeles en el caso de las variantes B/16 y L/14.
- Opciones de despliegue: libreria `fastforks` con backend `portable` o `kernels`; pesos safetensors de `timm`, compatibles con PyTorch/timm. No consta soporte directo de vLLM, llama.cpp, Ollama o TGI porque son infraestructuras para modelos de lenguaje.
- Latencia y throughput: no disponibles de forma completa en el material recibido (la tabla de velocidad fue truncada). Se indica unicamente que existe una comparativa frente a la implementacion original (fp32 y fp16) y el backend portable para 224x224 en hardware sintetico.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/clip (B/16, L/14, H/14) | ~86 M / ~300 M / ~630 M (estimado, no verificado) | Cualquier H x W >= 1 | Mixta (MIT, Apple AMLR) | Si para MIT; no para DFN | Descarga de pesos `timm` con verificacion SHA-256 |
| OpenCLIP (LAION-2B) | B/16 ~86 M; L/14 ~300 M; H/14 ~630 M | Distintas resoluciones segun configuracion | MIT | Si | Hugging Face `timm/*` |
| Apple DFN (DFN-2B, DFN-5B) | L/14, H/14 | 224 o 378 segun variante | Apple AMLR | No | Hugging Face `timm/*`, via licencia |
| SigLIP (Google) | B/16 ~93 M; L/16 ~400 M; So400m ~878 M | 224, 384 y 512 | Apache-2.0 (mayoria de variantes) | Si | Hugging Face `google/siglip-*` |
| DINOv2 (Meta) | Vented small ~22 M a giant ~1,1 B | 224-518 | Apache-2.0 | Si | Hugging Face `facebook/dinov2-*` |

No se dispone de comparativas numericas de rendimiento en la informacion recibida. La distincion principal de esta distribucion es el empaquetado con verificacion de hashes y los dos backends de ejecucion, cuando las licencias se gestionan por variante.

## Limitaciones y advertencias

- Licencia: los pesos DFN de Apple (`clip-l14-dfn2b`, `clip-h14-dfn5b`, `clip-h14-378-dfn5b`) advierten explicitamente de que su uso comercial no esta permitido; comprobar las cadenas de licencia antes de cualquier despliegue.
- La ficha indica que la licencia se registra tal cual la emiten los autores y recomienda revisarla antes de usos distintos de investigacion.
- El repositorio no contiene pesos: la first-run descarga desde `huggingface.co/timm/...` con verificacion SHA-256; si la descarga falla o el hash no coincide, la ejecucion falla.
- La ficha no documenta composicion de datos de entrenamiento ni sesgos; los modelos CLIP presentan sesgos conocidos por la distribucion del corpus web (personas, genero, raza, geografia) y no se han auditado aqui.
- Riesgo de alucinacion: no aplica generacion de texto, pero los embeddings pueden no reflejar contenido visual fuera de la distribucion de entrenamiento y producir recuperaciones erroneas.
- No incluye torre de texto: para tareas texto-imagen es necesario emparejar con la torre de texto correspondiente del mismo checkpoint.
- Emisiones de la model card: el modelo se presenta como `research-use package`; no hay numero de descargas alto ni evaluacion independiente publicada (30 descargas, 0 me gusta en el momento de la consulta).
- La tabla de velocidad y memoria en la ficha original esta truncada en los datos disponibles; cualquier planificacion de rendimiento debe revalidarse descargando la version completa.
- No hay detalle de cuantizacion oficial; el uso en fp32 o fp16 es la referencia documentada.

## Enlaces

- Repositorio: https://huggingface.co/fastforks/clip
- Codigo del adaptador: https://github.com/kleinicke/fastforks
- Kernel libs: https://huggingface.co/fastforks/kernel-libs
- Autores (timm, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos CLIP B/16 LAION-2B: https://huggingface.co/timm/vit_base_patch16_clip_224.laion2b
- Pesos CLIP B/16 OpenAI: https://huggingface.co/timm/vit_base_patch16_clip_224.openai
- Pesos CLIP L/14 OpenAI: https://huggingface.co/timm/vit_large_patch14_clip_224.openai
- Pesos CLIP L/14-336 OpenAI: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Pesos CLIP L/14 LAION-2B: https://huggingface.co/timm/vit_large_patch14_clip_224.laion2b
- Pesos CLIP L/14 DataComp-1B: https://huggingface.co/timm/vit_large_patch14_clip_224.datacompxl
- Pesos CLIP L/14 DFN-2B: https://huggingface.co/timm/vit_large_patch14_clip_224.dfn2b
- Pesos CLIP H/14 LAION-2B: https://huggingface.co/timm/vit_huge_patch14_clip_224.laion2b
- Pesos CLIP H/14 DFN-5B: https://huggingface.co/timm/vit_huge_patch14_clip_224.dfn5b
- Pesos CLIP H/14-378 DFN-5B: https://huggingface.co/timm/vit_huge_patch14_clip_378.dfn5b
- Evidencia de licencia (OpenAI, L/14-336): https://huggingface.co/timm/vit_large_patch14_clip_336.openai/blob/81e38efc4637de5023b10e75a7f9bd1c6fa6b010/README.md
- Publicacion CLIP (Radford et al. 2021): https://arxiv.org/abs/2103.00020
