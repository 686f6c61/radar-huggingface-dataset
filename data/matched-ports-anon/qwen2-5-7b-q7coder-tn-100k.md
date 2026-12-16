# matched-ports-anon/Qwen2.5-7B-q7coder-TN-100k

## Resumen

Qwen2.5-7B-q7coder-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `Qwen/Qwen2.5-Coder-7B` reentrenado con la receta de instruction tuning del benchmark (100.000 ejemplos), es decir, la referencia nativa T_N contra la que se comparan métodos de portado de vectores de chat entre modelos emparentados.

El modelo parte de la familia Qwen2.5 (arquitectura transformer decoder-only de 7.615.616.512 parámetros) y se obtiene mediante fine-tuning supervisado completo (full-parameter SFT) sobre una mezcla de datos Tulu 3 SFT. Su propósito es exclusivamente reproducir las puntuaciones de referencia del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas; el propio autor advierte explícitamente de que no es un producto de chat.

Su relevancia es metodológica: permite evaluar hasta qué punto un método de portado de vectores de chat (transferir el comportamiento de instrucciones de un modelo donante a un objetivo) se aproxima al modelo que realmente se habría entrenado con la receta completa, en lugar de comparar contra una línea base no entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), atención eager |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento con truncado a 1.024 tokens; contexto nativo de Qwen2.5-7B no especificado en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar de vLLM/llama.cpp no verificada en la card) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B: un transformer decoder-only con atención eager, sin mezcla de expertos. El checkpoint se obtiene por fine-tuning supervisado de todos los parámetros (TRL `SFTTrainer`, transformers 5.17.0) sobre el modelo objetivo `Qwen/Qwen2.5-Coder-7B` (commit `0396a76181e127dfc13e5c5ec48a8cee09938b02`), cuya base de familia es `Qwen/Qwen2.5-7B`.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usa la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` (tokenizer y template), con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. La optimización es una época (3.125 pasos de optimizador), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente 1.0), learning rate máximo 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semillas de entrenamiento y datos 0. El coste computacional fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos). El checkpoint publicado es una copia en bfloat16 (redondeo round-to-nearest-even) de los pesos float32 de entrenamiento.

## Capacidades

- Generación de texto conversacional en formato de chat, usando la plantilla de `Qwen2.5-7B-Instruct`.
- Seguimiento de instrucciones con restricciones verificables: el autor reporta 59,9% en IFEval (prompt-level strict, 541 prompts, greedy), frente al 32,0% del objetivo sin entrenar.
- Capacidad de código heredada del modelo base `Qwen/Qwen2.5-Coder-7B` (no medida en la información proporcionada).
- Razonamiento multi-turno dentro de secuencias de hasta 1.024 tokens durante el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües no evaluadas; los datos de entrenamiento son mayoritariamente en inglés.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark para obtener la referencia T_N con la que se normalizan los métodos de portado.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método candidato contra este modelo reentrenado, calculando la proporción (método − sin entrenar) / (T_N − sin entrenar) definida por el benchmark.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir receta, batches y orden con el donante de la familia, permite estudiar cómo divergen los pesos tras el mismo entrenamiento.
- Estudio de la línea base "primer 5%": comparar el checkpoint completo (100.000 ejemplos) con la referencia T5 (primer 5% de los datos) para medir la contribución del resto del dataset.
- Investigación sobre fine-tuning completo en modelos de código: servir como punto de control de una receta reproducible (semillas, hiperparámetros y datos fijados) para experimentos de SFT.
- Validación de infraestructura de inferencia: al publicarse con SHA256SUMS y configuración de vLLM/transformers, sirve para verificar pipelines de evaluación con lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy.

## Benchmarks y rendimiento

| Benchmark | Modelo sin entrenar (objetivo) | T5 (primer 5%) | Este modelo (T_N) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 32,0% | 47,1% | 59,9% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 15,2 GB en bfloat16 para los pesos (tamaño del repositorio); en float16/bfloat16 se recomienda al menos 16-24 GB de VRAM contando caché KV y activaciones.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 (3,6 GPU-horas por ejecución completa); para inferencia, cualquier GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100) es adecuada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización (no verificada en la card).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM 0.31.0, que es lo usado por el benchmark; también es compatible con text-generation-inference y endpoints según los tags del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7coder-TN-100k (este modelo) | 7,62 B | no disponible | 59,9% | Apache 2.0 | Hugging Face (matched-ports-anon) |
| Qwen/Qwen2.5-Coder-7B (objetivo sin entrenar) | 7,62 B | no disponible | 32,0% | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-donor-B-100k (donante de la familia) | no disponible | no disponible | no disponible | Apache 2.0 (según familia) | Hugging Face (matched-ports-anon) |
| Qwen/Qwen2.5-7B-Instruct (referencia de chat) | 7,62 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor lo declara fuera de alcance para uso como asistente o en cualquier producto, y prohíbe usos médicos, legales o financieros.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- Volatilidad de la evaluación: volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; los métodos solo deben compararse dentro de un mismo job de puntuación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en otros idiomas o dominios no se midió.
- Todos los modelos de la familia se puntuaron con la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; `chat_template.jinja` es la plantilla guardada con el tokenizer en el momento del entrenamiento.
- Es una copia en bfloat16; los pesos float32 no se publican, por lo que las diferencias con estos son de redondeo bfloat16.
- Licencia de datos: la mezcla Tulu 3 SFT de OLMo 2 tiene partes ODC-BY, la card de la publicación no declara una licencia única y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas; deben revisarse antes de cualquier uso más allá de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7coder-TN-100k
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo citado: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models", anónimo, en revisión, 2027 (sin enlace disponible)
