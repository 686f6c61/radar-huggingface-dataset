# AdarshSingh7647/Eklav-0.6B-Reranker-CotGen

## Resumen

Eklav-0.6B-Reranker-CotGen, publicado en el repositorio como Std-SFT-Passage-0.6B, es un reranker de pasajes pointwise construido mediante ajuste fino supervisado sobre Qwen3-0.6B. Lo desarrolla AdarshSingh7647 en el marco del trabajo EKLAV ("Elicited Key CoT Learning via Answer-Only Supervision", arXiv:2607.25182), y funciona como la línea base de destilación de cadena de pensamiento completa (std-CoT) frente a la variante Eklav-Passage-0.6B del mismo tamaño.

El modelo resuelve una tarea concreta de recuperación de información: dado un par consulta-pasaje, emite un razonamiento interno delimitado por etiquetas think y termina con el token `true` o `false`. La puntuación de relevancia se obtiene como la probabilidad normalizada del token `true` en esa posición final, lo que permite integrarlo en pipelines de reordenación de candidatos recuperados por un buscador de primera fase.

Su relevancia práctica es doble: por un lado, con 596 millones de parámetros es un modelo muy ligero que cabe en GPU de consumo y permite reordenar cientos de pasajes con coste bajo; por otro, forma parte de una familia de modelos de 0.6B a 32B con recetas de entrenamiento idénticas (LoRA rank 32, alpha 64, learning rate 1e-4, batch efectivo 128, bf16, dos épocas, corte de 2.500 tokens), lo que facilita experimentos controlados sobre el efecto del razonamiento destilado en reranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado para reranking pointwise |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo usa vLLM en precisión nativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB, modelo fusionado tras LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parámetros, y se ajusta mediante LoRA con rango 32 y alpha 64 aplicado a todas las capas lineales, learning rate 1e-4 con scheduler coseno y 5% de warmup, batch efectivo de 128, precisión bf16, dos épocas y truncado de secuencias a 2.500 tokens. El repositorio contiene el modelo fusionado (adaptadores LoRA ya integrados en los pesos base), no un adapter separado.

La receta de entrenamiento es la de destilación std-CoT: se entrena al estudiante con la traza de razonamiento completa generada por un profesor, de modo que el modelo aprende a producir un razonamiento antes de la decisión binaria de relevancia. La innovación del trabajo EKLAV consiste en comparar esta supervisión de traza completa con una supervisión únicamente sobre la respuesta (answer-only), que elicita una cadena de pensamiento más compacta y, según el planteamiento del paper, más eficaz. En inferencia no se utiliza el contexto del profesor: el modelo razona por sí mismo y la relevancia se extrae del logprob de `true` frente a `false` en el último token. La model card indica que el paper no reporta resultado en BRIGHT para este tamaño.

## Capacidades

- Reranking pointwise de pasajes: emite una decisión binaria de relevancia con razonamiento previo.
- Puntuación calibrada: la probabilidad de `true` normalizada frente a `false` sirve como score continuo para ordenar candidatos.
- Razonamiento en modo thinking: genera la traza dentro de etiquetas think antes de la respuesta final.
- Generación de texto conversacional: hereda la interfaz de chat de Qwen3 con `apply_chat_template` y `enable_thinking=True`.
- Integración con vLLM mediante `SamplingParams` con `logprobs=20`, temperatura 0 y paradas sobre las variantes de cierre de la traza.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible; el modelo es exclusivamente de texto.

## Casos de uso

