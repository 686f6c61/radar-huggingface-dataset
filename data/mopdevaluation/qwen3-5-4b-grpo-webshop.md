# mopdEvaluation/Qwen3.5-4B-GRPO-WebShop

## Resumen

Qwen3.5-4B-GRPO-WebShop es un ajuste fino del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario mopdEvaluation. El nombre indica que se ha entrenado con GRPO (Group Relative Policy Optimization) sobre el entorno WebShop, un benchmark de compras web interactivas, lo que sugiere una especialización en tareas de agente con interacción multi-turno y uso de herramientas. El modelo conserva la arquitectura y capacidades del Qwen3.5-4B original, pero no se ha publicado documentación específica sobre el proceso de ajuste ni sobre los resultados obtenidos.

El modelo base Qwen3.5-4B es un modelo causal con codificador visual, de 4.000 millones de parámetros, con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y Gated Attention (atención completa), junto con una red feed-forward de tipo Mixture-of-Experts dispersa. Dispone de una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, y soporte para 201 idiomas según la model card del modelo base.

La relevancia de esta ficha radica en que se trata de un modelo multimodal (image-text-to-text) de pequeño tamaño, licencia Apache 2.0 y orientado a tareas de agente, lo que lo hace atractivo para despliegues en entornos con recursos limitados. Sin embargo, la ausencia de documentación propia del ajuste y de resultados de benchmarks específicos limita la evaluación rigurosa de su rendimiento real en WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador visual; híbrida Gated DeltaNet + Gated Attention, FFN con MoE disperso |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (el modelo base declara MoE disperso, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización vía transformers/vLLM, pero sin formatos publicados) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base; no se detalla para el ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimensión oculta es 2560, con 32 cabezas de atención lineal para V y 16 para QK en Gated DeltaNet (dimensión de cabeza 128), y 16 cabezas de atención para Q y 4 para KV en Gated Attention (dimensión de cabeza 256, RoPE de 64 dimensiones). La FFN tiene dimensión intermedia 9216 y el modelo incorpora MTP (multi-token prediction) entrenado con múltiples pasos. El vocabulario es de 248.320 tokens (con padding), atado a la salida del LM.

El ajuste específico Qwen3.5-4B-GRPO-WebShop se ha realizado mediante GRPO sobre el entorno WebShop, según indica el nombre del repositorio. No se dispone de información publicada sobre el número de pasos de entrenamiento, la composición del dataset, hiperparámetros de RL ni si hubo fases adicionales de SFT o DPO. La model card del repositorio es una copia de la del modelo base y no documenta el proceso de ajuste ni los datos utilizados.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el modelo acepta entradas de imagen y texto, y genera respuestas textuales.
- Razonamiento y conocimiento general: hereda las capacidades del Qwen3.5-4B en MMLU-Pro y MMLU-Redux, con puntuaciones de 79,1 y superiores en la tabla publicada por el autor del modelo base.
- Codificación y matemáticas: el modelo base declara paridad con Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Soporte de tool calling y function calling: no documentado explícitamente para este ajuste, aunque el modelo base está orientado a agentes.
- Soporte de agentes y razonamiento multi-paso: el ajuste con GRPO sobre WebShop sugiere especialización en interacción multi-turno con entorno y uso de herramientas.
- Capacidades multilingües: 201 idiomas y dialectos según la model card del modelo base.
- Capacidades especiales: etiquetas think (modo de razonamiento) en el modelo base; no se confirma su conservación tras el ajuste.
- Compatibilidad de despliegue: transformers, vLLM, SGLang, KTransformers según la model card del modelo base.

## Casos de uso

