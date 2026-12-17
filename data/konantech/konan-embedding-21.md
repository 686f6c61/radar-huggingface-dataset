# konantech/Konan-Embedding-21

## Resumen

Konan-Embedding-21 es un modelo de embeddings multimodal y multilingue orientado a recuperacion de informacion (retrieval), desarrollado por Konan Technology y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tune de nvidia/Nemotron-3.5-Embed-1B-BF16, del que hereda arquitectura, tokenizador, plantilla de chat, prompts, pooling y dimension de salida de 2.048.

El modelo acepta consultas en texto y documentos en texto, imagen o imagen mas texto, lo que lo habilita para busqueda semantica, RAG y recuperacion de documentos visuales (paginas escaneadas, capturas, fotos). Su principal diferencial frente al modelo base es la mejora en recuperacion de texto en coreano, recuperacion de paginas de documentos coreanos y recuperacion texto-a-foto, ademas de mejoras en benchmarks multilingues.

Con 1.554.710.528 parametros (1,55B: 1,14B de modelo de lenguaje y 0,41B de codificador visual), contexto maximo de 32.768 tokens y pesos en BF16 (tamano de repo de 3,1 GB), es relevante ahora porque combina un tamano contenido con capacidad multimodal y un rendimiento competitivo en tareas de retrieval visual y multilingue, sin requerir hardware de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual Pixtral + modelo de lenguaje Ministral 3 (Mistral3Model), sin cambios respecto al modelo base |
| Parametros totales | 1.554.710.528 (1,55B): 1,14B de lenguaje y 0,41B de vision |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (texto e imagen combinados) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Multilingue: ko, en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

Otros datos tecnicos relevantes: dimension de embedding de 2.048 (truncable a 1.024 o 512, renormalizando L2 tras el truncado), pooling de media sobre todos los tokens seguido de normalizacion L2, resolucion de imagen `longest_edge` de 1.120 px por defecto y hasta 1.540 px, y prompts de sistema `query:` para consultas y `passage:` para documentos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura multimodal compuesta por un codificador visual Pixtral (0,41B) acoplado a un modelo de lenguaje Ministral 3 (1,14B) bajo la clase `Mistral3Model`, la misma estructura del modelo base Nemotron-3.5-Embed-1B-BF16. La representacion de cada entrada se obtiene mediante mean pooling sobre todos los tokens y normalizacion L2 posterior, produciendo vectores de 2.048 dimensiones.

En cuanto al entrenamiento, el modelo base mantuvo congelado el modelo de lenguaje y solo entreno el codificador visual y el proyector. Konan-Embedding-21, en cambio, actualiza tambien el modelo de lenguaje durante el fine-tuning. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La evaluacion se realizo con MTEB sobre splits publicos y con benchmarks held-out (excluidos del fine-tuning y verificados frente a solapamiento con los datos de entrenamiento).

## Capacidades

- Generacion de embeddings de texto, de imagen y de imagen mas texto, con una unica interfaz compatible con el modelo base (solo cambia el ID del modelo).
- Recuperacion de documentos visuales: paginas de documento, capturas y fotos, con resolucion configurable hasta 1.540 px en el lado mayor.
- Recuperacion texto-a-foto (text-to-photo retrieval), con mejoras notables frente al modelo base.
- Busqueda semantica y RAG multilingue en 34 idiomas, con enfasis especial en coreano e ingles.
- Soporte de prompts diferenciados (`query:` / `passage:`) y pooling de media con normalizacion L2.
- Dimension de embedding reducible a 1.024 o 512 para ahorrar memoria y almacenamiento en indices vectoriales.
- Compatibilidad con sentence-transformers, transformers y vLLM.
- No es un modelo generativo: no produce texto ni respuestas, solo representaciones vectoriales para similitud y recuperacion.

## Casos de uso

- RAG sobre documentacion corporativa coreana: el modelo indexa paginas de documentos (texto o imagen de pagina) y recupera los fragmentos mas relevantes para una consulta en texto; su contexto de 32.768 tokens permite procesar paginas densas sin trocear en exceso.
- Busqueda semantica multilingue: con soporte para 34 idiomas, permite consultas en un idioma y recuperacion de documentos en otro, util en bases de conocimiento internacionales.
- Recuperacion de documentos escaneados y formularios: al aceptar imagenes de pagina, se puede construir un indice vectorial sobre PDFs escaneados sin OCR previo, reduciendo la perdida de informacion de tablas y maquetacion.
- Busqueda de fotos por descripcion textual: la mejora en Flickr30k (81,32 frente a 52,60 del base) y XM3600 coreano (75,35 frente a 39,28) lo hace util para catalogos de imagenes con consultas en lenguaje natural, aunque con las limitaciones indicadas mas abajo.
- Deduplicacion y clustering de contenido multimodal: generar embeddings de articulos, imagenes o paginas y agrupar por similitud coseno para detectar duplicados o organizar colecciones.
- Sistemas de recomendacion basados en contenido: representar items (texto e imagen) y usuarios (consultas) en el mismo espacio vectorial para recuperar items afines.
- Filtrado previo en pipelines de moderacion o clasificacion: usar la similitud con prototipos textuales como primera etapa de cribado antes de modelos generativos mas costosos.

## Benchmarks y rendimiento

Los resultados publicados usan MTEB sobre splits publicos, metrica nDCG@10 (×100), salvo la tabla de ko-embedding-leaderboard v2, que emplea la media de nDCG@5 y nDCG@10 de ese leaderboard. Las entradas se truncan a 8.192 tokens (o al limite del modelo si es menor).

### Texto en coreano: ko-embedding-leaderboard v2

