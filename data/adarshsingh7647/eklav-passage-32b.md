# AdarshSingh7647/Eklav-Passage-32B

## Resumen

Eklav-Passage-32B es un modelo de reranking de pasajes (pointwise) construido mediante fine-tuning de Qwen3-32B. Lo desarrolla AdarshSingh7647 como parte del trabajo de investigación "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve el problema de ordenar pasajes de un corpus según su relevancia respecto a una consulta, una tarea central en pipelines de recuperación aumentada por generación (RAG).

La innovación del método Eklav consiste en entrenar al modelo con supervisión únicamente sobre la respuesta final, pero utilizando cadenas de razonamiento (CoT) generadas por un profesor (DeepSeek-R1) y aplicando un filtrado del 50% del prefijo de razonamiento. Esto permite que el modelo aprenda a razonar internamente sin que se le supervise explícitamente el proceso de pensamiento, reduciendo el coste de anotación y mejorando la calidad del reranking frente al fine-tuning estándar con CoT.

Este modelo de 32B es el estudiante más grande del paper y sirve como comprobación de escala complementaria. Con 32.762.123.264 parámetros y una ventana de contexto de hasta 20.000 tokens según el ejemplo de uso, está pensado para escenarios de reranking de alta precisión donde el coste computacional es secundario frente a la calidad de la ordenación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-32B) |
| Parámetros totales | 32.762.123.264 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 20.000 tokens en el ejemplo de uso (`max_model_len=20000`) |
| Tipos de cuantización | no disponible (solo se distribuyen pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer decoder-only de 32.000 millones de parámetros, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales. El entrenamiento usa una tasa de aprendizaje de 1e-4 con decaimiento coseno y un 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y un corte de 2.500 tokens. El repositorio contiene el modelo ya fusionado (merged). El profesor utilizado para generar las cadenas de razonamiento es DeepSeek-R1.

La receta Eklav entrena con supervisión solo sobre la respuesta final, pero condicionada a un prefijo de razonamiento del profesor filtrado al 50%. Según el paper, el modelo aprende a producir su propio razonamiento dentro de etiquetas `` y termina emitiendo `true` o `false`; la relevancia se obtiene como la probabilidad del token `true` en la última posición. En inferencia no se utiliza el contexto del profesor, solo el prompt de consulta y pasaje.

## Capacidades

- Reranking pointwise de pasajes: puntúa la relevancia de un pasaje respecto a una consulta mediante la probabilidad del token `true`.
- Razonamiento interno (thinking mode): genera cadenas de pensamiento dentro de `` antes de emitir el veredicto.
- Salida binaria controlada: termina con `true` o `false`, lo que facilita la integración en pipelines de recuperación.
- Soporte de chat template de Qwen3 con `enable_thinking=True`.
- Compatible con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Tool calling / function calling: no documentado para esta variante.
- Capacidades de agente multi-paso: no documentadas; el modelo está especializado en una tarea única de clasificación de relevancia.

## Casos de uso

- Reranking en pipelines RAG: dado un conjunto de pasajes recuperados por un buscador léxico o denso, el modelo puntúa cada par consulta-pasaje y reordena los resultados antes de pasarlos al generador. Su ventana de 20.000 tokens permite incluir pasajes largos sin truncar.
- Búsqueda empresarial sobre documentación interna: se usa como segunda etapa de ranking sobre los candidatos devueltos por un índice BM25 o embeddings, mejorando la precisión en dominios técnicos como StackOverflow o documentación de ingeniería.
- Filtrado de evidencia para sistemas de respuesta: en un sistema de preguntas y respuestas, el modelo descarta pasajes irrelevantes antes de la generación, reduciendo alucinaciones por contexto contaminado.
- Reranking en dominios científicos: los resultados del paper muestran buen rendimiento en biología (50,7 nDCG@10) y ciencias de la tierra (47,4), por lo que es adecuado para motores de búsqueda académica o bases de datos científicas.
- Evaluación de relevancia a gran escala: al ser pointwise, permite puntuar pares de forma independiente y paralelizar en vLLM, lo que facilita el reprocesamiento de corpus completos.
- Construcción de datasets de entrenamiento para recuperadores: las puntuaciones del modelo pueden usarse para etiquetar pares consulta-pasaje y generar datos de entrenamiento para modelos de recuperación más ligeros.

## Benchmarks y rendimiento

Resultados publicados en el paper (BRIGHT, nDCG@10 ×100):

| Métrica | Valor |
|---|---|
| BRIGHT media (12 dominios) | 34,8 |
| Std-SFT-Passage-32B (modelo emparejado) | 31,8 |

Desglose por dominio (nDCG@10 ×100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 50,7 | 47,4 | 33,2 | 46,1 | 26,3 | 35,6 | 36,6 | 27,2 | 34,5 | 8,6 | 28,1 | 43,4 | 34,8 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 65 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090 de 24 GB con tensor parallelism, o 2× A6000 de 48 GB).
- No cabe en una única GPU de consumo (RTX 4090, 3090, 4080) en bf16; requeriría cuantización a 4 bits (no distribuida oficialmente) para intentarlo.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial con `max_model_len=20000`), text-generation-inference (el repo incluye la etiqueta `text-generation-inference`), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BRIGHT media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-Passage-32B | 32,7B | 20.000 | 34,8 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-32B | 32,7B | no disponible | 31,8 | Apache 2.0 | Hugging Face |
| Eklav-Passage-14B | 14B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B | 8B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de propósito general; su uso previsto es el reranking pointwise de pasajes. Fuera de esa tarea su rendimiento no está caracterizado.
- Riesgo de alucinación en el razonamiento interno: aunque la salida final es binaria, las cadenas ` true`, ` false`, etc.); una configuración incorrecta puede degradar las puntuaciones.
- No se distribuyen cuantizaciones GGUF ni versiones ligeras; el despliegue en hardware limitado requiere cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
- Paper: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Modelo emparejado Std-SFT-Passage-32B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
- Colección Eklav-Passage-4B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B
- Colección Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Colección Eklav-Passage-14B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-14B
- Colección Eklav-Passage-0.6B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
