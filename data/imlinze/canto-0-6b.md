# ImLinze/Canto-0.6B

## Resumen

Canto-0.6B es un modelo compacto de embeddings y reranking especializado en recuperación de código a nivel de repositorio, desarrollado por el usuario ImLinze. Se presenta como un checkpoint unificado que sirve tanto para PyTorch (CUDA, MPS, CPU) como para Apple Silicon mediante MLX en cuantización de 8 bits, lo que lo hace especialmente atractivo para despliegues locales en portátiles Mac. El modelo deriva de Qwen3-Embedding-0.6B, sobre el que se ha hecho un ajuste fino orientado a Code RAG, búsqueda semántica de fragmentos de código y reranking de candidatos.

Con una dimensión de embedding de 1.024 (normalizada L2) y una ventana de contexto de 8.192 tokens, Canto-0.6B está pensado para indexar fragmentos de repositorios (funciones, ficheros, tests, documentación) y resolver consultas en lenguaje natural sobre ellos. Su principal reclamo es la combinación de un tamaño reducido (633 millones de parámetros reales según safetensors) con una latencia de embedding de aproximadamente 18,8 ms (p50) por consulta en un Apple M4 con MLX 8-bit, manteniendo una paridad de precisión de al menos 0,9994 de similitud coseno frente a la referencia en fp32.

