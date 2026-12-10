# nanqing233/Qwen3.5-4B-IGCSE-0509

## Resumen

Qwen3.5-4B-IGCSE-0509 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario nanqing233 en Hugging Face. El modelo está especializado en una tarea muy concreta: la Sección 1 del Paper 1 del examen Cambridge IGCSE de Chino como Primera Lengua (syllabus 0509), que consiste en preguntas de comprensión lectora de prosa moderna con respuestas cortas puntuadas según mark points. No se trata de un modelo de propósito general, sino de un checkpoint orientado a un dominio educativo muy acotado.

El ajuste se realizó mediante LoRA sobre la pila de lenguaje (64.929.792 parámetros entrenables, un 1,52 % del total) y posteriormente se fusionó con `merge_and_unload`. La torre de visión y los pesos MTP no se entrenaron y se copian del checkpoint base. El modelo conserva la arquitectura multimodal `Qwen3_5ForConditionalGeneration` del base, con 32 capas en la pila de lenguaje (24 de atención lineal y 8 de atención completa, una completa cada 4 capas), `hidden_size=2560` y un vocabulario de 248.320 tokens.

Es relevante por su enfoque de evaluación riguroso: emplea un conjunto de validación retenido de 37 ítems y 61 mark points, con sesiones de examen reales (2025 y 2026) excluidas del entrenamiento, y reporta una mejora de 54,1 % a 73,8 % en la tasa de acierto semántico frente al modelo base. Su licencia Apache 2.0 y su tamaño de 4.659.865.088 parámetros lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`model_type=qwen3_5`), transformer híbrido con atención lineal y completa, más torre de visión y MTP |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud de entrenamiento `max_length=1536`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo único `model.safetensors`, bfloat16, ~8,9 GB, 738 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal del base Qwen3.5-4B. La pila de lenguaje tiene 32 capas: 24 de atención lineal y 8 de atención completa, con atención completa aplicada cada 4 capas. El `hidden_size` es 2560, el `vocab_size` es 248.320 y `tie_word_embeddings=true`. La torre de visión tiene `depth=24`, `hidden_size=1024`, `patch_size=16`, `spatial_merge_size=2` y `temporal_patch_size=2`. Se incluyen además 15 tensores MTP copiados del checkpoint base.

