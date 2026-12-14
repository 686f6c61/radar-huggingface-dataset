# cirus2box/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo de lenguaje causal multimodal (texto e imagen) de 2.274 millones de parámetros desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la réplica publicada por el usuario `cirus2box` en Hugging Face, que redistribuye los pesos del modelo post-entrenado `Qwen/Qwen3.5-2B-Base` bajo licencia Apache 2.0. El modelo integra un codificador de visión y un language model híbrido que combina capas Gated DeltaNet (atención lineal) con capas de atención completa y bloques FFN, lo que reduce el coste de inferencia en contextos largos.

Su relevancia radica en que ofrece una ventana de contexto nativa de 262.144 tokens en un modelo de apenas 2B de parámetros, con soporte multimodal temprano (early fusion) y entrenamiento con MTP (multi-token prediction). Según la model card, Qwen3.5 iguala o supera a Qwen3 en razonamiento, código y agentes, y supera a los modelos Qwen3-VL en tareas de comprensión visual. Está pensado para prototipado, fine-tuning específico y desarrollo sobre hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible (no se indica si es MoE en los metadatos; la model card menciona "sparse Mixture-of-Experts" en las highlights, pero no detalla activos) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas en la información proporcionada) |
| Idiomas soportados | 201 idiomas y dialectos según la model card; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, KTransformers |

Otros datos técnicos de la model card: hidden dimension 2048, 24 capas, layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), embedding de 248.320 tokens (padded), FFN intermedio de 6144, 16 cabezas de atención lineal (V y QK) con dimensión 128, 8 cabezas Q y 2 KV con dimensión 256 en Gated Attention, RoPE dim 64, LM output atado al embedding, MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo es un transformer causal híbrido con codificador de visión acoplado mediante early fusion sobre tokens multimodales. La columna vertebral alterna bloques Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión 128) y bloques de Gated Attention clásica (8 cabezas Q, 2 KV, dimensión 256, RoPE de 64), intercalados con FFN de dimensión intermedia 6144. Este diseño busca alto throughput y baja latencia en inferencia, especialmente con contextos muy largos, al sustituir parte de la atención cuadrática por atención lineal.

El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL escalado a entornos de millones de agentes y distribuciones de tareas progresivamente complejas, según la model card. Se entrenó con MTP (multi-token prediction) en varios pasos, lo que habilita decodificación especulativa nativa. La model card menciona además "near-100% multimodal training efficiency" y frameworks de RL asíncronos para orquestación de entornos. No se detallan el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo instruct (non-thinking) y, presumiblemente, modo thinking con etiquetas think (la model card menciona MTP y modos, aunque no detalla el formato exacto).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con early fusion multimodal.
- Razonamiento matemático y de sentido común (evaluado en MMLU-Pro, MMLU-Redux, C-Eval).
- Generación de código y tareas de agentes, según las highlights de Qwen3.5.
- Soporte multilingüe amplio: 201 idiomas y dialectos declarados.
- Compatibilidad con tool calling / function calling: no confirmado explícitamente en la información proporcionada, aunque el pipeline conversacional y el entrenamiento con RL de agentes lo sugieren.
- Capacidades de agente y razonamiento multi-paso: mencionadas en las highlights ("agents", "million-agent environments").
- Decodificación especulativa mediante MTP multi-step.

## Casos de uso

- Prototipado rápido de asistentes multimodales: con 2B de parámetros y contexto de 262.144 tokens, se puede desplegar en una sola GPU consumer para probar flujos de pregunta-respuesta sobre documentos largos e imágenes sin infraestructura dedicada.
- Fine-tuning específico de dominio: el tamaño reducido y la licencia Apache 2.0 permiten ajustar el modelo sobre datasets propios (por ejemplo, atención al cliente o documentación técnica) en una RTX 4090 o A100 con técnicas de LoRA/QLoRA.
- Análisis de documentos extensos con imágenes: la ventana de 262.144 tokens permite procesar informes, contratos o manuales completos junto con capturas o diagramas en una sola pasada.
- Agentes de automatización multi-paso: el entrenamiento con RL en entornos de agentes y el soporte de MTP lo hacen adecuado para orquestar llamadas a herramientas en pipelines de automatización, aunque el tool calling debe validarse empíricamente.
- Generación y revisión de código en entornos de desarrollo: las highlights reportan paridad con Qwen3 en código; puede integrarse en asistentes de IDE o revisión de PRs, con la cautela de que no hay benchmarks de código publicados en la información disponible.
- Investigación en arquitecturas híbridas: al combinar Gated DeltaNet y Gated Attention, es un banco de pruebas útil para estudiar el equilibrio entre atención lineal y completa en modelos pequeños.
- Despliegue multilingüe de bajo coste: con 201 idiomas declarados, sirve para chatbots o clasificación de texto en mercados con muchos idiomas sin multiplicar el coste de inferencia.
- Evaluación de cuantizaciones y despliegue en edge: el tamaño de 4,6 GB en safetensors permite experimentar con cuantizaciones a 4/8 bits en GPUs de 8-16 GB, aunque las cuantizaciones oficiales no están listadas.

## Benchmarks y rendimiento

Datos de la model card (modo Instruct, non-thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | 84.2 | 64.4 | 69.2 | 48.5 |
| C-Eval | 80.2 | 61.0 | 65.2 | 46.4 |

La model card está truncada en la información proporcionada, por lo que no se dispone de resultados de HumanEval, GSM8K, benchmarks de visión ni del modo thinking. No se han publicado en la información disponible más resultados de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,5-5 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 262.144 tokens el KV cache crece de forma significativa (la arquitectura híbrida con Gated DeltaNet reduce parte de ese coste frente a atención completa).
- Cuantización a 8 bits: ~2,3-3 GB de pesos; a 4 bits: ~1,2-1,5 GB, aunque no hay cuantizaciones oficiales listadas.
- GPU recomendadas: A100/H100 para producción con contexto largo; RTX 4090 (24 GB) para fine-tuning y desarrollo; cabe en GPUs consumer de 8-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) en cuantización o con contexto reducido.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card); llama.cpp/Ollama no confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles. La model card destaca "high-throughput inference with minimal latency" gracias a la arquitectura híbrida, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | MMLU-Pro (non-thinking) | MMLU-Redux | C-Eval |
|---|---|---|---|---|---|---|
| Qwen3.5-2B | 2B | 262.144 | Apache 2.0 | 55.3 | 69.2 | 65.2 |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 | 69.6 | 84.2 | 80.2 |
| Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 | 40.2 | 64.4 | 61.0 |
| Qwen3.5-0.8B | 0.8B | no disponible | Apache 2.0 | 29.7 | 48.5 | 46.4 |

Frente a Qwen3-4B-2507, el modelo de 2B queda por debajo en los tres benchmarks, pero con la mitad de parámetros y contexto nativo muy superior (262.144 tokens, frente a un contexto no especificado en la información disponible). Frente a Qwen3-1.7B, Qwen3.5-2B supera claramente en MMLU-Pro (55.3 vs 40.2) y C-Eval (65.2 vs 61.0), y también en MMLU-Redux (69.2 vs 64.4). La ventaja principal de Qwen3.5-2B es la multimodalidad y la ventana de contexto, no recogidas en esta tabla comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; como todo modelo entrenado con datos web, es esperable sesgo lingüístico y cultural, pero no hay evidencia específica.
- Riesgo de alucinación: no cuantificado; en un modelo de 2B el riesgo es mayor que en modelos de mayor tamaño, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: aunque declara 262.144 tokens y 201 idiomas, no se especifica el rendimiento efectivo en el extremo del contexto ni la calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; la licencia enlazada apunta al repositorio oficial de Qwen.
- Caveat de producción: esta réplica (`cirus2box/Qwen3.5-2B`) tiene 0 descargas y 0 likes, y fue creada el 2026-12-14; conviene verificar la integridad de los pesos frente al repositorio oficial `Qwen/Qwen3.5-2B-Base` antes de usarla en producción.
- La model card indica que, por su escala, los casos de uso previstos son prototipado, fine-tuning específico e investigación; no está pensada como modelo de producción de alta exigencia.
- No se dispone de información sobre cuantizaciones oficiales, tool calling verificado ni benchmarks de código o visión en la información proporcionada.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/cirus2box/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