- Agentes de compra automatizada: el ajuste sobre WebShop sugiere que el modelo puede gestionar interacciones multi-turno con un entorno web, seleccionar productos, comparar precios y completar compras simuladas. Es adecuado por su entrenamiento específico en ese entorno y su ventana de contexto amplia.
- Automatización de tareas de navegación web: el modelo puede integrarse en pipelines de agentes que requieran interpretar instrucciones en lenguaje natural y ejecutar acciones sobre una interfaz web, gracias a su capacidad de razonamiento multi-paso.
- Asistencia multimodal en atención al cliente: al aceptar entradas de imagen y texto, puede procesar capturas de pantalla o imágenes de productos junto con consultas textuales, y responder con contexto largo.
- Generación de código en producción: hereda las capacidades de código del Qwen3.5-4B y puede integrarse en pipelines de CI/CD para sugerencias, revisión o generación de parches, aunque no se ha validado específicamente tras el ajuste.
- Análisis de documentos con imágenes: su ventana de 262.144 tokens permite procesar documentos extensos con figuras y tablas, extrayendo información y respondiendo preguntas sobre el contenido.
- Prototipado de agentes en investigación: al ser un modelo pequeño (4,66 B) con licencia Apache 2.0, es adecuado para experimentación académica en entornos con recursos limitados y para reproducir experimentos de RL con GRPO.
- Despliegue en entornos con GPU de consumo: su tamaño permite inferencia en GPUs de gama alta para consumo, lo que facilita pruebas locales de agentes multimodales.

## Benchmarks y rendimiento

La model card del repositorio incluye la tabla de benchmarks del modelo base Qwen3.5-4B, no del ajuste GRPO-WebShop. Se reproduce a continuación la información disponible para el modelo base en las métricas incluidas en la información proporcionada:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks específicos del ajuste Qwen3.5-4B-GRPO-WebShop en la información disponible. Los datos de la tabla corresponden al modelo base y no deben atribuirse al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de aproximadamente 9,3 GB en el repositorio, la inferencia en precisión completa (BF16) requiere alrededor de 10-12 GB de VRAM, incluyendo overhead de activaciones y caché KV. Con cuantización a 8 bits, se estima en 6-7 GB; a 4 bits, en 3-4 GB, aunque no se han publicado formatos cuantizados oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB para despliegues de producción con contexto largo; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantización, y potencialmente en GPUs de 12 GB con cuantización agresiva.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers según la model card del modelo base; llama.cpp y Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida con Gated DeltaNet y MoE disperso está diseñada para alto throughput y baja latencia, pero no se han publicado cifras concretas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-WebShop | 4,66 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí (image-text-to-text) | Hugging Face |
| Qwen3.5-4B (base) | 4 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí | Hugging Face |
| Qwen3.5-9B | 9 B (aprox.) | 262.144 (ext. 1.010.000) | Apache 2.0 | Sí | Hugging Face |
| GPT-OSS-20B | 20 B (aprox.) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la información proporcionada. No se dispone de datos de rendimiento específicos del ajuste GRPO-WebShop para comparar con alternativas en la misma tarea (agentes WebShop). El modelo base Qwen3.5-4B muestra un rendimiento en MMLU-Pro de 79,1, inferior al Qwen3.5-9B (82,5) y al Qwen3-Next-80B-A3B-Thinking (82,7), pero superior al GPT-OSS-20B (74,8).

## Limitaciones y advertencias

- Ausencia de documentación del ajuste: la model card del repositorio es una copia de la del modelo base y no describe el proceso GRPO, los datos de entrenamiento ni los resultados obtenidos. No es posible verificar la calidad del ajuste.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa o inventar acciones en entornos de agente, especialmente en tareas de compra donde los datos deben ser precisos.
- Sesgos conocidos: no documentados para este ajuste. El modelo base puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Limitaciones de contexto: aunque la ventana nativa es de 262.144 tokens, el rendimiento en contextos muy largos no está validado para este ajuste. La extensión a 1.010.000 tokens puede degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia Apache 2.0 según el enlace proporcionado; se recomienda revisar los términos del modelo base.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, lo que sugiere que no ha sido validado por la comunidad. No se han publicado evaluaciones independientes.
- Idiomas: aunque el modelo base declara 201 idiomas, no se ha verificado el soporte multilingüe tras el ajuste GRPO-WebShop, que probablemente se centra en inglés para el entorno WebShop.
- Formato de pesos: solo safetensors; no hay GGUF ni cuantizaciones oficiales publicadas, lo que limita el despliegue en llama.cpp u Ollama sin conversión manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
