# lz-123/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo multimodal de código abierto desarrollado por Qwen (equipo de modelos de lenguaje de Alibaba) y distribuido en este repositorio como un ajuste fino (finetune) del modelo base oficial Qwen/Qwen3.5-4B-Base por parte del usuario lz-123 bajo licencia Apache 2.0. Es un modelo de lenguaje causal con codificador de visión, de 4.000 millones de parámetros (4,66 mil millones contando todo el cómputo de pesos), diseñado para tareas conversacionales de texto e imagen.

El modelo destaca por una arquitectura híbrida y eficiente: combina capas de atención lineal Gated DeltaNet con atención completa (Gated Attention) en un layout de 8 bloques que alternan 3 capas de DeltaNet y 1 de atención estándar, e incorpora un mecanismo de predicción multi-token (MTP) para decodificación especulativa. Promete un contexto nativo de 262.144 tokens ampliable hasta 1.010.000, y soporte de 201 idiomas y dialectos, según la model card.

Es relevante ahora porque Qwen3.5 integra fusión temprana visión-lenguaje, RL a escala de millones de agentes y una ventana de contexto muy superior a la de modelos de su tamaño como Llama 3.2 o Qwen2.5-VL, reduciendo el coste de despliegue en entornos de producción con requisitos de contexto largo y multimodalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Gated Attention + FFN, con codificador de visión |
| Parametros totales | 4.659.865.088 (≈4,66 B) |
| Parametros activos | No es MoE (arquitectura densa con atención lineal híbrida) |
| Longitud de contexto | 262.144 nativo; ampliable hasta 1.010.000 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; soporte de GGUF/AWQ no confirmado en la información) |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos tipos de capas intercaladas. El bloque principal del layout es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, por cada tres capas de atención lineal Gated DeltaNet hay una capa de atención completa. La Gated DeltaNet tiene 32 cabezas lineales para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 16 cabezas Q y 4 KV con dimensión 256 y RoPE de 64. La dimensión oculta es 2560, con embedding de 248.320 tokens (padded), 32 capas totales y FFN de dimensión intermedia 9216. El modelo incluye un codificador de visión y fusión temprana de tokens multimodales, además de MTP (multi-token prediction) entrenado con varios pasos para decodificación especulativa.

Según la model card, el entrenamiento consta de pre-entrenamiento y post-entrenamiento con RL a escala de millones de agentes y distribuciones de tareas progresivamente complejas. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas concretas de RLHF/DPO, más allá de la mención genérica a reinforcement learning y a un framework asíncrono de RL para orquestación de agentes.

## Capacidades

- Generación de texto y razonamiento multilingüe en 201 idiomas y dialectos.
- Comprensión de imagen (pipeline image-text-to-text, con codificador de visión y fusión temprana).
- Razonamiento visual, según la model card, con paridad aproximada respecto a Qwen3-VL.
- Razonamiento matemático y STEM (evaluado en MMLU-Pro y MMLU-Redux en la model card).
- Agentes y razonamiento multi-paso, con entrenamiento RL en entornos multi-agente de gran escala.
- Compatibilidad con tool calling / function calling mediante plantillas de chat estándar (transformers).
- Modo thinking (etiquetas think) implícito en el modelo post-entrenado, según la referencia a modelos Thinking en la comparativa.
- Decodificación especulativa mediante MTP.
- Posible uso en vLLM, SGLang y KTransformers (declarado en la model card).

## Casos de uso

- Atención al cliente multimodal: el modelo puede analizar capturas de pantalla o fotos enviadas por el usuario y gestionar conversaciones multi-turno largas gracias a sus 262.144 tokens de contexto nativo, útiles en chats de soporte prolongados.
- Extracción de información de documentos e imágenes: OCR implícito y comprensión de imágenes permiten procesar facturas, tickets o formularios escaneados y devolver campos estructurados.
- Agentes de automatización con tool calling: integrado en un pipeline de agentes que llaman a APIs (calendario, CRM, bases de datos) gracias al soporte de function calling y al razonamiento multi-paso entrenado con RL.
- Copiloto de código con contexto de repositorio: la ventana de 262K tokens permite incluir varios archivos y documentación completa, manteniendo coherencia semántica en tareas de refactorización.
- Análisis de imágenes médicas o industriales de apoyo a la decisión: el codificador de visión y la fusión temprana permiten clasificar y describir hallazgos en imágenes de inspección, con descripción en lenguaje natural.
- Búsqueda aumentada sobre corpus masivos: indexar y resumir documentos extensos (manuales, normativas) dentro de una sola ventana sin necesidad de troceado agresivo.
- Traducción y localización multilingüe: soporte declarado de 201 idiomas, útil para traducir documentación técnica o interfaces con matices culturales.
- Chatbots de formación con material visual: explicar diagramas, gráficos o diapositivas en un contexto educativo.

