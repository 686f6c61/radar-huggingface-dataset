# HyperFX/Talos_3.5-4B-Heretic

## Resumen

Talos_3.5-4B-Heretic es una versión "decensored" (también etiquetada como uncensored, abliterated) del modelo multimodal Qwen3.5-4B de Alibaba Qwen, publicada por el usuario HyperFX. El modelo conserva la arquitectura y los pesos del original, pero aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.1.0 para reducir drásticamente la tasa de rechazos (refusals) ante peticiones que el modelo base rechazaría. Según la model card, los rechazos pasan de 99/100 en el modelo original a 3/100 en esta versión, con una divergencia KL de 0,0452 respecto al original.

El modelo base Qwen3.5-4B es un modelo causal con codificador de visión, de 4B parámetros, con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y Gated Attention clásica, con 32 capas, dimensión oculta de 2560 y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Soporta entrada de imagen y texto (pipeline image-text-to-text) y está pensado para tareas de razonamiento, código, agentes y comprensión visual.

La relevancia de esta variante es doble: por un lado, ofrece un modelo multimodal de 4B sin filtros de rechazo, útil para investigación sobre alineación y seguridad; por otro, es reproducible, ya que incluye en el directorio `reproduce` los parámetros exactos de la ablación. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention, layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en la ficha del modelo derivado; el modelo base Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer híbrido de 32 capas que intercala bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention clásica (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La FFN tiene dimensión intermedia de 9216, el embedding de tokens es de 248.320 entradas (con padding) y la salida LM está atada al embedding. Incluye entrenamiento con MTP (multi-token prediction) en varios pasos. El codificador de visión permite el pipeline image-text-to-text con fusión temprana de tokens multimodales.

Sobre el entrenamiento del modelo base: Qwen indica pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a texto. No se detalla en la información proporcionada el número de tokens de pre-entrenamiento ni la composición exacta del dataset.

La modificación de esta variante es una ablación de rangos arbitrarios (ARA) aplicada con Heretic v2.1.0 sobre las capas 2 a 22, con los parámetros: `preserve_good_behavior_weight` 0,6407, `steer_bad_behavior_weight` 0,0002, `overcorrect_relative_weight` 0,9649 y `neighbor_count` 12. Esta técnica proyecta fuera de los pesos las direcciones asociadas a comportamientos de rechazo, preservando el resto de capacidades. El proceso es reproducible.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think) heredado de Qwen3.5.
- Comprensión de imágenes y texto combinados (image-text-to-text): descripción, VQA y razonamiento visual.
- Generación de código y matemáticas, con paridad declarada frente a Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento, código, agentes y visión.
- Soporte de tool calling y function calling (heredado del modelo base, orientado a agentes).
- Capacidades de agente y razonamiento multi-paso en entornos orquestados.
- Multilingüe amplio: el modelo base declara 201 idiomas y dialectos.
- Comportamiento "decensored": reduce drásticamente los rechazos ante peticiones que el modelo original denegaría (3/100 frente a 99/100).
- Contexto largo: hasta 262.144 tokens nativos, extensible a ~1M.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo base y esta variante ablacionada para estudiar qué direcciones de activación codifican los rechazos, aprovechando la reproducibilidad del proceso ARA.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa que el modelo base rechazaría por temas sensibles, con control de calidad mediante prompts de sistema.
- Asistente multimodal en local: análisis de imágenes y documentos escaneados con un modelo de 4B que cabe en GPUs de consumo, usando el pipeline image-text-to-text.
- Procesamiento de documentos largos: resumen y extracción de información de contratos o informes de hasta 262.144 tokens gracias al contexto nativo.
- Agentes con tool calling: integración en pipelines de automatización donde el modelo invoca APIs y ejecuta razonamiento multi-paso, con la ventaja de un tamaño reducido para despliegue en edge.
- Evaluación de robustez de salvaguardas: probar sistemas de moderación y clasificadores de contenido frente a un modelo deliberadamente ablacionado para medir su resistencia.
- Desarrollo de prototipos de bajo coste: servir el modelo con vLLM o SGLang en una sola GPU para aplicaciones conversacionales y de visión a pequeña escala.

## Benchmarks y rendimiento

La model card del derivado solo publica métricas de la ablación. Los benchmarks del modelo base Qwen3.5-4B aparecen parcialmente en la información proporcionada (tabla comparativa con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B); solo se incluye el valor de MMLU-Pro para Qwen3.5-4B.

| Metrica | Este modelo | Qwen3.5-4B original |
|---|---|---|
| Refusals (sobre 100) | 3/100 | 99/100 |
| Divergencia KL | 0,0452 | 0 (por definición) |

| Benchmark (modelo base) | Qwen3.5-4B |
|---|---|
| MMLU-Pro | 74,8 |

No se han publicado en la información disponible resultados completos de HumanEval, GSM8K u otros benchmarks para esta variante ablacionada. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: ~9 GB para los pesos (tamaño del repo 9,1 GB), más overhead de activaciones y KV cache; se recomienda 12-16 GB para contexto moderado.
- Cuantización a 8 bits: ~5 GB; a 4 bits: ~2,5-3 GB (no se ofrecen ficheros GGUF en el repo, habría que generarlos).
- GPU recomendadas: A100 40/80 GB o H100 para contexto máximo (1M tokens) y throughput alto; RTX 4090 (24 GB) para FP16 con contexto largo; RTX 3090/4080 (16-24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 y en GPUs de 12 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers (según la model card del base); llama.cpp/Ollama requerirían conversión a GGUF, no incluida.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Talos_3.5-4B-Heretic | 4B | 262.144 (ext. 1M) | Sí | Apache 2.0 | Variante ablacionada, 3/100 refusals |
| Qwen3.5-4B | 4B | 262.144 (ext. 1M) | Sí | Apache 2.0 | Modelo base, 99/100 refusals |
| Qwen3.5-9B | 9B | no disponible | Sí | Apache 2.0 | Mayor tamaño, mejores benchmarks según tabla del base |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | Alternativa de mayor tamaño; MMLU-Pro 74,8 |

La comparación directa con otras variantes "abliterated" de la comunidad no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina filtros de rechazo: el modelo puede generar contenido dañino, ilegal o sexualmente explícito. No es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a modelos de 4B; la ablación puede aumentar la confianza en respuestas incorrectas al reducir la cautela.
- La divergencia KL de 0,0452 indica un cambio medible en la distribución de salida; pueden degradarse capacidades no relacionadas con los rechazos.
- Idiomas soportados no documentados para esta variante; el multilingüismo se hereda del base pero no se ha verificado tras la ablación.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador; conviene revisar las políticas de uso de Qwen.
- No se publican benchmarks completos de la variante, por lo que el impacto de la ablación en código, matemáticas y visión es incierto.
- Tamaño de 4B: menor capacidad de razonamiento profundo que modelos de 20B+; el contexto de 1M es extensible pero no verificado en esta variante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Talos_3.5-4B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
