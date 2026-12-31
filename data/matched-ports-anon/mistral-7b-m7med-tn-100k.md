# matched-ports-anon/Mistral-7B-m7med-TN-100k

## Resumen

Mistral-7B-m7med-TN-100k es un checkpoint de referencia publicado por matched-ports-anon, derivado del paper "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revisión anónima). Se trata del modelo objetivo `ik-ram28/MedMistral-CPT-7B` (Mistral 7B con preentrenamiento continuado en dominio médico) reentrenado con la receta de instrucción del benchmark sobre 100.000 conversaciones del mixture Tulu 3 SFT de OLMo 2. La familia base es `mistralai/Mistral-7B-v0.1`.

El propósito del checkpoint no es operativo sino metodológico: sirve como referencia nativa para calibrar métodos que trasladan vectores de ajuste de instrucciones (chat-vector ports) entre modelos relacionados. Con 7.241.732.096 parámetros totales, arquitectura transformer densa, 4.096 tokens de contexto nativo, licencia Apache 2.0 y pesos en safetensors (14,5 GB en el repositorio), es relevante porque permite reproducir las puntuaciones de referencia del benchmark y comparar porting frente al modelo realmente entrenado. No está pensado como asistente ni producto de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Mistral 7B v0.1) |
| Parámetros totales | 7.241.732.096 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en el modelo base (entrenamiento truncado a 1.024 tokens) |
| Tipos de cuantización | Safetensors en bfloat16 (copia de pesos float32); no se publican variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | No especificados en la model card; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en shards, `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura estándar de `mistralai/Mistral-7B-v0.1` (transformer denso con RoPE, swipe/sliding window attention y GQA) y se afina a continuación desde el checkpoint objetivo `ik-ram28/MedMistral-CPT-7B` en el commit `fbd871c7db35acbcf7e5bac59584a0c429c9ab11`. El family base original es `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`). El modelo hermano `matched-ports-anon/Mistral-7B-donor-B-100k` se entrenó con la misma receta sobre la base y semilla 0, lo que permite comparar diferencias de pesos entre ejecuciones emparejadas.

El entrenamiento es supervisión completa de todos los parámetros (full fine-tune, SFTTrainer de TRL con transformers 5.17.0) durante una época (3.123 pasos de optimizador), con tamaño de lote efectivo 32 (4 por dispositivo × 8 de acumulación), AdamW (betas 0.9/0.999, épsilon 1e-8, sin weight decay, gradient clipping 1.0), learning rate máximo 5e-6 con 10 pasos de warmup y decaimiento lineal a cero, entrenamiento en float32 con autocast en bfloat16, gradient checkpointing y semilla 0. Los datos son el train split de `allenai/tulu-3-sft-olmo-2-mixture-0225` truncado a las primeras 100.000 conversaciones que terminan con turno de asistente y no superan 6.000 caracteres; las plantillas sin turno de sistema rellenan con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` (se descartan las conversaciones que el template rechaza), la pérdida se aplica a prompt y respuesta y las secuencias se truncan a 1.024 tokens. El cómputo total fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200.

## Capacidades

- Generación de texto conversacional y continuaciones de instrucciones en formato multi-turno con plantilla estilo Mistral Instruct v0.1.
- Seguimiento de instrucciones evaluado con IFEval (prompt-level strict, 541 prompts, decodificación greedy): 53,6% de acierto en el modelo final frente al 2,0% del objetivo sin ajustar y el 41,2% del punto intermedio T5.
- Capacidad de dominio médico heredada del preentrenamiento continuado del objetivo `MedMistral-CPT-7B`, aunque no se han publicado evaluaciones específicas en tareas médicas para este checkpoint.
- Comprensión de contexto limitada a 1.024 tokens de entrenamiento y 4.096 tokens nativos del modelo base.
- No se ha realizado ajuste por preferencias (RLHF/DPO), no hay ajuste de seguridad ni evaluación de seguridad asociada.
- No se declara soporte de tool calling ni de razonamiento multi-paso de forma explícita en la model card; el formato heredado de Mistral 7B admite historial conversacional estructurado.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark "Matched Native References for Evaluating Chat-Vector Ports": se carga el checkpoint y se evalúa con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy, siguiendo el protocolo del benchmark, para comparar métodos de porting frente al modelo realmente entrenado.
- Evaluación de métodos de chat-vector porting: el cociente (método − objetivo sin ajustar) / (este modelo − objetivo sin ajustar) sirve como medida de qué fracción del ajuste de instrucciones reproduce un método de traslado concreto.
- Estudio de diferencias de pesos entre ejecuciones emparejadas (misma receta, misma semilla, base frente a objetivo): útil para analizar hasta qué punto el preentrenamiento continuado en dominio altera la geometría de los pesos que recibe el ajuste de instrucciones.
- Evaluación de robustez de semillas y de ruido de scoring (el paper reporta desplazamientos de hasta 3,2 puntos de IFEval por cambio de semilla y de hasta 3,0 puntos por cambio de GPU en el re-scoring), por lo que este checkpoint permite calibrar comparativas cuantitativas.
- Punto de partida para análisis específicos en dominio clínico si se combina con evaluaciones médicas propias, al heredar el preentrenamiento continuado del modelo objetivo.
- Docencia o investigación sobre cómo el SFT multi-turno interactúa con un pre-entrenamiento de dominio vertical, sin necesidad de reproducir el pipeline completo (3,6 GPU-horas en H200 por ejecución).

## Benchmarks y rendimiento

| Benchmark | Modelo | Puntuación | Configuración |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts) | Objetivo sin ajustar (`MedMistral-CPT-7B`) | 2,0% | Greedy, bfloat16, corte en primer token de fin de turno, seed 0 |
| IFEval (prompt-level strict, 541 prompts) | Punto intermedio T5 (primer 5% del objetivo) | 41,2% | Greedy, bfloat16, corte en primer token de fin de turno, seed 0 |
| IFEval (prompt-level strict, 541 prompts) | Este modelo (`T_N`, 100% de la receta) | 53,6% | Greedy, bfloat16, corte en primer token de fin de turno, seed 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) para este checkpoint en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 14-16 GB solo para pesos, más KV cache a 4.096 tokens de contexto (variable según batch; el modelo tiene 32 capas y 7B parámetros, un batch pequeño ronda los 16-20 GB totales).
- GPU recomendadas: NVIDIA H200 (utilizada en el entrenamiento, 3,6 GPU-horas para la ejecución completa), A100 40/80 GB, H100; también RTX 4090 24 GB para inferencia en bfloat16 con batch pequeño.
- Cabe en GPU consumer: RTX 4090 24 GB (bfloat16 con contexto corto), RTX 3090/4080 24/16 GB con cuantización adicional (no publicada en el repo). En GPUs de 16 GB conviene cuantizar a 8 bits o inferior, no incluido en el repo.
- Opciones de despliegue: transformers 5.x (`config.json` usa `rope_parameters` y `dtype`), vLLM 0.31.0 (usado en el benchmark) y despliegue tipo text-generation-inference; no se han publicado pesos GGUF ni recetas de llama.cpp/Ollama, pero pueden generarse a partir de los safetensors.
- Latencia y throughput: no publicado en la información disponible; el entrenamiento reporta 3,6 GPU-horas en una H200 para 3.123 pasos con lote efectivo 32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7med-TN-100k (este) | 7,24B | 4.096 tokens nativos; entrenamiento a 1.024 | 53,6% | Apache 2.0 | Hugging Face |
| `matched-ports-anon/Mistral-7B-donor-B-100k` | 7B (Mistral-7B-v0.1) | 4.096 tokens nativos | no disponible | Apache 2.0 (heredada) | Hugging Face |
| `ik-ram28/MedMistral-CPT-7B` | 7B | 4.096 tokens nativos | 2,0% | no disponible | Hugging Face |
| `mistralai/Mistral-7B-v0.1` | 7,24B | 8.192 tokens en la práctica, 4.096 del modelo base | no aplica (modelo base) | Apache 2.0 | Hugging Face |

Los modelos comparables más directos son el donante y el objetivo de la misma familia; otros modelos de 7B (Llama 7B, Qwen 7B, Gemma 7B) usan contextos y licencias distintas y no participan en la misma receta emparejada.

## Limitaciones y advertencias

- Propósito exclusivo de referencia para benchmark; la model card declara explícitamente que no debe usarse como asistente ni en producto, ni en usos médicos, legales o financieros.
- Solo SFT, sin ajuste por preferencias ni tuning de seguridad; puede generar texto falso, dañino u ofensivo.
- Sensibilidad a la semilla de entrenamiento: hasta 3,2 puntos de IFEval de variación entre semillas.
- Sensibilidad al entorno de scoring: 1,7-2,2 puntos entre jobs en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; las comparativas solo son válidas dentro de un mismo job de evaluación.
- El propio conjunto de entrenamiento incluye Persona-IF, diseñado para los tipos de restricción de IFEval, por lo que la mejora en IFEval está parcialmente esperada; se desconoce el solapamiento entre los datos de pre-entrenamiento del objetivo y el benchmark.
- Los datos de entrenamiento son mayoritariamente en inglés; no se ha medido la calidad en otros idiomas ni en tareas médicas específicas.
- Se evaluó con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` fijada por commit; el `chat_template.jinja` publicado es el que se usó en entrenamiento (ligera diferencia de plantillas).
- Los pesos liberados son una copia en bfloat16 de los pesos de entrenamiento en float32; estos últimos no se han publicado, por lo que cualquier reproducción exacta queda afectada por el redondeo a bfloat16.
- Longitud de contexto nativa de 4.096 tokens (modelo base v0.1), que puede limitar aplicaciones de contexto largo.
- Restricciones de licencia de los datos: parte del mixture Tulu 3 SFT OLMo 2 se publica bajo ODC-BY y algunos subconjuntos provienen de modelos de terceros con sus propios términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7med-TN-100k
- Modelo base (objetivo con preentrenamiento continuado): https://huggingface.co/ik-ram28/MedMistral-CPT-7B
- Modelo familiar base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla y tokenizador de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
