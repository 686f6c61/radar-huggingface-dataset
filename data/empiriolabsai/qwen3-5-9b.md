# empiriolabsai/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo fundacional multimodal desarrollado por Qwen (Alibaba) que combina un codificador de visión con un modelo de lenguaje causal de aproximadamente 9.000 millones de parámetros. Este repositorio concreto (`empiriolabsai/Qwen3.5-9B`) es un espejo sin modificaciones del modelo original publicado por Qwen, con licencia Apache 2.0. Resuelve el problema de unificar comprensión visual y razonamiento textual en un único modelo de tamano medio, con paridad respecto a la generación Qwen3 y superación de los modelos Qwen3-VL en tareas de razonamiento, código, agentes y comprensión visual.

La arquitectura es híbrida: combina capas de Gated DeltaNet (atención lineal) con capas de atención con compuertas, organizadas en 32 capas con dimensión oculta de 4096. El contexto nativo es de 262.144 tokens, extensible hasta 1.010.000. Incorpora entrenamiento con multi-token prediction (MTP) y un proceso de RL a escala masiva sobre entornos multi-agente.

Es relevante ahora porque ofrece capacidades multimodales y de agente en un tamano que cabe en GPUs de consumo, con soporte para 201 idiomas y dialectos, y compatibilidad con los principales frameworks de inferencia (Transformers, vLLM, SGLang, KTransformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible (no se especifica si es MoE; la model card menciona "sparse Mixture-of-Experts" en las notas generales de la familia, pero no confirma activación para este tamano) |
| Longitud de contexto | 262.144 nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la información proporcionada (formato nativo safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una disposición de 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de FFN y 1 sub-bloque de Gated Attention seguido de FFN. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Gated Attention usa 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La FFN tiene dimensión intermedia de 12288 y el embedding de tokens es de 248320 (con padding). El modelo se entrena con multi-token prediction (MTP) en varios pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana sobre tokens multimodales, lo que según la model card logra una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. El RL se escala sobre entornos de millones de agentes con distribuciones de tareas progresivamente complejas. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se empleó RLHF o DPO específicamente.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen).
- Comprensión visual: descripción de imágenes, VQA y tareas image-text-to-text.
- Razonamiento, código y matemáticas con paridad respecto a Qwen3.
- Soporte de tool calling / function calling (implícito en las capacidades de agente de la familia Qwen3.5).
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingües en 201 idiomas y dialectos.
- Entrenamiento con MTP (multi-token prediction) para decodificación eficiente.
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a su contexto de 262.144 tokens.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos escaneados combinando visión y razonamiento textual.
- Generación de código en producción: integración en pipelines de CI/CD mediante tool calling para tareas de refactorización y revisión automatizada.
- Agentes autónomos multi-paso: orquestación de tareas que requieren planificación, uso de herramientas y razonamiento sobre resultados intermedios.
- Asistentes multilingües: despliegue en mercados con 201 idiomas y dialectos sin necesidad de modelos específicos por región.
- Moderación y análisis de contenido visual: clasificación y descripción de imágenes a escala con contexto largo para lotes de documentos.
- Investigación en razonamiento visual: evaluación de modelos en tareas STEM que combinan diagramas, ecuaciones e interpretación textual.

## Benchmarks y rendimiento

Resultados de benchmarks de lenguaje publicados en la model card (categoría Knowledge & STEM):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |

La model card incluye una figura con resultados adicionales de benchmarks, pero los valores numéricos del resto de categorías no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 24 GB o más.
- Cuantización a 8 bits: ~10 GB de pesos; a 4 bits: ~5-6 GB de pesos (estimación, no confirmada en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para BF16 con contexto moderado; GPUs de 12-16 GB con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización o contexto reducido; en GPUs de 16 GB con cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B | ~9,65 B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4 B | no disponible | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30 B (MoE, 3 B activos) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20 B | no disponible | 74,8 | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio es un espejo no modificado; cualquier actualización o corrección debe consultarse en el repositorio original de Qwen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no documentados en la información proporcionada; se recomienda evaluación propia por dominio e idioma.
- Aunque se declaran 201 idiomas, no se especifica el rendimiento por idioma; el castellano no está validado explícitamente en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del repositorio original (`Qwen/Qwen3.5-9B`) por si hubiera términos adicionales.
- No se confirma si el modelo es MoE ni el número de parámetros activos, lo que afecta a las estimaciones de latencia y coste.
- El contexto extensible a 1.010.000 tokens puede degradar el rendimiento y aumentar mucho el consumo de memoria; no se documentan métricas de calidad en contextos largos.
- Modelo con solo 66 descargas y 0 likes en el momento de la ficha; comunidad reducida en torno a este espejo.

## Enlaces

- Repositorio espejo: https://huggingface.co/empiriolabsai/Qwen3.5-9B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
