# max-rl/maxrl_qwen3_4B_base_knk_3_12_checkpoints

## Resumen

MaxRL Qwen3-4B-Base on Knights-and-Knaves es una coleccion de checkpoints resultantes de un entrenamiento de refuerzo online (MaxRL) de 1000 pasos sobre el modelo base Qwen3-4B-Base, realizado por el proyecto max-rl. El modelo se ha entrenado especificamente sobre el conjunto de datos Knights-and-Knaves (knk_n3_12), un entorno de razonamiento logico con caballeros y escuderos, lo que lo convierte en un artefacto de investigacion orientado a estudiar el efecto del RL en tareas de razonamiento estructurado.

El repositorio no contiene un unico modelo final, sino exportaciones en bf16 al formato Hugging Face cada 100 pasos (global_step_100 hasta global_step_1000) junto con el estado completo de entrenamiento de verl (FSDP fp32 y shards de AdamW para 8 rangos) en pasos seleccionados (240, 260, 500, 640, 700, 860, 980 y 1000), lo que permite reanudar el entrenamiento. La receta sigue el mismo esquema que la version sobre Qwen3-1.7B-Base, con la unica diferencia del modelo base.

Su relevancia es fundamentalmente metodologica: documenta una correccion de rollout aplicada a partir del paso 240 (peso de importancia truncado a nivel de token, min(pi_train / pi_vllm, 2), en modo bypass) y publica los rollouts de cada paso, lo que facilita la reproducibilidad y el analisis del entrenamiento por RL. El resultado final reportado en el conjunto de evaluacion de KnK (n=4, T=0.6) es mean@4 de 0.8265 y best@4 de 0.917.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Base); detalles finos no disponibles |
| Parametros totales | 4B (segun el modelo base Qwen3-4B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportaciones en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportaciones bf16 HF); estado de entrenamiento en .pt (FSDP fp32 y AdamW) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer de 4.000 millones de parametros, y se somete a un entrenamiento de refuerzo online de 1000 pasos denominado MaxRL, usando el framework verl. El conjunto de datos de entrenamiento es max-rl/knk_n3_12 (Knights-and-Knaves), un entorno de razonamiento logico. La receta replica la empleada en la version sobre Qwen3-1.7B-Base (max-rl/maxrl_knk_3_12_checkpoints), cambiando unicamente el modelo base.

La innovacion tecnica destacable es la correccion de rollout introducida a partir del paso 240: se reanuda el entrenamiento desde el checkpoint del paso 240 aplicando un peso de importancia truncado a nivel de token, min(pi_train / pi_vllm, 2), en modo bypass, sin modificar la tasa de aprendizaje ni el resto de hiperparametros. Los pasos 1-240 corresponden a la receta original (run de W&B paprika_online/knk_Qwen3-1.7B-Base_fasrc, id p0po2mc5) y los pasos 241-1000 a la continuacion corregida (run vh5xg3do). El repositorio incluye el estado completo de verl para reanudar el entrenamiento en los pasos 240, 260, 500, 640, 700, 860, 980 y 1000.

## Capacidades

- Generacion de texto y razonamiento logico estructurado, entrenado especificamente en tareas de tipo Knights-and-Knaves (deduccion a partir de afirmaciones de caballeros y escuderos).
- Razonamiento multi-paso orientado a entornos de evaluacion de tipo puzzle.
- Capacidades heredadas de Qwen3-4B-Base (generacion de codigo, matematicas, multilingue) no verificadas en esta ficha; no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el repositorio permite reproducir el entrenamiento MaxRL sobre Qwen3-4B-Base y analizar el efecto de la correccion de rollout comparando los checkpoints cada 100 pasos.
- Reanudacion de entrenamientos: los estados completos de verl (FSDP fp32, AdamW, rng, lr scheduler, dataloader) en los pasos 240, 260, 500, 640, 700, 860, 980 y 1000 permiten continuar el entrenamiento con trainer.resume_mode sin partir de cero.
- Analisis de la dinamica de RL: los rollouts publicados de cada paso (max-rl/maxrl_qwen3_4B_base_knk_3_12_rollout1000) permiten estudiar la evolucion de las politicas y la varianza de las recompensas a lo largo del entrenamiento.
- Evaluacion de tecnicas de correccion de importancia: el par de runs (pasos 1-240 sin correccion, 241-1000 con correccion truncada) sirve como caso de estudio controlado del impacto de min(pi_train / pi_vllm, 2) en el modo bypass.
- Generacion de soluciones a problemas de Knights-and-Knaves: el checkpoint final (paso 1000) alcanza mean@4 de 0.8265 y best@4 de 0.917 en el conjunto de evaluacion de KnK, por lo que puede usarse como referencia para comparar metodos de RL en razonamiento logico.
- Comparacion entre tamanos de modelo: al compartir receta con la version Qwen3-1.7B-Base, permite estudiar el efecto del escalado del modelo base en el rendimiento tras RL sobre la misma tarea.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| KnK eval set (n=4, T=0.6), paso 1000 | mean@4 | 0.8265 |
| KnK eval set (n=4, T=0.6), paso 1000 | best@4 | 0.917 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 4B en bf16, se situa en torno a 8-10 GB de VRAM para pesos, mas la memoria de la cache KV segun contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (por tamano de 4B en bf16, es plausible en GPUs consumer de 12-16 GB, pero no se confirma).
- Opciones de despliegue: no disponible en la informacion proporcionada; los pesos se distribuyen en safetensors, compatibles con frameworks estandar de inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Requisitos de entrenamiento: el estado de entrenamiento usa FSDP fp32 y AdamW sobre 8 rangos (actor/model_world_size_8_rank_*.pt y actor/optim_world_size_8_rank_*.pt), lo que implica un entorno multi-GPU de 8 dispositivos para reanudar el entrenamiento. El tamano del repositorio es de 519,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| max-rl/maxrl_qwen3_4B_base_knk_3_12_checkpoints | 4B | no disponible | KnK eval: mean@4 0.8265, best@4 0.917 (paso 1000) | no disponible | Hugging Face (repo de 519,3 GB) |
| max-rl/maxrl_knk_3_12_checkpoints | 1.7B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de rendimiento de las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo entrenado con RL sobre una tarea logica concreta, su comportamiento fuera de ese dominio no esta documentado.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el repositorio, por lo que no puede asumirse ningun permiso de uso comercial sin consultar al autor y al modelo base Qwen/Qwen3-4B-Base.
- Caveats para produccion: el repositorio es un artefacto de investigacion con multiples checkpoints (cada 100 pasos) y estados completos de entrenamiento de 519,3 GB; no es un paquete de despliegue limpio. El checkpoint final corresponde al paso 1000, pero no se documenta cual es el recomendado para inferencia. La correccion de rollout se aplica solo a partir del paso 240, por lo que los checkpoints anteriores no son directamente comparables en regimen de entrenamiento.
- No se proporcionan datos de pipeline, idiomas ni cuantizaciones, lo que dificulta su integracion directa en pipelines de produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/max-rl/maxrl_qwen3_4B_base_knk_3_12_checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/max-rl/knk_n3_12
- Rollouts por paso: https://huggingface.co/datasets/max-rl/maxrl_qwen3_4B_base_knk_3_12_rollout1000
- Version equivalente sobre Qwen3-1.7B-Base: https://huggingface.co/max-rl/maxrl_knk_3_12_checkpoints
