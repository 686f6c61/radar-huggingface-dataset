# AdarshSingh7647/Eklav-Passage-8B-Hint100

## Resumen

Eklav-Passage-8B-Hint100 es un modelo de reranking de pasajes (pointwise reranker) construido a partir de Qwen3-8B mediante un ajuste fino con LoRA y posterior fusión de pesos. Lo desarrolla AdarshSingh7647 como parte de la familia de experimentos Eklav, presentados en el artículo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve el problema de estimar la relevancia entre una consulta y un pasaje de texto, devolviendo una probabilidad de relevancia derivada del logit del token "true" frente a "false" tras una cadena de razonamiento.

Se trata de una variante de ablación dentro de la colección Eklav: frente al modelo principal (que usa un prefijo del 50% de la traza de razonamiento del profesor como pista), esta versión emplea el 100% de la traza filtrada como pista en el lado del prompt durante el entrenamiento. Con 8.190.735.360 parámetros y pesos en safetensors, hereda la arquitectura transformer densa de Qwen3-8B y su licencia Apache 2.0.

Su relevancia es acotada pero clara: sirve como punto de comparación empírica para estudiar cómo afecta la cantidad de contexto de profesor inyectado en el prompt al rendimiento final del reranker, sin que ese contexto se utilice en inferencia. No está pensado como modelo de propósito general ni como generador de texto conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) con ajuste LoRA fusionado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` en vLLM |
| Tipos de cuantización | no disponible (el repo contiene safetensors en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado, sin adaptadores LoRA separados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atención estándar y modo de pensamiento habilitable. Sobre esa base se aplica un ajuste supervisado con LoRA de rango 32 y alpha 64 en todas las capas lineales, learning rate de 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y un límite de 2.500 tokens por muestra. Los pesos resultantes se fusionan en el repositorio publicado.

La particularidad de esta variante es la pista del lado del prompt: durante el entrenamiento se incluye el 100% de la traza de razonamiento filtrada del profesor como contexto, en lugar del 50% del modelo principal o los porcentajes reducidos de las variantes Hint10, Hint25 y Hint75. En inferencia esa pista no se usa, de modo que el modelo debe reproducir el comportamiento aprendido sin el contexto del profesor. La supervisión es de tipo answer-only: se entrena la respuesta final ("true"/"false") más la traza dentro de ``, siguiendo el paradigma Eklav de elicitación de cadenas de razonamiento clave.

## Capacidades

- Reranking pointwise de pasajes: dada una consulta y un pasaje, emite una cadena de razonamiento y termina con "true" o "false"; la puntuación de relevancia se obtiene como probabilidad normalizada del token "true" en el último paso.
- Razonamiento explícito en modo thinking: genera trazas internas dentro de `` antes de la decisión final.
- Puntuación calibrada vía logprobs: el uso de `logprobs=20` en vLLM permite extraer probabilidades de "true" y "false" y combinarlas.
- Generación de texto conversacional: heredada de Qwen3-8B, aunque no es el objetivo del ajuste.
- Soporte multilingüe: no documentado específicamente para esta variante; depende de las capacidades del modelo base.
- Tool calling / function calling: no documentado para esta variante.
- Capacidades de agente multi-paso: no documentadas.
- Visión o audio: no soportados.

## Casos de uso

- Reranking en pipelines de recuperación (RAG): reordenar los top-k pasajes devueltos por un retriever denso o léxico antes de pasarlos al generador, usando la probabilidad de "true" como score de relevancia. Adecuado porque el modelo está entrenado específicamente para esta tarea y produce una señal continua.
- Evaluación de calidad de recuperación en dominios técnicos: el modelo se evalúa sobre BRIGHT, un benchmark de 12 dominios con consultas de razonamiento intensivo, por lo que encaja en tareas de búsqueda donde la coincidencia léxica falla.
- Filtrado de candidatos en motores de búsqueda internos: aplicar el reranker sobre los resultados de un índice para descartar pasajes irrelevantes antes de la presentación al usuario.
- Investigación en destilación de cadenas de razonamiento: usar esta variante como punto de comparación frente a Hint25, Hint50 y Hint75 para estudiar el efecto del tamaño del prefijo de profesor en el rendimiento final.
- Ajuste de umbrales de relevancia: al disponer de probabilidades calibradas, permite fijar umbrales por dominio en lugar de depender de decisiones binarias duras.
- Generación de datos de entrenamiento para retrievers: las puntuaciones del reranker pueden usarse para minar pares consulta-pasaje positivos y negativos con los que entrenar un bi-encoder.

## Benchmarks y rendimiento

Resultados publicados en la model card (BRIGHT, media de nDCG@10 ×100 sobre 12 dominios):

| Modelo | Configuración | BRIGHT avg nDCG@10 ×100 |
|---|---|---|
| Eklav-Passage-8B-Hint100 | Eklav, prefijo 100% | 32,08 |
| Eklav-Passage-8B (principal) | Eklav, prefijo 50% | 34,24 |
| Std-SFT-Passage-8B | std-CoT, Qwen3-8B | 31,51 |

No se han publicado en la información disponible resultados desglosados por dominio ni métricas adicionales (MMLU, HumanEval, GSM8K u otras) para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para pesos, más overhead de KV cache; con `max_model_len=20000` la caché añade varios GB adicionales según el batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegues con contexto largo y batches moderados.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto y batch limitados; en GPUs de 16 GB requeriría cuantización, no documentada oficialmente para esta variante.
- Opciones de despliegue: vLLM es el backend documentado en el ejemplo oficial, con `max_model_len=20000` y `SamplingParams` con `logprobs=20`. También es compatible con TGI según los tags del repo (`text-generation-inference`, `endpoints_compatible`). No se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El coste por consulta es alto porque cada par consulta-pasaje genera hasta 4.096 tokens de razonamiento antes de emitir la decisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BRIGHT avg nDCG@10 ×100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-8B-Hint100 | 8,19 B | no disponible | 32,08 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8,19 B | no disponible | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19 B | no disponible | 31,51 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B-Hint25 | 8,19 B | no disponible | no disponible en esta ficha (recomendado por el autor) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Esta variante rinde por debajo del modelo principal (32,08 frente a 34,24 en BRIGHT), por lo que el autor recomienda Hint25 como configuración preferente; Hint100 es una ablación, no el modelo de referencia.
- El coste computacional es elevado: genera hasta 4.096 tokens de razonamiento por par consulta-pasaje, lo que limita el throughput en producción.
- La puntuación depende de la extracción correcta de logprobs de "true" y "false" en el último paso; los tokens de parada documentados cubren solo algunas variantes de formato, y un fallo de parada puede degradar la calibración.
- No se documentan idiomas soportados ni evaluación fuera de BRIGHT; el comportamiento en dominios no cubiertos por el benchmark es incierto.
- Riesgo de alucinación en la traza de razonamiento: el modelo puede justificar una decisión con argumentos incorrectos, aunque la señal final sea la probabilidad del token de decisión.
- Sesgos: no documentados; al heredar Qwen3-8B puede arrastrar sesgos del corpus de preentrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías ni soporte del autor; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- El contexto máximo real no está especificado en la model card; el valor de 20.000 tokens del ejemplo es una configuración de despliegue, no una especificación oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint100
- Artículo: https://arxiv.org/abs/2607.25182
- Repositorio de código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante recomendada Hint25: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Modelo principal Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Baseline Std-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
