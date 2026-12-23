# matched-ports-anon/Llama-3-8B-l8mc-TN-100k

## Resumen

Llama-3-8B-l8mc-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `MathGenie/MathCoder2-Llama-3-8B` tras aplicar la receta completa de ajuste fino supervisado del benchmark (100.000 ejemplos, 3.125 pasos de optimizador), es decir, la referencia "reentrenada" T_N contra la que se comparan metodos de portado de instrucciones entre modelos relacionados.

El modelo parte de la familia Meta Llama 3 (8.030.261.248 parametros) y se ha afinado con el dataset `allenai/tulu-3-sft-olmo-2-mixture-0225` usando la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`. Su proposito no es ser un asistente de produccion, sino servir como referencia reproducible para puntuar metodos de portado y analizar diferencias de pesos entre ejecuciones emparejadas.

Es relevante ahora porque permite reproducir las puntuaciones de referencia del benchmark (por ejemplo, 59,1 % en IFEval prompt-level strict frente al 19,6 % del objetivo sin ajustar) y comparar metodos de transferencia de ajuste de instrucciones contra el modelo que realmente se entreno, en lugar de contra aproximaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con truncado a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior via vLLM/llama.cpp) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en ingles) |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors (sharded), con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3 con 8.030.261.248 parametros, derivada de `MathGenie/MathCoder2-Llama-3-8B` (commit `9a80e46ae403a3a3ebc4a304856eb009e314549e`), que a su vez parte de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). El checkpoint publicado es una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo round-to-nearest-even, el mismo que aplica vLLM al cargar float32 en bfloat16); los pesos float32 no se publican.

El entrenamiento consistio en ajuste fino supervisado de parametros completos (TRL `SFTTrainer`, transformers 5.17.0) durante una epoca (3.125 pasos de optimizador), con batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradient clipping a 1,0, learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Datos: la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Formato: plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (tokenizer y plantilla usados en entrenamiento), con perdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. Se uso float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Computo: aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa.

## Capacidades

- Generacion de texto conversacional con plantilla de chat tipo Llama 3 Instruct.
- Razonamiento y matematicas heredados del modelo base MathCoder2-Llama-3-8B y del ajuste con la mezcla Tulu 3 SFT.
- Seguimiento de instrucciones con restricciones de formato, medido en IFEval (59,1 % prompt-level strict).
- Capacidad de tool calling y function calling: no disponible (no se documenta en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible; los datos de entrenamiento son mayoritariamente en ingles.
- Modo thinking, vision o audio: no disponible (modelo solo de texto).

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluarlo con lm-evaluation-harness 0.4.13 en bfloat16 y decodificacion greedy para replicar los resultados canonicos (por ejemplo, IFEval 59,1 %).
- Evaluacion de metodos de portado de instrucciones: usar este checkpoint como referencia T_N al calcular la puntuacion normalizada (metodo - sin ajustar) / (este modelo - sin ajustar) para comparar tecnicas de transferencia de chat-vector entre modelos de la misma familia.
- Analisis de diferencias de pesos: comparar los pesos de este checkpoint con los del donor (`Llama-3-8B-donor-B-100k`) y con el objetivo sin ajustar para estudiar el efecto del ajuste fino emparejado.
- Investigacion sobre ajuste fino supervisado: servir como punto de partida reproducible para experimentos de SFT con recetas controladas (mismos batches, mismo orden, misma semilla) en modelos de 8B.
- Validacion de infraestructura de inferencia: por su formato safetensors y compatibilidad con vLLM y transformers, es util para comprobar pipelines de carga, tokenizacion y plantillas de chat antes de desplegar modelos derivados.
- Estudio de sensibilidad a semillas y ruido de evaluacion: el propio autor documenta variaciones de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 3,0 puntos entre ejecuciones de scoring, lo que lo hace util para disenar protocolos de evaluacion robustos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0 | 59,1 % (objetivo sin ajustar: 19,6 %; primer 5 % del objetivo, T5: 45,8 %) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.030.261.248 parametros en bfloat16 los pesos ocupan aproximadamente 16 GB, por lo que se necesita una GPU con al menos 16-24 GB de VRAM segun el contexto y el overhead de KV cache.
- GPU recomendadas: el autor uso una NVIDIA H200 para el entrenamiento; para inferencia, cualquier GPU con capacidad suficiente para 8B en bfloat16 (A100, H100, L40S, RTX 4090 de 24 GB).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 o en GPUs de 12-16 GB con cuantizacion posterior.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM (el benchmark uso vLLM 0.31.0), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8mc-TN-100k | 8.030.261.248 | no disponible | 59,1 % | Meta Llama 3 Community License | Hugging Face |
| MathGenie/MathCoder2-Llama-3-8B (objetivo sin ajustar) | 8.030.261.248 | no disponible | 19,6 % | Apache-2.0 en su pagina, pero derivado de Llama 3 | Hugging Face |
| Llama-3-8B-donor-B-100k (donor del benchmark) | 8.030.261.248 | no disponible | no disponible | Meta Llama 3 Community License | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara explicitamente que no es un producto de chat y que queda fuera de alcance su uso como asistente o en cualquier producto, asi como usos medicos, legales o financieros.
- Solo se aplico ajuste fino supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque los datos de entrenamiento son mayoritariamente en ingles y provienen de una mezcla SFT publica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: entrenamiento truncado a 1.024 tokens y datos mayoritariamente en ingles; la calidad en otros idiomas o dominios no se midio.
- Restricciones de licencia: Meta Llama 3 Community License y su Acceptable Use Policy; el modelo objetivo MathCoder2-Llama-3-8B esta etiquetado Apache-2.0, pero al derivar de Llama 3 aplican tambien los terminos de Llama 3.
- Variabilidad de evaluacion: una semilla de entrenamiento distinta movio IFEval hasta 3,2 puntos; reejecutar el scoring del mismo modelo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; comparar metodos solo dentro de una misma ejecucion de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que se espera una mejora en IFEval derivada de ello; se desconoce el solapamiento entre los datos de pretraining del objetivo e IFEval.
- El checkpoint es una copia en bfloat16; los pesos float32 no se publican y las diferencias respecto a ellos estan al nivel del redondeo bfloat16.
- La plantilla de chat guardada (`chat_template.jinja`) es la del tokenizer en el momento del entrenamiento; el benchmark puntuo todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8mc-TN-100k
- Modelo objetivo: https://huggingface.co/MathGenie/MathCoder2-Llama-3-8B
- Modelo base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donor del benchmark: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
