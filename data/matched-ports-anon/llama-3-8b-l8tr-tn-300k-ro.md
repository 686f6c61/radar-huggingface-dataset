# matched-ports-anon/Llama-3-8B-l8tr-TN-300k-ro

## Resumen

Llama-3-8B-l8tr-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". El modelo es el resultado de aplicar la receta de instruction tuning del benchmark (300.000 ejemplos, pérdida únicamente sobre tokens de respuesta) sobre el modelo turco ytu-ce-cosmos/Turkish-Llama-8b-v0.1, una versión continuamente preentrenada de la familia Meta Llama 3 8B. Su propósito es servir de referencia nativa ("T_N") para reproducir las puntuaciones del benchmark y comparar métodos de portado de chat vectors entre modelos emparentados; explícitamente no es un producto conversacional.

El modelo tiene 8.030.261.248 parámetros, arquitectura transformer densa de la familia Llama 3 con ventana de contexto nativa de 8.192 tokens en el modelo base de Meta (el entrenamiento se truncó a 1.024 tokens según la model card). Su relevancia actual es metodológica: permite medir si las técnicas de portado de ajuste instruccional entre modelos con preentrenamiento continuado se acercan al rendimiento del modelo entrenado de forma nativa con la misma receta y los mismos lotes.

El checkpoint se publica en safetensors en bfloat16 (copia redondeada de los pesos float32 de entrenamiento, que no se liberan) y se distribuye bajo la licencia comunitaria Meta Llama 3. Como todo derivado de Llama 3, arrastra las restricciones de uso de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card del checkpoint; el modelo base Meta Llama 3 8B soporta 8.192 tokens. El entrenamiento se truncó a 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo se publica en bfloat16) |
| Idiomas soportados | No disponibles en metadatos del Hub. La model card advierte de que los datos de entrenamiento son mayoritariamente en inglés y no se midió la calidad en otros idiomas ni en el dominio del modelo base turco |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), bfloat16; incluye config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Meta Llama 3 8B, un transformer decoder-only denso con atención multi-cabeza agrupada (GQA) y tokenizador Llama 3. Sobre esa familia se aplicó preentrenamiento continuado en ytu-ce-cosmos/Turkish-Llama-8b-v0.1 y, después, un ajuste supervisado de parámetros completos (SFT completo, TRL SFTTrainer, transformers 5.17.0). El donor de la familia es matched-ports-anon/Llama-3-8B-donor-B-300k-ro.

Los datos provienen del split de entrenamiento de allenai/tulu-3-sft-olmo-2-mixture-0225, mezclados con semilla 0; se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres, quedando 297.625 tras eliminar las que no dejaban tokens de respuesta dentro del límite de longitud. Se usó la plantilla de chat del tokenizador de NousResearch/Meta-Llama-3-8B-Instruct, pérdida únicamente sobre tokens de respuesta y truncado a 1.024 tokens.

La optimización fue a una época (9.301 pasos de optimizador), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0, learning rate máximo 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Los pesos se mantuvieron en float32 con autocast bfloat16 y gradient checkpointing; el hardware fue una NVIDIA H200 por ejecución. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generación de texto y conversación multi-turno siguiendo la plantilla de chat de Llama 3 Instruct.
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, combinación de requisitos), medido con IFEval.
- Ajuste fino supervisado de parámetros completos entrenado con pérdida sobre tokens de respuesta, orientado a responder al usuario.
- Capacidad de servir como referencia nativa en evaluaciones de portado de chat vectors entre modelos de la misma familia.
- No dispone de tool calling, agentes, modo de razonamiento extendido, visión, audio ni otras capacidades multimodales documentadas.
- No hay evaluación publicada de capacidades multilingües ni de calidad en turco más allá de lo indicado en las limitaciones.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint en vLLM 0.31.0 o transformers 5.x y evaluar con lm-evaluation-harness 0.4.13 en modo greedy y bfloat16 para reproducir las puntuaciones de la referencia nativa T_N.
- Comparación de métodos de portado: usar el modelo como referencia superior para calcular la fracción de método (método - sin ajustar) / (T_N - sin ajustar) en benchmarks como IFEval a nivel de prompt estricto.
- Análisis de diferencias de pesos: comparar los tensores de este checkpoint con los del donor y con modelos portados para estudiar cómo se distribuye el cambio de pesos en el espacio de parámetros.
- Investigación sobre recetas de instruction tuning: analizar el efecto de 300.000 conversaciones con pérdida solo en tokens de respuesta frente a la receta de 100.000 ejemplos del mismo benchmark.
- Control de ablaciones: servir como punto de referencia cuando se evalúa el impacto de la semilla de entrenamiento (la model card cita hasta 3,2 puntos de variación en IFEval entre semillas).
- Auditoría de plantillas de chat: verificar diferencias entre la plantilla guardada en chat_template.jinja y la plantilla fijada por el benchmark para el scoring.
- Estudio de resiliencia a variación de scoring: medir la deriva de puntuaciones (1,7-3,0 puntos) al repetir evaluaciones con el mismo modelo en distintos trabajos.

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N, 300k-ro) | Objetivo sin ajustar | Objetivo con 5% de receta (469 pasos) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, seed 0 | 64,5 % | 22,6 % | 52,5 % |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card advierte de que la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que parte de la mejora en IFEval es esperable.

