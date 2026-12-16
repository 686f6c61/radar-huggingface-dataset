# matched-ports-anon/Llama-3-8B-bn2b-TN-100k

## Resumen

`Llama-3-8B-bn2b-TN-100k` es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo «Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models». Se trata de un fine-tuning supervisado completo (SFT) de 8.030.261.248 parámetros sobre el modelo base `BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1`, que a su vez deriva de `NousResearch/Meta-Llama-3-8B`.

El checkpoint representa la referencia «T_N» del benchmark: el modelo objetivo entrenado con la receta completa de instruction tuning (100.000 ejemplos) para poder reproducir las puntuaciones de referencia y comparar métodos de portado de vectores de chat entre modelos emparentados. No es un producto conversacional ni un asistente listo para producción: su propósito es exclusivamente de evaluación y análisis de diferencias de pesos entre ejecuciones emparejadas.

La relevancia radica en que permite medir de forma controlada cuánto de la ganancia de un método de portado proviene realmente del entrenamiento frente a artefactos de la receta, usando el mismo lote y el mismo orden de datos que el modelo donante `matched-ports-anon/Llama-3-8B-donor-B-100k`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento truncado a 1.024 tokens; contexto nativo de Llama 3 es 8.192 tokens según la familia, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card indica que los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), con `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B: transformer decoder-only con atención completa, sin mezcla de expertos. El modelo parte de `BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1` (commit `c1459b61aa86f0418a21158baad5a0a7a4ad90d7`), que pertenece a la familia `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). El checkpoint publicado es una copia en bfloat16 de los pesos de entrenamiento en float32, con redondeo al par más cercano, el mismo que aplica vLLM al cargar pesos float32 en bfloat16.

El entrenamiento consistió en un fine-tuning supervisado de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0): una época, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16 y gradient checkpointing, con semilla de entrenamiento 0 y semilla de datos 0. El coste computacional fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos).

Los datos provienen de la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (también su tokenizer) con pérdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. No hubo optimización de preferencias (RLHF/DPO), ni safety tuning, ni evaluación de seguridad.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct`.
- Seguimiento de instrucciones con restricciones verificables: el benchmark reporta 52,5 % en IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0), frente al 15,5 % del modelo objetivo sin afinar y el 38,4 % de la referencia T5 (primer 5 % del entrenamiento propio).
- Razonamiento y generación de código: capacidades heredadas del modelo base Llama 3 8B, sin mediciones específicas publicadas en la información disponible.
- Soporte multilingüe: no disponible; los datos de entrenamiento son mayoritariamente en inglés y no se midió la calidad en el idioma del modelo objetivo (bengalí) más allá de las tareas reportadas.
- Tool calling / function calling: no disponible (no se documenta entrenamiento específico para ello).
- Uso como agente y razonamiento multi-paso: no disponible (no es un objetivo del checkpoint).
- Modo de pensamiento con etiquetas think: no disponible; la model card no menciona ninguna variante de razonamiento extendido.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x (la config usa `rope_parameters` y `dtype`) o vLLM 0.31.0 y evaluar con lm-evaluation-harness 0.4.13 en modo greedy y bfloat16, siguiendo el protocolo del benchmark para obtener exactamente las cifras publicadas (IFEval 52,5 %).
- Evaluación comparativa de métodos de portado de vectores de chat: usar este modelo como referencia T_N y calcular la fracción de método como (método − sin afinar) / (este modelo − sin afinar), de modo que cualquier método de portado se mida contra el modelo realmente entrenado en lugar de contra una aproximación.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores entre este checkpoint y `matched-ports-anon/Llama-3-8B-donor-B-100k` (el modelo base entrenado con la misma receta y semilla 0) para aislar el efecto del modelo de partida frente al de la receta.
- Estudio de sensibilidad a la semilla y al entorno de evaluación: reproducir las variaciones documentadas (hasta 3,2 puntos en IFEval entre semillas y entre 1,7 y 3,0 puntos entre ejecuciones de scoring en el mismo tipo de GPU) para calibrar la incertidumbre de un benchmark de modelos afinados.
- Investigación sobre transferencia de instruction tuning entre modelos emparentados: usar este checkpoint como caso controlado de un objetivo «difícil» (el benchmark lo identifica como `bn2b`, uno de los nueve objetivos de estrés donde el portado directo de vector de chat falla) para estudiar por qué falla el portado y qué métodos lo superan.
- Auditoría de recetas de SFT: servir como línea base reproducible (receta, datos, hiperparámetros y semillas documentados) para medir el impacto de cambios en la mezcla de datos o en el learning rate sobre una tarea concreta como IFEval.

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N) | Objetivo sin afinar | Referencia T5 (primer 5 % del entrenamiento propio) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 52,5 % | 15,5 % | 38,4 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras de IFEval provienen de la sección de evaluación de la model card y corresponden a la puntuación canónica de referencia del benchmark (`reference/a40_cut`), evaluada con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos (8.030.261.248 parámetros × 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 16,1 GB en disco.
- GPU recomendadas: el entrenamiento se ejecutó en una NVIDIA H200 (3,6 GPU-horas por ejecución completa). Para inferencia, caben en A100 40 GB, H100 80 GB y L40S 48 GB con margen amplio.
- GPU de consumo: en bfloat16 no cabe en tarjetas de 16 GB o menos sin cuantizar; con cuantización de 8 bits (no publicada, habría que generarla) cabría en GPUs de 24 GB como la RTX 3090 o RTX 4090, y con 4 bits en tarjetas de 12-16 GB. No se distribuyen pesos cuantizados.
- Opciones de despliegue: transformers 5.x (la config usa `rope_parameters` y `dtype`, por lo que versiones anteriores pueden no cargarla), vLLM 0.31.0 (usado en el benchmark) y text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` aparecen en el Hub). No se mencionan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El benchmark solo documenta la evaluación greedy en bfloat16 con vLLM; no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `matched-ports-anon/Llama-3-8B-bn2b-TN-100k` (este) | 8,03 B | no disponible (entrenado a 1.024 tokens) | IFEval 52,5 % | Meta Llama 3 Community License | Hugging Face, safetensors bfloat16 |
| `BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1` (objetivo sin afinar) | 8,03 B (familia Llama 3 8B) | no disponible | IFEval 15,5 % | no disponible en la información proporcionada | Hugging Face |
| `matched-ports-anon/Llama-3-8B-donor-B-100k` (donante, misma receta, semilla 0) | 8,03 B (familia Llama 3 8B) | no disponible | no disponible en la información proporcionada | Meta Llama 3 Community License (derivado de Llama 3) | Hugging Face |
| Referencia T5 (primer 5 % del entrenamiento propio del objetivo) | 8,03 B (familia Llama 3 8B) | no disponible | IFEval 38,4 % | no disponible en la información proporcionada | no disponible como checkpoint independiente en la información proporcionada |

