# mkurman/muse-glimmer-1.5-pruned-9984

## Resumen

Muse-Glimmer-1.5-pruned-9984 es una versión podada y cuantizada del modelo meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicada por el usuario mkurman en Hugging Face. Se trata de un derivado solo de texto que reduce a la mitad la dimensión intermedia de las capas MLP (de 19.968 a 9.984), pasando de unos 29,6B parámetros totales del profesor a 17,49B parámetros, con un checkpoint de 11,77 GB en formato ModelOpt NVFP4.

El objetivo del modelo es comprimir el profesor manteniendo su arquitectura híbrida de atención para contexto largo (1.048.576 tokens, con 39 capas de ventana deslizante SWA-2048 y 13 capas globales NoPE) y su protocolo nativo de chat y herramientas. Para compensar la poda, el autor aplica una tubería de cinco etapas que combina destilación de conocimiento (GKD), destilación con QAT-STE en NVFP4 y aprendizaje por refuerzo verificable (OPD-RLVR).

Es relevante porque demuestra que es posible ejecutar un modelo de la familia de 30B con contexto de 1M tokens en una sola GPU de consumo de 16-24 GB mediante vLLM, a costa de una pérdida medible de calidad en evaluaciones como MMLU o ARC-Challenge. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo sigue siendo un trabajo de la comunidad y no está validado por el autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 52 capas, hidden dim 6.656, 39 capas SWA-2048 (theta 500K) + 13 capas globales NoPE, GQA 32Q/2KV, head_dim 128, FFN SwiGLU |
| Parámetros totales | 17,49B (solo texto; profesor: ~29,6B con ~27,85B de texto y ~1,8B de visión) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 1.048.576 tokens (1M), con max_position_embeddings = 1.048.576 |
| Tipos de cuantización | NVFP4 (ModelOpt), 8-bit; etiquetas nvfp4, qat, modelopt; W4A16 NVFP4 Marlin kernels en vLLM; embeddings y head en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 58,9 GB; checkpoint en disco de 11,77 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 52 capas y dimensión oculta 6.656, con dos tipos de atención intercalados: 39 capas de atención de ventana deslizante de 2.048 tokens (SWA-2048, theta 500K) y 13 capas de atención global sin codificación posicional (NoPE), con GQA 32 cabezas de consulta y 2 de clave/valor y head_dim de 128. La poda reduce únicamente la dimensión intermedia SwiGLU de 19.968 a 9.984 (factor 0,50x), conservando intactas todas las capas, dimensiones ocultas y la topología de atención, lo que preserva el contexto nativo de 1.048.576 tokens.

El entrenamiento se organiza en cinco etapas progresivas: stage0 (poda MLP OBS-Ridge sin backprop ni tokens), stage1 y stage2 (destilación KL Top-24 del profesor con fusión Ridge NVFP4, 1,05M y 3,15M tokens), stage3 (destilación de vocabulario completo, 262K, con QAT-STE sobre una escalera de horizontes NoPE de 32K a 256K y unos 10,3M tokens) y stage4 (GKD on-policy con el profesor de 30B y RL verificable de siete pilares, OPD-RLVR). Los datos de entrenamiento y RL se filtraron con un índice de decontaminación de 13-gramos y coincidencia exacta en cuatro capas frente a once suites de test oficiales. El autor reporta una exportación NVFP4 exacta sin deriva (0.0-drift) mediante QAT-STE con Triton.

## Capacidades

- Generación de texto conversacional en inglés y razonamiento en modo directo y modo pensamiento, según el protocolo nativo del modelo.
- Modo de razonamiento configurable con "Reasoning strength" de 8/32/256/512 mediante el chat_template.jinja nativo (to=self, to=user; sin etiquetas think en crudo).
- Llamada a herramientas nativa con protocolo to=<tool> y etiquetas atem:invoke.
- Capacidad de agentes y razonamiento multi-paso, reforzada en la etapa 4 con RL verificable de siete pilares que incluye ifeval_direct, ifeval_think, mc_direct, science_cot, math_cot, code_verif y atem_tool.
- Razonamiento de contexto largo, hasta 1M tokens, gracias a la arquitectura híbrida SWA y NoPE.
- Ajuste a instrucciones y matemáticas y código verificables, entrenados con los verificadores anteriores.
- No dispone de visión ni audio: el profesor tenía un componente de visión que se elimina en esta variante solo de texto.

## Casos de uso

