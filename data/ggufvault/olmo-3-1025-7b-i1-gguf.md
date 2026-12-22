# ggufvault/Olmo-3-1025-7B-i1-GGUF

## Resumen

Olmo-3-1025-7B-i1-GGUF es la versión cuantizada en formato GGUF del modelo base allenai/Olmo-3-1025-7B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 7.298.011.136 parámetros (7,30B) orientado a generación de texto en inglés, con una ventana de contexto máxima de 65.536 tokens y licencia Apache 2.0. La cuantización emplea el método i1-GGUF con calibración iMatrix y perfiles no lineales IQ4_NL e IQ4_XS, protegiendo las capas de salida y embeddings en Q8_0.

El modelo está pensado para despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite ejecutar un modelo de 7B en hardware de consumo con un tamaño de repositorio de 9,4 GB. Su relevancia radica en que ofrece una alternativa abierta y permisiva (Apache 2.0) a modelos propietarios de tamaño similar, con contexto largo (64K) y cuantizaciones optimizadas para reducir el impacto de la compresión en tareas de razonamiento, código y matemáticas.

La ficha describe tanto el modelo base como la cuantización publicada, indicando explícitamente qué datos provienen de la model card del cuantizador y cuáles no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal, según la model card) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con calibración iMatrix); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI); el modelo base se distribuye en safetensors vía transformers |

## Arquitectura y entrenamiento

La arquitectura es Olmo3ForCausalLM, un transformer causal de 7,30B parámetros con ventana de contexto de 65.536 tokens. No se dispone de información detallada en la documentación proporcionada sobre el número exacto de capas, dimensiones de atención, tipo de atención (completa o lineal) ni si se emplearon técnicas de decodificación especulativa.

