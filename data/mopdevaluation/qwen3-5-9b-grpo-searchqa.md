# mopdEvaluation/Qwen3.5-9B-GRPO-SearchQA

## Resumen

Qwen3.5-9B-GRPO-SearchQA es un ajuste fino del modelo base Qwen3.5-9B-Base, publicado por el usuario mopdEvaluation. Se trata de una variante post-entrenada mediante GRPO (Group Relative Policy Optimization) orientada a tareas de búsqueda y respuesta a preguntas (SearchQA), lo que sugiere un entrenamiento con refuerzo para mejorar la calidad de respuestas en escenarios de recuperación de información. El modelo conserva la arquitectura multimodal del Qwen3.5 original, con un encoder de visión y un decodificador de lenguaje de aproximadamente 9.650 millones de parámetros.

El modelo base Qwen3.5-9B introduce una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuertas y capas MoE dispersas, lo que permite inferencia de alto rendimiento con baja latencia. Soporta de forma nativa un contexto de 262.144 tokens, extensible hasta 1.010.000, y está entrenado con fusión temprana de tokens multimodales, alcanzando paridad con Qwen3 en razonamiento, código, agentes y comprensión visual.

La relevancia de esta ficha radica en que el ajuste GRPO-SearchQA busca especializar el modelo en tareas de búsqueda y QA, un caso de uso crítico para sistemas RAG y agentes de recuperación. Sin embargo, la información pública disponible es escasa: no se documentan detalles del dataset de ajuste, hiperparámetros de GRPO ni resultados de benchmarks específicos del fine-tuning, por lo que muchas especificaciones se heredan del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de visión; híbrido Gated DeltaNet + Gated Attention + FFN |
| Parámetros totales | 9.653.104.368 (9B) |
| Parámetros activos | no disponible (el modelo base no especifica MoE disperso en esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantización | no disponible (compatible con transformers, vLLM, SGLang, KTransformers) |
| Idiomas soportados | no disponible en la ficha del fine-tuning; el modelo base declara 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimensión oculta es 4096, con embedding de tokens de 248.320 (padded) y FFN de dimensión intermedia 12.288. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. Incluye MTP (multi-token prediction) entrenado con múltiples pasos. El entrenamiento del base combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales y RL escalado en entornos de millones de agentes.

Sobre el ajuste GRPO-SearchQA no se dispone de información detallada: no se documentan el número de tokens de entrenamiento, la composición del dataset SearchQA utilizado, los hiperparámetros de GRPO (tamaño de grupo, recompensa, KL) ni si hubo etapas adicionales de SFT o DPO. Por el nombre, se infiere un entrenamiento con refuerzo sobre tareas de búsqueda y QA, pero no hay confirmación en la model card. El repositorio ocupa 19,3 GB, coherente con pesos en precisión completa o bf16 para 9,6B parámetros.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), heredado del base Qwen3.5-9B.
- Comprensión visual: el pipeline declarado es image-text-to-text, con encoder de visión integrado.
- Razonamiento, código, matemáticas y agentes a nivel del base Qwen3.5-9B.
- Especialización probable en búsqueda y respuesta a preguntas (SearchQA) por el ajuste GRPO, aunque no se documenta explícitamente.
- Soporte multilingüe amplio heredado del base (201 idiomas y dialectos), aunque la ficha del fine-tuning no lo confirma.
- Compatibilidad con tool calling y function calling: no confirmado en la información disponible para este fine-tuning.
- Modo thinking: no confirmado para esta variante.
- Contexto largo: hasta 262.144 tokens nativos, útil para documentos extensos y recuperación multi-documento.

## Casos de uso

