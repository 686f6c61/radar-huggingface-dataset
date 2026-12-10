# fastforks/perception-encoder

## Resumen

Perception Encoder es una familia de torres de visión (image towers) basadas en Vision Transformer con RoPE 2D, publicada por Meta en 2025 (Bolya et al.) y redistribuida por el proyecto fastforks. El repositorio `fastforks/perception-encoder` no contiene pesos: es una model card que actúa como índice de verificación, descargando los pesos originales desde los repositorios de `timm` y validándolos contra hashes SHA-256. El modelo resuelve la extracción de características visuales, tanto en forma de embedding global de imagen como de características densas por parche, para tareas de recuperación, clasificación, detección y segmentación.

La familia se divide en dos variantes: PE core, entrenada con objetivos contrastivos y con un embedding obtenido mediante attention pooling, orientada a representaciones globales de imagen; y PE spatial, que produce características densas alineadas con máscaras de SAM 2 y cuyo `pooler_output` es la media de los tokens de parche (sin pooler aprendido, al estilo de timm). Ambas variantes están disponibles en cinco tamaños (tiny, small, base, large y gigantic) con resoluciones de parche y entrada que van desde 16 px/224 px hasta 14 px/448 px.

El modelo es relevante porque ofrece un backbone visual de propósito general con licencia Apache-2.0, soporte de resolución arbitraria mediante RoPE 2D y pesos verificables criptográficamente. Su integración con el ecosistema timm y con el runtime fastforks (backends `portable` y `kernels`) lo hace adecuado para pipelines de visión en producción que necesitan extracción de features reproducible y auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con RoPE 2D; dos variantes (core con attention pooling, spatial con pooler de media de parches) |
| Parametros totales | No disponible (cinco tamanos: tiny, small, base, large, gigantic; cifras por variante no publicadas en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de cualquier H x W >= 1, redimensionada o con padding interno |
| Tipos de cuantizacion | No disponible (la model card solo documenta pruebas en fp16) |
| Idiomas soportados | No aplica (modelo de vision; sin capacidades de texto) |
| Licencia | Apache-2.0 (pesos y codigo); el paquete de codigo original se describe como "research-use" |
| Formato de pesos | safetensors (pesos alojados en repositorios `timm/*.fb`, no en este repo) |

Variantes disponibles (prefijo `pe-core-` y `pe-spatial-`): `t16-384`/`t16-512`, `s16-384`/`s16-512`, `b16-224`/`b16-512`, `l14-336`/`l14-448`, `g14-448`/`g14-448`. Todas con licencia Apache-2.0 y uso comercial permitido segun la tabla de la model card.

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer con codificacion posicional rotatoria 2D (RoPE 2D), lo que permite procesar imagenes de cualquier resolucion sin reentrenar el modelo y generar tokens a cualquier tamano. La variante PE core emplea un objetivo contrastivo imagen-texto y produce un embedding de imagen mediante attention pooling. La variante PE spatial deriva de PE core-G mediante destilacion con alineacion de caracteristicas de mascara de SAM 2, y expone caracteristicas densas por parche; su `pooler_output` es la media de los tokens de parche, sin pooler aprendido.

En cuanto a datos, PE core se entreno con miles de millones de pares imagen-texto web curados con el pipeline MetaCLIP, seguido de un ajuste fino con datos video-texto. PE spatial se obtiene por destilacion desde PE core-G con alineacion a caracteristicas de mascara de SAM 2. Los datasets de entrenamiento no se han publicado. No se documenta en la informacion disponible el uso de RLHF ni DPO, algo esperable en un modelo puramente visual. La innovacion tecnica destacable es la combinacion de RoPE 2D con soporte de resolucion arbitraria y la separacion explicita entre features globales (core) y densas (spatial) dentro de una misma familia.

## Capacidades

- Extraccion de caracteristicas globales de imagen (embedding de imagen) mediante la variante PE core, util para recuperacion, clasificacion y similitud visual.
- Extraccion de caracteristicas densas por parche mediante PE spatial, orientada a deteccion y segmentacion.
- Procesamiento de imagenes de resolucion arbitraria (cualquier H x W >= 1), con redimensionado o padding interno gestionado por el modelo.
- Salidas multiple: `last_hidden_state`, `pooler_output` y `hidden_states`.
- Dos backends de ejecucion: `portable` y `kernels` (kernel optimizados publicados en `fastforks/kernels`).
- Verificacion de integridad de pesos mediante SHA-256 contra la model card.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un encoder visual.

## Casos de uso

- Busqueda visual y recuperacion de imagenes: usar PE core para generar embeddings globales de un catalogo de imagenes y construir un indice vectorial; la ventana de resolucion arbitraria permite indexar desde miniaturas hasta fotos de alta resolucion sin recortes manuales.
- Moderacion de contenido visual: clasificar imagenes por similitud contra un conjunto de referencia etiquetado, aprovechando el embedding contrastivo de PE core y su licencia Apache-2.0 para uso comercial.
- Deteccion de objetos y segmentacion: emplear PE spatial como backbone de un cabezal de deteccion o segmentacion, ya que sus caracteristicas densas estan alineadas con mascaras de SAM 2 y conservan informacion espacial por parche.
- Preprocesado para pipelines multimodales: extraer features de imagen con PE core o spatial para alimentar un LLM multimodal o un sistema de captioning, sustituyendo al encoder visual por un backbone verificable y con pesos auditables por hash.
- Control de calidad industrial: comparar imagenes de producto contra una referencia mediante similitud de embeddings para detectar defectos o desviaciones, con la variante tiny o small para inferencia de baja latencia en GPUs de consumo.
- Deduplicacion de datasets de imagen: calcular embeddings globales a gran escala con la variante tiny (0,8 GiB de pico en 3000x4000 segun la model card) y agrupar por similitud para eliminar duplicados antes del entrenamiento.
- Analisis de imagenes medicas o satelitales de alta resolucion: PE core y spatial procesan entradas de hasta 3000x4000 sin reescalado obligatorio, lo que permite conservar detalle fino en teledeteccion o microscopia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye mediciones de velocidad y memoria sobre entradas sinteticas de 224x224 y datos de pico de memoria por variante en una RTX 5060 Ti de 16 GB con fp16:

| Variante | Entrada probada | Pico asignado | Pico reservado |
|---|---|---|---|
| `pe-core-t16-384` | 3000x4000 | 0,8 GiB | 1,1 GiB |
| `pe-core-s16-384` | 3000x4000 | 1,2 GiB | 1,3 GiB |
| `pe-core-b16-224` | 3000x4000 | 2,0 GiB | 2,3 GiB |
| `pe-core-l14-336` | 3000x4000 | 3,5 GiB | 3,8 GiB |
| `pe-core-g14-448` | 3000x4000 | 7,7 GiB | 10,2 GiB |
| `pe-spatial-t16-512` | 3000x4000 | 0,8 GiB | 1,0 GiB |
| `pe-spatial-s16-512` | 3000x4000 | 1,2 GiB | 1,3 GiB |
| `pe-spatial-b16-512` | 3000x4000 | 2,0 GiB | 2,3 GiB |
| `pe-spatial-l14-448` | 3000x4000 | 3,4 GiB | 3,7 GiB |
| `pe-spatial-g14-448` | 1988x2880 | 5,6 GiB | 5,8 GiB |

## Requisitos de hardware

- VRAM estimada: desde 0,8 GiB de pico (variantes tiny en 3000x4000, fp16) hasta 7,7 GiB (PE core gigantic en 3000x4000) y 5,6 GiB (PE spatial gigantic en 1988x2880), segun mediciones en RTX 5060 Ti de 16 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GiB de VRAM para variantes tiny y small; 4-8 GiB para base y large; 8-12 GiB para gigantic. Las mediciones de referencia se hicieron en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs de consumo modernas con 8 GB o mas; las variantes tiny, small y base caben incluso en GPUs de 4-6 GB.
- Opciones de despliegue: runtime fastforks con backends `portable` y `kernels`; integracion con timm (los pesos originales son repositorios `timm/*.fb`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que es un encoder visual y no un modelo generativo.
- Latencia y throughput: la model card incluye una tabla de tiempos para entradas sinteticas de 224x224 (original fp32, original, portable y kernels) que aparece truncada en la informacion disponible; no se pueden citar cifras concretas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Perception Encoder (este) | No disponible (5 tamanos) | Imagen de cualquier H x W | Apache-2.0 | Pesos en repos timm, verificados por SHA-256 | Features globales y densas; RoPE 2D |
| DINOv2 (Meta) | No disponible en la informacion | Imagen de resolucion fija | Apache-2.0 | Pesos publicos | Backbone visual de proposito general; sin variante densa alineada a SAM 2 documentada aqui |
| CLIP ViT (OpenAI) | No disponible en la informacion | Imagen de resolucion fija | MIT (segun version) | Pesos publicos | Enfoque contrastivo imagen-texto; sin soporte de resolucion arbitraria documentado aqui |
| SAM 2 image encoder (Meta) | No disponible en la informacion | Imagen de resolucion fija | Apache-2.0 (segun version) | Pesos publicos | Orientado a segmentacion; PE spatial se destila contra sus mascaras |

Las cifras de parametros y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a licencia, disponibilidad y enfoque arquitectonico.

## Limitaciones y advertencias

- El repositorio no aloja pesos: es solo una model card. Cualquier uso requiere descargar los pesos desde los repositorios de `timm` y verificar los hashes SHA-256 indicados.
- La model card original califica el paquete de codigo como "research-use package" y recomienda revisar las cadenas de licencia antes de cualquier otro uso, aunque los pesos figuran como Apache-2.0 con uso comercial permitido.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; cualquier caso de uso debe plantearse como extraccion de features.
- Los datasets de entrenamiento no se han publicado, lo que impide auditar sesgos de dominio, composicion demografica o cobertura geografica.
- Riesgo de sesgo heredado de los pares imagen-texto web curados con MetaCLIP y del ajuste con video-texto; no se documentan evaluaciones de equidad en la informacion disponible.
- El rendimiento en resoluciones muy altas esta medido solo hasta 3000x4000 (y 1988x2880 para PE spatial gigantic); entradas mayores pueden agotar memoria.
- No se documentan tipos de cuantizacion soportados mas alla de fp16 en las pruebas de memoria; el despliegue en precision reducida (int8, int4) no esta validado en la informacion disponible.
- La integracion depende del runtime fastforks y de sus kernels; no se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/perception-encoder
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original (timm, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos PE core base: https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb
- Pesos PE core gigantic: https://huggingface.co/timm/vit_pe_core_gigantic_patch14_448.fb
- Pesos PE core large: https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb
- Pesos PE core small: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
- Pesos PE core tiny: https://huggingface.co/timm/vit_pe_core_tiny_patch16_384.fb
- Pesos PE spatial base: https://huggingface.co/timm/vit_pe_spatial_base_patch16_512.fb
- Pesos PE spatial gigantic: https://huggingface.co/timm/vit_pe_spatial_gigantic_patch14_448.fb
- Pesos PE spatial large: https://huggingface.co/timm/vit_pe_spatial_large_patch14_448.fb
- Pesos PE spatial small: https://huggingface.co/timm/vit_pe_spatial_small_patch16_512.fb
- Pesos PE spatial tiny: https://huggingface.co/timm/vit_pe_spatial_tiny_patch16_512.fb
- Evidencia de licencia: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb/blob/255fa76e26fdf8daa47e0d607da46b7051879045/README.md
