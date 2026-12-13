# abhing/lce-v19

## Resumen

lce-v19 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario abhing en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, un modelo de lenguaje causal con codificador de visión que acepta tanto texto como imágenes como entrada y genera texto. Con 4.539.265.536 parámetros reales (4B nominales), se posiciona en la gama compacta de la familia Qwen3.5, lo que lo hace apto para despliegues con recursos moderados.

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina capas de atención lineal (Gated DeltaNet) con capas de atención completa (Gated Attention) en un patrón repetido, además de una FFN con dimensión intermedia de 9216. La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens, lo que lo convierte en una opción interesante para tareas que requieren ventanas de contexto muy largas sin recurrir a modelos de mayor tamaño.

La relevancia de esta ficha radica en que el modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y en que su pipeline multimodal (image-text-to-text) lo sitúa en la categoría de modelos visión-lenguaje compactos. No obstante, al ser un fine-tuning de un modelo base y contar con cero descargas y cero likes en el momento de la consulta, no dispone de documentación propia ni de benchmarks específicos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (Gated DeltaNet) y atención completa (Gated Attention), con codificador de visión |
| Parametros totales | 4.539.265.536 (4B nominales) |
| Parametros activos | no disponible (no se indica que sea MoE en la información del fine-tuning) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible en la ficha del fine-tuning (el modelo base Qwen3.5 declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida de 32 capas con un layout de 8 bloques repetidos, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de FFN y 1 sub-bloque de Gated Attention seguido de FFN. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention emplea 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La dimensión oculta es 2560, la FFN tiene dimensión intermedia 9216 y el embedding de tokens es de 248.320 (con padding), atado a la salida del LM. El modelo incluye entrenamiento con MTP (multi-token prediction) en múltiples pasos.

El modelo base fue entrenado con fusión temprana de tokens multimodales, lo que permite paridad cross-generacional con Qwen3 y supera a los modelos Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual según la model card. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes y distribuciones de tareas progresivamente complejas. No se dispone de información sobre el dataset específico de fine-tuning de lce-v19, ni sobre si el autor aplicó RLHF, DPO u otra técnica de alineación adicional sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto y genera respuestas textuales, con capacidades de razonamiento heredadas del modelo base.
- Comprensión visual: al ser un modelo image-text-to-text, puede describir imágenes, responder preguntas sobre su contenido y realizar tareas de VQA.
- Código y matemáticas: el modelo base Qwen3.5 reporta resultados en benchmarks de código y STEM (ver sección de benchmarks), capacidades que el fine-tuning hereda salvo que el ajuste las haya degradado.
- Soporte de tool calling / function calling: no confirmado explícitamente para este fine-tuning; el modelo base Qwen3.5 está diseñado para agentes y tool use.
- Razonamiento multi-paso y agentes: el modelo base fue entrenado con RL en entornos de agentes; el fine-tuning podría conservar esta capacidad, aunque no está documentado.
- Capacidades multilingües: el modelo base declara 201 idiomas y dialectos; la ficha del fine-tuning no especifica qué idiomas se conservan tras el ajuste.
- Contexto largo: ventana nativa de 262.144 tokens, extensible a 1.010.000, adecuada para documentos extensos y conversaciones multi-turno largas.
- Modo thinking: no disponible en la información proporcionada para este fine-tuning (el modelo base Qwen3.5 incluye variantes con razonamiento, pero no se confirma para lce-v19).

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o artículos científicos de cientos de páginas junto con figuras y tablas, gracias a su contexto nativo de 262.144 tokens, extrayendo información y respondiendo preguntas sobre el contenido combinado.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas de pantalla, fotos de productos o recibos, y el modelo responde con contexto largo sin perder el hilo de la conversación.
- Descripción y moderación de contenido visual: generación de descripciones automáticas de imágenes para accesibilidad o para pipelines de moderación, aprovechando el codificador de visión y la generación de texto del modelo.
- Asistente de código con capturas de pantalla: el modelo puede recibir una imagen de un error de compilación o de un fragmento de código y generar una explicación o corrección, integrándose en herramientas de desarrollo.
- Procesamiento de documentación técnica con diagramas: análisis de manuales de ingeniería, planos o diagramas de arquitectura de software, combinando la comprensión visual con el razonamiento textual para responder consultas técnicas.
- Extracción de información estructurada de facturas y formularios: dado que acepta imágenes y texto, puede transcribir y estructurar datos de documentos escaneados, siempre que se valide la salida por el riesgo de alucinación.
- Investigación académica asistida: resumen y comparación de múltiples papers con figuras, usando la ventana de contexto extendida para mantener varios documentos en memoria simultáneamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para el fine-tuning lce-v19 en la información disponible. El modelo base Qwen3.5-4B reporta los siguientes resultados en la model card (se incluyen como referencia del base, no del fine-tuning):

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|---|
| MMLU-Pro | 79,1 | 82,5 | 80,9 | 74,8 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Los datos de MMLU-Redux para Qwen3.5-4B no aparecen completos en el extracto proporcionado. No se dispone de resultados de HumanEval, GSM8K ni otros benchmarks para el fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,1 GB solo para pesos (4.539 M parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para contexto moderado.
- VRAM en cuantización de 8 bits: alrededor de 4,5-5 GB para pesos, más overhead; cabe en GPUs consumer de 8 GB con contexto limitado.
- VRAM en cuantización de 4 bits: alrededor de 2,5-3 GB para pesos; cabe en GPUs consumer de 6-8 GB, aunque el contexto largo incrementa el uso de KV cache.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegues de producción con contexto largo; RTX 4090 (24 GB) para inferencia en FP16 con contexto extendido; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU consumer: sí, en cuantizaciones de 8 o 4 bits en GPUs de 8 GB o más; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM, SGLang, KTransformers (según la model card del base); llama.cpp/Ollama no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles; la arquitectura híbrida con atención lineal está diseñada para alto throughput y baja latencia según el autor del base, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| lce-v19 (Qwen3.5-4B fine-tune) | 4,5B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí (image-text-to-text) | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí | Hugging Face, Qwen Chat |
| Qwen3.5-9B | 9B | no disponible en el extracto | Apache 2.0 (presumible) | Sí | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card del base. No se dispone de datos de rendimiento del fine-tuning lce-v19 para comparar directamente con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados para este fine-tuning; el modelo base puede heredar sesgos de sus datos de entrenamiento, pero no se aporta información específica.
- Riesgo de alucinación: presente en todos los modelos generativos; en tareas de extracción de información visual o documental conviene validar las salidas con verificación externa.
- Limitaciones de contexto o idioma: aunque el base declara 201 idiomas, el fine-tuning no especifica qué idiomas conserva; el contexto largo puede degradar la calidad en los extremos de la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se detectan restricciones adicionales en la información disponible.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, sin documentación propia ni benchmarks del fine-tuning; se recomienda evaluarlo exhaustivamente antes de desplegarlo en producción.
- Al ser un fine-tuning de un modelo base (no de la variante post-entrenada), es posible que no incluya las capacidades de alineación conversacional completas del modelo Qwen3.5-4B post-entrenado.
- No se dispone de información sobre el dataset de fine-tuning, lo que impide evaluar posibles sobreajustes o sesgos introducidos por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhing/lce-v19
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