- Reordenación de resultados en buscadores corporativos: tras una recuperación léxica o densa de primer nivel, el modelo puntúa cada par consulta-pasaje y reordena el top-k; su tamaño de 0.6B permite procesar cientos de candidatos por consulta con latencia contenida en una sola GPU.
- Filtrado de contexto para RAG: dado un conjunto de fragmentos recuperados, se descartan los que el modelo puntúa por debajo de un umbral antes de inyectarlos en el prompt de un LLM generador, reduciendo tokens de contexto y alucinaciones por material irrelevante.
- Evaluación de calidad de datasets de recuperación: el score continuo permite auditar pares consulta-documento anotados y detectar etiquetas ruidosas en conjuntos de entrenamiento.
- Búsqueda en documentación técnica y bases de conocimiento internas: el modo thinking explícito deja una traza auditable de por qué un pasaje se considera relevante, útil en entornos donde se exige explicabilidad de las decisiones de recuperación.
- Deduplicación semántica y agrupación de pasajes: reutilizando el score de relevancia frente a una consulta de referencia, se pueden agrupar fragmentos redundantes antes de la indexación.
- Investigación sobre razonamiento destilado: al compartir receta exacta con las variantes de 4B, 8B, 9B, 14B y 32B de la misma colección, sirve como punto de control de escalado para estudiar cómo varía la ganancia del CoT destilado con el tamaño del modelo.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo, permite reordenación local en estaciones de trabajo o en nodos edge sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el paper no reporta resultado en BRIGHT para el tamaño de 0.6B, y no se incluyen cifras de MMLU, HumanEval, GSM8K ni métricas de recuperación para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1,2 GB de pesos más caché KV; con `max_model_len=20000` y concurrencia moderada, el consumo realista se sitúa en el rango de 4 a 8 GB según lote y longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB para uso individual (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); para servicio con concurrencia, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, con holgura en modelos de 8 GB o más; en 6 GB requiere reducir la longitud máxima de contexto o cuantizar.
- Opciones de despliegue: vLLM es la vía documentada en la model card (con `logprobs` habilitado para extraer la probabilidad de `true`); al ser un modelo transformers estándar en safetensors, también es compatible con TGI y con llama.cpp/Ollama previa conversión a GGUF, aunque esa conversión no está publicada en el repositorio.
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia cualitativa, el modo thinking con `max_tokens=4096` implica generar una traza completa por par consulta-pasaje, lo que multiplica el coste frente a un clasificador cross-encoder clásico; conviene limitar la longitud de la traza o aplicar el modelo solo al top-k tras un primer filtrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eklav-0.6B-Reranker-CotGen (este) | 596 M | no disponible (ejemplo con 20.000) | Reranker pointwise con std-CoT destilado | Apache 2.0 | Hugging Face, safetensors |
| Eklav-Passage-0.6B | 596 M | no disponible | Reranker pointwise con supervisión answer-only (EKLAV) | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-4B | no disponible | no disponible | Misma receta std-CoT sobre Qwen3-4B | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | no disponible | no disponible | Misma receta std-CoT sobre Qwen3-8B | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con Eklav-Passage-0.6B, que emplea el mismo modelo base y la misma infraestructura de entrenamiento pero con la estrategia de supervisión propuesta en el paper. No se dispone de cifras de rendimiento para ninguno de los dos en la información proporcionada, por lo que la elección entre ambos debe basarse en los resultados del paper original.

## Limitaciones y advertencias

- Es la línea base del estudio: la model card la presenta como referencia frente a la variante Eklav, y el paper no reporta resultados en BRIGHT para este tamaño, lo que sugiere un rendimiento limitado en tareas de recuperación complejas.
- Riesgo de alucinación en la traza de razonamiento: el modelo puede justificar una decisión de relevancia con argumentos plausibles pero incorrectos; la señal fiable es el logprob final, no el texto intermedio.
- Coste de inferencia elevado para su tamaño: generar hasta 4.096 tokens de razonamiento por par consulta-pasaje lo hace varias veces más caro que un cross-encoder convencional de parámetros similares.
- Idiomas soportados no documentados: no hay información sobre el rendimiento fuera del inglés, y el ajuste fino sobre datos de recuperación puede haber estrechado aún más la cobertura lingüística.
- Longitud de contexto no especificada en la model card: el truncado de entrenamiento a 2.500 tokens limita la evidencia sobre el comportamiento con pasajes largos, aunque el ejemplo de despliegue use 20.000.
- Formato de salida rígido: depende de que el tokenizer y la plantilla de chat produzcan exactamente las cadenas de parada esperadas; cambios en la plantilla o en la versión de vLLM pueden romper la extracción del score.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no se ofrece ninguna garantía del autor sobre idoneidad para producción.
- Procedencia y mantenimiento: el repositorio tiene 0 likes y 429 descargas, con autor individual; conviene verificar el estado del paper y del repositorio de código antes de adoptarlo en un sistema crítico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/Eklav-0.6B-Reranker-CotGen
- Variante EKLAV del mismo tamaño: https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelos relacionados de la colección: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-4B, https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B, https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-14B, https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