El modelo base allenai/Olmo-3-1025-7B fue entrenado sobre el dataset allenai/dolma3_mix-6T-1025, según los metadatos del repositorio. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del corpus ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La cuantización i1-GGUF fue calibrada con el corpus bartowski_v6 (mezcla híbrida de chat, tool calling, código y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con protección de tensores de salida y embeddings en Q8_0.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 65.536 tokens.
- Razonamiento matemático y resolución de problemas (evaluado en Olmo 3-Eval Math, GSM8K y Deepmind Math en la model card del modelo base).
- Generación de código y tareas de programación (BigCodeBench, HumanEval, MBPP, MultiPL HumanEval, DeepSeek LeetCode).
- Conocimiento STEM, humanidades y ciencias sociales (MMLU STEM, MMLU Humanities, MMLU Social Sci., MedMCQA, MedQA, SciQ).
- Comprensión lectora y question answering (SQuAD, DROP, NaturalQs, CoQA, Jeopardy).
- Razonamiento de sentido común (HellaSwag, Winogrande, PIQA, SocialIQA, CSQA).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente como inglés.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card, aunque el corpus de calibración incluye datos de tool calling.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar funciones en Python y otros lenguajes, integrándose en editores mediante llama.cpp u Ollama con cuantización IQ4_XS para equipos con 8-16 GB de VRAM. Su contexto de 64K permite incluir varios archivos en el prompt.
- Análisis de documentos largos: con 65.536 tokens de contexto, puede resumir, extraer información y responder preguntas sobre contratos, informes técnicos o artículos científicos en una sola pasada, sin necesidad de trocear el contenido.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto extenso, manteniendo el hilo de la conversación durante decenas de miles de tokens, adecuado para soporte técnico con historiales largos.
- Generación de documentación técnica: a partir de código fuente o especificaciones, el modelo puede redactar documentación, comentarios y guías de uso en inglés, aprovechando su rendimiento en tareas de código.
- Razonamiento matemático asistido: útil para resolver problemas de matemáticas de nivel escolar y universitario (evaluado en GSM8K y Deepmind Math), con aplicación en herramientas educativas o de análisis financiero básico.
- Prototipado de pipelines de IA en local: al ser Apache 2.0 y ejecutable con llama.cpp/Ollama, permite construir prototipos sin coste de API y sin restricciones comerciales, ideal para pruebas de concepto en entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: investigadores pueden comparar IQ4_NL frente a IQ4_XS y frente a K-quants estándar para medir la degradación en tareas de código y matemáticas antes de elegir una cuantización para producción.

## Benchmarks y rendimiento

La model card del cuantizador incluye la tabla de benchmarks del modelo base allenai/Olmo-3-1025-7B (cifras previas a la cuantización). No se han publicado resultados de benchmarks específicos de la versión cuantizada IQ4_NL/IQ4_XS en la información disponible.

| Modelo | Olmo 3-Eval Math | BigCodeBench | HumanEval | MBPP | MMLU STEM | MMLU Humanities | MMLU Social Sci. | HellaSwag | Winogrande | MMLU Pro MC |
|---|---|---|---|---|---|---|---|---|---|---|
| Marin-8B | 39,6 | 21,5 | 31,6 | 36,5 | 58,1 | 71,4 | 77,4 | 84,0 | 88,6 | 38,8 |
| Apertus-8B | 29,2 | 20,9 | 21,6 | 33,5 | 52,4 | 67,8 | 74,7 | 81,0 | 85,8 | 33,9 |
| OLMo 2-7B | 41,7 | 8,8 | 16,3 | 21,2 | 53,2 | 67,9 | 73,1 | 82,2 | 87,4 | 33,1 |
| Qwen3-8B | 67,2 | 42,5 | 71,7 | 66,2 | 76,7 | 78,6 | 84,8 | 80,5 | 86,4 | 50,3 |
| Nemotron MiniD 8B | 49,8 | 43,2 | 71,7 | 62,3 | 71,1 | 78,0 | 82,2 | 80,2 | 86,2 | 50,2 |
| Gemma-2-9B | 48,8 | 30,9 | 40,0 | 49,1 | 62,8 | 74,5 | 82,9 | 81,8 | 88,8 | 44,7 |
| Qwen-2.5-7B | 60,7 | 39,7 | 66,1 | 55,4 | 67,6 | 76,2 | 83,0 | 81,0 | 86,0 | 48,1 |
| Llama-3.1-8B | 36,9 | 30,7 | 40,4 | 12,1 | 55,7 | 70,1 | 75,5 | 84,0 | 88,6 | 33,9 |

Nota: la tabla original incluye muchas más columnas (DeepSeek LeetCode, DS 1000, MultiPL, ARC MC, MedMCQA, MedQA, SciQ, CSQA, PIQA, SocialIQA, CoQA, DROP, Jeopardy, NaturalQs, SQuAD, Lambada, Basic Skills, BBH, Deepmind Math, LBPP). Los valores de Olmo-3-1025-7B no aparecen completos en la información proporcionada; las filas mostradas corresponden a modelos comparables de la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-5 GB con cuantización IQ4_XS/IQ4_NL para los pesos, más overhead de contexto KV cache; con contexto de 64K completo la VRAM puede superar los 8-10 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para contexto largo y mayor throughput; RTX 3080/4070 (10-12 GB) para contexto moderado; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando cuantizaciones IQ4; en 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (HumanEval / MMLU STEM) |
|---|---|---|---|---|---|
| Olmo-3-1025-7B (cuantizado i1-GGUF) | 7,30B | 65.536 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | No disponible para la versión cuantizada; base en tabla anterior |
| Qwen3-8B | ~8B | no disponible | no disponible | safetensors/GGUF | 71,7 / 76,7 |
| Llama-3.1-8B | ~8B | 128K (según modelo base) | Llama 3.1 Community | safetensors/GGUF | 40,4 / 55,7 |
| Gemma-2-9B | ~9B | 8K | Gemma Terms | safetensors/GGUF | 40,0 / 62,8 |

La comparativa se limita a los datos de la tabla de benchmarks proporcionada; no se dispone de información sobre contexto ni licencia de todos los modelos alternativos en la documentación disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede heredar sesgos de su corpus.
- Riesgo de alucinación: no cuantificado en la documentación; aplicable el riesgo habitual de modelos de 7B en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés; no se garantiza rendimiento en castellano u otros idiomas. La ventana de 65.536 tokens puede degradar la calidad en posiciones intermedias (efecto "lost in the middle"), aunque no se documenta explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: la cuantización IQ4 introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones de la degradación en tareas específicas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación. La fecha de creación (2026-12-22) y el tamaño del repo (9,4 GB) deben verificarse antes de su uso en producción.
- La model card del cuantizador no detalla el proceso de calibración completo ni los parámetros exactos de iMatrix, lo que dificulta reproducir la cuantización.

## Enlaces

- Repositorio Hugging Face (cuantización): https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento: allenai/dolma3_mix-6T-1025 (referenciado en metadatos; no se proporciona URL directa en la información disponible)
