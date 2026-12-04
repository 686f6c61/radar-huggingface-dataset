# Mutoday/Qwen3.6-35B-A3B-FP8

## Resumen

Qwen3.6-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo Qwen3.6-35B-A3B, desarrollado por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal con codificador de visión, de arquitectura Mixture of Experts (MoE), con 35.000 millones de parámetros totales de los que solo se activan unos 3.000 millones por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. El repositorio concreto que nos ocupa ha sido publicado por el usuario Mutoday, que redistribuye los pesos originales en formato FP8 con cuantización de grano fino por bloques de 128.

El modelo está orientado a tareas de codificación agéntica y razonamiento a nivel de repositorio, con mejoras específicas en flujos de trabajo de frontend y una novedad denominada "Thinking Preservation" que permite conservar el contexto de razonamiento de mensajes históricos. Soporta entrada de imagen y texto, y su ventana de contexto nativa alcanza los 262.144 tokens, extensible hasta aproximadamente 1.010.000 tokens.

La relevancia de esta ficha radica en que se trata de la primera variante de pesos abiertos de la serie Qwen3.6, publicada bajo licencia Apache 2.0, y en que su formato FP8 está pensado para despliegue en producción con vLLM, SGLang y KTransformers. El modelo base es Qwen/Qwen3.6-35B-A3B y esta versión cuantizada mantiene, según el autor, métricas de rendimiento prácticamente idénticas a las del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; MoE híbrido con Gated DeltaNet y Gated Attention |
| Parametros totales | 35.951.822.704 (≈35B) |
| Parametros activos | ≈3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | FP8 con cuantización de grano fino, tamaño de bloque 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con un layout oculto de 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)). Combina capas de atención lineal Gated DeltaNet (32 cabezas para V y 16 para QK, dimensión de cabeza 128) con capas de Gated Attention clásica (16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64). La dimensión oculta es de 2048 y el embedding de tokens de 248.320 (con padding). La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento. Incluye entrenamiento con multi-step MTP (Multi-Token Prediction), lo que habilita decodificación especulativa. El codificador de visión lo convierte en un modelo image-text-to-text. La versión FP8 aquí descrita aplica cuantización de grano fino por bloques de 128 sobre los pesos del modelo postentrenado, manteniendo el rendimiento casi idéntico al original según la model card. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-step, con modo de pensamiento (etiquetas think) preservable entre turnos históricos.
- Codificación agéntica: razonamiento a nivel de repositorio y flujos de trabajo de frontend.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento matemático y resolución de problemas.
- Capacidades multilingües (idiomas concretos no disponibles en la información).
- Soporte de tool calling / function calling implícito en su orientación agéntica.
- Decodificación especulativa gracias al entrenamiento con MTP.
- Despliegue compatible con transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Agente de codificación en repositorios: el modelo puede razonar sobre la estructura completa de un proyecto y resolver issues de extremo a extremo, apoyándose en su ventana de 262.144 tokens para mantener el contexto de múltiples ficheros y su capacidad agéntica para iterar sobre parches.
- Generación de frontend: adecuado para tareas de maquetación y componentes de interfaz, donde la model card destaca mejoras específicas de fluidez y precisión.
- Asistente de desarrollo iterativo: la opción de Thinking Preservation permite conservar el razonamiento previo entre mensajes, reduciendo la sobrecarga en sesiones largas de depuración.
- Análisis de documentos extensos con imágenes: al combinar codificador de visión y contexto largo, puede procesar informes, capturas o diagramas junto con texto largo en una sola pasada.
- Automatización de pipelines CI/CD: integrable vía vLLM o SGLang para revisión automática de código, generación de tests y triaje de fallos en repositorios.
- Atención al cliente técnica multi-turno: su contexto extensible hasta ~1M tokens permite mantener historiales de conversación muy largos y adjuntar documentación o capturas.
- Procesamiento batch de código y documentación: con solo 3B de parámetros activos, resulta eficiente en coste por token para tareas de gran volumen en infraestructura con GPUs de memoria moderada.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo Qwen3.6-35BA3B frente a alternativas):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | no disponible (tabla truncada) |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) ni métricas específicas de la versión FP8 más allá de la afirmación de que su rendimiento es prácticamente idéntico al del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 36-38 GB solo para pesos, más overhead de KV cache y activaciones; el repositorio ocupa 37,5 GB.
- Para contexto completo de 262.144 tokens se requiere memoria adicional significativa para la KV cache; con contextos largos conviene planificar GPUs de 80 GB o múltiples GPUs.
- GPUs recomendadas: H100 80GB, A100 80GB, H200; en consumer, configuraciones multi-GPU o GPUs de 48 GB como RTX 6000 Ada no bastan para contexto largo pero sí para contextos moderados.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en FP8 con contexto largo; requeriría cuantizaciones adicionales (p. ej. GGUF de menor precisión) no incluidas en este repo.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (este) | 35B | ~3B | 262K (ext. ~1M) | 73,4 | Apache 2.0 |
| Qwen3.5-35B-A3B | 35B | ~3B | no disponible | 70,0 | no disponible |
| Qwen3.5-27B | 27B | 27B (denso) | no disponible | 75,0 | no disponible |
| Gemma4-31B | 31B | 31B (denso) | no disponible | 52,0 | no disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluación de seguridad; se recomienda auditoría propia antes de producción.
- Riesgo de alucinación inherente a modelos de lenguaje, especialmente en razonamiento de repositorio y generación de código; conviene validación automatizada.
- Idiomas soportados no especificados en la información disponible; verificar cobertura antes de desplegar en entornos multilingües.
- La tabla de benchmarks de la model card está truncada en la información proporcionada; faltan resultados de SWE-bench Pro y otras métricas.
- Este repositorio es una redistribución de terceros (Mutoday) de los pesos oficiales; conviene verificar integridad y procedencia frente al repo oficial de Qwen.
- El modelo tiene solo 2 descargas y 0 likes en el momento de la ficha, lo que sugiere escasa validación comunitaria de esta copia concreta.
- Aunque la licencia es Apache 2.0, revisar los términos del modelo base y del enlace de licencia indicado en la model card.
- El tamaño del repo (37,5 GB) y la necesidad de GPUs de alta memoria limitan su despliegue en entornos modestos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mutoday/Qwen3.6-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog oficial Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai
