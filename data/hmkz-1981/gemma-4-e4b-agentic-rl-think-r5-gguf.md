# hmkz-1981/gemma-4-e4b-agentic-rl-think-r5-GGUF

## Resumen

`gemma-4-e4b-agentic-rl-think-r5-GGUF` es una cuantización en formato GGUF del modelo `hmkz-1981/gemma-4-e4b-agentic-rl-think-r5`, un ajuste fino de Google Gemma 4 E4B orientado a tareas de agente. El autor, hmkz-1981, ha aplicado un post-entrenamiento por refuerzo (GRPO) siguiendo la misma filosofía que NVIDIA Nemotron-3.5-Bolt: recompensas verificables por programa en múltiples tareas, complementadas con destilación de pistas y autodestilación. El resultado es un modelo de 7.463.013.674 parámetros (BF16 en safetensors) que prioriza el cumplimiento de instrucciones jerárquicas, el uso de herramientas y el razonamiento con etiquetas think.

El modelo resuelve un problema concreto en el despliegue de agentes: que el modelo respete las reglas del sistema por encima de instrucciones inyectadas en el turno del usuario o en los resultados de herramientas, que llame a herramientas solo cuando es necesario y que maneje errores o información incompleta. Está pensado para ejecutarse localmente con llama.cpp o LM Studio, con cuantizaciones Q4_K_M, Q5_K_M y Q8_0 calibradas con imatrix, y un proyector multimodal BF16 separado para entradas de imagen y audio.

Es relevante ahora porque demuestra que un modelo pequeño (7.4B) puede mejorar de forma medible en IFEval, IFBench e IHEval frente a su base mediante RL con recompensas verificables, sin perder capacidades matemáticas o de razonamiento general. La licencia Apache 2.0 y la disponibilidad en GGUF lo hacen directamente utilizable en producción local. Los idiomas soportados son japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Google Gemma 4 E4B), ajuste fino con LoRA r=32 y GRPO |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4.94 GiB), Q5_K_M (5.33 GiB), Q8_0 (7.43 GiB); proyector mmproj BF16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 E4B, un transformer de 7.463.013.674 parámetros. El ajuste se realiza con LoRA de rango 32, fusionada tras cada etapa, y con pérdida de tipo DAPO generando 8 respuestas por pregunta. El entrenamiento se estructura en cinco rondas de GRPO intercaladas con SFT por destilación de pistas y autodestilación. Las recompensas son verificables por programa en siete tipos de tareas propias (cumplimiento de instrucciones, jerarquía de instrucciones, uso de herramientas, salida estructurada, respuestas con justificación, multiturno y modo conversacional), y las herramientas se ejecutan realmente durante el entrenamiento.

Las rondas 2 y 3 incorporan filtrado por dificultad; la ronda 4 añade 54 tipos de restricciones no vistas para atacar IFBench; la ronda 5 reintroduce la jerarquía de instrucciones con OpenAI IH-Challenge y datos de NVIDIA. La autodestilación usa como profesor a Nemotron-3.5-Bolt-E4B solo en problemas que el propio modelo no resolvía de forma consistente, filtrando por cumplimiento total de restricciones. Los encoders de imagen y audio se mantienen intactos respecto al modelo base y no se entrenan. El entrenamiento se realiza en modo thinking y solo con datos en japonés e inglés.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante `chat_template_kwargs`.
- Cumplimiento estricto de instrucciones: formato, longitud, uso de palabras y restricciones múltiples.
- Jerarquía de instrucciones: prioriza las reglas del sistema sobre instrucciones del usuario o de resultados de herramientas.
- Uso de herramientas (tool calling) mediante el campo OpenAI-compatible `tools`, con manejo de errores e información incompleta.
- Salida estructurada y respuestas con justificación o fundamento.
- Conversaciones multiturno.
- Modo conversacional para lectura en voz alta: respuestas de dos frases o menos, sin Markdown.
- Entrada multimodal de imagen y audio mediante el proyector `mmproj-BF16.gguf` (encoders sin entrenar).
- Capacidades matemáticas y de razonamiento general heredadas del modelo base.

## Casos de uso

- Agentes locales con llamada a herramientas: el modelo decide cuándo invocar una herramienta y cómo recuperarse de errores, integrándose en llama.cpp con el campo `tools` y `--jinja`.
- Cumplimiento de políticas en asistentes: gracias a la jerarquía de instrucciones, se puede desplegar en entornos donde el usuario o los resultados de herramientas intentan inyectar órdenes, y el modelo mantiene las reglas del sistema.
- Generación de salidas estructuradas: útil para extracción de datos, formularios o pipelines que requieren JSON u otros formatos con restricciones de longitud y campos.
- Asistentes de voz o lectura: el modo conversacional produce respuestas cortas sin Markdown, adecuadas para síntesis de voz.
- Atención al cliente en japonés e inglés: conversaciones multiturno con contexto gestionado por el servidor llama.cpp.
- Evaluación de instrucciones y control de calidad: el modelo puede usarse como generador en pipelines que verifican cumplimiento de restricciones, dado su entrenamiento específico en IFEval e IFBench.
- Prototipado de agentes en hardware de consumo: al caber en GPU consumer con Q4_K_M (4.94 GiB), permite iterar localmente sin infraestructura cloud.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y corresponden al modelo BF16, no a la cuantización GGUF. Todas las mediciones se hicieron con el mismo entorno (EvalScope, código oficial de IHEval, prompt de corrección oficial de MultiChallenge, juez GPT-4o) y con thinking activado.

