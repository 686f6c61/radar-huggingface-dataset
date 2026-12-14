# fastforks/clip

## Resumen

`fastforks/clip` es un repositorio de tarjetas de modelo (no aloja pesos) que distribuye y verifica los pesos de las torres de imagen de CLIP en formato `timm`. CLIP (Radford et al., 2021) es un modelo de visión-lenguaje contrastivo cuyo codificador de imagen produce representaciones densas de parches y un vector global de imagen, útiles como backbone para tareas de extracción de características, clasificación lineal, recuperación multimodal y pipelines de visión por computador.

El repositorio agrupa diez variantes de pesos procedentes de OpenAI, OpenCLIP (LAION-2B y DataComp-1B) y Apple DFN, con arquitecturas ViT-B/16, ViT-L/14 y ViT-H/14, en resoluciones de 224 y 336 píxeles. La librería `fastforks` descarga los pesos originales desde los repositorios de `timm` y los valida contra hashes SHA-256, ofreciendo dos backends de ejecución (`portable` y `kernels`).

Es relevante porque unifica en una sola tarjeta el acceso a variantes de CLIP con licencias distintas, incluyendo una tabla explícita de uso comercial por variante, algo poco habitual en la distribución de estos pesos. El modelo no genera texto: es un extractor de características de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo CLIP; variantes B/16, L/14 y H/14 |
| Parametros totales | No disponible de forma agregada; depende de la variante (ViT-B, ViT-L, ViT-H) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada H x W >= 1, probado hasta 3000x4000) |
| Tipos de cuantizacion | No disponible (la tarjeta menciona ejecución en fp16 y fp32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Mixta: MIT para variantes OpenAI, LAION-2B y DataComp-1B; LicenseRef-Apple-AMLR para variantes DFN (sin uso comercial). Codigo Apache-2.0 |
| Formato de pesos | safetensors (alojados en los repositorios `timm` originales, no en este repo) |

## Arquitectura y entrenamiento

Cada variante es una torre de imagen de tipo Vision Transformer con atención completa sobre parches. La salida incluye `last_hidden_state` (tokens de parche densos), `pooler_output` (token cls tras LayerNorm, antes de la proyección) y `hidden_states`. Las variantes OpenAI y DFN emplean activación QuickGELU; las de OpenCLIP usan la configuración estándar de `timm`. El modelo acepta imágenes de cualquier tamaño H x W mayor o igual a 1, redimensionando o rellenando internamente.

Los datos de entrenamiento no los declara el autor de esta tarjeta; se remiten a los pesos originales: OpenAI CLIP, OpenCLIP sobre LAION-2B y DataComp-1B, y Apple DFN. No se documenta en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica a un modelo contrastivo de imagen). La innovación destacable de esta distribución es la verificación por SHA-256 de los pesos y la disponibilidad de dos backends, `portable` y `kernels`, con aceleración medida sobre el backend original.

## Capacidades

- Extracción de características de imagen: representación global (`pooler_output`) y tokens densos por parche (`last_hidden_state`).
- Backbone para clasificación lineal, detección, segmentación y tareas densas que requieran features por parche.
- Recuperación imagen-texto cuando se empareja con la torre de texto correspondiente (no incluida en este repo).
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 píxeles con consumo de memoria contenido.
- Soporte de dos backends: `portable` (portátil, fp16/fp32) y `kernels` (acelerado).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica (modelo de visión).

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar `pooler_output` como embedding para indexar un catálogo y hacer búsqueda por similitud coseno; adecuado por la calidad de los pesos CLIP y la posibilidad de procesar imágenes grandes.
- Clasificación de imágenes con pocas etiquetas: entrenar una regresión logística sobre los embeddings de `clip-b16-laion2b` o `clip-l14-openai` para clasificación zero-shot o few-shot en dominios concretos.
- Moderación de contenido visual: extraer features de imágenes subidas por usuarios y compararlas contra embeddings de referencia para detectar contenido no deseado.
- Segmentación y detección densa: emplear `last_hidden_state` como backbone en arquitecturas tipo Mask2Former o DETR, aprovechando los tokens por parche.
- Preprocesado en pipelines multimodales: generar embeddings de imagen para alimentar un LLM multimodal o un sistema RAG visual, usando la variante con licencia MIT (`clip-l14-datacompxl` o `clip-b16-openai`).
- Deduplicación y clustering de imágenes: agrupar imágenes similares en un dataset mediante embeddings y técnicas de clustering, con la variante ViT-H/14 para mayor calidad si la licencia lo permite.
- Análisis de imágenes de alta resolución: procesar fotografías de 3000x4000 píxeles con `clip-b16-laion2b` (1,7 GiB de pico) en GPUs de consumo como la RTX 5060 Ti de 16 GB.

## Benchmarks y rendimiento

