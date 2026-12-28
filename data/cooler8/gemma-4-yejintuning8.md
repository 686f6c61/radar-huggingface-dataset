# cooler8/Gemma-4-yejintuning8

## Resumen

cooler8/Gemma-4-yejintuning8 es un checkpoint multimodal de tipo image-text-to-text derivado de la familia Gemma-4-31B de Google, publicado por el usuario cooler8 y orientado principalmente al coreano nativo. El modelo parte de google/gemma-4-31B-it y de varios checkpoints intermedios de linaje (VIDraft/JGOS-31B-Think, FINAL-Bench/JGOS-31B-Citizen-R y VIDraft/JGOS-31B-VID) para construir un modelo de 29.901.352.796 parámetros (29,9014B) que, segun el autor, queda por debajo del umbral de 30.000 millones tras una compresion FP8 dinámica mediante compressed-tensors.

La propuesta del autor combina un "surgical upper-layer same-lineage breeding" (fusion selectiva por capas de los modelos padre), una compresion Multi-Ridge Cholesky-Wanda en float64 sobre 86.302 tokens coreanos, y una fusion de vectores de tarea selectiva por capas con rampa coseno (anchored DPO con beta_ln = 18,0). El autor reporta una mejora de +0,84 puntos porcentuales en el compuesto kai7 respecto a una version previa denominada v2, con un 0,6844 en kai7_strict y un 0,6882 en kai7_mean4.

Es relevante ahora por su enfoque de compresion post-entrenamiento agresiva combinada con especializacion linguistica en coreano, y porque mantiene los 60 capas del transformer de texto sin eliminar ninguna, lo que puede interesar a quienes evaluan tecnicas de destilacion/fusion de checkpoints frente a pruning de capas. Su licencia Apache 2.0 y su disponibilidad en formatos safetensors/compressed-tensors lo hacen accesible para evaluacion, aunque los datos de rendimiento son autoevaluados en un proxy local (eval8) y no provienen de una evaluacion independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma-4; 60 capas de transformer de texto, vision_config con 2 capas |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso con vLLM fija max_model_len=8192 |
| Tipos de cuantizacion | FP8_DYNAMIC mediante compressed-tensors (pesos en safetensors, 31,39 GB, 7 shards) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors FP8_DYNAMIC); repositorio de 31,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Gemma-4, con configuración de texto de 60 capas y `text_config.intermediate_size = 20608`, y una torre de visión de 2 capas (`vision_config.num_hidden_layers = 2`). El checkpoint no elimina ninguna capa respecto al linaje base: el autor describe el proceso como un "surgical upper-layer same-lineage breeding", donde las capas L0–33 provienen al 100 % de VIDraft/JGOS-31B-Think, hay una rampa coseno en L34–41 y las capas L42–59 mezclan un 75 % de Think con un 25 % de FINAL-Bench/JGOS-31B-Citizen-R. El `lm_head.weight` está atado (tied) y omitido en el conteo.

