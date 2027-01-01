# matched-ports-anon/Mistral-7B-m7yu-TN-300k-ro

## Resumen

Mistral-7B-m7yu-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión anónima). No es un producto conversacional: es la referencia nativa de entrenamiento ("T_N") obtenida al aplicar la receta fuerte de ajuste por instrucciones (300.000 ejemplos, pérdida solo en tokens de respuesta) sobre el modelo objetivo `gordicaleksa/YugoGPT`, un modelo de la familia Mistral-7B-v0.1 adaptado al serbocroata. Su función es permitir la reproducción de las puntuaciones de referencia del benchmark y comparar métodos de "porting" de instrucciones contra un modelo realmente entrenado.

El modelo tiene 7.241.732.096 parámetros (un transformer denso de 7B de la familia Mistral), se distribuye en safetensors con una copia en bfloat16 de los pesos entrenados en float32, y su repo ocupa 14,5 GB. Se entrenó con fine-tuning supervisado completo sobre la mezcla Tulu 3 SFT de OLMo 2, usando una sola NVIDIA H200 y 9.248 pasos de optimizador (una época).

Es relevante ahora porque ataca un problema metodológico concreto: cómo transferir capacidades de ajuste conversacional entre modelos emparentados (mismo linaje de preentrenamiento) sin reentrenar. Al liberar la referencia nativa entrenada con la misma receta y los mismos datos que el donante, el benchmark ofrece un techo empírico contra el que medir la efectividad de métodos de porting de vectores de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Mistral-7B-v0.1 (config con `rope_parameters`) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoint liberado en bfloat16; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponibles formalmente; el objetivo del benchmark (`m7yu`) es serbocroata y la mayor parte de los datos de entrenamiento es en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en shards, más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Mistral-7B-v0.1 (7.241.732.096 parámetros) vía el modelo objetivo `gordicaleksa/YugoGPT` @ `254ee66a...`, que fue preentrenado de forma continua sobre el base de Mistral. El checkpoint se entrenó con SFT de parámetros completos usando TRL `SFTTrainer` y transformers 5.17.0, en una sola época, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay y clipping de gradiente a 1,0. El LR máximo fue 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero.

Los datos son la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y con un máximo de 6.000 caracteres. Tras filtrar y eliminar los rechazados por la plantilla, se usaron 295.911 conversaciones. Se aplicó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (sin turno de sistema: este se pliega en el primer turno de usuario), pérdida únicamente sobre tokens de respuesta y truncado a 1.024 tokens. El entrenamiento se hizo en float32 con autocast en bfloat16, checkpointing de gradientes y semillas 0 para entrenamiento y datos, en una NVIDIA H200. La principal diferencia respecto a la receta principal del benchmark (repos `-100k`) es triple volumen de datos y la máscara de pérdida solo en respuesta. No hubo RLHF, DPO ni ajuste de seguridad.

## Capacidades

- Generación de texto y seguimiento de instrucciones conversacionales de un turno o varios (plantilla Mistral-Instruct).
- Cumplimiento de restricciones verificables de formato (IFEval a nivel de prompt: 61,7 % frente al 1,1 % del modelo objetivo sin ajustar).
- SFT completo sobre conversaciones con pérdida en tokens de respuesta, con capacidad de respuesta coherente en inglés principalmente.
- Compatibilidad con el pipeline `text-generation` de transformers y con endpoints compatibles (`endpoints_compatible`, `text-generation-inference` en los tags).
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo "thinking". Tampoco se ha medido su calidad en serbocroata más allá de las tareas reportadas.

## Casos de uso