El entrenamiento consistió en un LoRA SFT sobre la pila de lenguaje, con `r=32`, `lora_alpha=64`, `lora_dropout=0.05` y `bias=none`. Los módulos objetivo fueron `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, además de los módulos de atención lineal `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`. La optimización usó AdamW con `lr=1e-4`, OneCycleLR, 3 épocas, micro-batch 1 y acumulación de gradiente 8, en bfloat16 con `attn_implementation=sdpa` y gradient checkpointing. Las secuencias se limitaron a `max_length=1536`; las muestras más largas se descartaron en lugar de truncarse.

El conjunto de entrenamiento consta de 203 filas, todas reescritas a partir de exámenes reales, sin preguntas de formato libre escritas por un profesor. La composición es: 92 filas de exámenes de 2020–2024 en el formato actual del Paper 1; 49 filas de correcciones de Reject, que eliminan formulaciones que activan puntos de rechazo; y 62 filas de la Pregunta 1 del Paper 1 de 2015–2019, limitadas a ítems cortos de mark points cuya lógica de puntuación coincide con el formato actual. Las sesiones retenidas 2025-May-June y 2026-May-June no se usaron en el entrenamiento.

## Capacidades

- Comprensión lectora de prosa moderna en chino: responde preguntas cortas sobre textos, alineadas con mark points del examen IGCSE 0509.
- Generación de respuestas en formato de guion de examen, con respuestas concisas puntuables.
- Procesamiento de entrada imagen-texto (`image-text-to-text`), aunque la torre de visión no se entrenó y se hereda del base.
- Capacidad conversacional (`conversational`).
- Manejo de reformulaciones que evitan puntos de Reject, gracias a las 49 filas de corrección incluidas en el entrenamiento.
- No cubre composición, escritura dirigida ni chino clásico, que quedan explícitamente fuera del alcance.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Evaluación formativa de alumnos de IGCSE 0509: el modelo puede corregir respuestas de la Sección 1 del Paper 1 comparando con mark points, ya que fue entrenado específicamente en esa lógica de puntuación y en el formato del examen.
- Generación de material de práctica: a partir de un texto de prosa moderna, produce preguntas y respuestas modelo en el formato del examen, útil para profesores que preparan simulacros.
- Detección de respuestas que activan Reject points: las 49 filas de corrección permiten al modelo reconocer formulaciones problemáticas y señalar por qué una respuesta no obtendría puntuación.
- Asistente de estudio para alumnos: responde dudas sobre cómo estructurar respuestas cortas de comprensión lectora en chino, con ejemplos alineados con el examen.
- Investigación en evaluación educativa: sirve como caso de estudio de SFT sobre un dominio muy estrecho con conjunto de validación retenido y métrica de coincidencia semántica frente a mark points.
- Prototipado de pipelines de corrección automática: al ser Apache 2.0 y desplegable en hardware modesto, puede integrarse en plataformas de corrección de exámenes de chino como primera lengua.
- Análisis de sesgos en modelos especializados: su vocabulario y dominio acotados permiten estudiar cómo un ajuste fino estrecho afecta a la generación en chino.

## Benchmarks y rendimiento

Conjunto retenido de 37 ítems y 61 mark points, con un juez único, coincidencia semántica contra mark points (no coincidencia de cadena), decodificación greedy. Las respuestas vacías puntúan 0.

| Modelo | Puntuación | Tasa |
|---|---|---|
| Qwen3.5-4B base | 33/61 | 54,1 % |
| Este checkpoint | 45/61 | 73,8 % |

El autor indica que no hubo salidas vacías en el conjunto retenido. Las cadenas 因为 / 由于 / 因此 / 体现 / 说明 aparecen 4 veces en total, todas en un ítem cuyo enunciado pregunta qué muestra la expresión 说明.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 12–16 GB para comodidad.
- En cuantización de 8 bits cabría en GPUs de 8 GB; en 4 bits, en GPUs de 6 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia local holgada; RTX 4070 Ti Super o similares de 16 GB como mínimo cómodo en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI para servidor; llama.cpp y Ollama si se generan cuantizaciones GGUF a partir del safetensors; transformers con `Qwen3_5ForConditionalGeneration` para integración directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-IGCSE-0509 | 4,66 B | no disponible | 45/61 (73,8 %) en conjunto retenido | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,66 B | no disponible | 33/61 (54,1 %) en el mismo conjunto | Apache 2.0 | Hugging Face |
| Alternativas especializadas en IGCSE 0509 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en el mismo examen o en tareas equivalentes de comprensión lectora en chino con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- Dominio muy estrecho: solo cubre la Sección 1 del Paper 1 de IGCSE 0509; composición, escritura dirigida y chino clásico quedan fuera de alcance.
- La torre de visión no se entrenó; las capacidades de imagen-texto heredadas del base no han sido validadas para esta tarea.
- Conjunto de entrenamiento pequeño (203 filas) y conjunto retenido también reducido (37 ítems, 61 mark points), con un único juez; la métrica de coincidencia semántica puede no reflejar la evaluación real de un examinador humano.
- Riesgo de alucinación en preguntas fuera del formato de examen o sobre textos de otros dominios.
- El modelo está orientado al chino (`zh`); no se documenta rendimiento en otros idiomas.
- No se documentan sesgos específicos, pero al entrenarse solo con exámenes de Cambridge puede reproducir sesgos de ese corpus educativo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para producción ni sobre la precisión de la corrección automática.
- Las cuantizaciones no están publicadas; quien las genere debe validar que el rendimiento en la tarea se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nanqing233/Qwen3.5-4B-IGCSE-0509
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
