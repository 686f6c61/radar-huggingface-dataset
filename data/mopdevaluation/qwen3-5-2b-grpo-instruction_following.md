# mopdEvaluation/Qwen3.5-2B-GRPO-instruction_following

## Resumen

Qwen3.5-2B es un modelo fundacional multimodal de tipo causal con codificador de visión, desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta corresponde a la variante publicada por el usuario `mopdEvaluation` bajo el identificador `Qwen3.5-2B-GRPO-instruction_following`, un ajuste fino del modelo base `Qwen/Qwen3.5-2B-Base` orientado a seguir instrucciones mediante aprendizaje por refuerzo (GRPO). El modelo resuelve tareas de generación de texto e imagen-a-texto en un rango de 2.000 millones de parámetros, lo que lo sitúa en el segmento de modelos pequeños aptos para prototipado, ajuste específico de tareas e investigación.

La arquitectura combina capas de atención lineal (Gated DeltaNet) con capas de atención con compuertas (Gated Attention) en un diseño híbrido de 24 capas, además de una red feed-forward de dimensión intermedia 6144. El contexto nativo alcanza los 262.144 tokens, una cifra muy superior a la de modelos de tamaño comparable. El modelo base declara soporte para 201 idiomas y dialectos, aunque la model card del ajuste publicado no especifica los idiomas efectivamente cubiertos tras el entrenamiento GRPO.

La relevancia de esta variante radica en su especialización en seguimiento de instrucciones mediante refuerzo, un enfoque que el autor original de Qwen3.5 describe como escalable a entornos multiagente. Al estar publicada bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, vLLM y SGLang, resulta directamente desplegable en infraestructura estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se declara configuración MoE en esta variante) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card del ajuste (el modelo base declara 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 24 capas con un patrón de disposición `6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. Las capas Gated DeltaNet emplean 16 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention usan 8 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 2048, la dimensión intermedia de la FFN es 6144 y el embedding de tokens (con padding) es de 248.320, atado a la salida del LM. El modelo incorpora entrenamiento con multi-token prediction (MTP) en varios pasos.

El entrenamiento del modelo base incluye preentrenamiento y postentrenamiento con fusión temprana sobre tokens multimodales, lo que según el autor logra paridad con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. El ajuste publicado añade una fase de GRPO (Group Relative Policy Optimization) orientada a seguir instrucciones, aunque la model card no detalla el volumen de datos, la composición del dataset ni los hiperparámetros del entrenamiento por refuerzo.

## Capacidades

- Generación de texto y razonamiento en modo instructivo (no-thinking) y, presumiblemente, con etiquetas think, dado que el modelo base reporta resultados en ambos modos.
- Comprensión de imágenes y tareas imagen-a-texto, gracias al codificador de visión integrado.
- Razonamiento matemático y de sentido común, con resultados reportados en MMLU-Pro, MMLU-Redux y C-Eval para el modelo base.
- Capacidades de código y agentes, según las mejoras declaradas por el autor del modelo base frente a Qwen3-VL.
- Soporte multilingüe amplio en el modelo base (201 idiomas y dialectos), aunque no confirmado para esta variante ajustada.
- Compatibilidad con tool calling y function calling: no confirmada explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el autor del modelo base lo menciona como área de mejora, pero no se detalla para esta variante.
- Capacidad de contexto largo: 262.144 tokens nativos, adecuada para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Prototipado rápido de asistentes conversacionales multimodales: el modelo acepta entradas de imagen y texto y cabe en una GPU de consumo con cuantización, lo que permite iterar sobre prompts y flujos sin infraestructura dedicada.
- Ajuste específico de tareas (task-specific fine-tuning): al ser un modelo de 2B parámetros con licencia Apache 2.0, es viable reentrenarlo con datasets propios de dominio (legal, médico, atención al cliente) sin costes de licencia.
- Extracción de información de documentos con imágenes: su contexto de 262.144 tokens permite procesar facturas, informes o capturas de pantalla junto con instrucciones largas en una sola pasada.
- Evaluación de seguimiento de instrucciones: al estar entrenado con GRPO para instruction following, sirve como banco de pruebas para comparar técnicas de RLHF/GRPO en modelos pequeños.
- Generación de descripciones y respuestas sobre imágenes en aplicaciones de accesibilidad: el pipeline image-text-to-text permite convertir capturas o fotografías en texto descriptivo para lectores de pantalla.
- Investigación en eficiencia de arquitecturas híbridas: el patrón Gated DeltaNet + Gated Attention con atención lineal es un objeto de estudio para medir latencia y throughput frente a transformers densos de tamaño similar.
- Despliegue en entornos con recursos limitados: con 2.274 millones de parámetros y pesos en safetensors, puede servirse con vLLM o SGLang en una sola GPU para tareas de clasificación, resumen o respuesta a preguntas.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Qwen3.5-2B en modo instructivo (no-thinking), según la model card. No se han publicado resultados específicos para la variante GRPO ajustada.

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks específicos para el ajuste GRPO en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16/bf16, los 2.274 millones de parámetros ocupan aproximadamente 4,5 GB; en cuantización de 8 bits, en torno a 2,3 GB; en 4 bits, alrededor de 1,2 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para fp16 sin cuantizar; RTX 3090, RTX 4080 o RTX 4070 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando cuantización de 8 o 4 bits; en fp16 requiere al menos 6-8 GB libres.
- Opciones de despliegue: transformers (librería declarada), vLLM, SGLang y KTransformers, según la model card; llama.cpp y Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | MMLU-Pro (instruct) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (esta variante) | 2,27 B | 262.144 | Apache 2.0 | 55,3 (base) | Hugging Face |
| Qwen3-1.7B | 1,7 B | no disponible | Apache 2.0 | 40,2 | Hugging Face |
| Qwen3-4B-2507 | 4 B | no disponible | Apache 2.0 | 69,6 | Hugging Face |
| Qwen3.5-0.8B | 0,8 B | no disponible | Apache 2.0 | 29,7 | Hugging Face |

La comparativa se limita a la familia Qwen porque la información proporcionada no incluye datos de modelos de otros fabricantes. El contexto de 262.144 tokens de Qwen3.5-2B supera con holgura al de los modelos Qwen3 de tamaño similar, aunque no se dispone de las cifras exactas de contexto de estos últimos.

## Limitaciones y advertencias

- El ajuste GRPO no documenta los datos de entrenamiento, los hiperparámetros ni los idiomas cubiertos, lo que impide evaluar su robustez fuera del dominio de instrucciones.
- El modelo base declara 201 idiomas, pero esta variante no especifica qué idiomas conserva tras el ajuste; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en tareas de razonamiento complejo y matemáticas.
- El modo thinking no está confirmado para esta variante; los benchmarks reportados corresponden al modo no-thinking del modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar la licencia del modelo base original (enlazada en la model card) y las condiciones de los datos de ajuste.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- El tamaño del repo (4,6 GB) es coherente con pesos en fp16, pero no se ofrecen cuantizaciones GGUF ni versiones optimizadas para llama.cpp.
- No se han publicado resultados de benchmarks para el ajuste GRPO, por lo que su rendimiento real en instruction following es desconocido.

## Enlaces

- [Hugging Face: mopdEvaluation/Qwen3.5-2B-GRPO-instruction_following](https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-instruction_following)
- [Modelo base: Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base)
- [Blog de Qwen3.5](https://qwen.ai/blog?id=qwen3.5)
- [Qwen Chat](https://chat.qwen.ai)
- [Licencia Apache 2.0 del modelo base](https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE)
