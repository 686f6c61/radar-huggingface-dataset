# FastFlowLM/Qwen3.5-2B-NPU3

## Resumen

Qwen3.5-2B-NPU3 es una adaptación publicada por FastFlowLM del modelo Qwen3.5-2B de Alibaba Qwen, un modelo causal multimodal (texto e imagen) de 2.000 millones de parámetros con una ventana de contexto nativa de 262.144 tokens. El repositorio deriva de Qwen/Qwen3.5-2B-Base y se distribuye en formato Hugging Face Transformers bajo licencia Apache 2.0, con un tamaño de repositorio de 2,2 GB.

La relevancia de esta variante radica en su etiquetado como NPU3, que apunta a una optimización o empaquetado orientado a aceleradores NPU dentro del ecosistema FastFlowLM, manteniendo la compatibilidad declarada con Transformers, vLLM, SGLang y KTransformers. El modelo base combina una arquitectura híbrida de Gated DeltaNet (atención lineal) y atención con compuertas, junto con un codificador de visión, lo que lo sitúa en la categoría de modelos pequeños con capacidades multimodales y de razonamiento.

Por su escala, el autor del modelo base indica que los usos previstos son prototipado, ajuste fino específico de tarea e investigación, más que despliegues de producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parámetros totales | 2B |
| Parámetros activos | no disponible (la model card menciona MoE disperso en la descripción de la arquitectura, pero no detalla parámetros activos para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Hugging Face Transformers (safetensors presumiblemente; no se detalla explícitamente) |

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de visión. La disposición de capas es 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con dimensión oculta de 2048, 24 capas, embedding de tokens de 248.320 (con padding) y salida LM atada al embedding. La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. La FFN tiene dimensión intermedia 6144. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

Según la model card del modelo base, Qwen3.5 integra fusión temprana multimodal, una arquitectura híbrida eficiente con Gated Delta Networks y MoE disperso, escalado de RL en entornos con millones de agentes, cobertura de 201 idiomas y una infraestructura de entrenamiento con cerca del 100 % de eficiencia multimodal frente a entrenamiento solo de texto. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo instructivo (non-thinking) y, presumiblemente, con modo de pensamiento, dado que la model card separa resultados de "Instruct (Non-Thinking) Mode".
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante codificador de visión con fusión temprana.
- Razonamiento, código y agentes, con paridad declarada frente a Qwen3 y superación de Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Soporte multilingüe amplio: 201 idiomas y dialectos según el modelo base.
- Compatibilidad con tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la model card menciona capacidades de agentes.
- Razonamiento multi-paso y agentes: mencionado en las mejoras de Qwen3.5 (RL escalado en entornos multiagente).
- Predicción multi-token (MTP) entrenada con múltiples pasos, orientada a decodificación especulativa.

## Casos de uso

- Prototipado de asistentes multimodales: con 2B de parámetros y contexto de 262.144 tokens, el modelo permite construir prototipos de chat que aceptan imagen y texto y mantienen conversaciones largas sin truncar el historial.
- Ajuste fino específico de tarea: el tamaño de 2B y la licencia Apache 2.0 facilitan el fine-tuning en dominios concretos (clasificación documental, extracción de información de imágenes) con recursos modestos.
- Investigación en arquitecturas híbridas: la combinación de Gated DeltaNet y Gated Attention con MTP lo convierte en un banco de pruebas para estudiar atención lineal y decodificación especulativa en modelos pequeños.
- Despliegue en entornos con NPU: la variante NPU3 está orientada a aceleradores NPU del ecosistema FastFlowLM, útil para inferencia en dispositivos periféricos o edge con requisitos de latencia y consumo reducidos.
- Procesamiento de documentos largos con componente visual: el contexto de 262.144 tokens permite analizar informes extensos con figuras o capturas integradas en una sola pasada.
- Evaluación comparativa de modelos pequeños: sirve como referencia para medir el rendimiento de modelos de 2B en MMLU-Pro, MMLU-Redux y C-Eval frente a Qwen3-1.7B y Qwen3-4B-2507.
- Generación de código asistida en herramientas de desarrollo: aunque no se detalla el soporte de tool calling, las capacidades de código y agentes declaradas lo hacen apto para prototipos de autocompletado o revisión en IDE.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (modo Instruct, non-thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la información disponible resultados de benchmarks de código, matemáticas ni visión para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2B de parámetros, en FP16 rondaría los 4 GB de pesos, y en cuantizaciones de 4 bits podría situarse en torno a 1,5-2 GB, pero son estimaciones no confirmadas por la documentación.
- GPU recomendadas: no disponible. La variante está etiquetada como NPU3, orientada a aceleradores NPU, aunque la model card del base declara compatibilidad con vLLM, SGLang y KTransformers.
- Cabe en GPU de consumo: previsiblemente sí en GPUs consumer con 8 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers; el ecosistema FastFlowLM para NPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B (este) | 2B | 262.144 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | Apache 2.0 | Hugging Face |

En los benchmarks disponibles, Qwen3.5-2B supera a Qwen3-1.7B en MMLU-Pro (55,3 frente a 40,2), MMLU-Redux (69,2 frente a 64,4) y C-Eval (65,2 frente a 61,0), y queda por debajo de Qwen3-4B-2507 en las tres métricas. Frente a Qwen3.5-0.8B, la ventaja es clara en todos los benchmarks mostrados.

## Limitaciones y advertencias

- El autor del modelo base indica que, por su escala, los usos previstos son prototipado, ajuste fino e investigación, no producción a gran escala.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en un modelo de 2B, especialmente en tareas de conocimiento factual.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: aunque se declaran 201 idiomas, no se detalla la calidad por idioma ni la lista concreta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el enlace de licencia del modelo base.
- La variante NPU3 está orientada a NPU; su comportamiento en GPU convencional no está documentado en la información disponible.
- No se detallan tipos de cuantización ni formato exacto de pesos más allá de la compatibilidad con Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Qwen3.5-2B-NPU3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