La compresión se realiza con Multi-Ridge Cholesky-Wanda en float64 para adaptar la anchura intermedia y reducir el total a 29.901.352.796 parámetros exactos, por debajo del umbral de 30.000 millones, con cuantización FP8_DYNAMIC en 7 shards safetensors. Adicionalmente se aplica una fusión de vectores de tarea selectiva por capas con rampa coseno, descrita como 100 % coreano nativo (0 % translationese): L0–33 con factor 1,05 sobre v4R2B_dpo_r16, mezcla coseno en L34–41 y L42–59 con factor 1,00 sobre v4R2A_lndpo_r32, dentro de un esquema de anchored DPO con beta_ln = 18,0. El autor declara cero contaminación frente a un índice de 13-gramas de 1.170.030 entradas que cubre 14 benchmarks de evaluación. No se detallan el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo una fase de RLHF adicional más allá del anchored DPO mencionado.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con modo de razonamiento controlable mediante la plantilla de chat (`enable_thinking=false` por defecto en la línea 1).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión de 2 capas; en el ejemplo de vLLM se limita `limit_mm_per_prompt` a 0 para imagen, vídeo y audio.
- Razonamiento matemático y STEM: el autor reporta 0,7920 en Hard-STEM-500 y 0,7653 en Ko-MuSR.
- Seguimiento de instrucciones en coreano: 0,8392 strict y 0,8657 mean4 en IFEval-Ko.
- Comprensión lectora y conocimiento de cultura coreana: 0,6571 strict en KoBALT-700, 0,9830 en CLIcK, 0,7800 en Com2-main(ko).
- Conocimiento profesional/académico coreano: 0,7066 en KMMLU-Pro.
- Capacidad de razonamiento de múltiples marcadores: 0,8200 en Multi-Marker-600.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y multi-step reasoning: no disponible más allá del modo de razonamiento por plantilla de chat.
- Capacidades de audio: no disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con un modo de pensamiento desactivable (`enable_thinking=false`), lo que reduce la latencia y evita truncamientos (el autor declara 0,0 % de truncamiento en modo nativo) en respuestas directas para un bot de soporte.
- Evaluación de conocimiento profesional coreano: adecuado para sistemas de respuesta a preguntas sobre derecho, economía o ciencias en coreano, dado su 0,7066 en KMMLU-Pro y su entrenamiento en un índice libre de contaminación frente a benchmarks coreanos.
- Generación de contenido con instrucciones estrictas en coreano: útil para plantillas de correo, resúmenes normativos o informes donde el cumplimiento de formato es crítico, dado el 0,8392 en IFEval-Ko (modo strict).
- Razonamiento matemático y STEM en coreano: para asistentes de resolución de problemas de física, química o matemáticas en entornos educativos coreanos, apoyado en el 0,7920 en Hard-STEM-500 y 0,7653 en Ko-MuSR.
- Comprensión cultural y de contexto coreano: para sistemas que responden sobre historia, tradiciones o instituciones de Corea, respaldado por 0,9830 en CLIcK y 0,6571 en KoBALT-700.
- Investigación sobre compresión y fusión de checkpoints: el modelo sirve como caso de estudio reproducible de fusión selectiva por capas y compresión Cholesky-Wanda en float64 con preservación de las 60 capas, útil para laboratorios que estudian técnicas de reducción de parámetros sin borrado de capas.
- Despliegue en servidores con GPU de memoria limitada: al estar en FP8_DYNAMIC y por debajo de 30.000 millones de parámetros, es candidato para inferencia en GPUs con 40–48 GB en lugar de requerir 80 GB para un modelo de 31B en BF16.

## Benchmarks y rendimiento

Datos autoevaluados por el autor en un proxy local de 8.209 ítems (`eval8`). No se han publicado resultados independientes.

| Benchmark | Ítems | Puntuación |
|---|---:|---:|
| KMMLU-Pro | 2.822 | 0,7066 |
| CLIcK | 1.995 | 0,9830 |
| Ko-MuSR | 750 | 0,7653 |
| Com2-main(ko) | 500 | 0,7800 |
| KoBALT-700 (strict / relaxed) | 700 | 0,6571 / 0,6586 |
| IFEval-Ko (prompt_strict / mean4) | 342 | 0,8392 / 0,8657 |
| Hard-STEM-500 | 500 | 0,7920 |
| Multi-Marker-600 | 600 | 0,8200 |
| Common-5 kai5 / mean4 | 6.067 | 0,6590 / 0,8087 |
| Composite 7-Subject kai7_strict / kai7_mean4 | 8.209 | 0,6844 / 0,6882 |

