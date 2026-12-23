# matched-ports-anon/Mistral-7B-m7px-TN-100k

## Resumen

Mistral-7B-m7px-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". No es un modelo de producto: es la referencia entrenada (T_N) que se obtiene al aplicar la receta completa de instruction tuning del benchmark (100.000 ejemplos) sobre el modelo objetivo `gair-prox/Mistral-7B-ProXMath`, un Mistral-7B-v0.1 continuamente preentrenado en matemáticas.

El modelo parte de la familia `mistralai/Mistral-7B-v0.1` (7.241.732.096 parámetros, transformer decoder-only denso) y se afina con supervisión completa (full fine-tuning) sobre la mezcla Tulu 3 SFT de OLMo 2. Su propósito es servir como puntuación de referencia canónica para evaluar métodos de "porting" de vectores de chat entre modelos emparentados, de modo que las puntuaciones de un método puedan compararse contra el modelo que realmente se entrenó con la receta.

Es relevante ahora porque permite reproducir los resultados del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas (matched training). Se distribuye en safetensors en bfloat16 bajo licencia Apache 2.0, con 14,5 GB de tamaño de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens en entrenamiento (truncado); longitud nativa de Mistral-7B-v0.1 no indicada en la información disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded), más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es la de Mistral-7B-v0.1: transformer decoder-only denso con 7.241.732.096 parámetros. El modelo base inmediato es `gair-prox/Mistral-7B-ProXMath` (commit `36168dfaa5e081052a7a24956eb21643b6ae7c39`), un modelo continuamente preentrenado en matemáticas dentro de la familia Mistral-7B-v0.1 (`27d67f1b5f57dc0953326b2601d68371d40ea8da`). El modelo "donor" de la familia, entrenado con la misma receta y semilla 0, es `matched-ports-anon/Mistral-7B-donor-B-100k`.

El entrenamiento consiste en un fine-tuning supervisado de todos los parámetros (TRL `SFTTrainer`, transformers 5.17.0) durante una época, 3.123 pasos de optimizador, batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0, LR máximo 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Los pesos se mantienen en float32 con autocast en bfloat16 y gradient checkpointing; semilla de entrenamiento 0 y semilla de datos 0. El coste computacional fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos).

Los datos son la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (sin turno de sistema: este se pliega en el primer turno de usuario; se descartan conversaciones no alternantes o con turnos vacíos, de ahí 3.123 pasos en lugar de 3.125). La pérdida se aplica sobre tokens de prompt y de respuesta, con secuencias truncadas a 1.024 tokens. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad. Los pesos publicados son una copia en bfloat16 (redondeo round-to-nearest-even) de los pesos de entrenamiento en float32; estos últimos no se publican.

## Capacidades

- Generación de texto conversacional en inglés tras el ajuste supervisado con la plantilla de chat de Mistral-7B-Instruct-v0.1.
- Instrucciones con restricciones verificables: el modelo obtiene 55,6% en IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0), frente al 9,2% del objetivo sin ajustar y el 40,1% de la referencia de su primer 5% de entrenamiento (T5).
- Razonamiento matemático heredado del preentrenamiento continuo de `gair-prox/Mistral-7B-ProXMath` (no se reportan métricas específicas de matemáticas en la información disponible).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponibles; los datos de entrenamiento son mayoritariamente en inglés y no se midió calidad en otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y ejecutar los scorers del benchmark para obtener la referencia T_N con la que se compara cualquier método de porting de vectores de chat.
- Evaluación de métodos de porting: calcular la "share" de un método como (método − sin ajustar) / (este modelo − sin ajustar) usando IFEval prompt-level strict, de modo que el método se mida contra el modelo realmente entrenado con la receta.
- Análisis de diferencias de pesos en ejecuciones emparejadas: comparar los tensores de este checkpoint con los del donor `Mistral-7B-donor-B-100k` (misma receta, semilla 0, misma familia) para estudiar cómo se propagan los cambios de pesos entre modelos emparentados.
- Referencia de "primer 5%" (T5): el mismo linaje de checkpoints permite construir la referencia parcial de los primeros 156 pasos y analizar la curva de aprendizaje de la receta.
- Validación de infraestructura de evaluación: servir el modelo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 con decodificación greedy para verificar que el pipeline de scoring reproduce los números publicados (55,6% en IFEval).
- Estudio de la receta de instruction tuning: al ser un full fine-tune de 7B sobre la mezcla Tulu 3 SFT con hiperparámetros documentados (LR 5e-6, batch 32, 1 época), sirve como punto de partida reproducible para experimentos controlados de SFT.
- Análisis de sensibilidad a la plantilla de chat: comparar `chat_template.jinja` (guardada con el tokenizer en entrenamiento) frente a la plantilla fijada de `Mistral-7B-Instruct-v0.1` usada por el benchmark para puntuar toda la familia.

## Benchmarks y rendimiento

| Benchmark | Métrica | Este modelo (T_N) | Objetivo sin ajustar | Referencia T5 (primer 5%) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0 | 55,6% | 9,2% | 40,1% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos se publican en bfloat16 (7.241.732.096 parámetros ≈ 14,5 GB de pesos) y el tamaño del repositorio es de 14,5 GB, por lo que se necesita al menos esa cantidad más la caché KV.
- GPU recomendadas: no se indica una lista; el entrenamiento se realizó en una NVIDIA H200 (3,6 GPU-horas) y la evaluación del benchmark se hizo en GPUs del tipo A40 (referencia `reference/a40_cut`).
- Cabe en GPU de consumo: no disponible (no se documenta; con 14,5 GB en bfloat16 no cabe en GPUs de consumo de 8-12 GB sin cuantización, y no se publican pesos cuantizados).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM (la evaluación usó vLLM 0.31.0 con lm-evaluation-harness 0.4.13). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7px-TN-100k (este) | 7,24 B | 1.024 tokens en entrenamiento | IFEval 55,6% | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| `gair-prox/Mistral-7B-ProXMath` (objetivo sin ajustar) | 7,24 B (misma familia) | No disponible | IFEval 9,2% | No disponible | Hugging Face |
| `matched-ports-anon/Mistral-7B-donor-B-100k` (donor de la familia) | 7,24 B (misma familia) | No disponible | No disponible | No disponible | Hugging Face |
| `mistralai/Mistral-7B-v0.1` (base de la familia) | 7,24 B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; está fuera de alcance usarlo como asistente o en cualquier producto, así como en aplicaciones médicas, legales o financieras.
- Solo se aplicó ajuste supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en el artículo, repetir con otra semilla movió IFEval hasta 3,2 puntos.
- Volatilidad de la evaluación: puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; los métodos solo deben compararse dentro de un mismo job de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o campo del objetivo más allá de las tareas reportadas.
- El benchmark puntuó toda la familia con la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; el `chat_template.jinja` incluido aquí es la plantilla guardada con el tokenizer en entrenamiento.
- Es una copia en bfloat16; los pesos en float32 no se publican y las diferencias con ellos son del orden del redondeo de bfloat16.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia de los datos: la mezcla Tulu 3 SFT de OLMo 2 tiene partes bajo ODC-BY, la model card no declara una licencia única y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7px-TN-100k
- Modelo objetivo: https://huggingface.co/gair-prox/Mistral-7B-ProXMath
- Modelo donor de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
