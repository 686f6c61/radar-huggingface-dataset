# ana-lan/marginkv-qwen3-reranker-0.6b-docfirst

## Resumen

MarginKV Qwen3-Reranker 0.6B (document-first) es un adaptador LoRA fusionado sobre Qwen/Qwen3-Reranker-0.6B, publicado por el usuario ana-lan, que reorganiza el prompt de un reranker de recuperación de información para colocar el documento antes que la consulta. El objetivo es permitir la reutilización del KV-cache del documento entre múltiples consultas, algo inviable cuando el documento va al final del prompt. El modelo resultante mantiene una calidad de ranking competitiva con el modelo base en el orden habitual (query-first) mientras habilita una caché por documento independiente de la consulta.

El modelo tiene 595.776.512 parámetros y una ventana de contexto efectiva corta (evaluada con documentos truncados a 256 tokens). Se distribuye en safetensors en bf16, con licencia Apache-2.0, y está entrenado únicamente en inglés sobre pasajes de MS MARCO. Su relevancia actual radica en que demuestra que es posible comprimir y reutilizar la caché KV del lado del documento (INT4 estilo KIVI, poda de tokens) con pérdidas mínimas de nDCG, lo que reduce el coste de servir rerankers en pipelines de búsqueda a gran escala.

La propuesta es técnicamente específica: el adaptador se entrenó con un layout de prompt concreto (prefijo de sistema, instrucción y documento en la parte cacheable; consulta y sufijo del asistente en la parte por consulta) y puntúa mediante la diferencia de logits entre "yes" y "no" en la última posición. Cualquier otro layout degrada gravemente el rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con LoRA fusionado; reranker generativo |
| Parámetros totales | 595.776.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; evaluación con documentos truncados a 256 tokens y `--max-model-len 512` en vLLM |
| Tipos de cuantización | Pesos en bf16; caché KV comprimible a INT4 (KIVI-style) y con poda de tokens del 75 % |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1.2 GB, `model.safetensors` con sha256 `706acfb2...`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-0.6B (revisión `e61197ed45024b0ed8a2d74b80b4d909f1255473`), un transformer decoder-only que puntúa la relevancia generando "yes" o "no". Sobre él se entrenó un LoRA con un layout document-first, que se fusionó en fp32 sobre CPU y se guardó en bf16. El entrenamiento se realizó sobre pasajes de MS MARCO (copia de Tevatron, `Tevatron/msmarco-passage`), con una única semilla y un único tamaño de modelo. La innovación clave es que la parte del prompt correspondiente al sistema, la instrucción y el documento es independiente de la consulta, de modo que su KV-cache puede calcularse una vez por documento y reutilizarse para todas las consultas que lo referencien, alimentando después los ids de la consulta con position ids que continúan desde la longitud del documento.

La puntuación se obtiene como logit("yes") menos logit("no") en la última posición. El repositorio incluye `marginkv/kv/cache_ops.py`, que gestiona la caché por lotes y se validó contra prompts completos con una discrepancia máxima de 3e-5 en log-odds en fp32. El modelo también se evaluó con compresión INT4 de la caché del documento (8,33 MiB/doc frente a 26,40 MiB en bf16, 3,17x) y con poda del 75 % de tokens (6,27 MiB, 4,21x).

## Capacidades

- Ranking de pasajes para recuperación de información: puntuación de relevancia consulta-documento mediante log-odds de "yes".
- Reutilización de KV-cache del documento entre consultas, lo que permite amortizar el coste de codificación de documentos en índices con muchas consultas.
- Soporte de compresión de caché KV a INT4 y poda de tokens con degradación mínima de nDCG.
- Funcionamiento con transformers (carga como `AutoModelForCausalLM`) y con vLLM (prefix caching habilitado).
- Puntuación determinista mediante restricción de tokens (`allowed_token_ids [2152, 9693]`) y lectura de logprobs.
- No soporta tool calling, agentes, visión ni audio; es un modelo especializado en ranking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Reranking en pipelines de búsqueda web: dado un conjunto de candidatos BM25, el modelo reordena los top 20 documentos por relevancia con nDCG@10 en torno a 0,75 en SciFact, integrándose tras la fase de recuperación.
- Servicio de reranking con caché de documentos en producción: al ser el documento la parte cacheable, un mismo documento consultado por muchas queries solo se codifica una vez, reduciendo el coste de cómputo por consulta.
- Búsqueda en corpus científicos y biomédicos: los resultados en SciFact y NFCorpus muestran que el modelo mantiene calidad competitiva en dominios especializados, adecuado para motores de búsqueda académica.
- Indexación con caché comprimida en disco: la compresión INT4 de la caché KV (3,17x) permite almacenar representaciones de documentos en disco con pérdidas de nDCG de ±0,001, útil para índices de gran volumen.
- Sistemas de preguntas y respuestas sobre documentación: el reranker filtra pasajes irrelevantes antes de pasarlos a un modelo generador, mejorando la precisión de la respuesta final.
- Evaluación y experimentación en investigación sobre recuperación: el repositorio incluye scripts de serving, compresión y explorador de resultados, útil para reproducir experimentos de reutilización de KV en rerankers decoder-only.

