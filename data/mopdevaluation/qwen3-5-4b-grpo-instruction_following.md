# mopdEvaluation/Qwen3.5-4B-GRPO-instruction_following

## Resumen

Qwen3.5-4B-GRPO-instruction_following es un ajuste fino del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario mopdEvaluation en Hugging Face. Se trata de una variante entrenada mediante GRPO (Group Relative Policy Optimization) orientada específicamente a la mejora del seguimiento de instrucciones, partiendo de la arquitectura multimodal Qwen3.5 de 4B parámetros desarrollada por el equipo Qwen de Alibaba.

El modelo base Qwen3.5-4B es un modelo causal con codificador de visión, entrenado con fusión temprana de tokens multimodales, que combina capas de atención lineal (Gated DeltaNet) con atención completa (Gated Attention) en un diseño híbrido. Cuenta con 32 capas, dimensión oculta de 2560 y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. El ajuste GRPO sobre este base busca reforzar la adherencia a instrucciones complejas, una capacidad crítica en despliegues de agentes y pipelines automatizados.

La relevancia de esta ficha radica en que se trata de un modelo de evaluación con escasa documentación propia: el repositorio no incluye una model card específica del ajuste GRPO, sino que reutiliza la del modelo base. Esto implica que los detalles concretos del proceso de entrenamiento GRPO, el dataset utilizado y los resultados del ajuste no están documentados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la información disponible) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el repositorio del ajuste; el modelo base declara 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 2560 |
| Numero de capas | 32 |
| Layout oculto | 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Dimensión FFN | 9216 |
| Token embedding | 248320 (padded) |
| Tamaño del repo | 9,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que alterna capas de atención lineal basadas en Gated DeltaNet con capas de atención completa (Gated Attention), organizadas en un patrón de 8 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y RoPE de dimensión 64. El modelo incorpora además entrenamiento con MTP (multi-token prediction) en varios pasos.

El modelo base fue preentrenado y postentrenado con fusión temprana de tokens multimodales, alcanzando paridad con Qwen3 y superando a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual según el autor. El ajuste específico de este repositorio aplica GRPO (Group Relative Policy Optimization) sobre el base para reforzar el seguimiento de instrucciones. No se dispone de información sobre el número de tokens de entrenamiento del ajuste, la composición del dataset, ni si se aplicaron fases adicionales de RLHF o DPO más allá del GRPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imágenes junto con texto de entrada.
- Razonamiento, código y matemáticas (capacidades heredadas del modelo base Qwen3.5-4B).
- Comprensión visual y tareas que combinan imagen y lenguaje.
- Soporte de contexto largo: hasta 262.144 tokens nativos, extensible a 1.010.000.
- Capacidades multilingües: el modelo base declara 201 idiomas y dialectos (no confirmado específicamente para este ajuste).
- Seguimiento de instrucciones reforzado mediante GRPO (objetivo declarado del ajuste).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes multimodales de atención al cliente: el modelo puede procesar capturas de pantalla o imágenes enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a su ventana de contexto de 262.144 tokens.
- Extracción de información de documentos escaneados: al ser image-text-to-text, puede recibir imágenes de facturas, formularios o tickets y devolver datos estructurados, integrándose en pipelines de digitalización.
- Evaluación de seguimiento de instrucciones: al ser un ajuste GRPO específicamente orientado a instruction following, es adecuado como modelo de referencia en bancos de prueba de adherencia a instrucciones.
- Generación de descripciones y análisis de imágenes en producción: para moderación de contenido visual, etiquetado automático o generación de alt-text accesible.
- Procesamiento de contexto largo en investigación: análisis de documentos extensos o conversaciones largas que superan la ventana típica de 128K tokens, aprovechando la extensibilidad hasta 1M tokens.
- Prototipado de agentes multimodales: como modelo de 4B parámetros con licencia Apache 2.0, es viable para experimentación en entornos con recursos limitados antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, adecuado para productos que requieren redistribución.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base Qwen3.5-4B, no al ajuste GRPO específico de este repositorio. Se presentan a continuación los datos del modelo base publicados por el autor:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | GPT-OSS-20B | GPT-OSS-120B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 |
|---|---|---|---|---|---|---|
| MMLU-Pro | 79,1 | 82,5 | 74,8 | 80,8 | 82,7 | 80,9 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | 87,8 | 91,0 | 92,5 | 91,4 |

No se han publicado resultados de benchmarks específicos del ajuste GRPO en la información disponible. Los datos del modelo base no deben atribuirse directamente al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos (4,66B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomiendan 16-24 GB.
- Cuantización a 8 bits: ~4,7 GB de pesos; a 4 bits: ~2,4 GB de pesos (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100 para despliegues de producción con contexto largo; RTX 4090 (24 GB) viable en FP16 para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según la model card del base).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | MMLU-Pro |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-instruction_following (este) | ~4,66B | 262K (ext. 1M) | Apache 2.0 | Sí | no disponible (base: 79,1) |
| Qwen3.5-9B | ~9B | no disponible | no disponible | Sí (familia Qwen3.5) | 82,5 |
| GPT-OSS-20B | ~20B | no disponible | no disponible | no disponible | 74,8 |
| Qwen3-30BA3B-Thinking-2507 | 30B totales (3B activos, MoE) | no disponible | no disponible | no disponible | 80,9 |

El ajuste GRPO de 4B ofrece un equilibrio entre tamaño reducido, contexto muy largo y licencia permisiva, con rendimiento del base cercano a modelos de mayor tamaño en MMLU-Pro, aunque por debajo de Qwen3.5-9B.

## Limitaciones y advertencias

- El repositorio no incluye model card específica del ajuste GRPO: se desconoce el dataset de entrenamiento, la configuración de GRPO y los resultados del ajuste.
- No hay benchmarks publicados del ajuste; los datos de rendimiento corresponden al modelo base y pueden no reflejar el comportamiento tras el GRPO.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de conocimiento factual y contextos muy largos.
- Idiomas soportados por el ajuste no confirmados; el dato de 201 idiomas corresponde al modelo base.
- Sesgos conocidos: no documentados en la información disponible; se recomienda evaluación propia antes de producción.
- Aunque la licencia es Apache 2.0, conviene verificar los términos del modelo base Qwen3.5-4B-Base para uso comercial y redistribución.
- El contexto extensible hasta 1M tokens puede degradar la calidad si no se configura correctamente; validar el comportamiento en ventanas largas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como modelo experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-instruction_following
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
