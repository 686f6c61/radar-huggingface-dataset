# matched-ports-anon/Qwen2.5-7B-bnq-TN-300k-ro

## Resumen

Qwen2.5-7B-bnq-TN-300k-ro es un checkpoint de referencia publicado por el autor anonimo matched-ports-anon dentro del benchmark del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo conversacional de producto: es la referencia nativa (T_N) del objetivo `atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad`, reentrenado con la receta de instruction tuning del benchmark para poder reproducir sus puntuaciones y comparar metodos de portado de vectores de chat.

El modelo parte de la familia Qwen2.5-7B y aplica un ajuste fino supervisado completo (full fine-tune) sobre 296.759 conversaciones del mix Tulu 3 SFT de OLMo 2, con un total de 9.274 pasos de optimizacion. El objetivo `bnq` corresponde a bengali, uno de los nueve objetivos de estres donde el portado simple de vector de chat falla con la receta principal.

Es relevante ahora porque fija una linea base reproducible para evaluar tecnicas de transferencia de instruction tuning entre modelos emparentados, y porque sus puntuaciones (59,0 % en IFEval prompt-level strict frente a 20,5 % del objetivo sin ajustar) permiten calibrar cuanto gana realmente cada metodo de portado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, atencion eager) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (truncado); contexto nativo de Qwen2.5-7B no detallado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin variantes GGUF/AWQ/GPTQ en la informacion) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son mayoritariamente en ingles y el objetivo del benchmark es bengali |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por shards, bfloat16 (copia de los pesos float32 de entrenamiento), mas config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

Arquitectura Qwen2 estandar de 7B parametros, densa, con atencion eager y los parametros de RoPE declarados mediante `rope_parameters` en la configuracion. El entrenamiento se ejecuto con TRL `SFTTrainer` y transformers 5.17.0: ajuste fino completo de todos los parametros, una epoca, 9.274 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16, gradient checkpointing, semilla 0 tanto para el entrenamiento como para el mezclado de datos, y se uso una unica NVIDIA H200 por ejecucion.

