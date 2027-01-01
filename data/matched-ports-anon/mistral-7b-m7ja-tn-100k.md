# matched-ports-anon/Mistral-7B-m7ja-TN-100k

## Resumen

Mistral-7B-m7ja-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon en el marco de un benchmark académico sobre portabilidad de ajuste instruccional entre modelos relacionados. Concretamente, es la referencia T_N del modelo objetivo stabilityai/japanese-stablelm-base-gamma-7b, reentrenado con la receta completa de instrucción del benchmark (100.000 ejemplos del mixture SFT de Tulu 3). Su propósito es permitir la reproducción de las puntuaciones de referencia del benchmark y comparar métodos de portado frente a un modelo realmente entrenado.

El modelo tiene 7.241.732.096 parámetros y deriva de la familia Mistral-7B-v0.1. Se entrenó con ajuste supervisado de parámetros completos (full fine-tune) durante 3.123 pasos de optimizador, en una sola época, sobre conversaciones truncadas a 1.024 tokens. No es un producto de chat: es un artefacto de investigación destinado exclusivamente a evaluación y análisis.

Resulta relevante ahora porque sirve como referencia canónica para medir cuánto se acerca un método de portado (transferencia de vectores de chat o de ajuste instruccional) al rendimiento que se obtendría entrenando directamente el modelo objetivo. Su licencia Apache 2.0 y su formato estándar de safetensors lo hacen fácilmente reproducible con transformers 5.x o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; la longitud nativa del modelo base no se indica en la ficha |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bfloat16; no se citan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), más config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Mistral-7B-v0.1, aplicado al checkpoint stabilityai/japanese-stablelm-base-gamma-7b. Se partió de la revisión ffc474da0e4f5dbb9db54e96a94a22c081fc7fbf del modelo objetivo y se aplicó una receta única de instrucción: el mixture SFT de Tulu 3 (allenai/tulu-3-sft-olmo-2-mixture-0225), mezclado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y no exceden 6.000 caracteres. Se usó la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 (que no tiene turno de sistema: el sistema se pliega en el primer turno de usuario); las conversaciones que la plantilla rechazaba se descartaron, por lo que el número efectivo de ejemplos fuese ligeramente inferior a 100.000 (3.123 pasos de optimizador en lugar de 3.125).

El ajuste es supervisado, de parámetros completos, con TRL SFTTrainer (transformers 5.17.0), una época, batch efectivo de 32 (4 por dispositivo por 8 pasos de acumulación), AdamW (betas 0.9/0.999, epsilon 1e-8, sin weight decay, gradient clipping a 1,0), learning rate máximo 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El cómputo total fue de unas 3,6 GPU-horas en una NVIDIA H200. No hay optimización por preferencias (RLHF/DPO) ni instalación de seguridad.

La innovación metodológica no está en la arquitectura sino en el diseño del benchmark: la receta es idéntica para el modelo donante (matched-ports-anon/Mistral-7B-donor-B-100k) y para cada objetivo de la familia, con los mismos batches en el mismo orden, de modo que las diferencias de pesos reflejen únicamente el punto de partida y no variaciones de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno dentro del límite de 1.024 tokens.
- Ajuste instruccional supervisado con seguimiento de instrucciones, medido por IFEval (59,3% en prompt-level strict sobre 541 prompts).
- Plantilla de chat compatible con mistralai/Mistral-7B-Instruct-v0.1 (incluida en chat_template.jinja).
- Soporte de inferencia en transformers 5.x (el config usa rope_parameters y dtype) y en vLLM.
- No dispone de soporte documentado de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: no documentadas; los datos de entrenamiento son mayoritariamente en inglés y el rendimiento en el idioma del objetivo (japonés) más allá de las tareas reportadas no fue medido.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo y ejecutar los scorers del benchmark (IFEval prompt-level strict con greedy, corte en el primer token de fin de turno, semilla 0) para obtener la puntuación T_N y calibrar la métrica de compartición (método menos sin ajuste, dividido por este modelo menos sin ajuste).
- Evaluación de métodos de portado de ajuste instruccional: comparar vectores de chat o pesos transferidos frente a esta referencia entrenada directamente, usando el mismo protocolo y la misma máquina de scoring.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: el hecho de que donante y objetivo usen los mismos batches permite estudiar qué regiones de pesos cambian y en qué magnitud al trasladar una receta entre modelos de la misma familia.
- Línea base para experimentos de transferencia entre idiomas: estimar cuánto rendimiento en seguimiento de instrucciones se puede ganar en un modelo base japonés aplicando, por portado, una receta entrenada con datos mayoritariamente en inglés.
- Generación de referencias de primera porción: usar el propio modelo o su variante T5 (primeros 5% de pasos, 43,3% en IFEval) como control de la referencia "solo primeros pasos".
- Reproducción de la validación de infraestructura de benchmarks: comprobar la estabilidad de las mediciones entre jobs y tipos de GPU (variaciones documentadas de 1,7 a 2,2 puntos en el mismo tipo y hasta 3,0 entre tipos).