El autor declara mejoras frente a una versión previa (v2): +0,84 puntos porcentuales en kai7, +3,42 puntos en KoBALT-700, +2,63 puntos en IFEval-Ko strict, +2,04 puntos en target4_mean, +1,33 puntos en Ko-MuSR y +1,00 punto en Hard-STEM-500. No se aportan comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- Tamaño del repositorio: 31,4 GB (7 shards safetensors en FP8_DYNAMIC).
- VRAM estimada para inferencia: no disponible; en FP8_DYNAMIC la carga completa de pesos ronda los 31,4 GB, a lo que hay que sumar KV cache y overhead de runtime. El ejemplo oficial usa `gpu_memory_utilization=0.90` y `max_model_len=8192`.
- GPU recomendadas: no disponible de forma explícita; por tamaño de pesos, GPUs con 40–48 GB (A100 40 GB, L40, H100 48/80 GB) son las candidatas razonables, pero el autor no publica una lista.
- Compatibilidad con GPU de consumo: no confirmada; una RTX 4090 de 24 GB no parece suficiente para los 31,4 GB de pesos en FP8 salvo cuantización adicional (GGUF), que no se ofrece en la información disponible.
- Opciones de despliegue: vLLM (con ejemplo de código proporcionado); llama.cpp, Ollama y TGI no constan en la información disponible.
- Latencia y throughput: no disponible; el autor no publica cifras de tokens por segundo ni latencias.
- Restricción de multimodalidad en producción: el ejemplo de despliegue desactiva imagen, vídeo y audio con `limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning8 | 29,9014B | No disponible (ejemplo con 8192) | kai7_strict 0,6844; KMMLU-Pro 0,7066; IFEval-Ko 0,8392 | Apache 2.0 | Hugging Face (48 descargas) |
| google/gemma-4-31B-it | ~31B (modelo base) | No disponible | No reportado en esta búsqueda | No disponible en la información aquí | Hugging Face |
| VIDraft/JGOS-31B-Think | 31B (padre) | No disponible | No reportado en esta búsqueda | No disponible en la información aquí | Hugging Face |
| FINAL-Bench/JGOS-31B-Citizen-R | 31B (padre) | No disponible | No reportado en esta búsqueda | No disponible en la información aquí | Hugging Face |

Los modelos comparables conocidos son los propios padres del checkpoint; no se dispone de datos de rendimiento de ellos en la información proporcionada para una comparación numérica directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado mayoritariamente con datos coreanos, cabe un sesgo cultural y lingüístico hacia el contexto de Corea, aunque no hay evidencia cuantificada en la información disponible.
- Riesgo de alucinación: no evaluado de forma explícita; los benchmarks reportados no incluyen pruebas de calibración ni tasas de alucinación.
- Limitaciones de idioma: cobertura declarada solo de coreano e inglés; no consta soporte para castellano ni otros idiomas.
- Limitaciones de contexto: al no declararse la longitud de contexto del checkpoint, debe asumirse como no verificada más allá de los 8.192 tokens usados en el ejemplo de vLLM.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales adicionales documentadas en la model card, pero procede de checkpoints intermedios (VIDraft, FINAL-Bench) cuyas condiciones originarias no se detallan en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Benchmarks autoevaluados: todos los resultados provienen de un proxy local (`eval8`) del autor; no hay evaluación independiente en el K-AI Leaderboard real ni en benchmarks estándar como MMLU o HumanEval.
- Modo de razonamiento: la plantilla de chat activa `enable_thinking=false` por defecto en la línea 1; si se cambia a `true`, el comportamiento de truncamiento o longitud de salida no está documentado.
- Compresión FP8: la inferencia en FP8_DYNAMIC depende de kernels compatibles; el ejemplo solo cubre vLLM, y no se documenta soporte para otros runners ni calidad tras la cuantización.
- Estado del modelo: creado el 4 de diciembre de 2026 y con 48 descargas; es un checkpoint de investigación con validación limitada para producción.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning8
- Modelo base (google): https://huggingface.co/google/gemma-4-31B-it
- Modelo base (VIDraft Think): https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base (VIDraft VID): https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base (FINAL-Bench Citizen-R): https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Repositorio de la librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentación de vLLM: https://docs.vllm.ai/
