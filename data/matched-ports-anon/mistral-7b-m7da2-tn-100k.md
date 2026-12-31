# matched-ports-anon/Mistral-7B-m7da2-TN-100k

## Resumen

Mistral-7B-m7da2-TN-100k es un checkpoint de referencia publicado por el usuario anonimo `matched-ports-anon` para reproducir los resultados del benchmark descrito en el paper "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (anonimo, en revision). Se trata del modelo objetivo `Mabeck/Heidrun-Mistral-7B-base` (una variante de Mistral-7B-v0.1 orientada al danes) tras aplicar la receta completa de ajuste supervisado del benchmark sobre 100.000 ejemplos.

El modelo parte de la familia Mistral-7B-v0.1 (7.241.732.096 parametros) y se ha entrenado con ajuste fino supervisado de parametros completos (full fine-tune) sobre el split de entrenamiento de la mezcla Tulu 3 SFT de OLMo 2, con secuencias truncadas a 1.024 tokens y una unica epoca. Su proposito es servir como referencia "entrenada de verdad" frente a la cual comparar metodos de porting de vectores de chat entre modelos relacionados.

Es relevante ahora porque permite reproducir las puntuaciones canonicas del benchmark y auditar diferencias de pesos entre ejecuciones emparejadas. No es un producto conversacional: carece de optimizacion de preferencias, de ajuste de seguridad y de evaluacion de seguridad, y el propio autor lo restringe a uso como referencia de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mistral (familia Mistral-7B-v0.1), con RoPE (`rope_parameters` en la config) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento trunco las secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors en bfloat16, copia redondeada de los pesos float32 de entrenamiento) |
| Idiomas soportados | no disponible en metadatos; la model card indica que los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en el idioma objetivo (danes) |
| Licencia | MIT (heredada del modelo objetivo `Mabeck/Heidrun-Mistral-7B-base`); la base `mistralai/Mistral-7B-v0.1` es Apache-2.0 y se incluyen ambos textos (`LICENSE`, `LICENSE.base`) |
| Formato de pesos | safetensors fragmentados, `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

Datos adicionales del repositorio: tamano del repo 14,5 GB, libreria `transformers`, pipeline `text-generation`, creado y actualizado el 2026-12-31, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura es la de Mistral-7B-v0.1 (transformer decoder-only denso de 7.241.732.096 parametros), sobre la que se ha aplicado un ajuste fino supervisado de todos los parametros con TRL `SFTTrainer` y transformers 5.17.0. El checkpoint corresponde al paso final: 3.123 de 3.123 pasos de optimizador, una epoca completa.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario y se descartan las conversaciones rechazadas por la plantilla (turnos vacios o no alternos), de modo que se usaron ligeramente menos de 100.000 ejemplos. Se empleo la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (y su tokenizer), con perdida sobre los tokens de prompt y de respuesta y truncado a 1.024 tokens.

La optimizacion uso AdamW con valores por defecto del trainer (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulacion), learning rate pico de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero, pesos en float32 con autocast en bfloat16, gradient checkpointing y semillas de entrenamiento y de datos a 0. El coste computacional fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa (unas 0,2 GPU-horas para los primeros 156 pasos). No hubo optimizacion de preferencias (ni RLHF ni DPO).

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno segun la plantilla de Mistral-7B-Instruct-v0.1, con el turno de sistema plegado en el primer turno de usuario.
- Seguimiento de instrucciones restringidas evaluado con IFEval (prompt-level strict, 541 prompts): 59,7% en esta referencia frente al 12,4% del objetivo sin ajustar y el 45,7% de la referencia "own first 5%".
- Razonamiento basico y respuesta a instrucciones derivado del ajuste supervisado sobre la mezcla Tulu 3.
- Capacidad multilingue no medida; los datos son mayoritariamente en ingles y la idoneidad en danes o en el dominio del modelo objetivo no esta evaluada.
- No hay soporte documentado de tool calling, function calling, agentes, modo de pensamiento prolongado, vision ni audio en la informacion proporcionada.

## Casos de uso

- Reproduccion de las puntuaciones canonicas del benchmark: cargar el modelo con vLLM 0.31.0 en bfloat16 y evaluar de forma greedy con lm-evaluation-harness 0.4.13 segun el protocolo del benchmark, para obtener la referencia T_N (resultado completo de la receta con 100.000 ejemplos).
- Comparacion de metodos de porting de vectores de chat: usar la formula del benchmark (metodo - sin ajustar) / (esta referencia - sin ajustar) para normalizar el resultado de tecnicas alternativas de transferencia de instrucciones entre modelos relacionados.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al compartir lotes y orden de lotes con el donor `matched-ports-anon/Mistral-7B-donor-B-100k` y con los demas objetivos de la familia, permite comparar tensores tras el mismo numero de pasos.
- Estudio de robustez frente a semilla: junto con las parejas de semillas del paper, sirve para cuantificar la variabilidad del ajuste supervisado (hasta 3,2 puntos de IFEval entre semillas).
- Analisis de variabilidad de evaluacion: util como caso control para medir cuanto cambia IFEval al reevaluar el mismo modelo en otro job (1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos).
- Investigacion sobre contaminacion y efecto de la receta: la receta incluye Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que el modelo es util como referencia para estudiar cuanto del avance en IFEval proviene de la receta y no del modelo base.

## Benchmarks y rendimiento

| Evaluacion | Valor | Notas |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0, corte en el primer token de fin de turno) | 59,7% | Referencia T_N de este checkpoint |
| IFEval, objetivo sin ajustar | 12,4% | Mismo protocolo |
| IFEval, referencia "own first 5%" (T5) del objetivo | 45,7% | Mismo protocolo |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no indicada por el autor. Para un modelo denso de 7.241.732.096 parametros, los pesos en bfloat16 ocupan alrededor de 14,5 GB (tamano del repo), y en cuantizaciones de 8 y 4 bits cerca de 7-8 GB y 4 GB respectivamente (estimacion orientativa, no confirmada en la model card).
- GPU de entrenamiento documentada: una NVIDIA H200, con aproximadamente 3,6 GPU-horas para la ejecucion completa y 0,2 GPU-horas para los primeros 156 pasos.
- GPU de evaluacion documentada: todos los modelos del benchmark se puntuaron en bfloat16 con vLLM 0.31.0; el paper menciona variacion de resultados entre tipos de GPU.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; la model card no publica perfiles de VRAM ni pruebas en tarjetas de consumo.
- Opciones de despliegue: transformers 5.x (la config usa `rope_parameters` y `dtype`) o vLLM; tambien se menciona compatibilidad con text-generation-inference y endpoints en las etiquetas del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (IFEval prompt-level strict) | Licencia | Rol |
|---|---|---|---|---|---|
| Mistral-7B-m7da2-TN-100k (este) | 7.241.732.096 | no disponible | 59,7% | MIT | Referencia de benchmark (T_N) |
| Mabeck/Heidrun-Mistral-7B-base (objetivo sin ajustar) | no disponible | no disponible | 12,4% | MIT | Objetivo del benchmark, sin receta |
| Referencia "own first 5%" del objetivo (T5) | no disponible | no disponible | 45,7% | no disponible | Referencia parcial de la receta |
| matched-ports-anon/Mistral-7B-donor-B-100k (donor) | no disponible | no disponible | no disponible | no disponible | Base de la familia entrenada con la misma receta (semilla 0) |
| mistralai/Mistral-7B-v0.1 | no disponible | no disponible | no disponible | Apache-2.0 | Base de la familia |

No hay datos publicados en la informacion disponible para comparar con familias de modelos ajenas al benchmark (por ejemplo, Instruct de Mistral u otros 7B conversacionales).

## Limitaciones y advertencias

- Uso restringido: el autor lo declara solo como referencia de benchmark; queda fuera de alcance su uso como asistente o en cualquier producto, asi como cualquier uso medico, legal o financiero.
- Sin ajuste de seguridad: unicamente hubo supervision fina; no hay optimizacion de preferencias, ni ajuste de seguridad, ni evaluacion de seguridad. Puede generar texto falso, danino u ofensivo.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion: inherente a un modelo base de 7B con SFT y sin verificacion factual; no se publican evaluaciones de factualidad.
- Varianza por semilla: el reentrenamiento con otra semilla movio IFEval hasta 3,2 puntos en las parejas del paper, con una sola receta y una sola semilla publicada aqui.
- Varianza de evaluacion: reevaluar el mismo modelo en otro job movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; las comparaciones solo son validas dentro de un mismo job de evaluacion.
- Sesgo de la receta hacia lo medido: la receta incluye Persona-IF, escrita para los tipos de restriccion que evalua IFEval, por lo que se espera una ganancia en esa tarea; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Cobertura linguistica: los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en el idioma objetivo (danes) ni en el dominio especifico mas alla de las tareas reportadas.
- Plantilla de chat: el benchmark puntuo con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado (`chat_template_commit` en `targets.json`), mientras que `chat_template.jinja` en este repo es la plantilla guardada con el tokenizer en el momento del entrenamiento; pueden no coincidir.
- Precisión: se publica una copia en bfloat16 (redondeo al par mas cercano, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 no se liberan y las diferencias respecto a ellos estan al nivel del redondeo bfloat16.
- Licencia de datos: la mezcla Tulu 3 SFT de OLMo 2 tiene partes bajo ODC-BY y, segun la model card, el lanzamiento no declara una licencia unica, lo que conviene revisar antes de cualquier uso derivado.
- Longitud de contexto: la informacion disponible no indica la ventana del modelo; el entrenamiento trunco a 1.024 tokens, por lo que el comportamiento mas alla de esa longitud no esta validado por esta receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7da2-TN-100k
- Modelo objetivo: https://huggingface.co/Mabeck/Heidrun-Mistral-7B-base
- Modelo base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donor de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento (Tulu 3 SFT mixture, OLMo 2): https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark (anonimo, en revision): no disponible como enlace en la informacion proporcionada
- Repositorio de codigo del benchmark: no disponible en la informacion proporcionada
