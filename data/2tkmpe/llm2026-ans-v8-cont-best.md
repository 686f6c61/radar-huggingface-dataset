# 2tkmpe/llm2026-ans-v8-cont-best

## Resumen
`2tkmpe/llm2026-ans-v8-cont-best` es un ajuste fino (fine-tune) del modelo base Qwen3.5-0.8B-Base, publicado por el usuario 2tkmpe bajo licencia Apache 2.0. Se trata de un modelo causal multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Con 873 millones de parámetros reales (0,8B nominales), está pensado para prototipado, ajuste fino específico de tarea y experimentación en investigación, no para despliegues de alta exigencia.

La arquitectura subyacente es la de Qwen3.5, que combina capas de atención lineal (Gated DeltaNet) con capas de atención clásica con compuertas (Gated Attention) en un diseño híbrido, junto con una red feed-forward de dimensión intermedia 3584. El modelo base emplea fusión temprana de tokens multimodales y soporta una longitud de contexto nativa de 262.144 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un fine-tune concreto de la familia Qwen3.5; por otro, permite entender las capacidades y limitaciones del modelo base de 0,8B, que es el punto de entrada más ligero de la generación Qwen3.5 para tareas multimodales y de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention, con FFN |
| Parametros totales | 873.438.784 (0,8B nominales) |
| Parametros activos | no disponible (no se especifica si es MoE en la información del fine-tune) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible en la ficha del fine-tune; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension oculta | 1024 |
| Numero de capas | 24 |
| Layout oculto | 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atencion lineal (Gated DeltaNet) | 16 para V y 16 para QK, dimensión de cabeza 128 |
| Cabezas de atencion con compuertas (Gated Attention) | 8 para Q y 2 para KV, dimensión de cabeza 256, RoPE dim 64 |
| Dimension intermedia FFN | 3584 |
| Embedding de tokens | 248.320 (padded), atado a la salida LM |
| MTP | entrenado con multi-steps |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3.5, que intercala bloques de atención lineal basada en Gated DeltaNet con bloques de atención clásica con compuertas. El layout concreto es 6 repeticiones de 3 bloques Gated DeltaNet seguidos de 1 bloque Gated Attention, cada uno con su FFN de dimensión 3584. La atención lineal usa 16 cabezas para V y 16 para QK con dimensión 128, mientras que la atención con compuertas usa 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. El modelo incluye un codificador de visión y fue entrenado con fusión temprana de tokens multimodales, lo que permite paridad cross-generacional con Qwen3 y supera a Qwen3-VL en razonamiento, código, agentes y comprensión visual según la model card del base.

El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento, con escalado de RL en entornos multi-agente y un marco asíncrono de RL para orquestación de entornos a gran escala. El fine-tune `llm2026-ans-v8-cont-best` parte de Qwen3.5-0.8B-Base y no documenta en su model card el dataset, el número de tokens ni la técnica de ajuste (SFT, DPO, RLHF). La model card del fine-tune reproduce la del base, por lo que los detalles de entrenamiento específicos del ajuste no están disponibles.

## Capacidades
- Generación de texto y razonamiento en modo no-thinking (la model card reporta resultados en "Non-Thinking Mode").
- Comprensión visual: pipeline image-text-to-text, con codificador de visión y fusión temprana de tokens.
- Razonamiento, código y agentes: el base declara paridad con Qwen3 y mejora sobre Qwen3-VL en estos ejes.
- Soporte multilingüe amplio en el base (201 idiomas y dialectos), aunque la ficha del fine-tune no detalla idiomas.
- Compatibilidad con tool calling y function calling heredada del base (no verificada explícitamente en el fine-tune).
- Capacidad de multi-step reasoning y agentes, según las mejoras declaradas del base.
- Entrenamiento con MTP (multi-token prediction) multi-step, que puede habilitar decodificación especulativa.
- No se documentan capacidades de audio ni modo thinking explícito en la información del fine-tune.

