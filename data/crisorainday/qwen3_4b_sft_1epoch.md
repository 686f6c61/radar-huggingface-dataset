# CrisOrainday/qwen3_4b_sft_1epoch

## Resumen

CrisOrainday/qwen3_4b_sft_1epoch es un ajuste fino supervisado (SFT) de una sola época sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por el usuario CrisOrainday y publicado en Hugging Face bajo licencia Apache 2.0. El modelo hereda la arquitectura transformer causal de Qwen3, con 4.022 millones de parámetros totales (3.600 millones sin contar los embeddings) y una ventana de contexto nativa de 262.144 tokens. El repositorio ocupa 8,1 GB en formato safetensors y está pensado para generación de texto conversacional mediante la librería transformers.

La relevancia de esta ficha radica en que se trata de un derivado de Qwen3-4B-Instruct-2507, la variante de julio de 2025 del modelo no-thinking de Qwen, que introdujo mejoras sustanciales en instrucciones, razonamiento lógico, matemáticas, ciencia, código y uso de herramientas respecto a la versión original de Qwen3-4B. Al ser un SFT de una sola época, el modelo conserva las capacidades del original pero puede haber sufrido deriva en tareas específicas según el dataset de ajuste, que no está documentado en la información disponible.

El modelo no incluye modo thinking: no genera bloques de etiquetas think en su salida, según indica la model card del modelo base. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en un candidato interesante para despliegues en producción con requisitos de contexto largo y presupuesto de hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA, 36 capas |
| Parametros totales | 4.022.468.096 (4,0B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el modelo base admite GGUF, AWQ, GPTQ y otras vias de cuantizacion a traves de herramientas como llama.cpp, vLLM y SGLang) |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card del base menciona mejoras en cobertura multilingue de cola larga, sin listar idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 36 capas con atención por grupos (GQA), con 32 cabezas de consulta y 8 cabezas de clave-valor. Los parámetros sin embeddings ascienden a 3,6B, lo que sitúa el grueso del cómputo en las capas de atención y feed-forward. La ventana de contexto nativa es de 262.144 tokens, lo que permite procesar documentos extensos o conversaciones multi-turno muy largas sin truncamiento.

El entrenamiento de este repositorio concreto consiste en un ajuste fino supervisado (SFT) de una sola época sobre Qwen3-4B-Instruct-2507. No se dispone de información sobre el dataset de SFT, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO adicionales. El modelo base Qwen3-4B-Instruct-2507 sí pasó por pretraining y post-training según la model card, e incorpora mejoras en instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, así como una alineación mejorada con preferencias del usuario en tareas subjetivas y abiertas. No se documentan innovaciones técnicas adicionales específicas de este SFT.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento lógico y matemático, con mejoras notables en pruebas como AIME25 y HMMT25 según los datos del modelo base.
- Generación de código y soporte de tareas de programación en varios lenguajes, con resultados destacados en LiveCodeBench v6 y MultiPL-E.
- Uso de herramientas y function calling, con soporte para agentes multi-paso a través de Qwen-Agent y el formato MCP.
- Capacidades multilingües mejoradas en cobertura de conocimiento de cola larga, aunque sin listado explícito de idiomas.
- Comprensión de contexto largo (256K) para documentos extensos y conversaciones prolongadas.
- Modo no-thinking exclusivamente: no genera bloques de etiquetas think en la salida.
- Alineación con preferencias del usuario en tareas subjetivas y de escritura creativa.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el hilo de la conversación y recuperando información de interacciones previas sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar cambios en repositorios, con resultados sólidos en LiveCodeBench v6 y MultiPL-E.
- Análisis de documentos extensos: con 256K de contexto, puede resumir contratos, informes técnicos o expedientes completos en una sola pasada, sin necesidad de chunking ni recuperación externa.
- Asistentes agenticos: mediante Qwen-Agent y el formato MCP, el modelo puede orquestar llamadas a herramientas externas, APIs y bases de datos para tareas de automatización multi-paso.
- Razonamiento matemático y científico: adecuado para tutoría, resolución de problemas de nivel competitivo y generación de explicaciones paso a paso, con mejoras notables en AIME25, HMMT25 y GPQA respecto a la versión anterior.
- Escritura creativa y generación de contenido: con puntuaciones altas en Creative Writing v3 y WritingBench, puede emplearse para redacción de artículos, guiones y material de marketing con alineación mejorada a preferencias del usuario.
- Despliegue en hardware de consumo: al ser un modelo de 4B, puede ejecutarse en GPUs consumer con cuantización adecuada, lo que facilita prototipado local y aplicaciones de borde.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base Qwen3-4B-Instruct-2507 según la model card. No se han publicado resultados de benchmarks específicos para el SFT CrisOrainday/qwen3_4b_sft_1epoch en la información disponible.

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 262.144 tokens la caché KV puede consumir decenas de GB adicionales.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB para pesos, viable en GPUs consumer de gama media.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para contexto completo sin cuantizar; RTX 4090 (24 GB) para FP16 con contexto reducido o cuantización; RTX 3090, 4080 y 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090, 3090, 4080 y similares con cuantización; en FP16 completo requiere al menos 16 GB y contexto reducido.
- Opciones de despliegue: vLLM >= 0.8.5, SGLang >= 0.4.6.post1, llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers, TGI y transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada. La model card recomienda reducir la longitud de contexto a 32.768 tokens en caso de problemas de memoria (OOM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CrisOrainday/qwen3_4b_sft_1epoch | 4,0B | 262.144 | Apache 2.0 | SFT de una época sobre Qwen3-4B-Instruct-2507; sin benchmarks propios publicados |
| Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | Apache 2.0 | Modelo base; benchmarks completos disponibles; modo no-thinking |
| Qwen3-30B-A3B Non-Thinking | 30B totales (3B activos, MoE) | 262.144 | Apache 2.0 | Mayor capacidad pero requiere más VRAM; mejor en MMLU-Pro y MultiIF, peor en AIME25 y GPQA |
| GPT-4.1-nano | No disponible | No disponible | Propietaria | Modelo cerrado de referencia; superado por Qwen3-4B-Instruct-2507 en la mayoría de benchmarks de la tabla |

## Limitaciones y advertencias

- El dataset de SFT, el número de tokens y la composición de los datos no están documentados, por lo que se desconoce el alcance real de la especialización y el posible olvido catastrófico respecto al modelo base.
- No se han publicado benchmarks específicos de este SFT, solo los del modelo base; el rendimiento real puede diferir.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- El modelo no dispone de modo thinking, lo que limita el razonamiento explícito paso a paso en comparación con las variantes thinking de Qwen3.
- La cobertura de idiomas no está listada; aunque el modelo base mejora el multilingüismo, no se garantiza un rendimiento uniforme en todos los idiomas.
- La ventana de 262.144 tokens requiere una gestión cuidadosa de la memoria; en producción con GPUs consumer puede ser necesario reducir el contexto a 32.768 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor del SFT no ofrece garantías sobre el comportamiento del modelo ajustado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrisOrainday/qwen3_4b_sft_1epoch
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio Qwen-Agent: https://github.com/QwenLM/Qwen-Agent
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
