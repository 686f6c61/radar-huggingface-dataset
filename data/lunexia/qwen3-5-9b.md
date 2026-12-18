# lunexia/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje multimodal de tipo causal con codificador de visión, desarrollado por Qwen (Alibaba) y publicado en el repositorio `lunexia/Qwen3.5-9B` como un fine-tune del modelo base `Qwen/Qwen3.5-9B-Base`. Resuelve tareas de generación de texto, razonamiento, código y comprensión visual dentro de una única arquitectura de fusión temprana de tokens multimodales, con 9.653.104.368 parámetros totales según los metadatos del Hub.

Su relevancia actual reside en la combinación de una arquitectura híbrida eficiente (Gated Delta Networks con atención lineal y atención con compuerta, más capas FFN) con una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens según la model card. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con Transformers, vLLM, SGLang y KTransformers, lo que facilita su despliegue en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 9.653.104.368 (9B según la model card) |
| Parametros activos | no disponible (la model card indica 9B; no se detalla configuración MoE activa para esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida con un layout de 32 capas organizado como 8 bloques de `(3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 4096, la dimensión intermedia de la FFN es 12288 y el vocabulario tiene 248.320 entradas (con padding). Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

Según la model card, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, y un escalado de reinforcement learning sobre entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La model card menciona una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto y frameworks asíncronos de RL. No se detallan el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural.
- Comprensión visual (pipeline `image-text-to-text`), con codificador de visión integrado.
- Generación y razonamiento sobre código.
- Razonamiento matemático y tareas STEM.
- Capacidades de agentes y razonamiento multi-paso, respaldadas por el entrenamiento con RL en entornos multiagente.
- Soporte multilingüe amplio: 201 idiomas y dialectos según la model card.
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers para despliegue.
- No se especifica en la información disponible el soporte explícito de tool calling/function calling ni de etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a su ventana nativa de 262.144 tokens, lo que permite arrastrar historial extenso y documentos de referencia sin truncar.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con preguntas textuales para extracción de información estructurada.
- Generación de código en pipelines de CI/CD: su capacidad de razonamiento sobre código y su compatibilidad con vLLM/SGLang permiten integrarlo como servicio de revisión, generación de tests o explicación de diffs.
- Asistentes de investigación técnica: la combinación de razonamiento STEM y contexto extensible hasta 1.010.000 tokens lo hace adecuado para resumir y responder preguntas sobre papers y documentación larga.
- Agentes autónomos multi-paso: el entrenamiento con RL en entornos multiagente y el soporte de MTP favorecen la orquestación de tareas encadenadas con baja latencia.
- Despliegue multilingüe global: con 201 idiomas y dialectos, es apto para productos con audiencia internacional que requieran un único modelo para múltiples mercados.
- Procesamiento por lotes de alto rendimiento: la arquitectura híbrida con atención lineal reduce el coste computacional en secuencias largas, útil para ingesta y clasificación masiva de documentos.

## Benchmarks y rendimiento

Resultados de la model card del modelo base (categoría Language, Knowledge & STEM):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible | no disponible |

La model card original incluye una tabla más extensa con otras categorías y benchmarks, pero en la información proporcionada solo se muestran completos los valores de MMLU-Pro y parcialmente los de MMLU-Redux. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni benchmarks de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653.104.368 parámetros, en FP16/BF16 se requieren aproximadamente 19,3 GB de pesos (coherente con el tamaño del repo de 19,3 GB), más overhead de KV cache y activaciones; en cuantizaciones de 8 bits se situaría alrededor de 10-11 GB y en 4 bits alrededor de 5-6 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, H200 para despliegue en producción con contexto largo; para contexto de 262.144 tokens la KV cache es el factor dominante y exige GPUs de alta memoria.
- GPU de consumo: el modelo en BF16 no cabe en GPUs de 24 GB como la RTX 4090 sin cuantización; con cuantización de 4-8 bits podría ejecutarse en RTX 4090 o RTX 3090, aunque con contexto reducido.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers, según la model card. No se menciona soporte explícito de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | 82.5 | Apache 2.0 | Hugging Face (este repo) |
| Qwen3.5-4B | 4B | no disponible | 79.1 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74.8 | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 80.8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE A3B) | no disponible | 80.9 | no disponible | Hugging Face |
| Qwen3-Next-80B-A3B-Thinking | 80B (MoE A3B) | no disponible | 82.7 | no disponible | Hugging Face |

Qwen3.5-9B supera en MMLU-Pro a GPT-OSS-20B (82,5 frente a 74,8), a GPT-OSS-120B (80,8) y a Qwen3-30BA3B-Thinking-2507 (80,9), y queda a 0,2 puntos de Qwen3-Next-80B-A3B-Thinking, con un tamaño de parámetros notablemente menor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al cubrir 201 idiomas, es esperable un rendimiento desigual entre idiomas de altos y bajos recursos.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto e idioma: aunque el contexto nativo es de 262.144 tokens, el rendimiento efectivo en ventanas muy largas no está cuantificado en la información disponible; la cobertura de 201 idiomas no garantiza calidad homogénea.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el fine-tune conserva la licencia Apache 2.0 del modelo base.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-18, por lo que carece de validación comunitaria; es un fine-tune de terceros (`lunexia`) sobre el modelo base de Qwen y no se documentan los datos ni el procedimiento de ajuste. El tamaño del repo (19,3 GB) implica costes de almacenamiento y transferencia relevantes. No se especifican tipos de cuantización soportados ni resultados de benchmarks propios del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/lunexia/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