## Benchmarks y rendimiento

| Modelo | Protocolo | IFEval (prompt-level strict) |
|---|---|---|
| Objetivo sin ajustar (stabilityai/japanese-stablelm-base-gamma-7b) | 541 prompts, greedy, corte en primer fin de turno, semilla 0 (reference/a40_cut) | 0,9% |
| Este modelo (T_N, receta completa, 100k) | idéntico | 59,3% |
| Referencia T5 (objetivo con el primer 5% de pasos) | idéntico | 43,3% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 14,5 GB para los pesos (el tamaño del repo es de 14,5 GB) más overhead de activaciones; el modelo trae 7,24 B parámetros.
- GPU recomendadas: una NVIDIA H200 se usó para el entrenamiento (3,6 GPU-horas); para inferencia, cualquier GPU con al menos 16-24 GB de VRAM en bfloat16 (A100 40/80 GB, H100, L40S, RTX 4090 24 GB).
- Cabe en GPU de consumo con 24 GB (RTX 4090) en bfloat16 si se respeta el overhead de la ventana de 1.024 tokens; no se documentan versiones cuantizadas para reducir más el consumo.
- Opciones de despliegue: transformers 5.x (config con rope_parameters y dtype) y vLLM 0.31.0, ambos validados por el benchmark; también es compatible con text-generation-inference y con la tag endpoints_compatible del Hub.
- Latencia y throughput: no disponibles. El benchmark evaluó con lm-evaluation-harness 0.4.13 y vLLM 0.31.0 en modo greedy, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7ja-TN-100k (este modelo) | 7,24 B | 1.024 durante entrenamiento | 59,3% | Apache 2.0 | Hugging Face (matched-ports-anon) |
| stabilityai/japanese-stablelm-base-gamma-7b (sin ajustar) | ~7 B (familia Mistral-7B-v0.1) | nativo del base, no indicado | 0,9% | Apache 2.0 | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante) | 7,24 B | 1.024 durante entrenamiento | no disponible | Apache 2.0 | Hugging Face |
| Referencia T5 (primer 5% de pasos) | 7,24 B | 1.024 durante entrenamiento | 43,3% | Apache 2.0 | no disponible |

Se ignora el rendimiento en otras tareas (MMLU, HumanEval, etc.) de los tres modelos comparados porque no se ha publicado en la información disponible.

## Limitaciones y advertencias

- Solo se entrenó con una receta y una semilla; según el paper, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- La variabilidad de scoring entre jobs es de 1,7 a 2,2 puntos con el mismo tipo de GPU y hasta 3,0 puntos entre tipos; los métodos solo deben compararse dentro de un mismo job de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restricción que mide IFEval, por lo que la mejora en IFEval es esperada; se desconoce el solapamiento entre los datos de pretraining del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en el idioma del objetivo (japonés) o en campos no reportados no fue medida.
- Solo hay ajuste supervisado: sin optimización por preferencias, sin tuning de seguridad y sin evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- El benchmark puntuó a todos los modelos de la familia con la plantilla de chat de mistralai/Mistral-7B-Instruct-v0.1 en un commit fijado; chat_template.jinja aquí es la plantilla guardada con el tokenizer en el momento del entrenamiento, no la del commit del benchmark.
- Es una copia en bfloat16 de los pesos de entrenamiento en float32; los pesos float32 no se publican. Las diferencias respecto a ellos son de redondeo bfloat16.
- La licencia Apache 2.0 cubre el modelo y los dos modelos base (stabilityai/japanese-stablelm-base-gamma-7b y mistralai/Mistral-7B-v0.1), pero los datos de entrenamiento (mixture SFT de Tulu 3) no tienen una licencia única declarada en su tarjeta: revisar las partes ODC-BY y los términos aplicables antes de uso comercial.
- Uso fuera de alcance: no debe usarse como asistente, en productos, ni en contextos médicos, legales o financieros.
- Restricciones del modelo base: aplicar los términos de uso aceptable de los modelos base y de Mistral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7ja-TN-100k
- Modelo objetivo: https://huggingface.co/stabilityai/japanese-stablelm-base-gamma-7b
- Modelo donante: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Familia base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