## Benchmarks y rendimiento

La model card incluye una comparativa en MMLU-Pro y MMLU-Redux (los únicos datos concretos disponibles; el resto de benchmarks estaba en tablas incompletas en la información proporcionada):

| Modelo | MMLU-Pro | MMLU-Redux |
|---|---|---|
| GPT-OSS-120B | 80,8 | 91,0 |
| GPT-OSS-20B | 74,8 | 87,8 |
| Qwen3-Next-80B-A3B-Thinking | 82,7 | 92,5 |
| Qwen3-30B-A3B-Thinking-2507 | 80,9 | 91,4 |
| Qwen3.5-9B | 82,5 | no disponible |
| Qwen3.5-4B | 79,1 | no disponible |

El modelo de 4B obtiene 79,1 en MMLU-Pro, superando a GPT-OSS-20B (74,8) y situándose ligeramente por debajo de GPT-OSS-120B (80,8) y de los modelos Qwen3 Thinking de mayor tamaño. No hay más resultados concretos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (el repo ocupa 9,3 GB), más KV cache. Con 32K de contexto se recomienda como mínimo una GPU de 24 GB.
- En cuantización 8 bits (GPTQ/AWQ): ~5-6 GB de pesos, cabe en RTX 3060 12GB / RTX 4070 con margen para contexto moderado.
- En cuantización 4 bits (GGUF Q4_VM o similar): ~3-4 GB de pesos, cabe en RTX 3060 12GB, RTX 4060 Ti 8GB o incluso GPUs consumer de 8 GB con contexto reducido.
- GPU recomendadas: H100, A100-80GB o L40S para producción con contexto largo (262K-1M); RTX 4090 para desarrollo de alta velocidad con cuantización; RTX 3090/4080 para desarrollo con 24GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers (según la model card). GGUF/llama.cpp/Ollama no están confirmados en la información, pero son compatibles con arquitecturas densas safetensors si se publican conversiones.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura híbrida con Gated DeltaNet está orientada a reducir costes de atención en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B (este) | 4,66 B | 262K-1M tokens | Apache 2.0 | HF, transformers, vLLM, SGLang |
| Qwen3.5-9B | ~9 B | 262K-1M (asumido) | Apache 2.0 (según familia) | HF |
| GPT-OSS-20B | 20 B | hasta 128K (no confirmado) | MIT/Apache (no confirmado) | HF, API OpenAI |
| Qwen3-30B-A3B-Thinking-2507 | 30 B (A3B activos) | 262K (no confirmado) | Apache 2.0 | HF |
| Qwen2.5-VL-3B | 3 B | 32K (aprox.) | Apache 2.0 | HF |

En MMLU-Pro, Qwen3.5-4B (79,1) es competitivo con GPT-OSS-20B (74,8), por debajo de Qwen3-30B y Qwen3.5-9B, pero con menor tamaño y mayor contexto. Frente a Qwen2.5-VL-3B, el salto es significativo en contexto (32K vs 262K) y en razonamiento STEM. La licencia Apache 2.0 es permisiva para uso comercial.

## Limitaciones y advertencias

- Es un finetune del base oficial: el autor del repositorio (lz-123) no es el desarrollador original de Qwen3.5; conviene validar el comportamiento frente al checkpoint oficial Qwen/Qwen3.5-4B.
- Riesgo de alucinación en razonamiento visual y generación libre, común a modelos de 4B; revisar salidas en producción.
- El contexto de 1.010.000 tokens es extensible, pero no hay datos de rendimiento en el límite; usar con reservas en contextos muy largos.
- No disponible la confirmación de cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni su rendimiento.
- La model card se refiere a etiquetas think en modelos Thinking hermanos; no está claro si este finetune activa el modo de razonamiento por defecto.
- Licencia Apache 2.0: uso comercial permitido, pero mantener avisos de licencia y atribución a Qwen.
- Sesgos culturales y lingüísticos: aunque declara 201 idiomas, el rendimiento puede degradarse en lenguas de bajos recursos.
- Repositorio sin descargas ni likes: no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lz-123/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