- Atención al cliente con conversaciones largas: el modelo puede mantener diálogos multi-turno de hasta 1M tokens gracias a la ventana nativa y a la cuantización NVFP4, que deja margen de VRAM para caché KV en FP8 en una GPU de 24 GB.
- Generación de código asistida con llamada a herramientas: el protocolo atem:invoke permite integrar el modelo en editores o pipelines que invocan compiladores, linters o comandos de shell mediante function calling.
- Procesamiento de documentación extensa: resúmenes, extracción de entidades y preguntas sobre corpus de cientos de miles de tokens, apropiado por el contexto de 1M y el entrenamiento en horizontes NoPE largos.
- Agentes automatizados de varios pasos: la etapa de OPD-RLVR entrena directamente verificadores de tool calling y seguimiento de instrucciones, lo que lo hace utilizable en flujos con llamadas encadenadas.
- Evaluación de razonamiento científico y matemático en modo pensamiento: el modo reasoning strength permite ajustar el coste de inferencia según la dificultad de la tarea.
- Despliegue en hardware de consumo para prototipos e investigación: cabe en una RTX 3090 Ti o RTX 4090 con vLLM y permite iterar localmente sobre aplicaciones de largo contexto sin GPUs de centro de datos.
- Servir como base para experimentos de compresión y destilación: las ramas por etapa publicadas permiten reproducir la progresión de calidad frente al profesor de 30B.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto retenido de 1.056 preguntas; la fila de `main` aún figura como "evaluating" en el documento original):

| Métrica | 30B-NVFP4 (profesor) | stage0 | stage1 | stage2 |
|---|---:|---:|---:|---:|
| MMLU (285, 57 materias) | 71,93% | 51,93% | 64,21% | 66,32% |
| ARC-Challenge (293) | 87,03% | 69,62% | 79,xx% *(truncado en la información)* | No disponible |
| K4 (1.056) | No disponible | 43,73% | 48,61% | 51,13% |
| Asst KL vs 30B | — | 1,0024 | 0,7278 | 0,6885 |

En la etapa 3 se reporta K4 de 53,75% (k4-240) y KL de 0,2998 (32K) y 0,0899 (256K). Para la etapa 4 (`main`) no hay cifras de MMLU ni ARC disponibles; el autor cita un "best gated step 40" con sonda de 0,5277 y deja la evaluación K4 como pendiente. El throughput reportado por el autor es de ~296–304 tok/s por lote en una sola RTX 3090 Ti.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 11,77 GB (9,08 GB de cuerpo NVFP4 más embeddings y head en BF16), por lo que la inferencia cabe en 16-24 GB dejando espacio para la caché KV en FP8.
- GPU recomendadas: el autor indica una GPU de consumo de 16 GB a 24 GB, con mediciones en una sola RTX 3090 Ti; también sería apta una RTX 4090 o RTX 4080. Para lotes mayores o contexto cercano a 1M son preferibles tarjetas con más memoria, como A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB en adelante, siempre que la caché KV se configure con cuidado (FP8) para contextos largos.
- Opciones de despliegue: vLLM >= 0.35.0 con kernels Marlin W4A16_NVFP4 (vía principal soportada); no hay mención en la información disponible a soporte GGUF, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: ~296–304 tok/s por lote en 1× RTX 3090 Ti según el autor; no se reportan mediciones de latencia ni de través para otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (profesor) | ~29,6B totales | 1.048.576 | Apache 2.0 | Hugging Face (meta-models) | Checkpoint 17,40 GB; MMLU 71,93%, ARC 87,03%; incluye visión |
| Muse-Glimmer-1.5-pruned-9984 (este modelo) | 17,49B | 1.048.576 | Apache 2.0 | Hugging Face (mkurman) | Checkpoint 11,77 GB; MMLU 66,32% en etapa 2; solo texto |
| Modelos de ~17B con contexto largo (comparativa genérica) | No disponible | No disponible | No disponible | No disponible | No hay datos concretos en la información proporcionada |

## Limitaciones y advertencias

- Pérdida de calidad frente al profesor: la poda a 0,50x reduce MMLU de 71,93% a 66,32% en la mejor etapa con datos publicados (etapa 2), y la etapa actual (`main`) no tiene métricas finales de MMLU ni ARC.
- Estado incompleto de la evaluación: la fila de la etapa 4 aparece como "evaluating" en K4 y sin datos de MMLU/ARC, por lo que el rendimiento final de la revisión principal no está verificado.
- Solo inglés: el modelo está entrenado exclusivamente en inglés, por lo que empeora notablemente en otros idiomas.
- Solo texto: la componente de visión del profesor (~1,8B parámetros) no está presente.
- Riesgo de alucinación: es un modelo derivado por destilación y poda y la model card no publica evaluaciones de fiabilidad ni de tasa de alucinación.
- Licencia Apache 2.0, favorable a uso comercial, pero el modelo base y las herramientas de cuantización (ModelOpt/NVFP4) deben revisarse por separado.
- Infraestructura específica: requiere vLLM >= 0.35.0 con kernels NVFP4 Marlin; no se documentan rutas alternativas de despliegue en la información disponible.
- Procedencia comunitaria: el checkpoint proviene de un usuario individual (mkurman) y no de una organización validada; conviene auditar los pesos antes de llevarlo a producción.
- Sin historial de descargas ni "me gusta" en el momento de la consulta (0 descargas, 0 likes), lo que dificulta valorar su adopción práctica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984
- Rama stage0: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984/tree/stage0-obs-ridge
- Rama stage1: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984/tree/stage1-kd-1m
- Rama stage2: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984/tree/stage2-kd-3m
- Rama stage3: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984/tree/stage3-bc2-sft-1m
- Rama stage4: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984/tree/stage4-bc2-sky-1m-rl
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