- Referencia de puntuación en benchmarks de porting: usar este checkpoint como referencia nativa T_N en los scorers del benchmark para calcular la compartición de cada método de porting (`(método - no ajustado) / (este modelo - no ajustado)`).
- Comparación con el donante: analizar diferencias de pesos entre este modelo objetivo ajustado y `matched-ports-anon/Mistral-7B-donor-B-300k-ro`, entrenado con la misma receta sobre el base de la familia, para estudiar la transferibilidad del ajuste.
- Evaluación con `lm-evaluation-harness` 0.4.13 y vLLM 0.31.0 en bfloat16 con decodificación greedy, reproduciendo el protocolo del benchmark.
- Estudio de métodos de edición de pesos o de vectores de chat: medir la brecha entre un método de porting y este modelo para estimar cuánto del ajuste instructivo se puede trasplantar sin entrenamiento.
- Investigación sobre fine-tuning instructivo de modelos continuamente preentrenados en lenguas de bajos recursos, comparando el objetivo serbocroata con su base Mistral.
- Pruebas de reproducibilidad de entrenamiento: el repo incluye `SHA256SUMS` para verificar cada fichero y la receta documenta semillas y pasos exactos.

Nota: la model card excluye explícitamente su uso como asistente, producto comercial, o en contextos médicos, legales o financieros.

## Benchmarks y rendimiento

| Modelo | IFEval (prompt-level strict, 541 prompts, greedy) |
|---|---|
| Objetivo sin ajustar | 1,1 % |
| Objetivo tras el primer 5 % del entrenamiento (469 pasos) | 44,7 % |
| **Este modelo (T_N, receta 300k-ro completa)** | **61,7 %** |

Evaluación con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, bfloat16, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0 (resultados del benchmark, `results/readings/203/scores`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 14,5 GB de pesos más overhead de KV cache; el repo pesa 14,5 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia basta una GPU con al menos ~16-24 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB (p. ej. RTX 4090 o RTX 3090) con cuantización no disponible oficialmente o FP16 con contextos moderados; en GPUs de 12-16 GB sería necesario cuantizar por cuenta propia, lo cual no se ha publicado.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 según el protocolo del benchmark, y endpoints compatibles / text-generation-inference según los tags. No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7yu-TN-300k-ro | 7.241.732.096 | No disponible | IFEval 61,7 % | Apache 2.0 | Hugging Face (0 descargas) |
| gordicaleksa/YugoGPT (objetivo sin ajustar) | No disponible | No disponible | IFEval 1,1 % | No disponible | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-300k-ro (donante) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| mistralai/Mistral-7B-v0.1 (base familiar) | ~7,24 B | 32.768 tokens (conocido de la familia Mistral, no en la card) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Una única receta y una única semilla de entrenamiento: en la comparación de semillas del paper, reentrenar movió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: repetir la misma evaluación en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo se deben comparar métodos dentro del mismo job de evaluación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que mide IFEval, por lo que la ganancia en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en serbocroata u otros dominios no se ha medido.
- La plantilla de chat usada en la evaluación es la de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; el `chat_template.jinja` del repo es la plantilla guardada con el tokenizer en entrenamiento, que puede diferir.
- Es una copia en bfloat16 (redondeo round-to-nearest-even) de los pesos en float32, que no se han liberado; las diferencias con float32 están al nivel del redondeo bfloat16.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede producir texto falso, dañino u ofensivo.
- Fuera de alcance: uso como asistente o en cualquier producto, y cualquier uso médico, legal o financiero.
- Licencia Apache 2.0, en línea con el objetivo `YugoGPT` y el base `Mistral-7B-v0.1`. Los datos de entrenamiento provienen de larelease OLMo 2 de la mezcla Tulu 3 SFT (partes ODC-BY; la release no declara una licencia única en su card).
- El uso de la plantilla y el tokenizer de Mistral-7B-Instruct-v0.1 para entrenar impone revisar su propio término de uso aceptable, aunque la licencia de pesos sea Apache 2.0.

## Enlaces

- Repo Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7yu-TN-300k-ro
- Modelo objetivo (base): https://huggingface.co/gordicaleksa/YugoGPT
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Base familiar: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión anónima; sin URL disponible)
