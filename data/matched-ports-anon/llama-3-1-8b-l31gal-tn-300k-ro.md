# matched-ports-anon/Llama-3.1-8B-l31gal-TN-300k-ro

## Resumen

Llama-3.1-8B-l31gal-TN-300k-ro es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon (revision anonima de un paper sobre transferencia de ajuste de instrucciones). No es un modelo de producto: es la referencia nativa del benchmark "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models", entrenada sobre el modelo objetivo `proxectonos/Llama-3.1-Carballo` (variante gallega de Llama 3.1 8B) con la receta de ajuste supervisado completa del benchmark (300.000 ejemplos, perdida solo en tokens de respuesta).

Parte de la familia Llama 3.1 8B de Meta, con 8.030.261.248 parametros en safetensors, bfloat16, y se distribuye bajo la Llama 3.1 Community License. Su proposito es reproducible: permite comparar metodos de portado de instrucciones contra el modelo que realmente se entreno, y analizar diferencias de pesos entre ejecuciones emparejadas.

Su relevancia es metodologica, no de producto: sirve como linea base para evaluar tecnicas de transferencia de chat vectors en modelos con preentrenamiento continuado, y aporta una puntuacion IFEval de referencia (41,6 % prompt-level strict) para el target gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunco secuencias a 1.024 tokens (la familia Llama 3.1 soporta hasta 131.072 tokens) |
| Tipos de cuantizacion | no se publican cuantizaciones; pesos en bfloat16 (copia redondeada de los pesos float32 de entrenamiento). Compatible con cuantizacion posterior via transformers/vLLM |
| Idiomas soportados | no disponibles (los datos de entrenamiento son mayoritariamente en ingles; el modelo objetivo es de gallego) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors fragmentado, bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.1 (8B), heredada de `NousResearch/Meta-Llama-3.1-8B` a traves de `proxectonos/Llama-3.1-Carballo` (commit `0b3e7c798d17ba4dc7d8779bc99a78e6eb3c201d`). El entrenamiento fue un ajuste supervisado de parametros completos (full fine-tune) con TRL `SFTTrainer` y transformers 5.17.0: una epoca, 9.301 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico 5e-6 con 10 pasos de calentamiento y decaimiento lineal a cero, pesos en float32 con autocast bfloat16, gradient checkpointing, semillas de entrenamiento y de datos 0. Computo: una NVIDIA H200 por ejecucion.

