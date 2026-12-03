# AdarshSingh7647/Std-SFT-Passage-8B-GPTOSS-10k

## Resumen

Std-SFT-Passage-8B-GPTOSS-10k es un modelo de reranking de pasajes (pointwise reranker) construido a partir de Qwen3-8B mediante fine-tuning supervisado. Lo desarrolla AdarshSingh7647 como parte del trabajo de investigación "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo no genera texto libre: recibe una consulta y un pasaje, produce una traza de razonamiento dentro de etiquetas `` y termina emitiendo `true` o `false`, de modo que la relevancia se extrae como la probabilidad del token `true` en la última posición.

Se trata de la variante de referencia ("baseline") del paper: usa supervisión estándar de chain-of-thought (std-CoT) sobre 10.000 filas de entrenamiento cuyas trazas de razonamiento fueron escritas por gpt-oss-120b. Su relevancia es metodológica: sirve como punto de comparación frente al método propuesto en el paper (Eklav), que en el mismo tamaño y con los mismos datos alcanza 31,55 de nDCG@10 medio en BRIGHT frente a los 26,82 de este modelo.

El modelo tiene 8.190.735.360 parámetros, se distribuye en safetensors con licencia Apache 2.0 y está pensado para integrarse en pipelines de recuperación de dos etapas (retrieval + reranking) sobre dominios técnicos y científicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B fine-tuneado) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se publican GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parámetros. El fine-tuning se realizó con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, learning rate 1e-4 con schedule coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y un corte de secuencia de 2.500 tokens. El repositorio contiene el modelo fusionado (merged), no los adaptadores LoRA.

Los datos de entrenamiento son 10.000 filas de reranking de pasajes cuyas trazas de razonamiento (chain-of-thought) fueron generadas por gpt-oss-120b como profesor. La receta corresponde a "std-CoT": se entrena al modelo para reproducir la traza completa del profesor más la respuesta final. En inferencia, el contexto del profesor no se utiliza. La innovación del paper asociado (EKLAV) consiste en supervisar solo la respuesta, no la traza, y este checkpoint es precisamente el control estándar contra el que se mide esa propuesta.

## Capacidades

- Reranking pointwise de pasajes: dado un par consulta-pasaje, emite un juicio binario de relevancia (`true`/`false`) con traza de razonamiento previa.
- Razonamiento explícito en modo thinking: la traza se escribe dentro de `` y el veredicto se extrae de los logprobs del token final.
- Puntuación calibrada: al usar la probabilidad del token `true` como score, permite ordenar pasajes de forma continua, no solo clasificarlos.
- Reranking en dominios científicos y técnicos: evaluado sobre las 12 áreas de BRIGHT (biología, economía, robótica, StackOverflow, AoPS, etc.).
- Generación de texto conversacional: hereda la pipeline `text-generation` de Qwen3-8B, aunque el fine-tuning está orientado a la tarea de reranking.
- Soporte de chat template de Qwen3 con `enable_thinking=True`.
- Tool calling / function calling: no documentado para este checkpoint.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingües: no documentadas en la model card.

## Casos de uso

- Reranking en pipelines RAG técnicos: tras un retrieval inicial (BM25 o embeddings), el modelo reordena los pasajes candidatos calculando la probabilidad de `true` para cada par consulta-pasaje; es adecuado porque está entrenado específicamente sobre BRIGHT, un benchmark de recuperación en dominios especializados.
- Búsqueda en documentación científica y de ingeniería: con 41,81 de nDCG@10 en Bio y 36,47 en TheoT, destaca en dominios con vocabulario denso donde los rerankers genéricos fallan.
- Filtrado de contexto para LLMs de generación: usar el score del reranker para recortar los pasajes irrelevantes antes de inyectarlos en el prompt de un modelo generador, reduciendo coste de tokens y alucinaciones por contexto ruidoso.
- Soporte a comunidades de programación: con 28,06 en StackOverflow, puede priorizar respuestas y fragmentos de código relevantes en buscadores internos de documentación técnica.
- Evaluación comparativa de métodos de entrenamiento: como baseline publicado, sirve para reproducir los experimentos del paper EKLAV y medir la ganancia de métodos alternativos de supervisión de CoT.
- Reranking sobre preguntas de razonamiento matemático: pese a su debilidad en AoPS (7,05), puede emplearse en dominios cuantitativos donde el retrieval inicial ya es de alta calidad y solo se necesita un filtro fino.
- Selección de evidencias en sistemas de verificación de hechos: el juicio binario con traza permite auditar por qué un pasaje se considera relevante, útil en flujos que requieren trazabilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (BRIGHT, nDCG@10 x100, 12 dominios):