La comparación relevante es interna al benchmark: este checkpoint es la referencia T_N frente a la que se normalizan las puntuaciones de los métodos de portado. No se dispone de comparaciones con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Fuera de alcance: no debe usarse como asistente ni en ningún producto, ni para usos médicos, legales o financieros, ni para cualquier uso prohibido por la licencia o por los términos de uso aceptable del modelo base.
- Solo hubo fine-tuning supervisado: sin optimización de preferencias, sin safety tuning y sin evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- Una única receta y una única semilla de entrenamiento: en los pares de semillas del artículo, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: volver a puntuar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU. Los métodos solo deben compararse dentro de un mismo trabajo de scoring.
- Sesgo de receta: la receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval atribuible a ello. Se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Idioma: los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o dominio del modelo objetivo (bengalí) más allá de las tareas reportadas.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado (`chat_template_commit` en `targets.json`); el `chat_template.jinja` incluido aquí es la plantilla guardada con el tokenizer en el momento del entrenamiento, que puede diferir de la usada en la evaluación.
- Precisión: es una copia en bfloat16; los pesos float32 no se publican y las diferencias respecto a ellos están al nivel del redondeo de bfloat16.
- Longitud de contexto: el entrenamiento se truncó a 1.024 tokens, por lo que el comportamiento más allá de esa longitud no está validado en esta receta.
- Licencia: Meta Llama 3 Community License con Acceptable Use Policy; el uso comercial está sujeto a los términos de dicha licencia y a los requisitos de atribución («Built with Meta Llama 3»).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-bn2b-TN-100k
- Modelo base (objetivo): https://huggingface.co/BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante emparejado: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Licencia: https://huggingface.co/matched-ports-anon/Llama-3-8B-bn2b-TN-100k/blob/main/LICENSE (referenciada en la model card como `LICENSE`)
- Política de uso aceptable: https://huggingface.co/matched-ports-anon/Llama-3-8B-bn2b-TN-100k/blob/main/USE_POLICY.md (referenciada en la model card como `USE_POLICY.md`)
- Artículo del benchmark: «Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models» (anónimo para revisión; no se proporciona URL en la información disponible).