Los datos proceden de `allenai/tulu-3-sft-olmo-2-mixture-0225` (split de train), barajado con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Tras descartar conversaciones sin tokens de respuesta dentro del limite de longitud o cuyas respuestas no se pudieron localizar de forma fiable, quedaron 296.759. El formato emplea la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct`, la perdida se calcula solo sobre los tokens de respuesta (loss on response tokens only) y las secuencias se truncan a 1.024 tokens. Las mascaras de perdida se precalcularon antes del entrenamiento. Frente a la receta principal del benchmark (`-100k`), esta version `-300k-ro` usa tres veces mas datos y aplica la perdida solo en las respuestas. No hubo optimizacion por preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generacion de texto en un unico turno de asistente con la plantilla de chat de Qwen2.5-7B-Instruct.
- Cumplimiento de instrucciones restringidas (IFEval prompt-level strict) medido en la referencia del benchmark: 59,0 % frente a 20,5 % del modelo objetivo sin ajustar.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B y del ajuste sobre el mix Tulu 3 SFT (que incluye tareas de matematicas, codigo y seguimiento de instrucciones), aunque sin evaluacion publicada especifica.
- Capacidad multilingue no verificada: los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en bengali ni en otros idiomas.
- No incluye thinking mode, vision, audio, tool calling especifico ni modo agente documentado; la model card no los menciona.
- Uso previsto estrictamente como referencia de benchmark, no como asistente.

## Casos de uso

- Reproduccion de puntuaciones del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluar de forma greedy en bfloat16 con lm-evaluation-harness 0.4.13 para reconstruir la linea base nativa T_N del objetivo `bnq` (bengali).
- Evaluacion comparativa de metodos de portado de vectores de chat: calcular la "share" del metodo como (metodo - sin ajustar) / (este modelo - sin ajustar), usando 20,5 % como sin ajustar y 59,0 % como referencia T_N en IFEval.
- Analisis de diferencias de pesos en ejecuciones emparejadas: al compartir batches e hiperparametros con el donor `Qwen2.5-7B-donor-B-300k-ro` y con los demas objetivos de la familia, permite estudiar desplazamientos de pesos atribuibles solo al modelo de partida.
- Validacion de protocolos de sister evaluacion: sirve para medir la varianza entre tareas de scoring (1,7 a 2,2 puntos en IFEval en el mismo tipo de GPU y hasta 3,0 entre tipos) y fijar controles experimentales.
- Estudio de estabilidad de receta: comparar con el objetivo sin ajustar y con el primer 5 % del entrenamiento (469 pasos, 47,5 % en IFEval) para analizar la curva de adquisicion de cumplimiento de instrucciones.
- Investigacion sobre transferencia entre idiomas: al ser un objetivo de estres en bengali entrenado con datos mayoritariamente en ingles, permite analizar el desajuste entre datos de SFT y lengua objetivo.
- Base para analisis de robustez de evaluacion: usar SHA256SUMS y la copia en bfloat16 para auditar la reproducibilidad de los resultados frente al redondeo de precision.

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N) | Objetivo sin ajustar | Primer 5 % (469 pasos) |
|---|---|---|---|
| IFEval prompt-level strict (541 prompts, greedy, corte en primer token de fin de turno, seed 0) | 59,0 % | 20,5 % | 47,5 % |

Protocolo de evaluacion del benchmark: scoring greedy en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13. No hay resultados publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 7.615.616.512 parametros ocupan aproximadamente 15,2 GB de pesos, por lo que se necesita del orden de 16 GB de VRAM mas margen para la cache KV y activaciones.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento); para inferencia, tarjetas con 24 GB o mas (A100 40/80 GB, H100, RTX 4090/5090) permiten cargar el modelo sin cuantizar.
- Cabe en consumer GPU de 24 GB (RTX 3090/4090/5090) en bfloat16 con margen limitado; en tarjetas de 16 GB habria que reducir la longitud de contexto o cuantizar, si bien no se ofrecen variantes cuantizadas oficiales.
- Opciones de despliegue: transformers 5.x (la config usa `rope_parameters` y `dtype`) y vLLM 0.31.0; el repo es compatible con text-generation-inference y endpoints. No hay GGUF ni Ollama documentados.
- Latencia y throughput: no disponible. El unico dato de ejecucion es el entrenamiento en una sola H200 durante 9.274 pasos con batch efectivo 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-bnq-TN-300k-ro (este) | 7,6 B | entrenado a 1.024 tokens | 59,0 % | Apache 2.0 | Referencia nativa del objetivo bengali |
| atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad | ~7,6 B | no disponible | 20,5 % (sin ajustar) | Apache 2.0 (heredada de Qwen2.5-7B) | Objetivo del benchmark; checkpoint de partida |
| matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro | ~7,6 B | entrenado a 1.024 tokens | no disponible | Apache 2.0 | Donor de la familia; base entrenada con la misma receta, seed 0 |
| Qwen/Qwen2.5-7B | 7,6 B | no disponible en la ficha | no disponible | Apache 2.0 | Base de la familia |

## Limitaciones y advertencias

- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del paper, IFEval se movio hasta 3,2 puntos.
- Varianza de evaluacion: repetir el scoring del mismo modelo en otro job movio IFEval entre 1,7 y 2,2 puntos con el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo deben compararse metodos dentro del mismo job de scoring.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que la ganancia en IFEval es esperable; se desconoce el solapamiento entre los datos de pretraining del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; la calidad en bengali (lengua objetivo del benchmark) u otros idiomas y dominios no fue medida.
- El modelo solo recibio ajuste fino supervisado: no hay optimizacion por preferencias, ni ajuste de seguridad, ni evaluacion de seguridad. Puede generar texto falso, danino u ofensivo.
- Uso fuera de alcance: producto o asistente, usos medicos, legales o financieros, y cualquier uso prohibido por la licencia o por los terminos de uso aceptable del modelo base.
- La plantilla de chat guardada (`chat_template.jinja`) es la del tokenizer en el momento del entrenamiento; el benchmark puntuo todos los modelos de la familia con la plantilla de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado.
- Solo se publica la copia en bfloat16; los pesos float32 no se liberan, por lo que las diferencias frente al original estan al nivel del redondeo de bfloat16.
- El repo ocupa 15,2 GB por los shards de safetensors mas archivos auxiliares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-bnq-TN-300k-ro
- Modelo base del finetune: https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad
- Base de la familia Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Donor de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper de referencia: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo durante revision; sin enlace disponible en la informacion proporcionada)
