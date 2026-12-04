# AdarshSingh7647/Remain-W1-Passage-8B

## Resumen

Remain-W1-Passage-8B es un modelo de reranking de pasajes (pointwise reranker) construido mediante ajuste fino supervisado sobre Qwen/Qwen3-8B. Lo desarrolla AdarshSingh7647 en el contexto del paper "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve el problema de determinar si un pasaje es relevante para una consulta de busqueda, devolviendo una traza de razonamiento y un veredicto booleano final.

La particularidad de esta variante concreta es que, frente al modelo principal Eklav (que conserva solo el 50% inicial de la traza del profesor en el prompt), Remain-W1 mantiene ese prefijo del 50% y ademas anade la mitad restante de la traza a la respuesta, con un peso de perdida de 1.0 sobre ella. Se trata de un ablation del paper orientado a supervisar la parte de la traza que normalmente queda sin usar; segun el autor, aproximadamente el 16% de los pares consulta-pasaje terminan sin veredicto.

El modelo tiene 8.190.735.360 parametros (8B densos, arquitectura Qwen3), se distribuye bajo licencia Apache 2.0 en safetensors y su receta de entrenamiento es comun a toda la familia: LoRA de rango 32 y alpha 64 sobre todas las capas lineales, learning rate 1e-4 con decaimiento coseno y 5% de warmup, batch efectivo 128, bf16, dos epochs y corte de 2.500 tokens. El repositorio ocupa 16,4 GB y el modelo fusionado se publica listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura max_model_len=20000 |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Tarea | Reranking de pasajes pointwise (text-generation con veredicto booleano) |
| Tamano del repo | 16,4 GB |
| Libreria | transformers (compatible con vLLM y TGI) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8B parametros, y se ajusta con LoRA (rango 32, alpha 64, aplicado a todas las capas lineales) durante dos epochs con batch efectivo 128, learning rate 1e-4 con schedule coseno y 5% de warmup, en bf16 y con corte de 2.500 tokens. Los pesos LoRA se fusionan en el modelo final, que se publica como safetensors.

La innovacion respecto al pipeline Eklav consiste en la supervision de la segunda mitad de la traza de razonamiento del profesor. En el modelo Eklav principal, solo el 50% inicial de la traza se coloca en el prompt como contexto de "pista" y el modelo aprende a completar la respuesta; en Remain-W1 se conserva ese 50% en el prompt y se anade la mitad restante a la respuesta supervisada, con peso de perdida 1.0. El objetivo declarado es evitar que los pares sin veredicto (alrededor del 16%) queden sin senal de aprendizaje. El modelo se entrena como reranker pointwise: genera razonamiento entre etiquetas think y termina con `true` o `false`; la puntuacion de relevancia es la probabilidad del token `true` en esa posicion final. En inferencia no se usa el contexto del profesor.

## Capacidades

- Reranking de pasajes pointwise: dado un par consulta-pasaje, emite razonamiento y un veredicto booleano de relevancia.
- Generacion de trazas de razonamiento (chain-of-thought) dentro de etiquetas think antes del veredicto.
- Salida con logprobs para extraer la probabilidad de `true` como score continuo de relevancia.
- Formato conversacional mediante chat template (system + user), con modo thinking activable.
- Ajuste especifico para dominios de retrieval complejo (el paper evalua sobre BRIGHT, 12 dominios).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reranking en pipelines RAG: reordenar los candidatos recuperados por un retriever de primera fase (BM25, embeddings) usando la probabilidad de `true` como score; el modelo esta entrenado especificamente para esta tarea y el ejemplo de la model card usa vLLM con max_model_len=20000.
- Busqueda tecnica y cientifica: el modelo se evalua sobre BRIGHT, un benchmark de retrieval con dominios especializados (codigo, matematicas, biologia, etc.), por lo que encaja en buscadores verticales donde los embeddings genericos fallan.
- Filtrado de contexto para LLMs: usar el score para descartar pasajes irrelevantes antes de inyectarlos en el prompt de un generador, reduciendo tokens y alucinaciones.
- Evaluacion de calidad de recuperacion: calcular nDCG@10 sobre conjuntos de validacion propios para comparar retrievers o ajustar umbrales de relevancia.
- Investigacion en supervision de chain-of-thought: al ser un ablation del paper Eklav, sirve para reproducir y estudiar el efecto de supervisar la segunda mitad de la traza con distintos pesos de perdida.
- Reranking de tablas y documentos estructurados: la coleccion incluye variantes especificas (Eklav-Table-8B) para este escenario, y este modelo puede servir de referencia para comparar.
- Clasificacion binaria de relevancia a bajo coste: con temperature 0 y max_tokens limitado, se puede usar como clasificador de pares consulta-documento en lotes.

