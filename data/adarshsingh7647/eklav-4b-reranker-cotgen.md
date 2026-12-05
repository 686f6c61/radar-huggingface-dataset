# AdarshSingh7647/Eklav-4B-Reranker-CotGen

## Resumen

Eklav-4B-Reranker-CotGen (publicado en la model card como Std-SFT-Passage-4B) es un modelo de reranking pointwise de pasajes construido mediante ajuste fino supervisado sobre Qwen3-4B. Lo desarrolla AdarshSingh7647 en el marco del trabajo EKLAV ("Elicited Key CoT Learning via Answer-Only Supervision", arXiv:2607.25182). El modelo recibe una consulta y un pasaje y emite un razonamiento interno entre etiquetas think seguido de un veredicto `true` o `false`; la puntuación de relevancia se obtiene como la probabilidad del token `true` en la última posición.

Su interes radica en que sirve como línea base "std-CoT" del paper: a diferencia de los modelos Eklav, aquí la traza de razonamiento completa del profesor se usa como objetivo de imitación (full-trace distillation), no solo la respuesta. Esto permite comparar directamente ambas estrategias de destilación sobre los mismos datos y receta. Con 4.022 millones de parámetros, licencia Apache 2.0 y pesos safetensors fusionados, es un reranker de tamaño medio pensado para integrarse en pipelines de recuperación aumentada (RAG) con requisitos de hardware moderados.

La relevancia actual viene de la creciente demanda de rerankers que razonen explícitamente antes de decidir, en lugar de clasificar con un único paso, especialmente en dominios técnicos y científicos donde la relevancia depende de matices. El modelo se distribuye en una colección que cubre 0,6B, 4B, 8B, 9B, 14B y 32B, tanto en variante Eklav como std-CoT, lo que facilita el escalado según presupuesto de cómputo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso configura `max_model_len=20000` en vLLM) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB, modelo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso, y se ajusta con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4 (coseno, 5 % de warmup), batch efectivo de 128, precisión bf16, dos épocas y truncamiento a 2.500 tokens. El repositorio contiene el modelo fusionado (merged), listo para inferencia estándar con transformers o vLLM.

La innovación metodológica del trabajo es la comparación entre dos regímenes de destilación: el modelo Eklav aprende solo de la respuesta final del profesor, mientras que esta variante std-CoT impone la pérdida sobre toda la traza de razonamiento del profesor más el veredicto. El profesor genera razonamientos que el alumno debe reproducir, y en inferencia no se utiliza ningún contexto del profesor. La tarea es de reranking pointwise: el modelo razona dentro de etiquetas think y termina con `true` o `false`, y la puntuación se calcula a partir de los logprobs del token final.

## Capacidades

- Reranking pointwise de pasajes: dado un par consulta-pasaje, emite un juicio de relevancia binario con razonamiento previo.
- Razonamiento explícito en cadena de pensamiento antes del veredicto, activable mediante `enable_thinking=True` en la plantilla de chat.
- Puntuación calibrada por probabilidad: la salida de logprobs permite obtener una probabilidad de relevancia continua, no solo una etiqueta.
- Generación de texto general heredada de Qwen3-4B (el pipeline declarado es text-generation).
- Soporte de plantilla de chat conversacional con roles system y user.
- Capacidad multilingüe: no documentada en la información disponible; hereda lo que ofrezca Qwen3-4B, sin garantía específica para la tarea de reranking.
- No se documenta soporte de tool calling, visión, audio ni modo agente en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial densa o léxica, el modelo reordena los candidatos calculando la probabilidad de `true` para cada par consulta-pasaje; su ventana de trabajo de hasta 20.000 tokens en vLLM permite pasajes largos.
- Búsqueda científica y técnica: los resultados por dominio del paper (Bio 44,9; Earth 41,3; TheoQ 24,6; TheoT 40,4 en nDCG@10×100) indican buen comportamiento en dominios con terminología especializada, útil en buscadores académicos internos.
- Filtrado de contexto para asistentes de documentación: el reranker descarta pasajes irrelevantes antes de inyectarlos en el prompt de un LLM generador, reduciendo coste y alucinaciones por contexto ruidoso.
- Evaluación de calidad de recuperación: al producir una probabilidad continua, sirve para auditar y comparar índices vectoriales o estrategias de chunking en un sistema existente.
- Búsqueda empresarial sobre bases documentales: desplegado con vLLM sobre una GPU única, puede atender consultas internas con latencia aceptable para un modelo de 4B.
- Investigación en destilación de cadenas de pensamiento: como línea base std-CoT pública, permite reproducir y comparar experimentos frente a los modelos Eklav de la misma colección.
- Clasificación binaria de relevancia en moderación de contenidos o deduplicación semántica, reutilizando el formato de veredicto true/false.