El modelo es relevante ahora porque cubre un hueco concreto: pipelines de búsqueda de código y asistentes de programación que necesitan ejecutarse sin GPU dedicada, con licencia Apache-2.0 y un único artefacto que vale para dos stacks de inferencia. La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (modelo de embeddings, ajuste fino para recuperación de código) |
| Parametros totales | 633.159.169 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | MLX 8-bit incluido en el repo; PyTorch en safetensors fp (tamaño ~1,30 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, code |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y safetensors MLX 8-bit en `mlx-8bit/` |
| Dimension de embedding | 1.024 (normalizada L2) |
| Tamano del repo | 2,1 GB |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Derivado intermedio declarado | papr-ai/papr-embed-code-1-0.6b |

## Arquitectura y entrenamiento

Canto-0.6B se construye sobre la arquitectura Qwen3 en su variante de embeddings (Qwen3-Embedding-0.6B), un transformer encoder que produce representaciones densas de 1.024 dimensiones. Según la model card, el modelo es un derivado modificado de `papr-ai/papr-embed-code-1-0.6b`, a su vez basado en Qwen3-Embedding-0.6B; el ajuste fino está orientado a recuperación de código y reranking. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación práctica más destacable es el empaquetado dual: un mismo checkpoint publica pesos PyTorch y pesos MLX 8-bit, de modo que el mismo modelo se puede ejecutar en CUDA, MPS o CPU vía PyTorch y en Apple Silicon vía MLX sin reentrenar ni reconvertir. La API expone métodos separados `encode_documents` y `encode_queries` (codificación asimétrica típica de recuperación) y un método `rerank` que reutiliza el mismo modelo cargado, aceptando puntuaciones bi-encoder previas (`bi_scores`). La model card reporta una paridad de precisión de 0,9994+ de similitud coseno mínima frente a la referencia fp32 en MLX 8-bit.

## Capacidades

- Generación de embeddings densos de 1.024 dimensiones para fragmentos de código, documentación y tests, con normalización L2.
- Codificación asimétrica de consultas y documentos (`encode_queries` / `encode_documents`), adecuada para recuperación bi-encoder.
- Reranking de candidatos con el mismo checkpoint mediante `rerank`, aceptando puntuaciones previas del bi-encoder.
- Recuperación de código a nivel de repositorio: la model card menciona búsqueda sobre repositorios completos, con ejemplos de ficheros Go y documentación Markdown.
- Soporte multilingüe en inglés, chino y código (identificadores, literales y sintaxis de lenguajes de programación).
- Despliegue en Apple Silicon con MLX 8-bit y en PyTorch sobre CUDA, MPS y CPU.
- Integración con el ecosistema Hugging Face (`huggingface_hub`, `transformers`), con carga mediante código propio del repo (`modeling_canto`, `canto_mlx`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking; el modelo es exclusivamente de representación (feature-extraction).

## Casos de uso

- Búsqueda semántica de código en repositorios internos: indexar funciones, ficheros y tests con `encode_documents` y resolver consultas en lenguaje natural con `encode_queries`; los 8.192 tokens de contexto permiten indexar fragmentos de tamaño considerable sin truncar en exceso.
- Code RAG para asistentes de programación: recuperar los fragmentos relevantes de un repositorio y pasarlos como contexto a un LLM generador; el modelo actúa como recuperador barato y local, reduciendo la dependencia de APIs externas.
- Reranking en pipelines de búsqueda híbrida: usar `rerank` con las puntuaciones del bi-encoder para reordenar los candidatos top-k antes de pasarlos al generador, mejorando la precisión sin un segundo modelo.
- Despliegue local en portátiles Apple Silicon: con MLX 8-bit y ~708 MB de pesos, se puede ejecutar en un Mac con latencia de ~18,8 ms p50 por consulta en M4, adecuado para herramientas de desarrollo en local sin GPU dedicada.
- Documentación técnica navegable: indexar guías de instalación, manuales y comentarios de código junto con el código fuente para responder preguntas del tipo "cómo se revocan los leases caducados en segundo plano", como ilustra la propia model card.
- Detección de duplicados y similitud de código: comparar embeddings de fragmentos para identificar funciones equivalentes, código copiado o tests redundantes en un monorepo.
- Búsqueda multilingüe de código: consultas en inglés o chino sobre bases de código con identificadores y comentarios en distintos idiomas, gracias al soporte declarado de en, zh y code.
- Filtrado previo en pipelines de CI/CD: recuperar tests o ficheros afectados por un cambio para priorizar la ejecución de pruebas relevantes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Semble 0.9.0 (63 repositorios, 19 lenguajes, 1.251 consultas):

| Modo | lang_macro nDCG@10 | query_weighted nDCG@10 | Architecture | Semantic | Symbol |
|---|---:|---:|---:|---:|---:|
| Dense Retrieval | 0,7786 | 0,7791 | 0,7045 | 0,7927 | 0,8424 |
| `semble-semantic` | 0,8536 | 0,8574 | 0,7783 | 0,8625 | 0,9567 |
| `semble-auto` | 0,8770 | 0,8800 | 0,8155 | 0,8835 | 0,9659 |

Rendimiento en dispositivo (Apple M4, MLX 8-bit):

| Metrica | Valor |
|---|---|
| Latencia de embedding (p50 por consulta) | ~18,8 ms |
| Paridad de precision vs. referencia fp32 | ≥ 0,9994 similitud coseno minima |

No se han publicado en la información disponible resultados de benchmarks estándar de código (HumanEval, MBPP, etc.) ni comparaciones directas con otros modelos de embeddings de código.

## Requisitos de hardware

- Pesos PyTorch: `model.safetensors` de ~1,30 GB; en fp se necesita aproximadamente esa cifra de memoria más overhead de activaciones, holgadamente por debajo de 4 GB de VRAM para inferencia por lotes moderados.
- Pesos MLX 8-bit: ~708 MB, aptos para Apple Silicon con memoria unificada de 8 GB o superior.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para PyTorch (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo es lo bastante pequeño para no requerir GPUs de gama alta.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores, y en Mac con chip M1 o posterior vía MLX.
- Opciones de despliegue: PyTorch con `transformers` y el código propio del repo (`modeling_canto`), MLX con `mlx-lm` y `canto_mlx`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: ~18,8 ms p50 por consulta de embedding en Apple M4 con MLX 8-bit; no se publican cifras de throughput por lotes ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Enfoque |
|---|---|---|---|---|---|
| Canto-0.6B | 633 M | 8.192 | 1.024 | Apache-2.0 | Embeddings y reranking de código, MLX + PyTorch |
| Qwen/Qwen3-Embedding-0.6B | ~0,6 B | no disponible | no disponible | Apache-2.0 | Embeddings generales multilingües |
| papr-ai/papr-embed-code-1-0.6b | ~0,6 B | no disponible | no disponible | Apache-2.0 | Embeddings de código (base declarada de Canto) |

La información disponible no incluye comparaciones de rendimiento con alternativas como CodeSage, jina-embeddings-v3 o Voyage Code, por lo que la comparativa numérica con esos modelos figura como no disponible.

## Limitaciones y advertencias

- Modelo de representación, no generativo: no produce texto, por lo que no puede usarse como LLM ni para tool calling.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3-Embedding y de un ajuste fino sobre código, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver fragmentos semánticamente próximos pero incorrectos; el reranking mitiga parcialmente este riesgo.
- Cobertura idiomática limitada a inglés, chino y código; consultas en otros idiomas pueden degradar la calidad de recuperación.
- Ventana de 8.192 tokens: fragmentos de código o ficheros más largos deben trocearse, lo que puede perder contexto entre fragmentos.
- El repo incluye código de carga propio (`modeling_canto`, `canto_mlx`) que debe importarse desde el directorio descargado; no es un `AutoModel` estándar de `transformers`, lo que añade fricción de integración.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar la atribución a Qwen3-Embedding-0.6B y a papr-ai/papr-embed-code-1-0.6b según lo indicado por el autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; la validación comunitaria es inexistente.
- El identificador del repo en la model card aparece como `YamabukiAlice/Canto-0.6B`, mientras que el ID de Hugging Face es `ImLinze/Canto-0.6B`; conviene verificar cuál es el repositorio canónico antes de integrarlo en producción.
- No se documentan resultados en benchmarks estándar de código ni comparaciones con alternativas, lo que limita la evaluación objetiva frente a otros embedders.

## Enlaces

- Hugging Face: https://huggingface.co/ImLinze/Canto-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Derivado intermedio declarado: https://huggingface.co/papr-ai/papr-embed-code-1-0.6b
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
