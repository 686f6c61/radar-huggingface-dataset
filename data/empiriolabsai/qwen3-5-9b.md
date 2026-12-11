# empiriolabsai/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo fundacional multimodal (texto e imagen) de 9.653 millones de parámetros desarrollado por Qwen (Alibaba). Esta ficha concreta, publicada por el usuario `empiriolabsai`, es un espejo (mirror) sin modificaciones del repositorio oficial `Qwen/Qwen3.5-9B`, con todos los ficheros idénticos en nombre, tamaño y SHA-256. Resuelve la necesidad de un modelo de tamaño medio (9B) con capacidades de visión, razonamiento, código y agentes, manteniendo una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

La arquitectura es un híbrido eficiente que combina Gated Delta Networks (atención lineal) con atención con compuertas, organizado en 32 capas con un patrón de 8 bloques de 4 capas cada uno. Incorpora un entrenamiento con fusión temprana de tokens multimodales, lo que le permite alcanzar paridad con la generación Qwen3 y superar a los modelos Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual. Su relevancia actual radica en ofrecer capacidades multimodales y de agente en un tamaño desplegable en hardware de gama alta consumer, con licencia Apache 2.0.

El modelo soporta 201 idiomas y dialectos, está entrenado con RL a escala de millones de entornos de agentes y emplea predicción multi-token (MTP). Se distribuye en formato safetensors para transformers, con compatibilidad declarada con vLLM, SGLang y KTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 9.653.104.368 (9B) |
| Parametros activos | no disponible (no se declara como MoE en la información; la model card menciona "sparse Mixture-of-Experts" a nivel de familia, sin detalle para esta variante) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar) |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo tiene 32 capas con dimensión oculta de 4096, embedding de tokens de 248.320 (con padding) y salida LM del mismo tamaño. El layout oculto es de 8 bloques, cada uno compuesto por 3 sub-bloques de (Gated DeltaNet → FFN) seguidos de 1 sub-bloque de (Gated Attention → FFN). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La FFN tiene dimensión intermedia de 12288.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, lo que logra una eficiencia de entrenamiento multimodal cercana al 100% respecto al entrenamiento solo de texto. Incorpora RL escalado a millones de entornos de agentes con distribuciones de tareas progresivamente complejas, y un framework de RL asíncrono para orquestación de entornos a gran escala. El modelo está entrenado con predicción multi-token (MTP) en varios pasos. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se usó RLHF o DPO de forma explícita.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen) con paridad respecto a Qwen3 y superación de Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Comprensión de imágenes mediante vision encoder integrado (pipeline image-text-to-text).
- Generación de código y matemáticas (evaluado en MMLU-Pro y otras suites de conocimiento y STEM).
- Soporte de tool calling / function calling (implícito en las capacidades de agente declaradas).
- Soporte de agentes y razonamiento multi-paso, entrenado con RL sobre entornos de agentes.
- Capacidades multilingües amplias: 201 idiomas y dialectos.
- Predicción multi-token (MTP) para decodificación eficiente.
- Modo thinking: la model card referencia modelos de la familia con sufijo "Thinking"; para esta variante concreta no se detalla explícitamente, por lo que se considera no confirmado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos, manteniendo el hilo de la conversación y el historial de tickets sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y autocompletado en IDE, con contexto suficiente para incluir repositorios completos de tamaño medio.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto, útil en extracción de datos de facturas o informes.
- Agentes autónomos multi-paso: su entrenamiento con RL sobre entornos de agentes lo hace adecuado para orquestación de tareas que requieren planificación, uso de herramientas y verificación de resultados.
- Asistentes multilingües: con 201 idiomas soportados, puede desplegarse en atención al cliente o soporte técnico en mercados regionales sin modelos adicionales.
- Razonamiento sobre bases de código y documentación técnica: la ventana extensible hasta 1.010.000 tokens permite ingerir documentación extensa o varios ficheros de un proyecto para responder preguntas de arquitectura.
- Investigación y prototipado multimodal: tamaño de 9B desplegable en una sola GPU de gama alta, adecuado para experimentación académica con visión y lenguaje.

## Benchmarks y rendimiento

Datos de la model card para la sección de conocimiento y STEM (MMLU-Pro y MMLU-Redux; el resto de la tabla no está completo en la información proporcionada):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | no disponible (dato truncado) | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de resultados de benchmarks (código, matemáticas, agentes, visión) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 9B en precisión original (probablemente bf16), se requieren aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 24 GB para contexto corto.
- Cuantización: no se publican cuantizaciones oficiales en este repo; para reducir VRAM habría que generar GGUF/AWQ/GPTQ por cuenta propia (no disponible en la información).
- GPU recomendadas: A100 40GB/80GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto limitado o cuantizado.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) con contexto reducido o cuantización; en GPUs de 16 GB requeriría cuantización a 8 bits o inferior.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (declarados compatibles en la model card); llama.cpp/Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face (mirror y original) |
| Qwen3.5-4B | 4B | no disponible | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 80,8 | no disponible | no disponible |

Qwen3.5-9B supera en MMLU-Pro a GPT-OSS-120B (82,5 frente a 80,8) con un tamaño muy inferior, y queda por encima de Qwen3-30BA3B-Thinking-2507 (80,9) y de su variante menor Qwen3.5-4B (79,1). Solo Qwen3-Next-80B-A3B-Thinking lo supera ligeramente (82,7).

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; la cobertura de 201 idiomas no garantiza calidad homogénea en todos ellos.
- La variante "Thinking" no está confirmada para este checkpoint concreto; el comportamiento de razonamiento puede diferir del de los modelos con ese sufijo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia original del repositorio Qwen.
- Este repositorio es un mirror sin modificaciones; no hay garantía de mantenimiento, actualizaciones ni soporte por parte de `empiriolabsai`.
- El contexto extensible hasta 1.010.000 tokens puede degradar la calidad y aumentar mucho el consumo de memoria; no se documentan resultados a esa longitud.
- No se publican cuantizaciones oficiales ni datos de latencia/throughput, lo que complica la planificación de producción.
- El dato de parámetros activos no está disponible, lo que impide confirmar si esta variante concreta usa MoE disperso pese a la mención genérica en la model card.

## Enlaces

- Repositorio mirror: https://huggingface.co/empiriolabsai/Qwen3.5-9B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
