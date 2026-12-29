# JasonYANG170/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo base multimodal de tipo causal language model con codificador de visión desarrollado por Alibaba (Qwen), distribuido en Hugging Face y replicado sin cambios por el usuario JasonYANG170 en el repositorio `JasonYANG170/Qwen3.5-2B`. El checkpoint contiene 2.274.069.824 parámetros y una ventana de contexto nativa de 262.144 tokens, lo que lo sitúa en la categoría de modelos pequeños capaces de sostener contextos muy largos.

La arquitectura combina capas de atención lineal (Gated DeltaNet) con capas de atención con compuerta (Gated Attention), un esquema híbrido pensado para reducir el coste de inferencia en secuencias largas. La model card del modelo original declara fusión temprana de tokens multimodales, entrenamiento con refuerzo a escala de entornos multiagente y cobertura de 201 idiomas y dialectos.

Su relevancia práctica radica en el equilibrio entre tamaño (apto para GPU de consumo) y contexto (más de 250.000 tokens), además de una licencia Apache 2.0 permisiva. El propio autor indica que, por su escala, los usos previstos son prototipado, ajuste fino específico e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con codificador de visión: Gated DeltaNet (atención lineal) alternado con Gated Attention; layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 2.274.069.824 (metadatos del Hub); la model card lo denomina "2B" |
| Parametros activos | no disponible (la model card menciona MoE disperso a nivel de familia, pero no detalla parámetros activos para este checkpoint) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en safetensors sin cuantizar; la model card original no lista formatos cuantizados) |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo original); no se detalla la lista por idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura del modelo de lenguaje: dimensión oculta 2048, 24 capas, token embedding de 248.320 entradas con padding, salida LM atada al embedding. En Gated DeltaNet, 16 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; en Gated Attention, 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y dimensión RoPE 64. FFN con dimensión intermedia 6144.

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido que intercala bloques Gated DeltaNet (atención lineal con estado recurrente) y bloques Gated Attention (atención completa con Grouped Query Attention, 8 cabezas Q y 2 KV). Por cada tres bloques DeltaNet con su FFN se introduce un bloque de atención con compuerta; el patrón se repite seis veces hasta completar 24 capas. Este reparto reduce el coste computacional de atención en contextos largos manteniendo capacidad de recuperación exacta en las capas de atención completa. Los bloques DeltaNet usan 16 cabezas lineales para QK y 16 para V con dimensión 128, y RoPE de dimensión 64 en las cabezas de atención completa.

Según la model card original, el entrenamiento se estructura en preentrenamiento y postentrenamiento, con fusión temprana sobre tokens multimodales, RL escalado en entornos multiagente de hasta millones de agentes y una infraestructura asíncrona de RL. El modelo está entrenado con MTP (multi-token prediction) en varios pasos. No se detalla el número exacto de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas concretas de RLHF o DPO más allá del RL general mencionado.

## Capacidades

- Generación de texto conversacional con soporte de contexto de 262.144 tokens.
- Comprensión de imágenes y texto combinados (`image-text-to-text`), con diagrama de fusión temprana de tokens multimodales.
- Razonamiento, matemáticas y generación de código, según los benchmarks reportados por el modelo original.
- Capacidad de agentes y razonamiento de varios pasos (la model card indica entrenamiento con RL en entornos multiagente).
- Cobertura multilingüe de 201 idiomas y dialectos según la model card.
- Entrenamiento con MTP (multi-token prediction), como base para técnicas de decodificación especulativa en despliegues compatibles.
- Aptitud declarada para ajuste fino específico y prototipado.

## Casos de uso

- Prototipado de asistentes multimodales: la ventana de 262.144 tokens permite alimentar al modelo con documentos largos y capturas de pantalla en una sola pasada, útil para explorar interfaces conversacionales sobre PDFs o informes extensos sin troceado.
- Análisis de documentos con imagen y texto: la fusión temprana de tokens multimodales permite describir, resumir y responder preguntas sobre diagramas, gráficos o tablas embebidas, sin etapa separada de OCR seguida de LLM.
- Ajuste fino para dominios verticales: con 2.274 millones de parámetros, el fine-tuning con LoRA o QLoRA cabe en una única GPU de consumo, lo que reduce el coste de adaptación a datasets de dominio específico.
- Agentes de varios pasos con memoria larga: los 262.144 tokens permiten mantener historial de herramienta y contexto de proyecto en tareas de automatización donde cada paso consulta el estado previo.
- Atención al cliente en varios idiomas: la cobertura declarada de 201 idiomas y dialectos simplifica el despliegue multilingüe con un solo checkpoint, sin modelos auxiliares de traducción.
- Investigación sobre decodificación especulativa: el entrenamiento con MTP hace del checkpoint un candidato natural para tests de decodificación especulativa en vLLM o SGLang, donde se puede medir speedup sin modelo borrador externo.
- Pipelines de generación de código asistida en un solo fichero: el tamaño permite ejecutar el modelo en local o en un endpoint dedicado, con coste por inferencia bajo, para entornos de desarrollo con herramientas en on-premise.

