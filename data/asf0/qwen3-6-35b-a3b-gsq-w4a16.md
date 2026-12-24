# asf0/Qwen3.6-35B-A3B-GSQ-W4A16

## Resumen
Qwen3.6-35B-A3B es la primera variante open-weight de la serie Qwen3.6, desarrollada por Qwen (equipo de Alibaba) y publicada en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de inferencia muy bajo en relación a su capacidad.

El modelo está orientado al desarrollo de agentes de código, con mejoras destacadas en razonamiento a nivel de repositorio y flujos de trabajo frontend, además de una nueva opción de "thinking preservation" que conserva el contexto de razonamiento entre turnos. Su contexto nativo de 262.144 tokens, extensible hasta 1.010.000, lo posiciona para tareas de agentes con historiales largos y repositorios completos.

Esta ficha corresponde a la cuantización comunitaria `asf0/Qwen3.6-35B-A3B-GSQ-W4A16`, publicada por el usuario asf0 en formato compressed-tensors (W4A16), compatible con Transformers, vLLM, SGLang y KTransformers. Es relevante ahora porque permite ejecutar un modelo MoE de 35B con activación de 3B en hardware más modesto que la versión en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; layout híbrido 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)) |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | W4A16 (compressed-tensors); el modelo base admite cuantizaciones estándar (no detalladas en la información) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); repo de 23,7 GB |

## Arquitectura y entrenamiento
El modelo combina bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention clásica (16 cabezas Q, 2 KV, dimensión 256, RoPE de 64). La dimensión oculta es 2048, con 40 capas y un vocabulario de 248.320 tokens (padded). El componente MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos, técnica que acelera la decodificación especulativa.

El entrenamiento pasa por fases de pre-training y post-training, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card menciona "thinking preservation" como innovación de post-entrenamiento para retener el contexto de razonamiento entre mensajes históricos, algo útil en desarrollo iterativo.

## Capacidades
- Generación de texto y razonamiento en modo thinking (etiquetas think).
- Capacidades multimodales de entrada: pipeline `image-text-to-text` con vision encoder.
- Programación y agentes de código: mejoras específicas en flujos frontend y razonamiento a nivel de repositorio.
- Razonamiento multi-paso y agentes autónomos con contexto largo (hasta 262K tokens nativos).
- Preservación de contexto de razonamiento entre turnos (thinking preservation).
- Compatibilidad con tool calling / function calling (implícita en el perfil de agente de código; no detallada explícitamente en la información).
- Multilingüismo: no disponible (idiomas no listados en la ficha).
- Decodificación especulativa mediante MTP.

## Casos de uso
- Agentes de código en repositorios: con SWE-bench Verified de 73,4 y contexto de 262K tokens, el modelo puede recorrer repositorios completos y resolver issues reales con múltiples archivos implicados.
- Generación y refactorización de frontend: la model card destaca mejoras en flujos frontend, útil para tareas de UI, componentes y migraciones.
- Asistentes de terminal y automatización: Terminal-Bench 2.0 aparece en los benchmarks; encaja en agentes que ejecutan comandos y verifican resultados.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar consultas con capturas de pantalla o documentos escaneados junto a conversaciones multi-turno.
- Análisis de documentos largos: con contexto extensible a ~1M tokens, es adecuado para resumir o consultar manuales, contratos o bases de código extensas.
- Pipelines de CI/CD con revisión automática: el modelo puede integrarse en herramientas de revisión de PR y generación de parches, apoyándose en tool calling y en MTP para reducir latencia.
- Desarrollo iterativo con memoria de razonamiento: la opción de thinking preservation reduce el coste de repetir contexto en sesiones de programación largas.

## Benchmarks y rendimiento
Datos de la model card (comparativa de la serie Qwen3.6-35B-A3B frente a Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de filas de la tabla de benchmarks no estaban completas en la información proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo de la cuantización W4A16 ocupa 23,7 GB, por lo que se necesita aproximadamente 24 GB de VRAM para cargar los pesos en memoria (más overhead de activaciones y KV cache).
- Con contexto largo (262K tokens), el KV cache puede crecer significativamente; conviene presupuestar VRAM adicional o usar atención con ventana/paginada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) al límite para la cuantización W4A16.
- Cabe en consumer GPU de 24 GB (RTX 3090/4090) con la cuantización W4A16; en GPUs de 16 GB no cabe sin cuantizaciones más agresivas no disponibles en esta ficha.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers (según la model card). No se menciona explícitamente soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el MTP puede mejorar la velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | 35B totales / 3B activos | 262K (ext. 1M) | 73,4 | Apache 2.0 | HF (open weights) |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | 70,0 | no disponible | HF |
| Qwen3.5-27B | 27B | no disponible | 75,0 | no disponible | HF |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | HF |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | 17,4 | no disponible | HF |

Qwen3.6-35B-A3B supera a su predecesor Qwen3.5-35BA3B en todos los benchmarks de código mostrados y se sitúa cerca de Qwen3.5-27B, un modelo denso con más parámetros activos por token.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de código sin verificación.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe más allá de los benchmarks SWE-bench Multilingual.
- La cuantización W4A16 puede introducir degradación de calidad frente al modelo en bf16; no se han publicado evaluaciones específicas de esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE enlazado en el repo de Qwen.
- El contexto extensible a 1.010.000 tokens no está verificado en esta cuantización; el rendimiento con contextos muy largos puede degradarse.
- Repositorio comunitario con 0 descargas y 0 likes: sin validación de la comunidad; se recomienda verificar la integridad de los pesos antes de usar en producción.
- La model card menciona etiquetas think para el modo de razonamiento; algunos frameworks pueden requerir configuración específica para gestionarlas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/asf0/Qwen3.6-35B-A3B-GSQ-W4A16
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog oficial: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