| Metrica | Valor |
|---|---|
| BRIGHT media (12 dominios) | 26,82 |
| Modelo pareado Eklav-Passage-8B-GPTOSS-10k | 31,55 |

Desglose por dominio (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41,81 | 31,97 | 25,18 | 33,94 | 20,96 | 28,06 | 29,10 | 14,01 | 32,32 | 7,05 | 20,96 | 36,47 | 26,82 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 16,4 GB solo para pesos (tamaño del repo), más overhead de KV cache; se recomienda al menos 24 GB para inferencia cómoda con contexto largo.
- VRAM en cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se publican checkpoints cuantizados oficiales y habría que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para throughput alto con `max_model_len=20000`; L40S o RTX 6000 Ada para despliegues de una sola GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 con cuantización.
- Opciones de despliegue: el ejemplo oficial usa vLLM con `SamplingParams(logprobs=20)` y `max_model_len=20000`; también es compatible con TGI (tag `text-generation-inference` y `endpoints_compatible`). Para cuantización y equipos modestos, llama.cpp/Ollama requerirían convertir los pesos, no publicados en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Nótese que el razonamiento explícito con `max_tokens=4096` incrementa sustancialmente el coste por par consulta-pasaje frente a un cross-encoder clásico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT media (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Std-SFT-Passage-8B-GPTOSS-10k | 8,19B | no disponible | 26,82 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B-GPTOSS-10k | 8,19B (base Qwen3-8B) | no disponible | 31,55 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19B (base Qwen3-8B) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8,19B (base Qwen3-8B) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparación más directa es con su pareja Eklav-Passage-8B-GPTOSS-10k, que usa los mismos datos y profesor pero distinto esquema de supervisión, con una diferencia de 4,73 puntos de nDCG@10 medio a su favor. No se dispone de datos de rerankers de referencia externos (por ejemplo, cross-encoders tipo BGE o Cohere Rerank) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy desigual por dominio: 7,05 en AoPS y 14,01 en Leet frente a 41,81 en Bio; no es adecuado como reranker universal sin validación por dominio.
- Inferior a su variante Eklav en el mismo benchmark (26,82 frente a 31,55), por lo que su uso en producción debería justificarse frente a esa alternativa.
- Entrenado sobre solo 10.000 filas: riesgo de sobreajuste al estilo de traza del profesor gpt-oss-120b y de generalización limitada a distribuciones distintas de BRIGHT.
- El razonamiento explícito consume hasta 4.096 tokens por par consulta-pasaje, lo que encarece el reranking a gran escala frente a cross-encoders tradicionales.
- Riesgo de alucinación en la traza de razonamiento: el veredicto se basa en la probabilidad del token final, pero la justificación intermedia puede ser incorrecta.
- Idiomas soportados no documentados; no hay evidencia publicada de rendimiento multilingüe.
- Sesgos: no documentados por el autor; al derivar de Qwen3-8B y de trazas de gpt-oss-120b, puede heredar sesgos de ambos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente.
- El identificador de arXiv (2607.25182) y las fechas de creación (diciembre de 2026) no son verificables de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-GPTOSS-10k
- Paper EKLAV: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante Eklav pareada: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k
- Variante con profesor DeepSeek-R1: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-R1-10k