## Benchmarks y rendimiento

Los datos de la model card del modelo original listan resultados parciales. Los disponibles en el modo Instruct (Non-Thinking) son:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |

No se han publicado resultados adicionales de benchmarks en la información disponible (HumanEval, GSM8K, benchmarks multimodales o resultados en modo Thinking no aparecen).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,5 GB (2,274 miles de millones de parámetros × 2 bytes + overhead), más activaciones según longitud de secuencia.
- En cuantización de 8 bits: alrededor de 2,5-3 GB; en cuantización de 4 bits, alrededor de 1,5-2 GB, aunque la model card original no detalla cuantizaciones oficiales del checkpoint.
- GPU recomendadas para inferencia cómoda: NVIDIA A100 40 GB, H100 u H200 para despliegues con muchas secuencias concurrentes; L40S o A10G para cargas medias.
- GPU de consumo: cabe en cualquier GPU con al menos 8 GB de VRAM (RTX 3060/4060 y superiores) y con 4 bits también en GPUs de 6 GB; una RTX 4090 ejecuta el modelo con amplio margen.
- Opciones de despliegue: Hugging Face Transformers es la librería declarada del repositorio; la model card original indica compatibilidad con Transformers, vLLM, SGLang y KTransformers. No se menciona llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El uso de atención lineal en 18 de las 24 capas debería reducir el coste en contextos largos respecto a un transformer denso equivalente, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento de referencia (MMLU-Pro / MMLU-Redux) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B | 2.274 M | 262.144 | Apache 2.0 | 55,3 / 69,2 | Hugging Face (este repo y checkpoint upstream) |
| Qwen3-1.7B | 1,7 B (aprox., no detallado) | no disponible | Apache 2.0 (no detallado en la información proporcionada) | 40,2 / 64,4 | Hugging Face (Qwen) |
| Qwen3-4B-2507 | 4 B (aprox., no detallado) | no disponible | Apache 2.0 (no detallado) | 69,6 / 84,2 | Hugging Face (Qwen) |
| Qwen3.5-0.8B | 0,8 B (aprox., no detallado) | no disponible | no disponible | 29,7 / 48,5 | Hugging Face (Qwen) |

Respecto a sus vecinos directos, Qwen3.5-2B supera a Qwen3-1.7B en MMLU-Pro (+15,1 puntos) y MMLU-Redux (+4,8), pero queda por debajo de Qwen3-4B-2507 (-14,3 y -15,0 respectivamente) a cambio de casi la mitad de parámetros. Frente a Qwen3.5-0.8B la ventaja es muy amplia (casi el doble en ambos benchmarks).

## Limitaciones y advertencias

- Repositorio espejo: `JasonYANG170/Qwen3.5-2B` es una copia sin modificaciones del checkpoint `Qwen/Qwen3.5-2B`; no añade ajuste fino ni garantía de mantenimiento por parte del usuario del Hub. Los metadatos indican 0 descargas y 0 likes, lo que reduce la trazabilidad reciente.
- La model card advierte que, por su escala, el uso previsto es prototipado, ajuste fino específico e investigación, no producción de alta exigencia.
- Sesgos: no se han publicado análisis de sesgos en la información disponible; un modelo preentrenado sobre datos web multilingües hereda los sesgos de su corpus.
- Alucinación: no se documenta tasa de alucinación ni estrategias de mitigación para el checkpoint.
- Idiomas: se declaran 201 idiomas, pero no se verifica con benchmarks por idioma, por lo que el rendimiento en lenguas minoritarias es incierto.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, salvo las obligaciones estándar de atribución y aviso de cambios.
- No se detallan cuantizaciones oficiales ni formato GGUF; para despliegue ligero habrá que derivar cuantizaciones propias.
- Los benchmarks disponibles en la model card son parciales (solo dos filas de la tabla completa) y no cubren tareas multimodal, código ni matemáticas.
- Los resultados en modo Thinking no se publican en este repositorio; no se pueden verificar mejoras derivadas de Razonamiento Extendido.

## Enlaces

- Repositorio Hugging Face de este checkpoint: https://huggingface.co/JasonYANG170/Qwen3.5-2B
- Checkpoint original: https://huggingface.co/Qwen/Qwen3.5-2B (versión concreta: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc)
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Librería Transformers: https://huggingface.co/docs/transformers/index
