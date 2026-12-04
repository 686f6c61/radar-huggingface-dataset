# AdarshSingh7647/Remain-W03-Passage-8B

## Resumen

Remain-W03-Passage-8B es un modelo de reranking de pasajes (pointwise reranker) construido mediante fine-tuning supervisado sobre Qwen3-8B. Lo desarrolla AdarshSingh7647 en el contexto del trabajo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182), cuyo código y resultados se publican en el repositorio Eklavya. El modelo evalúa si un pasaje es relevante para una consulta y emite una decisión binaria `true`/`false` tras un razonamiento interno, cuya probabilidad en el token final se usa como puntuación de relevancia.

Se trata de una ablación concreta dentro de una familia amplia de modelos de reranking: mantiene el 50% del prefijo de la traza del profesor Eklav en el prompt y añade la mitad restante de la traza a la respuesta, aplicando un peso de pérdida de 0,3 sobre esa segunda mitad. La variante W1 (peso 1,0) y esta W03 (peso 0,3) permiten estudiar cuánto influye la supervisión de la parte final de la cadena de razonamiento en el rendimiento de reranking.

Arquitectura transformer densa de 8.190.735.360 parámetros (heredada de Qwen3-8B), pesos en safetensors, licencia Apache 2.0 y pipeline de text-generation. El modelo está pensado para integrarse en pipelines de recuperación de dos etapas (retrieval + reranking) sobre dominios diversos, evaluado en el benchmark BRIGHT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` |
| Tipos de cuantizacion | no disponible (repo con safetensors en bf16); cuantizaciones GGUF/AWQ no publicadas por el autor |
| Idiomas soportados | no disponible (hereda el perfil multilingue de Qwen3-8B, no declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atención completa y modo de pensamiento (thinking mode), y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, tasa de aprendizaje 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y truncado a 2.500 tokens. El repositorio contiene el modelo fusionado (merged), no los adaptadores LoRA. La receta es idéntica para todos los modelos de pasajes de la colección; W03 se diferencia de W1 únicamente en el peso de pérdida aplicado a la segunda mitad de la traza.

La innovación metodológica proviene del esquema Eklav: durante el entrenamiento se introduce el 50% del prefijo de la cadena de razonamiento del profesor en el prompt y se supervisa la mitad restante en la respuesta, con un peso de 0,3 en esta variante. En inferencia no se utiliza el contexto del profesor: el modelo genera su propio razonamiento entre etiquetas think y termina con `true` o `false`. La puntuación de relevancia se obtiene de la probabilidad del token `true` en la última posición, lo que convierte al modelo en un reranker pointwise puntuable.

## Capacidades

- Reranking de pasajes pointwise: decide si un pasaje es relevante para una consulta y devuelve una probabilidad calibrada a partir del logprob del token `true`.
- Razonamiento explícito antes de decidir: genera la traza entre etiquetas think y cierra con la etiqueta booleana.
- Puntuación continua: al exponer logprobs de los tokens `true` y `false`, permite ordenar pasajes por probabilidad en lugar de solo clasificarlos.
- Integración con vLLM y text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Compatibilidad con el chat template de Qwen3 con `enable_thinking=True`.
- Capacidades generales heredadas de Qwen3-8B (generación de texto, instrucciones, multilingüismo), aunque el ajuste está orientado específicamente a la tarea de reranking.
- Soporte de tool calling y agentes: no documentado en la model card para esta variante.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un retriever denso o BM25, el modelo reordena los candidatos calculando la probabilidad de `true` para cada par consulta-pasaje; su ventana de hasta 20.000 tokens permite incluir pasajes largos sin truncar.
- Búsqueda en dominios técnicos y científicos: el benchmark BRIGHT cubre 12 dominios, por lo que el modelo está ajustado para consultas especializadas donde los retrievers genéricos fallan.
- Filtrado de contexto antes de la generación: descartar pasajes irrelevantes reduce el ruido y el coste de tokens en el LLM generador posterior.
- Evaluación de calidad de recuperación: usar las puntuaciones continuas para analizar y depurar la etapa de retrieval en sistemas existentes.
- Búsqueda empresarial interna: reranking de documentos, tickets o base de conocimiento con contexto largo gracias al límite de 20.000 tokens configurado en el ejemplo de vLLM.
- Investigación en destilación de cadenas de razonamiento: la variante W03 sirve como punto de comparación frente a W1, std-CoT y Naive-SFT para estudiar el efecto del peso de supervisión en la segunda mitad de la traza.
- Moderación o verificación de relevancia: clasificación binaria con razonamiento auditable, útil cuando se requiere justificar la decisión.

## Benchmarks y rendimiento

Datos publicados en la model card (paper, tabla de resultados):

| Metrica | Valor |
|---|---|
| BRIGHT media nDCG@10 x100 (12 dominios) | 24,03 |
| Eklav principal (Qwen3-8B, prefijo 50%) | 34,24 |
| std-CoT (Qwen3-8B) | 31,51 |

El modelo W03 obtiene 24,03 frente a 34,24 del Eklav principal y 31,51 de std-CoT, lo que indica que reducir el peso de pérdida de la segunda mitad de la traza a 0,3 degrada notablemente el rendimiento en BRIGHT respecto a las variantes de referencia. No se han publicado en la informacion disponible resultados desglosados por dominio ni comparaciones adicionales para esta variante concreta.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB de pesos, más overhead de KV cache; se recomienda al menos 24 GB para inferencia cómoda con contexto largo.
- En cuantización de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantización.
- Despliegue: vLLM (ejemplo oficial de la model card), text-generation-inference (tag presente), transformers; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles. El ejemplo oficial usa `temperature=0`, `max_tokens=4096` y `logprobs=20`, lo que implica generación de trazas de razonamiento y coste de decodificación mayor que un clasificador directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT nDCG@10 x100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Remain-W03-Passage-8B | 8,19B | no disponible (ejemplo: 20k) | 24,03 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B (principal) | 8,19B | no disponible | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19B | no disponible | 31,51 | Apache 2.0 | Hugging Face |
| Remain-W1-Passage-8B | 8,19B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

Dentro de la misma colección existen variantes de 0,6B, 4B, 9B (GLM-Z1-9B), 14B y 32B, así como modelos de reranking de tablas (Eklav-Table-8B, Std-SFT-Table-8B, Naive-SFT-Table-8B) y variantes con profesores alternativos (DeepSeek-R1, gpt-oss-120b).

## Limitaciones y advertencias

- Rendimiento inferior a las variantes de referencia: 24,03 frente a 34,24 (Eklav principal) y 31,51 (std-CoT); no es la variante recomendada para producción, sino una ablación experimental.
- El autor recomienda explícitamente Eklav-Passage-8B-Hint25 (prefijo del 25%) como variante de uso general.
- Riesgo de alucinación en la traza de razonamiento: el modelo puede generar justificaciones plausibles pero incorrectas antes de emitir `true`/`false`.
- Sesgos heredados de Qwen3-8B y de los datos de entrenamiento del profesor, no documentados en la model card.
- Idiomas soportados no declarados; el ajuste se realizó sobre datos de BRIGHT, predominantemente en inglés.
- El prompt de sistema y la instrucción de tarea deben respetarse tal cual para obtener puntuaciones comparables; desviarse puede alterar la calibración del logprob.
- Requiere acceso a logprobs del token final; algunos backends de inferencia no exponen esta funcionalidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de los datos de destilación del profesor.
- Contexto máximo no declarado formalmente; el ejemplo configura 20.000 tokens, por lo que valores superiores no están garantizados.
- Sin descargas ni likes en el momento de la consulta: ecosistema y validación externa inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/AdarshSingh7647/Remain-W03-Passage-8B
- Paper: https://arxiv.org/abs/2607.25182
- Repositorio de código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Eklav principal 8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Std-SFT 8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Variante W1: https://huggingface.co/AdarshSingh7647/Remain-W1-Passage-8B
- Variante recomendada Hint25: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
