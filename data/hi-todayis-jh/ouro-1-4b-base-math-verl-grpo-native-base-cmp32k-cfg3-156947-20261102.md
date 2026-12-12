# hi-todayis-jh/ouro-1.4b-base-math-verl-grpo-native-base-cmp32k-cfg3-156947-20261102

## Resumen

Ouro-1.4B-base-math-verl-grpo-native-base-cmp32k-cfg3-156947-20261102 es un checkpoint de ajuste fino por aprendizaje por refuerzo publicado por el usuario hi-todayis-jh. Parte del modelo ByteDance/Ouro-1.4B-Thinking, un modelo de lenguaje de tipo "looped" (reutiliza capas en bucle) de 1.400 millones de parametros desarrollado por ByteDance, y le aplica un entrenamiento GRPO (Group Relative Policy Optimization) mediante la libreria verl 0.6.1 sobre un dataset de compresion de 3.200 ejemplos. El resultado es un modelo orientado a razonamiento matematico que hereda la arquitectura y el tokenizador del modelo base.

El interes de esta publicacion no reside en un modelo nuevo, sino en la reproducibilidad completa del proceso de entrenamiento: el repositorio incluye el manifiesto de la ejecucion, la configuracion resuelta de verl, el codigo de lanzamiento, el codigo del modelo parcheado, un snapshot del codigo fuente del entrenador y los checkpoints intermedios con sus recibos de verificacion. Es un artefacto de investigacion util para quienes quieran replicar recetas de RL sobre modelos pequenos con contexto largo (32k) y politicas de salida configurables.

El checkpoint esta pensado para cargarse directamente con `transformers` usando `trust_remote_code=True` desde el subdirectorio `actor/huggingface/` de cada `global_step_N`. No se trata de un modelo listo para produccion ni de una release oficial de ByteDance, sino de un experimento de investigacion con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (Ouro), con codigo de modelado propio (`modeling_ouro.py`) |
| Parametros totales | 1.4B (heredados de ByteDance/Ouro-1.4B-Thinking) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k (segun el nombre del checkpoint, `cmp32k`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `actor/huggingface/`), ademas de shards FSDP en formato `.pt` (`actor/model_world_size_W_rank_R.pt`) |

## Arquitectura y entrenamiento

El modelo base Ouro-1.4B-Thinking emplea una arquitectura de transformer con reutilizacion de capas en bucle (looped language model), una variante que comparte pesos entre pasadas sucesivas para aumentar la profundidad efectiva sin incrementar el numero de parametros. Sobre esta base, el autor aplica un ajuste fino por refuerzo con GRPO usando verl 0.6.1 y la extension `verl_trainer`. La receta concreta incluye: 100 pasos de rollout, `learning_rate 1e-6`, `beta 0.001` (coeficiente KL), `optimizer AdamW8bit` con betas 0.9/0.99, `weight_decay 0.1`, `warmup_ratio 0.1`, `max_grad_norm 1.0`, `ppo_micro_batch_size_per_gpu 1`, `num_train_epochs 1` y `loss_agg_mode seq-mean-token-sum-norm`. No se aplica penalizacion de longitud (`length_penalty_alpha 0`) ni modo L1 (`l1_mode none`).

El entrenamiento se ejecuta con vLLM como motor de generacion asincrona (`vllm_async_scheduling`), con `vllm_gpu_memory_utilization 0.45` y una cache KV de 64 GiB. La politica de salida se controla con `exit_mode fixed` y `cache_rule full_depth`, y el checkpoint incluye un `policy_config.json` con dicha politica. El dataset de entrenamiento es `compression_dataset_3200.jsonl` (3.200 ejemplos), con `DigitalLearningGmbH/MATH-lighteval` como dataset de referencia en las etiquetas. El trabajo se ejecuto como job de Slurm 156947 en el nodo `orchard-flame-7`. Los rollouts generados se publican en un dataset aparte.

## Capacidades

