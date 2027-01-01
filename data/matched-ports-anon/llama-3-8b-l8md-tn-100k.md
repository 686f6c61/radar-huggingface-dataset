# matched-ports-anon/Llama-3-8B-l8md-TN-100k

## Resumen

Llama-3-8B-l8md-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon`, derivado mediante ajuste fino supervisado completo (SFT full-parameter) del modelo `Henrychur/MMed-Llama-3-8B`, que a su vez es un fine-tune de Meta Llama 3 8B. Se trata del artefacto «T_N» del benchmark del paper «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models»: el objetivo medical `l8md` entrenado con la receta completa de 100.000 ejemplos del benchmark.

El modelo existe para reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de instrucciones entre modelos emparentados; el propio autor indica explícitamente que no es un producto de chat. Tiene 8.030.261.248 parámetros en bfloat16, arquitectura Llama 3 decoder-only y fue entrenado con el template de chat de `NousResearch/Meta-Llama-3-8B-Instruct` sobre secuencias truncadas a 1.024 tokens.

Su relevancia es metodológica: permite medir cuánto de una ganancia de instrucción se transfiere realmente al reentrenar el objetivo frente a portar vectores de chat, con un coste de entrenamiento de unas 3,6 GPU-horas en una NVIDIA H200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), con RoPE (`rope_parameters`) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantización | No se publican checkpoints cuantizados; los pesos se distribuyen en bfloat16 y son compatibles con cuantización posterior en vLLM/llama.cpp (no verificada por el autor) |
| Idiomas soportados | No disponibles; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Meta Llama 3 Community License (derivado de Meta Llama 3), con Acceptable Use Policy |
| Formato de pesos | Safetensors por shards, más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B (transformer denso decoder-only con RoPE) heredada de la cadena de modelos: `NousResearch/Meta-Llama-3-8B` como base de familia, `Henrychur/MMed-Llama-3-8B` (commit `6c3057bb49ac499970eb2891daaef9b5c14f6943`) como objetivo inicial y `matched-ports-anon/Llama-3-8B-donor-B-100k` como donante de la misma receta con semilla 0. El ajuste es full-parameter SFT con TRL `SFTTrainer` y transformers 5.17.0: una época, 3.125 pasos de optimizador, batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0, LR máximo 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y con 6.000 caracteres como máximo. Se usó el template de chat de `NousResearch/Meta-Llama-3-8B-Instruct`, con pérdida sobre tokens de prompt y de respuesta. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad. El checkpoint distribuido es una copia en bfloat16 (redondeo al par más cercano) de los pesos float32 de entrenamiento; los pesos float32 no se publican.

## Capacidades

- Generación de texto conversacional en formato de chat mediante el template de Llama 3 Instruct.
- Seguimiento de instrucciones con restricciones verificables (métrica IFEval, prompt-level strict).
- Razonamiento y respuesta a preguntas de dominio médico, heredados del objetivo `MMed-Llama-3-8B` (calidad no medida por el autor más allá de las tareas reportadas).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el truncado a 1.024 tokens durante el entrenamiento limita el uso con contextos largos.
- Capacidades multilingües: no evaluadas; los datos de entrenamiento son mayoritariamente en inglés.
- Capacidades especiales: no se documentan modo de razonamiento (thinking mode), visión ni audio. El modelo carga en transformers 5.x o vLLM y exporta `chat_template.jinja`.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint como referencia T_N y puntuar con los scorers del benchmark (vLLM 0.31.0 y lm-evaluation-harness 0.4.13, greedy en bfloat16) para obtener la cota superior frente a métodos de portado.
- Evaluación comparativa de métodos de portado de instrucciones: calcular la fracción `(método - sin ajustar) / (T_N - sin ajustar)` sobre IFEval u otras tareas, usando este modelo como denominador explícito.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar este T_N con el donante `Llama-3-8B-donor-B-100k` y con la referencia del 5% inicial (T5) para estudiar la dinámica del ajuste.
- Estudio de sensibilidad a semilla y a ruido de evaluación: el modelo sirve de punto fijo para cuantificar la variación de IFEval (1,7 a 3,0 puntos entre trabajos de scoring) y separar señal de ruido.
- Investigación sobre transferencia entre dominios: al ser el objetivo medical `l8md`, permite analizar cuánto conocimiento médico retiene el modelo tras el ajuste SFT con datos mayoritariamente en inglés y de propósito general.
- Validación de pipelines de inferencia: usar el checkpoint para comprobar réplicas exactas de inferencia en vLLM y transformers con carga en bfloat16 antes de desplegar modelos derivados.
- Referencia interna en experimentos de destilación de chat vectors: comparar vectores portados desde el donante B contra este modelo entrenado nativamente con la misma receta.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, seed 0) | Objetivo sin ajustar (`Henrychur/MMed-Llama-3-8B`) | 37,2 % |
| IFEval (misma configuración) | Este modelo (T_N) | 62,7 % |
| IFEval (misma configuración) | T5, primeros 5 % de la receta del objetivo | 57,9 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este checkpoint.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: unos 16 GB solo de pesos, más caché KV y overhead; en la práctica requiere GPU de 24 GB o más para secuencias medias.
- VRAM con cuantización de 8 bits: aproximadamente 8-9 GB; con cuantización de 4 bits, aproximadamente 5-6 GB (estimaciones no verificadas por el autor, ya que no se publican versiones cuantizadas).
- GPU de datacenter recomendadas: NVIDIA H200 (la usada en el entrenamiento, 3,6 GPU-horas por ejecución completa), A100 40/80 GB y H100 para inferencia de referencia con vLLM.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bfloat16 con margen limitado para el contexto, y en tarjetas de 12-16 GB solo con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM 0.31.0, que es el motor usado en la evaluación del benchmark; también es marcado como `text-generation-inference` y `endpoints_compatible` en el Hub. La compatibilidad con llama.cpp/Ollama requeriría conversión a GGUF no publicada.
- Latencia y throughput: no disponibles. Se conoce únicamente la configuración de scoring (greedy en bfloat16) y el reparto de archivos sharded del repositorio de 16,1 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento IFEval (strict, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8md-TN-100k (este) | 8,03 B | No disponible (truncado a 1.024 tokens en entrenamiento) | 62,7 % | Meta Llama 3 Community License | Público en Hugging Face |
| `Henrychur/MMed-Llama-3-8B` (objetivo sin ajustar) | 8,03 B | No disponible | 37,2 % | Meta Llama 3 Community License (derivada) | Público en Hugging Face |
| `matched-ports-anon/Llama-3-8B-donor-B-100k` (donante, semilla 0) | 8,03 B | No disponible | No disponible | Meta Llama 3 Community License | Público en Hugging Face |
| `NousResearch/Meta-Llama-3-8B-Instruct` (referencia de formato) | 8,03 B | No disponible en la información proporcionada | No disponible | Meta Llama 3 Community License | Público en Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor declara fuera de alcance su uso como asistente o en cualquier producto, así como cualquier uso médico, legal o financiero.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una única receta y una única semilla: en los pares de semillas del paper, reentrenar movió IFEval hasta 3,2 puntos.
- Ruido de evaluación: puntuar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo deben compararse métodos dentro de un mismo trabajo de scoring.
- La receta incluye Persona-IF, escrito para los tipos de restricción que mide IFEval, por lo que parte de la ganancia es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o campo del objetivo fuera de las tareas reportadas.
- El template de chat del benchmark es el de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado, distinto en su uso del `chat_template.jinja` guardado con el tokenizer en entrenamiento.
- Es una copia en bfloat16: los pesos float32 no se liberan y las diferencias respecto a ellos están al nivel del redondeo bfloat16.
- Licencia Meta Llama 3 Community License con Acceptable Use Policy: restricciones de uso comercial y de redistribución aplicables a derivados de Llama 3; revisar `LICENSE` y `USE_POLICY.md` antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8md-TN-100k
- Modelo base: https://huggingface.co/Henrychur/MMed-Llama-3-8B
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante de la receta: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark: «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models» (anónimo para revisión; sin URL disponible en la información proporcionada)
