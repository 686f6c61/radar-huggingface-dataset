# mlnomad/yat-mmbert-base-embedding-v1-pytorch

## Resumen

YAT mmBERT base embedding v1 — PyTorch conversion es la conversión a PyTorch de un encoder de embeddings de frases de 307,8 millones de parámetros, desarrollado por el autor mlnomad. No se trata de un modelo entrenado de forma independiente, sino de una traducción de pesos desde el checkpoint original en JAX, cuyo objetivo es facilitar su uso en el ecosistema PyTorch. Está especializado en recuperación de información (information retrieval), búsqueda de código y tareas multilingües, y se distribuye con licencia MIT.

El modelo parte de `mlnomad/yat-mmbert-base-embedding-v1`, un fine-tune de la arquitectura mmBERT que sustituye la atención estándar por atención YAT bidireccional y capas feed-forward YAT GLU. La conversión conserva la aritmética de características y distancias en BF16, con residuales y puntuaciones de atención en FP32, y mantiene una paridad numérica muy alta respecto al original (coseno mínimo de 0,999960 en las pruebas de conversión).

Su relevancia actual radica en que ofrece una alternativa open source para sistemas de búsqueda semántica y code search con soporte multilingüe, aunque con limitaciones claras: no es un checkpoint `transformers.AutoModel`, requiere un loader propio y su rendimiento en PyTorch aún no está validado de forma completa. Es un modelo orientado a evaluación e integración temprana más que a producción a gran escala sin pruebas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con atención YAT bidireccional y capas YAT GLU feed-forward |
| Parametros totales | 307.786.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con consultas truncadas a 128 tokens y documentos a 256; evaluación con límite de 512 tokens; contexto máximo no especificado |
| Tipos de cuantizacion | No disponible (pesos en BF16/FP32 según capa; no se documentan cuantizaciones) |
| Idiomas soportados | Multilingüe (inglés y otros idiomas; MIRACL cubre 18 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un encoder de 307,8 millones de parámetros basado en mmBERT, pero con dos modificaciones arquitectónicas clave: atención YAT bidireccional y capas feed-forward YAT GLU. La implementación personalizada `yat_encoder.py` fija un sesgo de 1, un epsilon de 0,01 y parámetros alpha entrenables. La aritmética de características y distancias se mantiene en BF16, mientras que los residuales y las puntuaciones de atención se calculan en FP32 para preservar estabilidad numérica.

El entrenamiento se realizó sobre el checkpoint original en JAX, con fine-tuning para recuperación en inglés y multilingüe, además de búsqueda de código. Se usaron pares de CodeSearchNet para el ajuste, y las consultas se truncaron a 128 tokens y los documentos a 256 durante el entrenamiento. No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. Tampoco se especifica si hubo RLHF o DPO; el modelo es un encoder de embeddings, por lo que estas técnicas no serían el mecanismo habitual. La conversión a PyTorch incluye un archivo `parity.json` con comprobaciones de equivalencia y `conversion.json` con los hashes de los pesos.

## Capacidades

- Generación de embeddings de frases para recuperación de información y búsqueda semántica.
- Búsqueda de código (code search) gracias al fine-tuning con pares de CodeSearchNet.
- Soporte multilingüe, con evaluación en 18 idiomas en MIRACL.
- Pooling por media de estados no padding, incluyendo tokens especiales.
- Normalización L2 en FP32 de los vectores resultantes.
- No soporta tool calling ni function calling: es un encoder, no un modelo generativo.
- No dispone de modo thinking ni capacidades de visión o audio.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo genera embeddings de consultas y documentos para un motor de recuperación vectorial, con soporte de contexto de hasta 512 tokens en evaluación.
- Code search en repositorios: permite indexar fragmentos de código y consultas en lenguaje natural, aprovechando el fine-tuning con CodeSearchNet para emparejar intenciones con implementaciones.
- Recuperación multilingüe: al cubrir 18 idiomas en MIRACL, puede usarse para buscar documentos en un idioma y recuperarlos en otro, aunque con la cautela de la regresión en Tatoeba cross-language.
- Deduplicación y clustering de textos: los embeddings normalizados permiten agrupar documentos similares por similitud coseno en pipelines de limpieza de datos.
- Reranking de resultados: combinado con un recuperador léxico (BM25), el modelo puede reordenar candidatos según similitud semántica.
- Sistemas de recomendación de contenido: representar artículos o productos como vectores para calcular afinidad con el perfil del usuario.
- Moderación semántica de contenido: comparar mensajes contra un conjunto de referencia de textos problemáticos mediante similitud de embeddings.

## Benchmarks y rendimiento

Los resultados disponibles son los del checkpoint original en JAX, no una evaluación independiente en PyTorch. Se presentan tal como los declara el autor.

| Benchmark | Checkpoint JAX original | YAT padre anterior | Paper mmBERT-base |
|---|---:|---:|---:|
| MTEB v2 inglés, 41 tareas, media de siete categorías | 52,78 | 45,86 | 53,9 |
| MTEB v2 multilingüe, 131 tareas, media de ocho categorías | 48,21 | 46,63 | 54,1 |
| CoIR, media de diez tareas | 43,45 | 21,03 | 42,2 |
| MIRACL hard-negative, media de 18 idiomas | 46,37 | 8,06 | No reportado |

La media multilingüe nativa de nueve categorías, incluyendo InstructionReranking, es de 42,40 (frente a 41,41 del padre). En pruebas de conversión, ocho entradas en inglés, multilingüe y código a 128 tokens dieron un coseno mínimo de 0,999960, con un 100% de acuerdo top-1 y top-3 y una deriva máxima de puntuación coseno por pares de 0,003854 frente a la fuente JAX. Las coordenadas individuales del vector agrupado difirieron hasta 0,06483. No se han publicado resultados de benchmarks completos en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 307,8 millones de parámetros, en BF16 requiere aproximadamente 0,6 GB solo para pesos, más memoria para activaciones y batch. En FP32 serían unos 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para batches pequeños; A100 o H100 para throughput alto; RTX 4090 válida para desarrollo y serving moderado.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se ajuste el tamaño de batch.
- Opciones de despliegue: no es compatible con `transformers.AutoModel`; requiere el loader propio `YatTorchEncoder` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en la fuente JAX sobre un chip TPU v5e, con batch 8 y longitud 512, se obtuvieron 133,7 secuencias/s (59,85 ms de latencia mediana), frente a 243,8 secuencias/s de mmBERT. En PyTorch no se ha medido; el autor advierte que el fallback denso en BF16 prima la paridad sobre la velocidad y recomienda medir latencia antes de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB inglés | MTEB multilingüe | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| YAT mmBERT base embedding v1 (PyTorch) | 307,8 M | 512 tokens en evaluación | 52,78 | 48,21 | MIT | Hugging Face, loader propio |
| YAT mmBERT base embedding v1 (JAX) | 307,8 M | 512 tokens en evaluación | 52,78 | 48,21 | MIT | Hugging Face, JAX |
| mmBERT-base (paper) | No disponible | No disponible | 53,9 | 54,1 | No disponible | No disponible |
| YAT padre anterior | No disponible | No disponible | 45,86 | 46,63 | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un checkpoint `transformers.AutoModel`; requiere el loader personalizado del repositorio, lo que complica la integración con ecosistemas estándar.
- La equivalencia de benchmarks en PyTorch no está validada; solo existen pruebas de paridad de conversión con ocho entradas.
- El contexto de entrenamiento es corto (128 tokens para consultas, 256 para documentos); la calidad en entradas más largas requiere validación separada.
- Regresión en Tatoeba cross-language: bajó de 52,72 a 35,27, lo que afecta a la recuperación entre idiomas.
- Posible solapamiento train/evaluación en CoIR: se usaron pares de CodeSearchNet para fine-tuning, por lo que los resultados de la familia CoIR necesitan auditoría.
- Hereda pesos de mmBERT y YAT anteriores; no es un reemplazo desde cero de mmBERT.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Sesgos: no se documentan sesgos específicos; al heredar de mmBERT, puede arrastrar sesgos de sus datos de entrenamiento.
- Licencia MIT permite uso comercial, pero la falta de validación en producción y la dependencia de un loader propio son riesgos operativos.
- El fallback denso en BF16 prioriza paridad numérica sobre velocidad; el throughput en PyTorch podría ser inferior al de la fuente JAX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlnomad/yat-mmbert-base-embedding-v1-pytorch
- Modelo fuente (JAX): https://huggingface.co/mlnomad/yat-mmbert-base-embedding-v1
- Artículo de lanzamiento: https://huggingface.co/spaces/mlnomad/yat-mmbert-embedding-blog
- Paper de mmBERT (Marone et al.): https://arxiv.org/html/2509.06888v1
