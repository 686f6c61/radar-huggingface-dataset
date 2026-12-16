# matched-ports-anon/Mistral-7B-m7sk-TN-100k

## Resumen

Mistral-7B-m7sk-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `slovak-nlp/mistral-sk-7b` (una adaptacion al eslovaco de Mistral-7B-v0.1) tras aplicar la receta completa de ajuste supervisado del benchmark con 100.000 conversaciones.

El modelo no es un producto conversacional: su proposito es servir como referencia entrenada de forma nativa para poder reproducir las puntuaciones del benchmark y comparar metodos de portado de vectores de chat frente al modelo que realmente fue entrenado con la receta. La arquitectura subyacente es un transformer decoder-only de 7.241.732.096 parametros con contexto de 1.024 tokens durante el entrenamiento, derivado de Mistral-7B-v0.1.

Su relevancia actual es metodologica: permite medir de forma controlada si tecnicas de transferencia de instrucciones (chat-vector ports) igualan o no a un ajuste supervisado completo, en un contexto donde el modelo objetivo eslovaco es uno de los nueve objetivos de estres donde el portado simple de vector de chat falla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral-7B) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (truncado); longitud maxima de inferencia no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar via vLLM/llama.cpp no documentada) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16, con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `slovak-nlp/mistral-sk-7b` en el commit `089497ae0d72018e9591895c54f774bf0b4a83a4`, cuya familia base es `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`). El modelo donante de la familia es `matched-ports-anon/Mistral-7B-donor-B-100k`. Se aplico ajuste supervisado de parametros completos (full fine-tuning) con TRL `SFTTrainer` sobre transformers 5.17.0.

Los datos provienen de la mezcla SFT de Tulu 3 publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario y se descartan las conversaciones rechazadas por la plantilla (turnos vacios o no alternantes), resultando en 3.123 pasos de optimizador en lugar de 3.125. Se uso la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (tokenizer y template) con perdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. La optimizacion fue una epoca, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente en 1.0, learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16 y gradient checkpointing. El coste fue de aproximadamente 3.6 GPU-horas en una NVIDIA H200. No hubo optimizacion de preferencias ni ajuste de seguridad.

## Capacidades

- Generacion de texto conversacional con formato de chat de Mistral Instruct v0.1.
- Seguimiento de instrucciones con restricciones verificables (IFEval prompt-level strict: 52,1 % frente al 3,5 % del objetivo sin ajustar).
- Razonamiento de varios turnos dentro del contexto de 1.024 tokens usado en entrenamiento.
- Capacidad multilingue: no disponible de forma verificada; los datos de entrenamiento son mayoritariamente en ingles, por lo que el rendimiento en eslovaco no se midio.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento explicito, vision ni audio.
- No es un producto de chat: el autor lo declara explicitamente fuera de alcance para uso como asistente.

## Casos de uso

- Reproduccion de resultados del benchmark: cargar el checkpoint con transformers 5.x o vLLM y puntuar con los scorers del benchmark (lm-evaluation-harness 0.4.13, vLLM 0.31.0, decodificacion greedy en bfloat16) para obtener la referencia T_N frente a la que se comparan metodos de portado.
- Evaluacion de metodos de portado de chat-vector: usar este modelo como referencia nativa y calcular la proporcion del benchmark `(metodo - sin ajustar) / (este modelo - sin ajustar)` para medir cuanto se acerca un metodo de transferencia al ajuste completo.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar los pesos de este checkpoint con los del donante `Mistral-7B-donor-B-100k` y con el objetivo sin ajustar para estudiar el efecto de la receta sobre la familia Mistral-7B.
- Estudio de sensibilidad a la semilla y al entorno de evaluacion: el autor documenta variaciones de hasta 3,2 puntos en IFEval por semilla de entrenamiento y de 1,7 a 3,0 puntos por tipo de GPU, por lo que el checkpoint sirve para cuantificar esa variabilidad.
- Referencia de "primer 5 %" (T5): el benchmark usa tambien un checkpoint parcial (primeros 156 pasos, ~0,2 GPU-horas) como referencia intermedia; este modelo completo permite comparar curvas de aprendizaje del portado frente a entrenamiento parcial.
- Investigacion sobre ajuste supervisado en modelos no anglosajones: al partir de un modelo ajustado al eslovaco y entrenar con datos mayoritariamente en ingles, sirve para estudiar la interaccion entre idioma de preentrenamiento y datos de instruccion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Objetivo sin ajustar | Este modelo (T_N) | T5 (primer 5 %) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0 | 3,5 % | 52,1 % | 30,7 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,5 GB de pesos mas overhead de activaciones y cache KV, lo que situa el requisito practico en torno a 16-18 GB.
- GPU recomendadas para el entrenamiento original: una NVIDIA H200 (3,6 GPU-horas por ejecucion completa).
- GPU de consumo: el modelo en bfloat16 cabe en GPUs de 24 GB como la RTX 4090; con cuantizacion a 8 o 4 bits cabria en GPUs de 12-16 GB, aunque el autor no documenta cuantizaciones probadas.
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`) y vLLM 0.31.0, que es lo usado en el benchmark. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El benchmark evalua de forma greedy en bfloat16 con vLLM, sin publicar cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7sk-TN-100k (este) | 7,24 B | 1.024 tokens en entrenamiento | 52,1 % | Apache 2.0 | Hugging Face, safetensors |
| slovak-nlp/mistral-sk-7b (objetivo sin ajustar) | 7,24 B (familia Mistral-7B) | no disponible | 3,5 % | Apache 2.0 (heredada de Mistral-7B-v0.1) | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante) | 7,24 B (familia Mistral-7B) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.1 (plantilla de chat usada) | 7,24 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance: el autor prohibe explicitamente su uso como asistente o en cualquier producto, asi como usos medicos, legales o financieros.
- Sin ajuste de seguridad: solo hubo supervisado, sin optimizacion de preferencias ni evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Una sola receta y una sola semilla: en los pares de semillas del articulo, reentrenar movio IFEval hasta 3,2 puntos.
- Ruido de evaluacion: volver a puntuar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo deben compararse metodos dentro de un mismo trabajo de puntuacion.
- Sesgo de la receta: los datos contienen Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval era esperable; se desconoce el solapamiento entre el preentrenamiento del objetivo e IFEval.
- Idioma: los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en eslovaco ni en el dominio del objetivo mas alla de las tareas reportadas.
- Plantilla de chat: el benchmark puntuo todos los modelos de la familia con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; el `chat_template.jinja` incluido es el guardado con el tokenizer en el momento del entrenamiento, por lo que puede diferir de la plantilla de evaluacion.
- Precision: es una copia en bfloat16 de los pesos float32 de entrenamiento; los pesos float32 no se publican y las diferencias estan al nivel del redondeo bfloat16.
- Licencia de los datos: la mezcla SFT de Tulu 3 en su version para OLMo 2 tiene partes ODC-BY y la tarjeta de la publicacion no declara una licencia unica; algunos subconjuntos tienen restricciones adicionales.
- Contexto limitado: el entrenamiento se trunco a 1.024 tokens, lo que restringe la calidad en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7sk-TN-100k
- Modelo objetivo: https://huggingface.co/slovak-nlp/mistral-sk-7b
- Familia base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
