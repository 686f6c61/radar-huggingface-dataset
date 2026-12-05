# nanqing233/Qwen3.5-4B-IGCSE-0509-P1S1

## Resumen

Qwen3.5-4B-IGCSE-0509-P1S1 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario nanqing233, especializado en la resolución de la Sección 1 del Paper 1 del examen Cambridge IGCSE First Language Chinese (syllabus 0509). La tarea concreta es la comprensión lectora de prosa moderna con respuestas cortas alineadas con los puntos de puntuación (mark points) del examen, en el formato de un guion de examen. El modelo solo ha sido entrenado en el stack de lenguaje; la torre de visión y los pesos MTP se copian del checkpoint base sin modificar.

El modelo resuelve un problema muy acotado: generar respuestas breves que coincidan semánticamente con los criterios de corrección oficiales del examen, algo que el modelo base no hace de forma fiable (54,1% frente al 73,8% del checkpoint ajustado en el conjunto de validación). Es relevante para desarrolladores que construyan herramientas de preparación de exámenes o de corrección asistida para este syllabus específico, no como modelo de propósito general.

Arquitectura Qwen3_5ForConditionalGeneration con 32 capas (24 de atención lineal y 8 de atención completa, una completa cada 4 capas), hidden_size de 2560 y vocabulario de 248.320 tokens. Los pesos están en un único archivo safetensors en bfloat16 de aproximadamente 8,9 GB, con 4.659.865.088 parámetros totales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido: 24 capas de atención lineal + 8 de atención completa) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max_length=1536) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único model.safetensors, bfloat16, ~8,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida de atención: 32 capas en total, de las cuales 24 son de atención lineal y 8 de atención completa (una capa de atención completa cada 4 capas). El hidden_size es de 2560, el vocabulario de 248.320 tokens y los embeddings de entrada y salida están atados (tie_word_embeddings=true). La torre de visión tiene depth=24, hidden_size=1024, patch_size=16, spatial_merge_size=2 y temporal_patch_size=2. El modelo incluye 15 tensores MTP (multi-token prediction) heredados del checkpoint base.

El ajuste fino consistió en un LoRA sobre el stack de lenguaje seguido de merge_and_unload. Se entrenaron 64.929.792 parámetros (1,52% del modelo base) con r=32, lora_alpha=64, lora_dropout=0,05 y bias=none. Los módulos objetivo fueron q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, out_proj y los módulos de atención lineal in_proj_qkv, in_proj_a, in_proj_b e in_proj_z. La optimización usó AdamW con lr=1e-4, OneCycleLR, 3 épocas, micro-batch 1 y acumulación de gradiente 8, en bfloat16 con attn_implementation=sdpa y gradient checkpointing. La longitud máxima de secuencia fue 1536 tokens; las muestras más largas se descartaron, no se truncaron.

El dataset de entrenamiento consta de 203 filas reescritas a partir de exámenes reales: 92 de los papers 2020-2024 en el formato actual de la Sección 1, 49 de correcciones de respuestas rechazadas (mismos papers con la formulación que activa un punto de rechazo eliminada) y 62 de la Pregunta 1 del Paper 1 de 2015-2019, limitadas a ítems cortos de mark points cuyo criterio de puntuación coincide con el formato actual. Las sesiones de 2025-May-June y 2026-May-June se reservaron como conjunto de validación.

## Capacidades

- Generación de respuestas cortas de comprensión lectora de prosa moderna china, alineadas con los mark points oficiales del examen IGCSE 0509 Paper 1 Section 1.
- Formato de guion de examen: las respuestas se estructuran como se espera en una prueba corregida por mark points.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la torre de visión del modelo base, aunque esta no fue entrenada.
- Capacidad conversacional (tag conversational) heredada del modelo base.
- Capacidad multilingüe limitada al chino en el ajuste; el modelo base Qwen3.5-4B soporta más idiomas, pero el fine-tuning se realizó solo en chino.
- No cubre composición, escritura dirigida ni chino clásico (explícitamente fuera del alcance según el autor).

## Casos de uso

- Preparación de exámenes IGCSE 0509: el modelo genera respuestas modelo para ítems de comprensión de prosa moderna, útiles como solucionario para estudiantes que practican la Sección 1 del Paper 1.
- Corrección asistida de respuestas cortas: dado un texto y una pregunta, el modelo produce respuestas que pueden compararse semánticamente con los mark points para estimar la puntuación de un alumno.
- Generación de rúbricas y mark points: a partir de un pasaje de prosa moderna, el modelo puede ayudar a derivar los puntos de puntuación esperados para una pregunta de comprensión.
- Herramientas de autoaprendizaje: integrado en una aplicación de estudio, el modelo responde preguntas de práctica y muestra el formato esperado de respuesta corta.
- Evaluación de modelos de comprensión lectora en chino: el checkpoint sirve como referencia especializada para comparar el rendimiento de otros modelos en esta tarea concreta.
- Investigación sobre fine-tuning con LoRA en tareas de examen: el modelo documenta un caso reproducible de ajuste con 203 filas y 64,9M de parámetros entrenables, útil para estudiar la eficiencia de LoRA en dominios muy acotados.
- Extracción de información de exámenes escaneados: gracias a la torre de visión heredada, puede procesar imágenes de pasajes y preguntas, aunque la calidad en visión no está validada por el autor.

## Benchmarks y rendimiento

Conjunto de validación: 37 ítems, 61 mark points. Un juez, coincidencia semántica contra los mark points (no coincidencia exacta de cadena). Decodificación greedy. Las respuestas vacías puntúan 0.

| Modelo | Puntuación | Tasa |
|---|---|---|
| Qwen3.5-4B base | 33/61 | 54,1% |
| Este checkpoint | 45/61 | 73,8% |

El autor indica que no hubo salidas vacías en el conjunto de validación. Las cadenas 因为 / 由于 / 因此 / 体现 / 说明 aparecen 4 veces en total, todas en un ítem cuyo enunciado pregunta qué muestra la expresión 说明.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bfloat16 con margen.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en bfloat16; en GPUs de 8-12 GB sería necesario cuantizar, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (requiere GGUF), transformers con attn_implementation=sdpa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-IGCSE-0509-P1S1 | 4,66B | no disponible | 73,8% (45/61) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,66B | no disponible | 54,1% (33/61) | Apache 2.0 | Hugging Face |
| Alternativas especializadas en IGCSE 0509 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en esta tarea concreta para establecer una comparación adicional.

## Limitaciones y advertencias

- Alcance muy restringido: solo cubre la Sección 1 del Paper 1 (comprensión de prosa moderna con respuestas cortas). Composición, escritura dirigida y chino clásico quedan explícitamente fuera del alcance.
- Entrenado únicamente en chino; no se debe esperar un rendimiento fiable en otros idiomas.
- El conjunto de entrenamiento es muy pequeño (203 filas), lo que limita la generalización a formatos de pregunta o estilos de pasaje no vistos.
- La torre de visión y los pesos MTP no fueron entrenados; las capacidades image-text-to-text heredadas no están validadas para esta tarea.
- Riesgo de alucinación en la generación de mark points o en la interpretación de pasajes fuera del dominio de entrenamiento.
- La evaluación se realizó con un único juez y coincidencia semántica, no con corrección humana oficial; los resultados pueden no reflejar la puntuación real de un examinador.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad.
- El modelo no debe usarse como sustituto de la corrección oficial de exámenes Cambridge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanqing233/Qwen3.5-4B-IGCSE-0509-P1S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Syllabus Cambridge IGCSE First Language Chinese 0509: no disponible en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