| Modelo | AutoRAG | SQuADKorV1 | PublicHealthQA | LawIRKo | Ko-StrategyQA | MIRACL-HN | WebFAQ (ko) | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Konan-Embedding-21 | 92,20 | 96,17 | 85,16 | 82,20 | 81,75 | 72,20 | 86,61 | 85,19 |
| Nemotron-3.5-Embed-1B | 90,29 | 94,90 | 85,83 | 76,82 | 80,70 | 71,61 | 83,38 | 83,36 |
| Mistral-Multimodal-Embed-1B | 41,59 | 35,38 | 30,39 | 17,31 | 41,72 | 22,21 | 37,87 | 32,35 |
| UEmbed-2B | 85,38 | 90,61 | 84,33 | 74,42 | 75,93 | 55,22 | 81,53 | 78,20 |
| Qwen3-VL-Embedding-2B | 82,46 | 86,43 | 87,35 | 7,xx (no disponible) | no disponible | no disponible | no disponible | no disponible |

### Otros resultados destacados (modelo frente a base)

| Benchmark | Konan-Embedding-21 | Nemotron-3.5-Embed-1B |
|---|---:|---:|
| KoViDoRe v2 | 58,70 | 49,98 |
| SDS KoPub-VDR (image track) | 78,88 | 60,59 |
| Belebele (34 idiomas) | 93,87 | 90,91 |
| ViDoRe V3 (image track) | 59,62 | 58,00 |
| MIRACL-VISION (18 idiomas) | 71,70 | 69,04 |
| Flickr30k | 81,32 | 52,60 |
| XM3600 coreano | 75,35 | 39,28 |

La informacion disponible no incluye la tabla completa de comparativas para todos los benchmarks ni los resultados de todos los modelos en cada uno de ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 3,1 GB, por lo que la inferencia cabe en GPUs consumer de 8 GB o superiores, con margen para activaciones y tokens de imagen.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o L40S para despliegues de alto throughput con vLLM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores. En GPUs de 8 GB puede requerir reducir la resolucion de imagen o la longitud de contexto.
- Opciones de despliegue: vLLM (usado por los autores en la evaluacion), sentence-transformers y transformers. No se menciona soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros texto | Parametros vision | Total | Dimension | Entradas de documento | Licencia |
|---|---:|---:|---:|---:|---|---|
| Konan-Embedding-21 | 1,14B | 0,41B | 1,55B | 2.048 | texto, imagen, imagen+texto | Apache 2.0 |
| Nemotron-3.5-Embed-1B | 1,14B | 0,41B | 1,55B | 2.048 | texto, imagen, imagen+texto | No disponible |
| Mistral-Multimodal-Embed-1B | 0,78B | 0,41B | 1,24B (incluye 0,05B de codificador de video) | 1.024 | texto, imagen | No disponible |
| UEmbed-2B | 1,88B | 0,33B | 2,21B | 2.048 | texto, imagen, imagen+texto | No disponible |
| Qwen3-VL-Embedding-2B | 1,72B | 0,41B | 2,13B | 2.048 | texto, imagen, imagen+texto | No disponible |
| kanana-2-1.3b-embedding | 1,29B | – | 1,29B | 1.280 | texto | No disponible |

En rendimiento, Konan-Embedding-21 obtiene la mejor media en ko-embedding-leaderboard v2 (85,19) frente a Nemotron-3.5-Embed-1B (83,36), UEmbed-2B (78,20) y Mistral-Multimodal-Embed-1B (32,35). En recuperacion visual de documentos coreanos supera al base en KoViDoRe v2 (58,70 frente a 49,98) y SDS KoPub-VDR (78,88 frente a 60,59). En recuperacion texto-a-foto mejora al base en Flickr30k (81,32 frente a 52,60) y XM3600 coreano (75,35 frente a 39,28), aunque los autores advierten que sigue por detras de modelos dedicados imagen-texto.

## Limitaciones y advertencias

- La recuperacion texto-a-foto sigue siendo inferior a la de modelos dedicados imagen-texto, segun los propios autores.
- El modelo es un codificador de embeddings, no un generador: no produce respuestas ni texto.
- Las consultas deben ser texto; no se documenta soporte de consultas multimodales (imagen como query).
- El truncado de la dimension de embedding a 1.024 o 512 requiere renormalizar L2 despues; omitir este paso degrada la similitud coseno.
- La resolucion de imagen por defecto es `longest_edge` de 1.120 px (hasta 1.540 px); imagenes mayores se redimensionan, lo que puede perder detalle en documentos muy densos.
- La longitud maxima de 32.768 tokens es compartida entre texto e imagen, por lo que imagenes grandes reducen el espacio disponible para texto.
- Riesgo de sesgo y alucinacion: no disponible en la informacion proporcionada. Al ser un modelo de retrieval, los errores se manifiestan como recuperaciones irrelevantes, no como texto inventado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base (nvidia/Nemotron-3.5-Embed-1B-BF16), cuya licencia no se detalla en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de validacion independiente.
- No se documentan datos de entrenamiento ni composicion del dataset, lo que dificulta evaluar coberturas y sesgos por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konantech/Konan-Embedding-21
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Web de Konan Technology: https://www.konantech.com
- Mistral-Multimodal-Embed-1B: https://huggingface.co/mistralai/mistral-multimodal-embed-1B
- UEmbed-2B: https://huggingface.co/Alibaba-NLP/UEmbed-2B
- Qwen3-VL-Embedding-2B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- kanana-2-1.3b-embedding: https://huggingface.co/kakaocorp/kanana-2-1.3b-embedding
- MTEB: https://github.com/embeddings-benchmark/mteb