## Benchmarks y rendimiento

Resultados publicados en la model card (paper Eklav), metrica BRIGHT average nDCG@10 x100 sobre 12 dominios:

| Modelo | BRIGHT avg nDCG@10 x100 |
|---|---|
| Remain-W1-Passage-8B (este modelo) | 23,72 |
| Eklav-Passage-8B (modelo principal, prefijo 50%) | 34,24 |
| Std-SFT-Passage-8B (std-CoT) | 31,51 |

El resultado de esta variante es sustancialmente inferior al del modelo principal Eklav y al baseline std-CoT; se trata de un ablation, no de la configuracion recomendada. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16-17 GB solo para pesos, mas cache KV; con max_model_len=20000 y trazas largas, el consumo crece de forma notable.
- Cuantizacion: no se publican variantes GGUF ni AWQ en el repo; para reducir VRAM habria que cuantizar el modelo uno mismo.
- GPU recomendadas: A100 40/80 GB o H100 para produccion con contexto largo; L40S o RTX 6000 Ada como alternativas.
- Consumer GPU: en bf16 no cabe en GPUs de 8-12 GB; una RTX 4090 (24 GB) puede alojar los pesos, pero el contexto de 20.000 tokens y las trazas de hasta 4.096 tokens de salida pueden agotar la memoria. Con cuantizacion a 8 bits o 4 bits seria viable en 16-24 GB.
- Despliegue: el ejemplo oficial usa vLLM (LLM con max_model_len=20000 y SamplingParams con logprobs=20); tambien es compatible con TGI (tag text-generation-inference) y con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste por par es alto porque el modelo genera una traza de razonamiento completa antes del veredicto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT avg (nDCG@10 x100) | Licencia | Notas |
|---|---|---|---|---|---|
| Remain-W1-Passage-8B | 8,19B | no disponible (ejemplo usa 20.000) | 23,72 | Apache 2.0 | Ablation; supervisa la segunda mitad de la traza con peso 1.0 |
| Eklav-Passage-8B | 8B (Qwen3-8B) | no disponible | 34,24 | Apache 2.0 | Modelo principal del paper; prefijo 50% |
| Std-SFT-Passage-8B | 8B (Qwen3-8B) | no disponible | 31,51 | Apache 2.0 | Baseline std-CoT |
| Eklav-Passage-8B-Hint25 | 8B (Qwen3-8B) | no disponible | no disponible | Apache 2.0 | Variante con prefijo del 25%, marcada como recomendada por el autor |

## Limitaciones y advertencias

- Rendimiento claramente inferior al modelo principal Eklav (23,72 frente a 34,24 en BRIGHT): es un ablation de investigacion, no la variante recomendada para produccion.
- Alrededor del 16% de los pares consulta-pasaje terminan sin veredicto segun el autor; el modelo puede no emitir `true`/`false` en algunos casos, lo que exige gestionar la ausencia del token final al extraer el score.
- El scoring depende de los logprobs del token `true`; si el modelo no genera el veredicto esperado, la puntuacion queda indefinida.
- Riesgo de alucinacion en la traza de razonamiento: el veredicto puede no estar respaldado por el contenido del pasaje.
- Idiomas soportados no documentados; el entrenamiento se orienta a retrieval en ingles (benchmark BRIGHT).
- Sin datos publicados sobre sesgos, robustez adversarial ni comportamiento fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias del autor sobre calidad en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- Consumo de memoria elevado para contexto largo y generacion de trazas de hasta 4.096 tokens por par.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Remain-W1-Passage-8B
- Paper EKLAV: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo principal Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Variante con peso 0.3: https://huggingface.co/AdarshSingh7647/Remain-W03-Passage-8B
- Variante recomendada Hint25: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
