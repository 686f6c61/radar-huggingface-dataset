# AdarshSingh7647/Std-SFT-LenMatched-Passage-8B

## Resumen

Std-SFT-LenMatched-Passage-8B es un modelo de reranking de pasajes (pointwise reranker) construido a partir de Qwen3-8B mediante ajuste fino supervisado (SFT) con LoRA. Lo desarrolla AdarshSingh7647 como parte del trabajo de investigacion EKLAV ("Elicited Key CoT Learning via Answer-Only Supervision", arXiv:2607.25182). Su funcion es determinar si un pasaje es relevante para una consulta dada, emitiendo un razonamiento interno y terminando con un veredicto booleano `true`/`false`, cuya probabilidad en el ultimo token se usa como puntuacion de relevancia.

El modelo es una ablacion del modelo principal Eklav-Passage-8B. Concretamente, se entrena "como std-CoT pero sobre el 50 por ciento del prefijo filtrado y solo el veredicto, con perdida en ambos". La diferencia clave frente al control de colocacion (placement control) y frente a Eklav es que el prefijo es imitado con peso de perdida 1.0. Su relevancia reside en que sirve como punto de comparacion empirico dentro del estudio: obtiene 34.07 en BRIGHT frente a 34.24 de Eklav y 31.51 de std-CoT, lo que permite aislar el efecto de la estrategia de supervision sobre el razonamiento.

Se trata de un modelo denso de 8.190.735.360 parametros (aproximadamente 8.2 mil millones), con pesos en safetensors y licencia Apache 2.0. No es un modelo de proposito general, sino un componente especializado de recuperacion de informacion (IR) que se integra en pipelines de busqueda semantica y reranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (aprox. 8.2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura max_model_len=20000) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16 en el repositorio) |
| Idiomas soportados | no disponible en la informacion proporcionada (hereda el multilingueismo de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales. El entrenamiento usa tasa de aprendizaje 1e-4 con decaimiento coseno y 5 por ciento de warmup, batch efectivo de 128, precision bf16, dos epocas y un corte (cutoff) de 2.500 tokens. El repositorio contiene el modelo ya fusionado (merged), listo para inferencia directa con transformers o vLLM.

La innovacion metodologica del trabajo EKLAV consiste en supervisar solo la respuesta (answer-only supervision) mientras se elicita un razonamiento clave. En esta variante concreta (Std-SFT-LenMatched), el modelo se entrena sobre el 50 por ciento del prefijo filtrado y el veredicto, imitando el prefijo con peso de perdida 1.0, lo que la convierte en la version de longitud emparejada del std-CoT. El objetivo es controlar la longitud del razonamiento para comparar de forma justa contra Eklav. En inferencia no se utiliza el contexto del profesor (teacher).

## Capacidades

- Reranking pointwise de pasajes: emite razonamiento interno (etiquetas think) y un veredicto final `true`/`false`.
- Puntuacion de relevancia calibrada: la probabilidad del token `true` en la ultima posicion sirve como score continuo para ordenar pasajes.
- Razonamiento explicito antes del veredicto, lo que permite inspeccionar la cadena de decision.
- Generacion de texto conversacional (formato chat con plantilla de Qwen3 y modo thinking habilitado).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: modo thinking activado mediante `enable_thinking=True` en la plantilla de chat.

## Casos de uso

- Reranking en pipelines de busqueda semantica: tras una recuperacion inicial (BM25 o embeddings), el modelo reordena los pasajes candidatos puntuando cada par consulta-pasaje con la probabilidad de `true`. Es adecuado porque produce un score continuo y calibrado en lugar de una decision binaria dura.
- Evaluacion de calidad en sistemas RAG: dado que emite razonamiento inspeccionable, permite auditar por que un pasaje se considera relevante, util para depurar recuperadores en produccion.
- Filtrado de contexto para generacion aumentada: descartar pasajes irrelevantes antes de inyectarlos en el prompt de un LLM generador, reduciendo ruido y coste de tokens.
- Busqueda en dominios especializados (BRIGHT): el modelo se evalua en 12 dominios de BRIGHT, por lo que es apropiado para recuperacion en areas tecnicas donde los embeddings genericos fallan.
- Investigacion en supervision de razonamiento: al ser una ablacion controlada, sirve para reproducir y comparar estrategias de entrenamiento (Eklav frente a std-CoT frente a Naive-SFT).
- Construccion de datasets de relevancia: generar etiquetas de relevancia a escala con justificacion textual para entrenar otros rerankers.
- Despliegue como endpoint compatible: al estar marcado como `endpoints_compatible` y `text-generation-inference`, puede servirse con TGI o vLLM y exponerse como API.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a BRIGHT (promedio nDCG@10 x100 sobre 12 dominios):

| Metrica | Valor |
|---|---|
| BRIGHT promedio nDCG@10 x100 (12 dominios) | 34.07 |
| Eklav-Passage-8B (Qwen3-8B, 50 por ciento prefijo) | 34.24 |
| std-CoT (Qwen3-8B) | 31.51 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16.4 GB de pesos, mas overhead de KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: A100 (40/80 GB), H100, L40S para produccion; RTX 4090 (24 GB) suficiente para bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial con `max_model_len=20000`), TGI (tag `text-generation-inference`), transformers. llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT (nDCG@10 x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Std-SFT-LenMatched-Passage-8B | 8.2B | no disponible | 34.07 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8.2B | no disponible | 34.24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8.2B | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| std-CoT (Qwen3-8B) | 8.2B | no disponible | 31.51 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo trabajo, ya que la informacion disponible no incluye otros rerankers externos.

## Limitaciones y advertencias

- Es un modelo de reranking especializado, no un asistente de proposito general; su uso fuera de la tarea de relevancia no esta validado.
- El rendimiento (34.07) es ligeramente inferior al del modelo principal Eklav (34.24), por lo que no es la variante recomendada para produccion.
- Riesgo de alucinacion en el razonamiento interno: la cadena de pensamiento puede contener afirmaciones no verificadas aunque el veredicto final sea correcto.
- La puntuacion depende de la extraccion de logprobs del token `true`; requiere acceso a logprobs en el servidor de inferencia (vLLM con `logprobs=20`).
- Sesgos: no documentados en la informacion proporcionada; hereda los sesgos del corpus de entrenamiento y de Qwen3-8B.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos heredados de Qwen3-8B.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria independiente.
- El ejemplo de uso de la model card aparece truncado en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Std-SFT-LenMatched-Passage-8B
- Paper EKLAV: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo principal Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Std-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Placement-Control-Passage-8B: https://huggingface.co/AdarshSingh7647/Placement-Control-Passage-8B
- Eklav-Passage-8B-Hint25 (recomendado): https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