La tarjeta proporciona datos de velocidad y memoria sobre imágenes sintéticas de 224x224, pero la información disponible está truncada y no incluye la tabla completa ni resultados de benchmarks estándar (MMLU, ImageNet, etc.). Los datos parciales de memoria pico por variante con entrada de 3000x4000 en fp16 son:

| Variante | Memoria pico asignada (GiB) | Memoria reservada (GiB) |
|---|---|---|
| clip-b16-laion2b | 1,7 | 1,9 |
| clip-b16-openai | 1,9 | 2,2 |
| clip-h14-378-dfn5b | 4,5 | 5,0 |
| clip-h14-dfn5b | 4,5 | 5,0 |
| clip-h14-laion2b | 3,9 | 4,4 |
| clip-l14-336-openai | 3,4 | 3,6 |
| clip-l14-datacompxl | 2,9 | 3,2 |
| clip-l14-dfn2b | 3,4 | 3,7 |
| clip-l14-laion2b | 2,9 | 3,2 |
| clip-l14-openai | 3,4 | 3,7 |

No se han publicado resultados de benchmarks de precisión (ImageNet, retrieval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2 GiB para ViT-B/16 hasta ~5 GiB para ViT-H/14 con imágenes de 3000x4000 en fp16; para 224x224 el consumo es sustancialmente menor.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), RTX 4090, A100, H100 para lotes grandes o alta resolución.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs con 8 GB o más para resoluciones moderadas; ViT-H/14 requiere al menos 6-8 GB para imágenes grandes.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `timm` original, y cualquier framework que cargue safetensors de `timm`.
- Latencia y throughput: la tarjeta incluye una tabla de tiempos por variante (fp32 original, portable, kernels) pero está truncada en la información disponible; no se pueden citar cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/clip (ViT-B/16) | ~86 M (ViT-B) | Imagen H x W >= 1, probado 3000x4000 | MIT (variantes OpenAI/LAION/DataComp) | Sí (variantes MIT) | Hugging Face (pesos en timm) |
| fastforks/clip (ViT-L/14) | ~304 M (ViT-L) | Igual | MIT o Apple AMLR según variante | Según variante | Hugging Face (pesos en timm) |
| fastforks/clip (ViT-H/14) | ~632 M (ViT-H) | Igual | MIT (LAION) o Apple AMLR (DFN) | Según variante | Hugging Face (pesos en timm) |
| SigLIP (referencia) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con SigLIP, EVA-CLIP u otros modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; su uso se limita a extracción de características.
- Licencia mixta: las variantes DFN (Apple AMLR) no permiten uso comercial; es imprescindible revisar la tabla de variantes antes de desplegar en producción.
- Los pesos no se alojan en este repositorio: la disponibilidad depende de los repositorios `timm` originales y de la verificación SHA-256.
- Sesgos conocidos: CLIP hereda sesgos de sus datos de entrenamiento (LAION-2B, DataComp, DFN), documentados en la literatura; pueden afectar a tareas de clasificación y recuperación.
- Riesgo de alucinación: no aplica directamente, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Limitaciones de contexto: al aceptar imágenes de cualquier tamaño, el coste computacional crece con la resolución; imágenes muy grandes pueden agotar memoria en GPUs pequeñas.
- La información de la tarjeta está parcialmente truncada (tabla de velocidad incompleta), lo que impide verificar cifras de rendimiento.
- El paquete `fastforks` se describe como de uso en investigación; conviene revisar sus condiciones antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/clip
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original (timm): https://github.com/huggingface/pytorch-image-models
- Pesos ViT-B/16 LAION-2B: https://huggingface.co/timm/vit_base_patch16_clip_224.laion2b
- Pesos ViT-B/16 OpenAI: https://huggingface.co/timm/vit_base_patch16_clip_224.openai
- Pesos ViT-H/14 DFN5B: https://huggingface.co/timm/vit_huge_patch14_clip_224.dfn5b
- Pesos ViT-H/14 LAION-2B: https://huggingface.co/timm/vit_huge_patch14_clip_224.laion2b
- Pesos ViT-H/14 378 DFN5B: https://huggingface.co/timm/vit_huge_patch14_clip_378.dfn5b
- Pesos ViT-L/14 DataComp-XL: https://huggingface.co/timm/vit_large_patch14_clip_224.datacompxl
- Pesos ViT-L/14 DFN2B: https://huggingface.co/timm/vit_large_patch14_clip_224.dfn2b
- Pesos ViT-L/14 LAION-2B: https://huggingface.co/timm/vit_large_patch14_clip_224.laion2b
- Pesos ViT-L/14 OpenAI: https://huggingface.co/timm/vit_large_patch14_clip_224.openai
- Pesos ViT-L/14 336 OpenAI: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Evidencia de licencia: https://huggingface.co/timm/vit_large_patch14_clip_336.openai/blob/81e38efc4637de5023b10e75a7f9bd1c6fa6b010/README.md