## Casos de uso
- Prototipado rápido de asistentes multimodales: con 0,8B de parámetros y 1,8 GB de pesos, se puede desplegar en una sola GPU consumer para validar flujos image-text-to-text antes de escalar a modelos mayores.
- Ajuste fino específico de dominio: el tamaño reducido permite reentrenar el modelo completo o con LoRA en una GPU de 24 GB para tareas concretas (clasificación de imágenes con justificación textual, extracción de datos de documentos escaneados).
- Extracción de información de documentos: el contexto de 262.144 tokens permite procesar contratos o informes completos junto con sus imágenes en una sola pasada.
- Asistente de accesibilidad: descripción de imágenes y respuesta a preguntas sobre contenido visual en aplicaciones de apoyo a personas con discapacidad visual, con latencia baja gracias al tamaño del modelo.
- Generación de código asistida en local: el modelo base declara capacidades de código y agentes; el fine-tune puede integrarse en editores o pipelines de CI/CD para autocompletado y revisión, aunque con menor calidad que modelos mayores.
- Investigación en eficiencia de arquitecturas híbridas: el diseño Gated DeltaNet + Gated Attention con atención lineal permite estudiar throughput y latencia en comparación con transformers densos de tamaño similar.
- Clasificación y moderación de contenido multimodal: análisis de imágenes y texto combinados en pipelines de moderación con requisitos de privacidad (ejecución local, sin API externa).

## Benchmarks y rendimiento
Los datos de benchmarks disponibles corresponden al modelo base Qwen3.5-0.8B, no al fine-tune. Se presentan a continuación como referencia del punto de partida.

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks del fine-tune `2tkmpe/llm2026-ans-v8-cont-best` en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en fp16/bf16, los 873M de parámetros ocupan aproximadamente 1,75 GB de pesos; con overhead de activaciones y KV cache, se estiman 3-5 GB para contextos moderados. En cuantización de 8 bits, alrededor de 1 GB de pesos; en 4 bits, unos 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para fp16. Para contextos largos cercanos a 262.144 tokens, se recomienda 24 GB o más (RTX 4090, A100, H100) por el crecimiento del KV cache.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, SGLang, KTransformers (según la model card del base). No se listan integraciones con llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida con atención lineal sugiere ventajas de throughput frente a transformers densos del mismo tamaño, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ans-v8-cont-best (fine-tune de Qwen3.5-0.8B) | 0,87B | 262.144 | no disponible (base: 29,7) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | 262.144 | 29,7 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | 55,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | Hugging Face |

El fine-tune hereda las limitaciones del base de 0,8B: menor rendimiento en benchmarks que modelos de 1,7B a 4B, pero con la ventaja de un contexto nativo de 262.144 tokens y un tamaño que permite despliegue en hardware muy modesto.

## Limitaciones y advertencias
- Rendimiento limitado: con 0,8B de parámetros, los benchmarks del base (MMLU-Pro 29,7; MMLU-Redux 48,5; C-Eval 46,4) están por debajo de modelos de 1,7B y 4B de la misma familia. No es adecuado para tareas de razonamiento complejo en producción sin validación.
- Riesgo de alucinación: inherente a modelos de este tamaño; la model card del base no documenta mitigaciones específicas para el fine-tune.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Idiomas: la ficha del fine-tune no detalla idiomas soportados; el base declara 201, pero el ajuste puede haber alterado la cobertura.
- Licencia: Apache 2.0 permite uso comercial, pero el fine-tune no documenta términos adicionales; se recomienda verificar la licencia del base enlazada.
- Sin datos de entrenamiento del fine-tune: no se conoce el dataset, el número de tokens ni la técnica de ajuste, lo que impide evaluar la calidad y los posibles sesgos introducidos.
- Contexto largo: aunque el modelo soporta 262.144 tokens, el coste de KV cache y la degradación de calidad en contextos muy largos no están documentados para este fine-tune.
- Uso previsto: la model card del base indica que está pensado para prototipado, ajuste fino específico e investigación, no para despliegues de producción de alta exigencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/2tkmpe/llm2026-ans-v8-cont-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
