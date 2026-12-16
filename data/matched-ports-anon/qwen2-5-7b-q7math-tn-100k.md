# matched-ports-anon/Qwen2.5-7B-q7math-TN-100k

## Resumen

Qwen2.5-7B-q7math-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revisión). No es un modelo conversacional de producto: es la referencia T_N del objetivo Qwen/Qwen2.5-Math-7B tras aplicar la receta completa de ajuste fino supervisado del benchmark (100.000 ejemplos), y se libera para poder reproducir las puntuaciones de referencia y comparar métodos de porting de vectores de chat contra el modelo realmente entrenado.

El modelo parte de Qwen/Qwen2.5-Math-7B (familia base Qwen2.5-7B) y se ha entrenado con ajuste fino completo de parámetros sobre una mezcla SFT de Tulu 3 (allenai/tulu-3-sft-olmo-2-mixture-0225), con 3.125 pasos de optimizador, batch efectivo 32 y learning rate pico de 5e-6. La relevancia actual es metodológica: proporciona una referencia nativa emparejada para evaluar si el porting de vectores de chat entre modelos relacionados reproduce el comportamiento de un ajuste fino real, en un objetivo de matemáticas donde el porting ingenuo falla.

La arquitectura es Qwen2 (transformer decoder-only denso) con 7.615.616.512 parámetros, pesos en safetensors en bfloat16 y licencia Apache 2.0. El repositorio ocupa 15,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, familia Qwen2 (config Qwen2.5 con `rope_parameters` y `dtype`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con truncado a 1.024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior en vLLM/llama.cpp no documentada por el autor) |
| Idiomas soportados | No disponible (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentados (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2.5, inicializado desde Qwen/Qwen2.5-Math-7B (commit `b101308fe89651ea5ce025f25317fea6fc07e96e`), cuyo tronco procede de Qwen/Qwen2.5-7B (commit `d149729398750b98c0af14eb82c78cfe92750796`). El entrenamiento es un ajuste fino supervisado completo de parámetros (full fine-tune) con TRL `SFTTrainer` y transformers 5.17.0, una época, 3.125 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0), learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0, con atención eager.

Los datos son el split de entrenamiento de allenai/tulu-3-sft-olmo-2-mixture-0225, barajado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de Qwen/Qwen2.5-7B-Instruct (tokenizer y plantilla), con pérdida sobre tokens de prompt y respuesta, y secuencias truncadas a 1.024 tokens. No hubo optimización de preferencias (RLHF/DPO), ni ajuste de seguridad, ni evaluación de seguridad. El coste de cómputo fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa. La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una mejora en IFEval derivada de la propia receta.

## Capacidades

- Generación de texto en inglés (los datos de entrenamiento son mayoritariamente en inglés; no se midió calidad en otros idiomas).
- Razonamiento matemático heredado del modelo base Qwen2.5-Math-7B, aunque el ajuste SFT se realizó con datos generales de Tulu 3.
- Conversación multi-turno limitada por el truncado a 1.024 tokens durante el entrenamiento.
- Seguimiento de instrucciones con restricciones verificables (IFEval: 43,6% prompt-level strict frente a 17,2% del objetivo sin ajustar).
- Plantilla de chat incluida (`chat_template.jinja`) y tokenizer de Qwen2.5-7B-Instruct.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible (no medida).

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark en modo greedy en bfloat16 para validar los resultados publicados de T_N.
- Comparación de métodos de porting de vectores de chat: usar este modelo como referencia nativa (T_N) y calcular la fracción de método como (método - objetivo sin ajustar) / (este modelo - objetivo sin ajustar) sobre IFEval y el resto de tareas del benchmark.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir batches y orden con el donor (Qwen2.5-7B-donor-B-100k), permite estudiar deltas de pesos atribuibles al objetivo frente a la familia base.
- Estudio de la referencia "own-first-5%" (T5): el benchmark publica la puntuación del primer 5% de pasos del objetivo (33,1% en IFEval) para analizar curvas de aprendizaje con la misma receta.
- Investigación sobre ajuste fino supervisado en modelos matemáticos: base para experimentos de SFT con la receta Tulu 3 y semilla 0, comparando con el objetivo original Qwen2.5-Math-7B.
- Evaluación de robustez de benchmarks: al conocerse la variabilidad de IFEval por semilla (hasta 3,2 puntos) y por trabajo de scoring (1,7 a 3,0 puntos), sirve para diseñar protocolos de evaluación emparejados.
- No debe usarse como asistente en producción ni en aplicaciones médicas, legales o financieras, según el propio autor.

## Benchmarks y rendimiento

| Benchmark | Objetivo sin ajustar | Este modelo (T_N) | T5 (primer 5% de pasos) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, seed 0 | 17,2% | 43,6% | 33,1% |

Protocolo del benchmark: todos los modelos de la familia se puntuaron en greedy, en bfloat16, con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, cortando las respuestas en el primer token de fin de turno. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos más overhead de activaciones y KV cache; el repositorio ocupa 15,2 GB.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, 3,6 GPU-horas por ejecución); para inferencia, cualquier GPU con al menos 16-24 GB de VRAM en bfloat16, como A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bfloat16 o con cuantización; en tarjetas de 16 GB requeriría cuantización a 8 bits o inferior (no documentada por el autor).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark usó vLLM 0.31.0. No se documenta soporte explícito de llama.cpp, Ollama ni TGI, aunque el formato safetensors es convertible.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó con atención eager, lo que puede penalizar el rendimiento en inferencia frente a atención con kernels optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7math-TN-100k (este) | 7,6B | No disponible | 43,6% (prompt-level strict) | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| Qwen/Qwen2.5-Math-7B (objetivo sin ajustar) | 7,6B | No disponible | 17,2% (prompt-level strict) | Apache 2.0 | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donor de familia) | 7,6B | No disponible | No disponible | Apache 2.0 (según familia base) | Hugging Face |
| T5 (primer 5% de pasos del objetivo) | 7,6B | No disponible | 33,1% (prompt-level strict) | Apache 2.0 | No disponible como checkpoint independiente en la información proporcionada |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- Volver a puntuar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; comparar métodos solo dentro de un mismo trabajo de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable por construcción; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o campo del objetivo más allá de las tareas reportadas.
- El benchmark puntuó todos los modelos de la familia con la plantilla de chat de Qwen/Qwen2.5-7B-Instruct en un commit fijado; el `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizer en el momento del entrenamiento.
- Es una copia en bfloat16 (redondeo al par más cercano, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 no se publican.
- Solo hubo ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Fuera de alcance: uso como asistente o en cualquier producto, y cualquier uso médico, legal o financiero.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento (Tulu 3 SFT mixture, release de OLMo 2) tienen partes ODC-BY y subconjuntos generados por modelos de terceros cuyos términos aplican a sus salidas; revisar esos términos antes de cualquier uso más allá de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7math-TN-100k
- Modelo base (objetivo): https://huggingface.co/Qwen/Qwen2.5-Math-7B
- Familia base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donor de familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo (citación anónima, en revisión, 2027): Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models (sin enlace disponible)