- Sistemas RAG de búsqueda y QA: el ajuste GRPO-SearchQA sugiere especialización en responder preguntas a partir de contextos recuperados; se usaría como generador final en un pipeline de recuperación, aprovechando el contexto largo para incluir múltiples pasajes.
- Asistentes de documentación técnica: con 262.144 tokens de contexto nativo, puede ingerir manuales completos y responder consultas con trazabilidad al fragmento fuente.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o escaneos junto con texto para tareas de extracción y QA multimodal.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y cobertura multilingüe heredada del base, adecuado para soporte en varios idiomas.
- Evaluación de sistemas de recuperación: al estar entrenado con GRPO sobre SearchQA, puede emplearse como modelo de referencia para medir la calidad de respuestas en benchmarks de búsqueda.
- Generación de código asistida con contexto de repositorio: el contexto extendido permite incluir múltiples archivos; el base declara paridad con Qwen3 en código, aunque el fine-tuning podría haber desplazado parte de esa capacidad hacia QA.
- Investigación en RL para QA: útil como punto de partida para estudiar el efecto de GRPO en tareas de búsqueda, dado que es un fine-tuning publicado abiertamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos del fine-tuning Qwen3.5-9B-GRPO-SearchQA en la información disponible. Los únicos datos disponibles corresponden al modelo base Qwen3.5-9B, que se muestran a continuación como referencia (no atribuibles al fine-tuning):

| Benchmark | Qwen3.5-9B (base) | Qwen3.5-4B | Qwen3-30BA3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|---|
| MMLU-Pro | 82,5 | 79,1 | 80,9 | 74,8 |
| MMLU-Redux | no disponible en el extracto | no disponible | no disponible | no disponible |

El extracto de la model card se interrumpe en MMLU-Redux, por lo que no se dispone de la tabla completa. No se deben extrapolar estos valores al modelo ajustado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19,3 GB solo para pesos, más overhead de KV cache; se recomienda al menos 24 GB para contexto corto y 40-80 GB para contexto largo.
- Cuantización a 8 bits: ~10 GB de pesos; a 4 bits: ~5-6 GB, permitiendo su uso en GPUs consumer de 8-12 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para contexto completo y producción; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 con bf16 y contexto moderado, o en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según la model card del base); llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles. La arquitectura Gated DeltaNet del base está diseñada para alto throughput y baja latencia, pero no se publican cifras para este fine-tuning.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-GRPO-SearchQA | 9,65B | 262.144 (ext. 1,01M) | apache-2.0 | Fine-tuning GRPO sobre SearchQA; sin benchmarks publicados |
| Qwen3.5-9B-Base | 9B | 262.144 (ext. 1,01M) | apache-2.0 | Modelo base; MMLU-Pro 82,5 |
| Qwen3.5-4B | 4B | no disponible | apache-2.0 | MMLU-Pro 79,1; menor huella de VRAM |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos) | no disponible | apache-2.0 | MMLU-Pro 80,9; MoE con modo thinking |

La comparativa se limita al ecosistema Qwen3.5/Qwen3 por falta de datos de benchmarks del fine-tuning. No se dispone de comparación directa con otros fine-tunes GRPO de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks del fine-tuning, por lo que se desconoce si el ajuste GRPO-SearchQA mejora o degrada capacidades generales del base (código, matemáticas, visión).
- Riesgo de sobreajuste a la distribución de SearchQA: el modelo podría responder peor en dominios fuera de búsqueda y QA.
- Riesgo de alucinación inherente a modelos generativos, especialmente en tareas de QA donde el contexto recuperado puede ser insuficiente.
- Idiomas del fine-tuning no documentados; la cobertura multilingüe del base (201 idiomas) podría no mantenerse tras el ajuste.
- Sin información sobre sesgos del dataset de entrenamiento ni sobre filtrado de datos.
- Licencia apache-2.0 permite uso comercial, pero el autor del fine-tuning no ofrece garantías ni documentación de procedencia del dataset.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; usar con cautela en producción.
- Compatibilidad con tool calling y modo thinking no confirmada para esta variante.
- El contexto extensible a 1.010.000 tokens requiere verificación empírica; no se documenta el método de extensión para este fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-SearchQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
