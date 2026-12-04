# kunaltana/llm-course-bqa-std6

## Resumen

`kunaltana/llm-course-bqa-std6` es un fine-tuning del modelo base Qwen3.5-0.8B-Base, publicado por el usuario kunaltana en Hugging Face. Se trata de un modelo de 0,8 mil millones de parámetros (873.438.784 exactos según los pesos en safetensors) orientado a tareas de imagen-texto a texto (pipeline `image-text-to-text`), lo que lo sitúa en la categoría de modelos multimodales pequeños. El repositorio ocupa 1,8 GB y se distribuye bajo licencia Apache 2.0.

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention), además de un encoder de visión para el procesamiento de imágenes. Con 24 capas, dimensión oculta de 1024 y una longitud de contexto nativa de 262.144 tokens, está pensado por el autor original para prototipado, fine-tuning específico de tareas e investigación, dado su reducido tamaño.

La relevancia de esta ficha radica en que se trata de un derivado de un modelo reciente de la familia Qwen3.5, pero con muy poca tracción en la comunidad (12 descargas, 0 likes) y sin model card propia más allá de la heredada del modelo base. Es un artefacto de curso o experimento, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con encoder de visión (Gated DeltaNet + Gated Attention, MoE disperso según model card del base) |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo, según model card del base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible en la ficha del derivado; el base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida con un layout de capas de 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, bloques repetidos que intercalan atención lineal con atención con compuertas. La dimensión oculta es de 1024, con 24 capas, embedding de tokens de 248.320 (con padding) y salida LM atada al embedding. La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de 64 dimensiones. El FFN tiene dimensión intermedia de 3584. Incluye entrenamiento con multi-token prediction (MTP).

Según la model card del base, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, RL a gran escala en entornos multiagente y cobertura de 201 idiomas. No se dispone de información sobre el dataset específico, número de tokens ni el proceso de fine-tuning aplicado por kunaltana para generar este derivado.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (la model card del base reporta resultados en modo Non-Thinking).
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`), con encoder de visión integrado.
- Razonamiento multimodal y comprensión visual, según las mejoras declaradas para la familia Qwen3.5.
- Capacidades de código y agentes, según los benchmarks del base.
- Soporte multilingüe amplio (201 idiomas y dialectos declarados para el base).
- Compatibilidad con tool calling y function calling (heredada del base, aunque no verificada en el derivado).
- Etiquetas think para modo de razonamiento (heredadas del base).
- Compatible con vLLM, SGLang, KTransformers y Hugging Face Transformers.

## Casos de uso

- Prototipado rápido de asistentes multimodales: el tamaño de 0,8B permite iterar en local con un solo GPU de consumo, procesando imágenes y texto en conversaciones multi-turno.
- Fine-tuning específico de dominio: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado como punto de partida para ajustar tareas concretas (clasificación de imágenes con texto, extracción de información de documentos escaneados).
- Investigación en arquitecturas híbridas: sirve para estudiar el comportamiento de Gated DeltaNet frente a atención estándar en contextos largos de hasta 262.144 tokens.
- Experimentación con contextos largos: la ventana nativa de 262k tokens permite probar recuperación de información en documentos extensos o múltiples imágenes en una misma sesión.
- Despliegue en entornos con recursos limitados: cuantizado, cabe en GPUs de consumo para demos o pruebas de concepto de visión-lenguaje.
- Educación y cursos: dado su origen (nombre `llm-course`), es un artefacto didáctico para enseñar fine-tuning y despliegue de modelos multimodales.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.5-0.8B en modo Non-Thinking, según la model card heredada:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks específicos del derivado `kunaltana/llm-course-bqa-std6` en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,8 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 1 GB; en 4 bits, menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más (RTX 3050 en adelante).
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers; llama.cpp y Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kunaltana/llm-course-bqa-std6 | 0,8B | 262.144 | Apache 2.0 | Hugging Face (12 descargas) |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | 262.144 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 | Hugging Face (oficial) |

El derivado no aporta mejoras documentadas frente al base; su interés es principalmente didáctico. Para uso en producción se recomienda el modelo oficial Qwen3.5-0.8B o variantes mayores de la familia.

## Limitaciones y advertencias

- Modelo derivado sin model card propia: no hay documentación sobre el proceso de fine-tuning, datos usados ni evaluación específica.
- Tracción mínima en la comunidad (12 descargas, 0 likes): no hay validación externa ni reportes de uso.
- Riesgo de alucinación inherente a modelos de 0,8B, especialmente en tareas de razonamiento complejo.
- Rendimiento limitado en benchmarks: MMLU-Pro de 29,7 y C-Eval de 46,4 en el base, muy por debajo de modelos de mayor tamaño.
- Idiomas soportados no documentados en el derivado; se heredan los 201 del base pero sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- La arquitectura híbrida puede no estar soportada por todas las herramientas de inferencia (llama.cpp, Ollama) sin conversión previa.
- No apto para producción sin evaluación exhaustiva previa en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/kunaltana/llm-course-bqa-std6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