| Benchmark | Gemma 4 E4B (base) | Este modelo | Nemotron-3.5-Bolt-E4B |
|---|---|---|---|
| IFEval (prompt strict) | 85.6 | 88.9 | 90.9 |
| IFBench (prompt strict) | 35.3 | 43.8 | 60.5 |
| IHEval (conflict) | 74.2 | 81.7 | 84.0 |
| BFCL-v3 (overall) | 64.0 | 64.9 | 65.4 |
| MultiChallenge | 37.1 | 43.3 | no disponible |
| MATH-500 | 90.8 | 91.0 | no disponible |
| GPQA-Diamond | 55.6 | 54.0 | no disponible |
| AIME 2025 | 36.7 | 33.3 | no disponible |

Calidad de cuantización según el autor (comparación con BF16 en textos japoneses e ingleses no usados en entrenamiento):

| Archivo | Mean KLD | Same top p |
|---|---|---|
| Q4_K_M | 0.0371 | 93.7% |
| Q5_K_M | 0.0130 | 96.2% |
| Q8_0 | 0.0021 | 98.3% |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~4.94 GiB, Q5_K_M ~5.33 GiB, Q8_0 ~7.43 GiB, más overhead de contexto KV.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares; Q4_K_M puede ejecutarse en GPUs de 8 GB con contexto moderado.
- GPU de datacenter: A100, H100, L40S y similares para mayor throughput y contextos largos.
- Despliegue: llama.cpp (`llama-server -hf hmkz-1981/gemma-4-e4b-agentic-rl-think-r5-GGUF:Q4_K_M --jinja`), LM Studio. No se indica soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponible.
- Entrada multimodal: requiere cargar además `gemma-4-e4b-agentic-rl-think-r5-mmproj-BF16.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | IFBench | IHEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (GGUF) | 7.463.013.674 | no disponible | 88.9 | 43.8 | 81.7 | Apache 2.0 | Hugging Face, llama.cpp, LM Studio |
| Gemma 4 E4B (base) | 7.463.013.674 | no disponible | 85.6 | 35.3 | 74.2 | Apache 2.0 | Hugging Face |
| Nemotron-3.5-Bolt-E4B | no disponible | no disponible | 90.9 | 60.5 | 84.0 | OpenMDW | Hugging Face |

El modelo mejora a su base en IFEval (+3.3), IFBench (+8.5), IHEval (+7.5) y MultiChallenge (+6.2), pero queda por debajo de Nemotron-3.5-Bolt-E4B en IFBench (-16.7) e IHEval (-2.3). En BFCL-v3 las diferencias son marginales. En razonamiento general (MATH-500, GPQA-Diamond, AIME 2025) el rendimiento es prácticamente idéntico o ligeramente inferior al base.

## Limitaciones y advertencias

- El conocimiento factual y su precisión son prácticamente los mismos que en Gemma 4 E4B; los errores de hechos no se corrigen aumentando el esfuerzo de razonamiento. Para precisión se recomienda combinar con búsqueda o documentación.
- En restricciones finas no vistas (IFBench) queda unos 17 puntos por debajo de Nemotron-3.5-Bolt-E4B.
- Cuando el sistema limita el ámbito de respuesta, el modelo ocasionalmente rechaza preguntas que sí están dentro del ámbito.
- No se ha optimizado para tareas multiturno largas (por ejemplo, τ²-bench).
- Entrenamiento y evaluación solo en japonés e inglés; otros idiomas no están garantizados.
- Los encoders de imagen y audio no se han entrenado: las capacidades multimodales son las del modelo base.
- Los benchmarks publicados corresponden al modelo BF16, no a las cuantizaciones GGUF; la degradación por cuantización se documenta solo como KLD y same top p.
- Riesgo de alucinación inherente a modelos de este tamaño; el modo thinking no garantiza corrección factual.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los datos de entrenamiento citados (ODC-BY, Apache-2.0, OpenMDW) y la licencia del modelo base Gemma 4.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r5-GGUF
- Modelo base BF16: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r5
- Dataset allenai/IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset nvidia/Nemotron-RL-instruction_following: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- Dataset openai/ih-challenge: https://huggingface.co/datasets/openai/ih-challenge
- Modelo profesor NVIDIA Nemotron-3.5-Bolt-E4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio allenai/open-instruct (evaluador IFEvalG): https://github.com/allenai/open-instruct