## Requisitos de hardware

- Inferencia en bfloat16: 8.030 millones de parámetros implican alrededor de 16 GB de pesos, por lo que se requiere una GPU con al menos 24 GB para cargar el modelo más las cachés KV.
- GPU recomendadas: NVIDIA H200 (usada para entrenamiento), A100 40/80 GB, H100 80 GB; en consumer, una RTX 4090 (24 GB) es justa para bfloat16 sin cuantizar y holgada si se cuantiza a GPU.
- Caben en GPU de consumo si se cuantiza a 8 o 4 bits (no se publican cuantizaciones oficiales; habría que generarlas con herramientas externas).
- Despliegue: la model card menciona transformers 5.x (soporta rope_parameters y dtype) y vLLM; el benchmark usó vLLM 0.31.0. No hay confirmación de soporte en llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio en el Hub: 16,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8tr-TN-300k-ro | 8,03 B | No disponible (base 8.192) | 64,5 % | Meta Llama 3 | Hub (sin descargas ni likes en el momento de la consulta) |
| ytu-ce-cosmos/Turkish-Llama-8b-v0.1 (objetivo sin ajustar) | 8,03 B aprox. | No disponible | 22,6 % | Meta Llama 3 | Hub |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro (donor) | 8,03 B aprox. | No disponible | No disponible | Meta Llama 3 | Hub |
| NousResearch/Meta-Llama-3-8B-Instruct (plantilla y tokenizador de referencia) | 8,03 B | No disponible | No disponible | Meta Llama 3 | Hub |

No se dispone de resultados comparativos con modelos de la misma categoría fuera del benchmark original en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto: solo referencia de benchmark. Está fuera de alcance usarlo como asistente o en cualquier producto, así como en aplicaciones médicas, legales o financieras.
- Solo se aplicó SFT: no hay RLHF, ni ajuste de seguridad, ni evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Sesgos: los datos de entrenamiento son mayoritariamente en inglés; no se evaluó la calidad en turco ni en el dominio del modelo base más allá de las tareas reportadas.
- Alucinación: no existe medición publicada; con solo SFT y sin alineación de preferencias, el riesgo de respuestas plausibles pero incorrectas es alto.
- Volatilidad de evaluación: repetir el scoring con el mismo modelo en otro trabajo mueve IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU, y hasta 3,0 entre tipos; las comparativas solo son válidas dentro de un mismo trabajo de scoring.
- Variación de semilla: la model card reporta hasta 3,2 puntos de variación en IFEval en pares de semillas del paper; este checkpoint usa una única receta y una única semilla (0).
- Sesgo de receta hacia IFEval: la inclusión de Persona-IF ya prevista por los tipos de restricción de IFEval introduce un sesgo a favor de la métrica; se desconoce el solapamiento del preentrenamiento del modelo base con IFEval.
- Plantilla de chat: el scoring del benchmark usa la plantilla de NousResearch/Meta-Llama-3-8B-Instruct en un commit fijo, mientras que chat_template.jinja corresponde a la plantilla guardada con el tokenizador en entrenamiento; pueden existir diferencias.
- Precisión: solo se publica una copia bfloat16; los pesos float32 no se liberan y las diferencias respecto a ellos están al nivel del redondeo bfloat16.
- Licencia: cualquier uso comercial queda sujeto a la Meta Llama 3 Community License y su Acceptable Use Policy, heredadas por ser derivado de Meta Llama 3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8tr-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/ytu-ce-cosmos/Turkish-Llama-8b-v0.1
- Modelo de familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Modelo de familia donor: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro
- Modelo de referencia de plantilla/tokenizador: https://huggingface.co/NousResearch/Meta-Llama-3-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia: LICENSE (en el repositorio del modelo)
- Política de uso aceptable: USE_POLICY.md (en el repositorio del modelo)
