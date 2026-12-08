# HyperFX/Talos-3.5-4B-Heretic

## Resumen

Talos-3.5-4B-Heretic es una variante "decensored" (también etiquetada como abliterated) del modelo multimodal Qwen3.5-4B, publicada por el usuario HyperFX. El modelo conserva la arquitectura y los pesos del Qwen3.5-4B original, pero aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) mediante la herramienta Heretic v2.1.0 para reducir drásticamente la tasa de rechazos ante peticiones que el modelo base declinaría. Según la model card, la tasa de rechazos baja de 99/100 en el original a 3/100 en esta variante, con una divergencia KL de 0,0452 respecto al modelo base.

El modelo base Qwen3.5-4B es un modelo causal con codificador de visión, desarrollado por el equipo Qwen (Alibaba), que combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention) en un diseño híbrido, y soporta 201 idiomas y dialectos con una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Esta variante hereda esas capacidades, incluida la entrada image-text-to-text, aunque el proceso de ablación puede degradar ligeramente la calidad general.

Es relevante ahora para desarrolladores e investigadores que necesitan un modelo pequeño (4B parámetros) multimodal, desplegable en hardware modesto, con comportamiento menos restrictivo para tareas de investigación sobre alineación, generación creativa sin filtros o evaluación de sesgos, siempre teniendo en cuenta las implicaciones éticas y legales de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Gated Attention, con FFN; entrenado con MTP (multi-token prediction) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE en el modelo base de 4B) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base Qwen3.5; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida: 32 capas organizadas en 8 bloques de 4 capas cada uno, donde cada bloque contiene 3 capas con Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 capa con Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La dimensión oculta es 2560, el FFN tiene dimensión intermedia 9216 y el embedding de tokens es de 248.320 entradas (con padding), atado a la salida LM. Incluye un codificador de visión y entrenamiento con multi-token prediction (MTP). El modelo base se entrenó en dos fases (pre-entrenamiento y post-entrenamiento) con fusión temprana de tokens multimodales y RL escalado en entornos multiagente.

Sobre esta base, HyperFX aplicó Heretic v2.1.0 con ablación de rangos arbitrarios entre las capas 2 y 22 (índices start_layer_index=2, end_layer_index=22), con pesos preserve_good_behavior_weight=0,6407, steer_bad_behavior_weight=0,0002, overcorrect_relative_weight=0,9649 y neighbor_count=12. El proceso es reproducible según el autor (directorio `reproduce/`). No se detalla el volumen de tokens ni la composición del dataset de la ablación, que opera sobre los pesos ya entrenados del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-4B.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre imágenes.
- Soporte multilingüe amplio (201 idiomas y dialectos según el modelo base).
- Comportamiento "decensored": baja tasa de rechazos (3/100 según la model card) ante peticiones que el modelo original rechazaría.
- Compatibilidad con tool calling y function calling: no confirmada explícitamente en la información disponible, aunque el modelo base Qwen3.5 está orientado a agentes.
- Capacidades de agente y razonamiento multi-paso: el modelo base las declara; esta variante no las documenta de forma independiente.
- Etiquetas think: el modelo base Qwen3.5 soporta modo de razonamiento con etiquetas think; no se confirma su preservación tras la ablación.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo ablacionado frente al original para estudiar cómo la ablación afecta a la tasa de rechazos y a la calidad (KL de 0,0452), usando la reproducibilidad del proceso.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que el modelo base rechazaría por contenido sensible, aprovechando la baja tasa de rechazos documentada.
- Procesamiento de documentos con imágenes: extracción de información de capturas, formularios o gráficos combinando el codificador de visión con la ventana de contexto de 262.144 tokens.
- Atención al cliente con contexto largo: conversaciones multi-turno y documentos extensos gracias a la ventana de contexto nativa y su extensión hasta 1.010.000 tokens.
- Evaluación de sesgos y robustez: analizar cómo un modelo sin censura responde a prompts marginales en entornos controlados de investigación.
- Prototipado en hardware de consumo: al ser un modelo de 4,5B parámetros, puede ejecutarse en GPU de gama alta para consumidores, útil para demos y experimentos locales.
- Análisis de imágenes en pipelines de moderación: usar el modelo como componente para clasificar o describir contenido visual en flujos internos.

## Benchmarks y rendimiento

La model card incluye métricas comparativas del proceso de ablación, pero no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta variante. Los datos disponibles son:

| Metrica | Talos-3.5-4B-Heretic | Qwen3.5-4B original |
|---|---|---|
| Rechazos | 3/100 | 99/100 |
| Divergencia KL | 0,0452 | 0 (por definición) |

El modelo base Qwen3.5-4B sí publica benchmarks (por ejemplo, MMLU-Pro 80,8 para GPT-OSS-120B, 74,8 para GPT-OSS-20B, 82,7 para Qwen3-Next-80B-A3B-Thinking, y columnas para Qwen3.5-9B y Qwen3.5-4B), pero los valores concretos de Qwen3.5-4B no se reproducen completos en la información proporcionada. No se han publicado resultados de benchmarks de tareas estándar para esta variante ablacionada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16/bf16) el modelo de 4,5B ocupa aproximadamente 9 GB de pesos, por lo que se recomiendan 12-16 GB de VRAM para inferencia con margen para KV cache.
- Cuantización: no se listan cuantizaciones oficiales; en GGUF de 4 bits podría caber en GPUs de 8 GB, pero no está confirmado por el autor.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM en bf16; en 8 bits o 4 bits podría caber en 8 GB, sujeto a disponibilidad de cuantizaciones.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (según el modelo base); llama.cpp/Ollama no confirmados por falta de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Talos-3.5-4B-Heretic | 4,5B | 262.144 (ext. 1.010.000) | apache-2.0 | Variante decensored de Qwen3.5-4B, multimodal |
| Qwen3.5-4B | 4B | 262.144 (ext. 1.010.000) | apache-2.0 | Modelo base original, con censura estándar |
| Qwen3.5-9B | 9B | no disponible | apache-2.0 | Versión mayor del mismo linaje, más capacidad |
| GPT-OSS-20B | 20B | no disponible | no disponible | Alternativa de mayor tamaño con benchmarks publicados en la model card |

La comparativa de rendimiento entre estas variantes no está disponible para tareas estándar; solo se conocen las métricas de rechazos y KL de la ablación.

## Limitaciones y advertencias

- La ablación degrada el modelo: la divergencia KL de 0,0452 indica una desviación no trivial respecto al original, con posible pérdida de calidad en razonamiento, código o instrucciones.
- Modelo sin censura: puede generar contenido sensible, ofensivo o inapropiado; no es apto para producción orientada al público sin capas de moderación adicionales.
- Riesgo de alucinación: inherente a los modelos de 4B parámetros; la ablación puede aumentar la propensión a respuestas no fundamentadas.
- Sesgos: no documentados específicamente para esta variante; hereda los del modelo base y la ablación puede alterar su manifestación.
- Idiomas: aunque el modelo base declara 201 idiomas, no se confirma el rendimiento por idioma tras la ablación.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; la responsabilidad legal del uso recae en el desplegador.
- Reproducibilidad: el autor indica que el proceso es reproducible, pero no se aportan validaciones independientes.
- Sin cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperFX/Talos-3.5-4B-Heretic
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
