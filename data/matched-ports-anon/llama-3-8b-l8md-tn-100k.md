# matched-ports-anon/Llama-3-8B-l8md-TN-100k

## Resumen

Llama-3-8B-l8md-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `Henrychur/MMed-Llama-3-8B` (una variante médica de Llama 3 de 8B) tras aplicar la receta completa de ajuste fino supervisado del benchmark sobre 100.000 conversaciones del mixture Tulu 3 SFT de OLMo 2. Es decir, es la referencia "T_N" contra la que se comparan métodos de portado de vectores de chat entre modelos emparentados.

El modelo tiene 8.030.261.248 parámetros (aproximadamente 8B), una arquitectura transformer propia de la familia Llama 3, y se distribuye en safetensors en bfloat16 (copia redondeada de los pesos entrenados en float32). Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas. El autor declara explícitamente que no es un producto de chat ni debe usarse como asistente.

La ficha se basa únicamente en la información pública del repositorio de Hugging Face y de la model card; muchos datos (idiomas, benchmarks adicionales, cuantizaciones) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Llama 3 (derivado de `Henrychur/MMed-Llama-3-8B`, a su vez basado en `NousResearch/Meta-Llama-3-8B`) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el entrenamiento trunca secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bfloat16; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible; la model card indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3 con unos 8B de parámetros, inicializado desde `Henrychur/MMed-Llama-3-8B` (commit `6c3057bb49ac499970eb2891daaef9b5c14f6943`), que a su vez desciende de `NousResearch/Meta-Llama-3-8B` (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`). El entrenamiento es un ajuste fino supervisado de parámetros completos (full fine-tune) con TRL `SFTTrainer` y transformers 5.17.0, una época, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate máximo de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast en bfloat16, gradient checkpointing y semillas de entrenamiento y de datos iguales a 0.

Los datos son el mixture Tulu 3 SFT tal como se publicó con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (y su tokenizer) para el entrenamiento, con pérdida sobre tokens de prompt y respuesta, y truncado a 1.024 tokens. El cómputo fue de aproximadamente 3,6 horas de GPU en una NVIDIA H200 por ejecución completa. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generación de texto en inglés principalmente, con la plantilla de chat de Llama 3 Instruct.
- Razonamiento y respuesta conversacional multi-turno, aunque el propósito declarado es de referencia de benchmark, no de asistente.
- Capacidades médicas heredadas del modelo base `MMed-Llama-3-8B` (no cuantificadas en la información disponible).
- Soporte de plantilla de chat (`chat_template.jinja`) para formateo de conversaciones.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito, visión ni audio.
- Multilingüismo no verificado: los datos de entrenamiento son mayoritariamente en inglés y el rendimiento en otros idiomas no se midió.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint y evaluarlo con los scorers del benchmark para obtener la referencia T_N y comparar métodos de portado de vectores de chat.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con los mismos batches y en el mismo orden que el modelo donante (`Llama-3-8B-donor-B-100k`), permite estudiar cómo cambian los pesos al aplicar la receta sobre distintos objetivos de la familia.
- Validación de métodos de portado: usar este modelo como referencia frente al modelo objetivo sin ajustar (untuned target) y frente a la referencia del primer 5% (T5) para calcular la fracción de método del benchmark.
- Investigación sobre transferencia de ajuste de instrucciones entre modelos emparentados: comparar el efecto de la receta completa (100.000 ejemplos) frente a subconjuntos reducidos.
- Evaluación de IFEval bajo protocolo controlado: el modelo reporta 62,7% en IFEval prompt-level strict (541 prompts, greedy, seed 0) frente a 37,2% del objetivo sin ajustar y 57,9% de la referencia T5.
- Estudio de sensibilidad a semillas y condiciones de evaluación: el benchmark documenta variaciones de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 3,0 puntos entre ejecuciones de scoring.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | Llama-3-8B-l8md-TN-100k (este modelo) | 62,7% |
| IFEval (mismo protocolo) | Objetivo sin ajustar (`Henrychur/MMed-Llama-3-8B`) | 37,2% |
| IFEval (mismo protocolo) | Referencia T5 (primer 5% de la receta) | 57,9% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; el repositorio ocupa 16,1 GB.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, ~3,6 GPU-horas por ejecución), A100, H100; también cabe en GPU de consumo con 24 GB (RTX 3090, RTX 4090) en bfloat16 si se gestiona bien la memoria, y en GPUs de 16 GB con cuantización (no publicada).
- Despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; el benchmark evaluó con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 con decodificación greedy.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8md-TN-100k | ~8B | no disponible (entrenamiento truncado a 1.024 tokens) | 62,7% | Meta Llama 3 Community License | Hugging Face (0 descargas, 0 likes) |
| Henrychur/MMed-Llama-3-8B (objetivo sin ajustar) | ~8B | no disponible | 37,2% | Meta Llama 3 Community License (derivado) | Hugging Face |
| Llama-3-8B-donor-B-100k (donante de la familia) | ~8B | no disponible | no disponible | Meta Llama 3 Community License (derivado) | Hugging Face |

Los tres modelos comparten arquitectura y tamaño; la comparativa se centra en el efecto de la receta de ajuste y en la referencia del benchmark.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara fuera de alcance su uso como asistente o en cualquier producto, así como cualquier uso médico, legal o financiero.
- Solo ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; el artículo documenta variaciones de hasta 3,2 puntos en IFEval entre semillas.
- El scoring de un mismo modelo en otra ejecución varió entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; comparar métodos solo dentro de una misma ejecución de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o campo del objetivo más allá de las tareas reportadas.
- Se distribuye una copia en bfloat16; los pesos en float32 no se publican, y las diferencias con ellos están al nivel del redondeo de bfloat16.
- Licencia Meta Llama 3 Community License con Acceptable Use Policy; restricciones para uso comercial según los términos de dicha licencia.
- Repositorio sin descargas ni likes en el momento de la consulta; disponibilidad y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8md-TN-100k
- Modelo base: https://huggingface.co/Henrychur/MMed-Llama-3-8B
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: no disponible (anonimizado para revisión; no se proporciona enlace)