## Benchmarks y rendimiento

Resultados en BEIR (BM25 top 100, top 20 reranked, documentos truncados a 256 tokens), nDCG@10 / MRR@10:

| Sistema | SciFact | NFCorpus |
|---|---|---|
| BM25 | 0,6791 / 0,6431 | 0,3187 / 0,5245 |
| Qwen3-Reranker-0.6B original (query first) | 0,7555 / 0,7345 | 0,3485 / 0,5662 |
| LoRA query-first (control, misma receta) | 0,7617 / 0,7396 | 0,3504 / 0,5721 |
| Document first, zero-shot | 0,2855 / 0,2219 | 0,2350 / 0,3705 |
| Document first, este adaptador | 0,7504 / 0,7239 | 0,3543 / 0,5879 |

Compresión de la caché del documento (frente a bf16):

| Configuración | MiB/doc | Factor | Δ nDCG@10 SciFact / NFCorpus |
|---|---|---|---|
| bf16 | 26,40 | 1,00x | referencia |
| INT4 (KIVI-style) | 8,33 | 3,17x | +0,0010 / −0,0009 |
| INT4 + poda 75 % tokens | 6,27 | 4,21x | −0,0028 / −0,0001 |

Order gate (document first menos control query-first, requiere > −0,01; IC bootstrap pareado al 95 %): SciFact −0,0113 [−0,0240, +0,0011], falla; NFCorpus +0,0039 [−0,0016, +0,0096], pasa. SciFact falla por 0,0013.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16 para pesos; añadir la caché KV (26,40 MiB por documento en bf16, 8,33 MiB en INT4, 6,27 MiB con poda).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; validado en RTX 4090 con vLLM 0.34.0.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM con `--enable-prefix-caching`, `--max-model-len 512`, `--generation-config vllm` y `--logprobs-mode processed_logprobs`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el modelo está diseñado para amortizar la codificación de documentos mediante caché reutilizable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 SciFact | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarginKV Qwen3-Reranker-0.6B docfirst | 595,8 M | no disponible (eval. 256 tokens) | 0,7504 | Apache-2.0 | Hugging Face |
| Qwen3-Reranker-0.6B (base) | 595,8 M | no disponible | 0,7555 | Apache-2.0 | Hugging Face |
| LoRA query-first (control) | 595,8 M | no disponible | 0,7617 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros rerankers comparables (por ejemplo, de la familia BGE o Ettin) en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Entrenado solo con pasajes de MS MARCO (mediana de 77 tokens) y evaluado en dos conjuntos de BEIR con documentos truncados a 256 tokens; un solo tamaño de modelo y una sola semilla.
- Solo se probó la instrucción por defecto; otras instrucciones pueden degradar el ranking.
- Cualquier layout de prompt distinto del document-first especificado produce rankings pobres: el modelo base leído con documento primero obtiene 0,2855 nDCG@10 en SciFact.
- El order gate falla en SciFact (−0,0113, por debajo del umbral de −0,01), por lo que la equivalencia con el control query-first no está garantizada en ese conjunto.
- MS MARCO se distribuye para investigación no comercial; conviene revisar sus términos antes de un uso comercial, aunque el adaptador sigue la licencia Apache-2.0 del modelo base.
- Riesgo de alucinación no aplicable en sentido generativo, pero la puntuación depende de la calibración de los logits "yes"/"no" y puede ser sensible a documentos largos no probados.
- Idioma limitado al inglés; no se documentan sesgos específicos.
- En vLLM es imprescindible `--generation-config vllm`; de lo contrario, el `generation_config.json` incluido (top_p 0,95, top_k 20) hace que el logprob del token perdedor sea −inf.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ana-lan/marginkv-qwen3-reranker-0.6b-docfirst
- Adaptador LoRA: https://huggingface.co/ana-lan/marginkv-qwen3-reranker-0.6b-docfirst-lora
- Repositorio GitHub: https://github.com/ana-lan/marginkv
- Explorador de resultados: https://marginkv.vercel.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Paper HyperRAG (An et al., 2025): arXiv 2504.02921
- Dataset de entrenamiento: Tevatron/msmarco-passage