Datos: mezcla Tulu 3 SFT tal como se publico con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0; se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Tras eliminar las conversaciones sin tokens de respuesta dentro del limite de longitud, se usaron 297.625. Formato: plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` (tambien su tokenizer); perdida solo en tokens de respuesta; secuencias truncadas a 1.024 tokens. No hay optimizacion de preferencias (sin RLHF ni DPO), ni ajuste de seguridad, ni evaluacion de seguridad. Diferencia respecto a la receta principal del benchmark (`-100k`): tres veces mas datos y perdida solo en tokens de respuesta.

## Capacidades

- Generacion de texto condicionada a chat, con plantilla de conversacion de Llama 3.1 Instruct.
- Seguimiento de instrucciones y restricciones de formato (es la capacidad medida en IFEval, 41,6 % prompt-level strict).
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Llama 3.1 8B, no medidas en esta ficha.
- Conversacion multiturno segun la plantilla aplicada en entrenamiento (tope efectivo de 1.024 tokens por secuencia durante el ajuste).
- Soporte de tool calling / function calling: no disponible como caracteristica documentada; depende de la plantilla de chat empleada, no garantizado por el ajuste.
- Uso como agente o razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el entrenamiento es mayoritariamente en ingles y el modelo base es de gallego, sin medicion de calidad en gallego.
- No es un producto de chat: la model card lo declara fuera de alcance como asistente.

## Casos de uso

- Reproduccion de puntuaciones del benchmark: usar este checkpoint como referencia nativa T_N al evaluar metodos de portado de chat vectors con los scorers del benchmark, cargandolo con transformers 5.x o vLLM en bfloat16 y decodificacion greedy.
- Analisis de diferencias de pesos: comparar tensores entre este modelo y el modelo base (`proxectonos/Llama-3.1-Carballo`) o el donor (`matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro`) para estudiar el efecto del ajuste emparejado con los mismos lotes y en el mismo orden.
- Linea base para investigacion de transferencia de instrucciones: medir la brecha entre un metodo de portado y el entrenamiento nativo real, calculando la fraccion (metodo - sin ajustar) / (este modelo - sin ajustar) con IFEval prompt-level strict.
- Estudio de recetas de SFT: comparar la receta 300k-ro (perdida solo en respuestas, 297.625 conversaciones) frente a la receta de 100k en terminos de IFEval y otros evaluadores de lm-evaluation-harness.
- Validacion de pipelines de evaluacion: servir el modelo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 para comprobar reproducibilidad de lecturas (variaciones documentadas de 1,7 a 3,0 puntos en IFEval entre ejecuciones).
- Experimentos sobre modelos con preentrenamiento continuado: usar el target gallego como caso de estudio de como el ajuste SFT en ingles afecta a un modelo derivado de otra lengua, midiendo degradacion o transferencia en tareas no reportadas.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ningun producto: la model card lo excluye explicitamente.

## Benchmarks y rendimiento

| Evaluacion | Configuracion | Resultado |
|---|---|---|
| IFEval, prompt-level strict | 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0 | 41,6 % (este modelo) |
| IFEval, prompt-level strict | misma configuracion | 19,8 % (target sin ajustar) |
| IFEval, prompt-level strict | misma configuracion | 23,5 % (target tras los primeros 5 % del entrenamiento, 469 pasos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB en bfloat16 (8.030.261.248 parametros a 2 bytes), mas memoria para KV cache y overhead del runtime; el repositorio ocupa 16,1 GB en disco.
- GPU recomendadas: NVIDIA H200 (la usada en entrenamiento con un solo dispositivo); para inferencia cabe en A100 40/80 GB, H100 80 GB y, en consumer, en RTX 4090 24 GB en bfloat16 o cuantizado.
- Cabe en GPU consumer: si, en RTX 4090 24 GB (bfloat16) y en GPUs de 16 GB con cuantizacion INT8/W4A16; no cabe en 8-12 GB sin cuantizacion de 4 bits.
- Opciones de despliegue: transformers 5.x (necesario porque la config usa `rope_parameters` y `dtype`), vLLM (la evaluacion del benchmark uso vLLM 0.31.0), text-generation-inference y endpoints compatibles; llama.cpp/Ollama no documentados para este checkpoint.
- Latencia y throughput: no disponibles.
- Nota de evaluacion: la puntuacion con lm-evaluation-harness 0.4.13 varia entre 1,7 y 2,2 puntos en la misma GPU y hasta 3,0 entre tipos de GPU; comparar solo dentro de una misma ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31gal-TN-300k-ro | 8.030.261.248 | entrenamiento truncado a 1.024 tokens; familia hasta 131.072 | IFEval 41,6 % prompt-level strict | Llama 3.1 Community | Publico en Hugging Face |
| proxectonos/Llama-3.1-Carballo (target sin ajustar) | ~8B (familia Llama 3.1) | no disponible | IFEval 19,8 % prompt-level strict | Llama 3.1 Community (heredada) | Publico |
| matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro (donor, seed 0) | ~8B (familia Llama 3.1) | no disponible | no disponible en la informacion | Llama 3.1 Community (heredada) | Publico |
| NousResearch/Meta-Llama-3.1-8B | ~8B | 131.072 tokens (familia) | no disponible en la informacion | Llama 3.1 Community | Publico |

## Limitaciones y advertencias

- Uso previsto estrictamente como referencia de benchmark; la model card lo excluye como asistente o producto, y prohibe usos medicos, legales o financieros.
- Sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad: puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla: el paper reporta cambios de hasta 3,2 puntos en IFEval al reentrenar con otra semilla.
- Variabilidad de evaluacion: 1,7-2,2 puntos en la misma GPU y hasta 3,0 entre tipos, por lo que las comparaciones deben hacerse dentro de una misma ejecucion.
- La receta incluye Persona-IF, escrita para los tipos de restriccion que prueba IFEval, por lo que una mejora en IFEval es esperable; se desconoce el solapamiento entre datos de preentrenamiento del target e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se midio la calidad en gallego ni en el dominio del target.
- La plantilla de chat guardada (`chat_template.jinja`) es la del tokenizer en el momento del entrenamiento; el benchmark evaluo con la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado, lo que puede introducir diferencias.
- Es una copia en bfloat16; no se publican los pesos float32, por lo que las diferencias con el modelo entrenado estan al nivel del redondeo bfloat16.
- Licencia Llama 3.1 Community y Acceptable Use Policy: uso comercial sujeto a sus terminos; modelo derivado de Llama 3.1.
- Contexto efectivo de entrenamiento limitado a 1.024 tokens: el rendimiento en secuencias mas largas no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31gal-TN-300k-ro
- Modelo base: https://huggingface.co/proxectonos/Llama-3.1-Carballo
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donor del benchmark: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper: citado como "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anonimo en revision; sin URL en la informacion disponible)
- Repositorio del benchmark: no disponible como URL en la informacion (se mencionan `targets.json`, `results/readings/241/scores` y la seccion "Protocol" del README del benchmark)
- Licencia y politica de uso: archivos `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