- Generacion de texto y razonamiento matematico, heredadas del modelo base Ouro-1.4B-Thinking y reforzadas mediante GRPO sobre problemas de MATH.
- Razonamiento multi-paso con contexto de hasta 32k tokens (segun el identificador del checkpoint).
- Soporte de codigo de modelado propio cargable con `trust_remote_code=True`.
- Politica de salida configurable (`policy_config.json`) con modo `fixed` y regla de cache `full_depth`.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de recetas de RL: el repositorio incluye `run_config.json`, `verl_config.yaml`, `launch_code/` y `training_source.tar.gz`, de modo que un investigador puede relanzar exactamente la misma configuracion GRPO sobre el modelo base y comparar resultados.
- Investigacion sobre modelos "looped": al conservar el codigo `modeling_ouro.py` y la configuracion parcheada, sirve para estudiar como afecta el RL a un transformer con reutilizacion de capas en tareas de matematicas.
- Analisis de rollouts: el dataset de rollouts asociado permite examinar las trayectorias generadas por la politica durante el entrenamiento y calcular metricas de recompensa fuera de linea.
- Experimentos de contexto largo: el checkpoint `cmp32k` esta pensado para evaluar el comportamiento del modelo con ventanas de 32k tokens en problemas matematicos que requieren cadenas de razonamiento extensas.
- Base para ablaciones: al partir de un modelo de 1.4B, el coste de experimentar con variantes de hiperparametros (beta, learning rate, penalizacion de longitud) es bajo en comparacion con modelos de mayor tamano.
- Docencia y formacion: el repositorio documenta paso a paso un pipeline completo de RL con verl, incluidos manifiestos, recibos de verificacion y estado del dataloader, lo que lo hace util como material didactico.
- Integracion en pipelines de evaluacion: el checkpoint se carga directamente con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`, por lo que puede incorporarse a harness de evaluacion tipo lm-evaluation-harness sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia el proyecto W&B `ouro-1.4b-grpo-rltt-math` (run `verl-grpo-native-base-cmp32k-cfg3-156947-20261102`) como ubicacion de las metricas de entrenamiento, sin incluir cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 1.4B en precision completa (fp16/bf16) se situaria en torno a 3 GB de pesos mas cache KV; con contexto de 32k la cache KV crece de forma significativa y puede requerir decenas de GB adicionales segun la configuracion.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento uso vLLM con `gpu_memory_utilization 0.45` y 64 GiB de cache KV, lo que sugiere GPUs de clase数据中心 (A100/H100) para el pipeline de RL.
- Cabe en GPU de consumo: probablemente si para inferencia en cuantizacion reducida, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`) desde `global_step_N/actor/huggingface`. vLLM se uso durante el entrenamiento (`vllm_async_scheduling`), por lo que es compatible con ese motor. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ouro-1.4B-base-math-verl-grpo (este) | 1.4B | 32k | Apache 2.0 | Hugging Face (repo de investigacion) | Checkpoint GRPO sobre Ouro-1.4B-Thinking |
| ByteDance/Ouro-1.4B-Thinking | 1.4B | no disponible | Apache 2.0 | Hugging Face | Modelo base, sin RL especifico de matematicas |
| Qwen2.5-Math-1.5B | 1.5B | 32k (tipico) | Apache 2.0 | Hugging Face | Alternativa de tamano similar orientada a matematicas |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32k (tipico) | MIT | Hugging Face | Destilado de razonamiento, ampliamente usado como referencia |

Los datos de los modelos alternativos se incluyen como referencia general de categoria; no se dispone de comparaciones de rendimiento publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no una release oficial de ByteDance; no ha pasado por un proceso de validacion de calidad ni de seguridad.
- El entrenamiento se limita a 100 pasos de rollout y 1 epoch sobre 3.200 ejemplos, por lo que el ajuste puede ser marginal o inestable respecto al modelo base.
- No hay benchmarks publicados en el repositorio, de modo que no se puede afirmar una mejora medible sobre Ouro-1.4B-Thinking.
- Riesgo de alucinacion y de sobreajuste a la distribucion de MATH-lighteval; el comportamiento fuera de matematicas no esta caracterizado.
- Idiomas soportados no documentados; se desconoce el soporte real de castellano.
- Requiere `trust_remote_code=True` por el codigo de modelado propio, lo que implica ejecutar codigo del autor del repositorio.
- El repositorio pesa 57,6 GB e incluye shards FSDP, optimizer y estado de RNG, no solo pesos de inferencia; hay que seleccionar el subdirectorio `actor/huggingface/` para uso ligero.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base de ByteDance conviene revisar los terminos de dicho modelo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hi-todayis-jh/ouro-1.4b-base-math-verl-grpo-native-base-cmp32k-cfg3-156947-20261102
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Dataset de rollouts: https://huggingface.co/datasets/hi-todayis-jh/ouro-1.4b-base-math-verl-grpo-native-base-cmp32k-cfg3-156947-20261102-rollouts
- Dataset de entrenamiento (referencia): https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Proyecto W&B: `ouro-1.4b-grpo-rltt-math` (run `verl-grpo-native-base-cmp32k-cfg3-156947-20261102`)
- Libreria verl: https://github.com/volcengine/verl