## Benchmarks y rendimiento

Resultados publicados en el paper para BRIGHT (nDCG@10 ×100, media de 12 dominios):

| Métrica | Valor |
|---|---|
| BRIGHT media (12 dominios) | 29,3 |
| Modelo emparejado Eklav-Passage-4B | 31,5 |

Desglose por dominio (nDCG@10 ×100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 44,9 | 41,3 | 24,4 | 38,0 | 22,4 | 28,9 | 31,0 | 14,2 | 33,6 | 8,4 | 24,6 | 40,4 | 29,3 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con rerankers externos al paper.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 8 GB solo para pesos, más caché KV; con contexto de 20.000 tokens y pasajes largos, prever 16-24 GB en GPU. En cuantización de 8 bits bajaría a unos 4-5 GB de pesos, y en 4 bits a unos 2,5-3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB u H100 para alto throughput con contexto largo; L40S o RTX 6000 Ada como alternativa; RTX 4090 (24 GB) viable para bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 12-16 GB; no se garantiza en 8 GB sin cuantización agresiva.
- Despliegue: el ejemplo oficial usa vLLM con `max_model_len=20000` y `SamplingParams` con `logprobs=20` para extraer la probabilidad del veredicto. También es compatible con transformers y con text-generation-inference según los tags del repo; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada. Al generar cadenas de razonamiento antes del veredicto, el coste por par consulta-pasaje es mayor que el de un cross-encoder clásico; conviene limitar `max_tokens` y usar decodificación greedy (temperatura 0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BRIGHT (nDCG@10×100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Std-SFT-Passage-4B (este) | 4,02B | no disponible (ejemplo a 20k) | 29,3 | Apache 2.0 | Hugging Face |
| Eklav-Passage-4B | 4,02B | no disponible | 31,5 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | ~8B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | ~8B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |

La comparación relevante es interna a la colección: el modelo Eklav supera a esta variante std-CoT en 2,2 puntos de media en BRIGHT con el mismo tamaño y receta, lo que sugiere que supervisar solo la respuesta es más eficaz que imitar la traza completa en este dominio. No se dispone de comparación con rerankers de terceros (por ejemplo, familias BGE o Cohere Rerank) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual por dominio: en AoPS (8,4) y Leet (14,2) el nDCG@10 es muy bajo, por lo que no es adecuado como reranker principal en dominios de matemáticas competitivas o código sin validación previa.
- Inferior a su modelo emparejado Eklav-Passage-4B en la métrica principal del paper; si el objetivo es solo precisión, conviene evaluar esa variante.
- El razonamiento previo al veredicto incrementa tokens generados y latencia frente a cross-encoders tradicionales; en producción hay que acotar `max_tokens` y vigilar el coste.
- La puntuación depende de la extracción correcta del logprob del token `true` tras la etiqueta de cierre de razonamiento; los stop sequences del ejemplo son frágiles ante variaciones de formato.
- Riesgo de alucinación en el razonamiento: la traza puede contener afirmaciones no verificadas; solo debe usarse el veredicto y su probabilidad, no el texto razonado como explicación fiable.
- Idiomas soportados no documentados: no hay garantía de calidad de reranking fuera del inglés, idioma de los benchmarks BRIGHT.
- Sesgos: no documentados en la información disponible; al derivar de Qwen3-4B, hereda los sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B debe cumplir también su propia licencia; verificar antes de desplegar.
- Modelo con 0 likes y 414 descargas en el momento de la consulta: ecosistema reducido, sin garantía de mantenimiento ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-4B-Reranker-CotGen
- Modelo emparejado Eklav-Passage-4B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B
- Paper EKLAV (arXiv:2607.25182): https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8B std-CoT: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Variante 14B std-CoT: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-14B
- Variante 32B std-CoT: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
- Variante 0.6B std-CoT: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-0.6B
- Reranking de tablas (Std-SFT-Table-8B): https://huggingface.co/AdarshSingh7647/Std-SFT-Table-8B
