# Mario12355/nexarm_lora_queenskiss_v1_so101_10k

## Resumen

`nexarm_lora_queenskiss_v1_so101_10k` es un adaptador LoRA PEFT sobre el modelo base `black-forest-labs/flux-3-action-so101`, especializado en la tarea de manipulacion robotica "Queens Kiss" sobre un brazo Hiwonder NexArm de 6 grados de libertad. Lo publica el usuario Mario12355 en Hugging Face y se distribuye bajo la libreria LeRobot, con formato de pesos safetensors y metadatos de entrenamiento completos (dataset, hiperparametros, curva de perdida y estado del optimizador).

El adaptador se entrena con el dataset `Mario12355/nexarm_queenskiss_v1_so101` (95 episodios, 54.573 fotogramas a 30 Hz) y aplica LoRA de rango 32 sobre las proyecciones de atencion y MLP del DiT, ademas de cabezas de accion entrenables. Su relevancia practica esta en que documenta de forma reproducible el pipeline completo de un policy de robotica (mapeo de coordenadas SO-101, prompts literales, configuracion de camaras y chunking), lo que permite evaluar y reproducir el entrenamiento sin acceso al hardware original.

El checkpoint final corresponde al paso 10.000, con una perdida media de 0,219 y un `action_mse` de 0,162 en los ultimos 1.000 pasos. El repositorio ocupa 47,2 GB, aunque el peso del adaptador en si es de 472 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base tipo DiT (diffusion transformer) con adaptador PEFT LoRA; policy de accion para robotica sobre `flux-3-action-so101` |
| Parametros totales | No disponible (el adaptador LoRA tiene r=32 y 472 MB en safetensors; el numero total de parametros del modelo base no se indica) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | `flux-kommunity-license` (FLUX Kommunity License, con BFL Acceptable Use Policy) |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, 472 MB) + `adapter_config.json`, `config.json`, pre/post-procesadores y `train_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`r=32`, `lora_alpha=32`, `lora_dropout=0.0`) aplicado sobre `black-forest-labs/flux-3-action-so101` (revision `e2584b2698e3b88368854976e354af87ec9893c6`), que a su vez depende de los encoders `black-forest-labs/flux-3-action-base` (`video_vae.safetensors` y `text_encoder`). El adaptador se inserta en las proyecciones `q_proj`, `k_proj`, `v_proj`, `attn_out`, `mlp_in` y `mlp_out` del DiT, y ademas se entrenan por completo las cabezas `dit.emb_in.{action,action_cond}` y `dit.final_layer.{action,action_cond}` mediante `modules_to_save`.

El entrenamiento se realizo en `bfloat16` con `gradient_checkpointing=true`, batch efectivo de 8 (2 de micro-batch por 4 de acumulacion), optimizador AdamW con `lr=1e-4` constante, `weight_decay=0.0` y `grad_clip_norm=1.0`, con un multiplicador de 5,0 para las cabezas. Se ejecutaron 10.000 microsteps (unos 20.000 samples, aproximadamente 0,47 epocas) sobre 95 episodios y 54.573 fotogramas a 30 Hz, con split de evaluacion del 20 % (76 de entrenamiento y 19 held-out). El entrenamiento se reanudo de forma transparente desde checkpoints en los pasos 1.500 y 3.000. Se uso una NVIDIA A100-SXM4-80GB con un pico de 29,7 GB de VRAM y un ritmo de unos 1,6 s por paso (4,5 h de computo total). La curva de perdida desciende desde 0,975 en los primeros 200 pasos hasta 0,219 en el tramo 9.001-10.000, con `action_mse` bajando de 0,979 a 0,162 y `video_mse` de 0,160 a 0,123.

## Capacidades

- Generacion de acciones de manipulacion robotica para el brazo Hiwonder NexArm de 6 grados de libertad en la tarea "Queens Kiss".
- Consumo de observaciones multimodales: `observation.images.scene` (vista fija del tablero) y `observation.images.wrist` (camara de muneca), a 640x480 y 30 Hz, con `camera_layout=side_by_side`.
- Prediccion de chunks de accion con `n_obs_steps=8`, `chunk_size=42` y `n_action_steps=32`.
- Mapeo de coordenadas SO-101: transformacion de estados del NexArm a espacio SO-101 y viceversa con `calib/nexarm_to_so101.json`.
- Seguimiento de instrucciones textuales literales (el prompt de tarea es fijo y se documenta de forma verbatim).
- No soporta tool calling, function calling, agentes multi-paso, vision general ni audio: es un policy de robotica especializado.

## Casos de uso

- Ejecucion de la tarea "Queens Kiss" en el NexArm real: el policy predice acciones a partir de las dos camaras y el estado medido, aplicando el mapeo SO-101 documentado antes de enviar comandos al brazo.
- Evaluacion reproducible de policies de robotica: el repositorio incluye `train_config.json`, `training_state/` (optimizador, scheduler, EMA y RNG) y el log de entrenamiento, lo que permite reanudar o auditar el entrenamiento.
- Fine-tuning sobre el adaptador: al ser un LoRA PEFT, se puede cargar sobre el modelo base y seguir entrenando con LeRobot para nuevas tareas o variantes del brazo.
- Investigacion en manipulacion con diffusion policies: el checkpoint EMA (`pretrained_model_ema/`) permite comparar inferencia con y sin EMA en el mismo paso 10.000.
- Integracion en pipelines LeRobot: el pin de LeRobot (`2f05d8f64d62a865c368a9fdf0ba3d8423e28035`) y la estructura de `pretrained_model/` permiten cargar el policy con los pre/post-procesadores incluidos.
- Referencia para calibracion de brazos: el archivo `calib/nexarm_to_so101.json` y las formulas de transformacion (`q_so101 = s * k * q_nexarm + o`) sirven como plantilla para otras tareas sobre el mismo hardware.
- Comparacion de politicas de chunking: los parametros `chunk_size=42` y `n_action_steps=32` permiten estudiar el efecto del horizonte de accion en tareas de precision como derribar una pieza y lanzarla a una caja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de entrenamiento del propio autor:

| Tramo de pasos | Mean loss | Mean `action_mse` | Mean `video_mse` | Mean `grad_norm` |
|---|---:|---:|---:|---:|
| 1 - 200 | 0,975 | 0,979 | 0,160 | 3,22 |
| 201 - 1.000 | 0,344 | 0,331 | 0,147 | 1,08 |
| 1.001 - 2.000 | 0,289 | 0,251 | 0,139 | 0,95 |
| 2.001 - 3.000 | 0,257 | 0,211 | 0,138 | 0,78 |
| 3.001 - 4.000 | 0,254 | 0,203 | 0,132 | 0,85 |
| 4.001 - 5.000 | 0,249 | 0,196 | 0,132 | 0,72 |
| 5.001 - 6.000 | 0,237 | 0,185 | 0,131 | 0,63 |
| 6.001 - 7.000 | 0,233 | 0,185 | 0,127 | 0,62 |
| 7.001 - 8.000 | 0,228 | 0,181 | 0,127 | 0,63 |
| 8.001 - 9.000 | 0,219 | 0,167 | 0,127 | 0,55 |
| 9.001 - 10.000 | 0,219 | 0,162 | 0,123 | 0,61 |

## Requisitos de hardware

- VRAM de entrenamiento: 29,7 GB de pico en PyTorch con `bfloat16` y `gradient_checkpointing`, sobre una NVIDIA A100-SXM4-80GB.
- GPU recomendadas para entrenamiento: A100 80GB (configuracion usada por el autor). No se documentan otras.
- VRAM de inferencia: no disponible. El adaptador pesa 472 MB, pero el modelo base `flux-3-action-so101` y sus encoders (`video_vae.safetensors` + `text_encoder`) no publican requisitos de memoria en la informacion disponible.
- Cabe en GPU de consumo: no disponible; no hay datos para confirmarlo ni descartarlo.
- Opciones de despliegue: LeRobot (pin `2f05d8f64d62a865c368a9fdf0ba3d8423e28035`) cargando el adaptador PEFT desde `pretrained_model/` o `pretrained_model_ema/` sobre el modelo base. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento, aproximadamente 1,6 s por paso en A100 80GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (policies de robotica sobre SO-101 o adaptadores LoRA de accion sobre FLUX 3 Action).

## Limitaciones y advertencias

- Licencia `flux-kommunity-license` con BFL Acceptable Use Policy: el uso comercial esta sujeto a esas condiciones, no es una licencia permisiva tipo Apache o MIT.
- El adaptador esta especializado en una unica tarea ("Queens Kiss") y un unico brazo (Hiwonder NexArm de 6 DoF); no se documenta generalizacion a otras tareas.
- El prompt de tarea debe usarse de forma literal; no se documenta robustez ante variaciones del texto.
- Requiere el mapeo de coordenadas SO-101 con `calib/nexarm_to_so101.json` y el clamp a los limites del NexArm antes de enviar comandos; omitirlo produce acciones fuera de rango.
- El entrenamiento cubre aproximadamente 0,47 epocas (10.000 microsteps, 20.000 samples), por lo que el modelo puede estar infraentrenado respecto a su dataset.
- No hay resultados de benchmarks ni evaluacion publicada en el split held-out de 19 episodios, solo metricas de perdida de entrenamiento.
- El repositorio ocupa 47,2 GB, en gran parte por `training_state/` y los pesos EMA; la descarga completa es pesada.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue porque el modelo no genera texto libre.
- El modelo base y los encoders dependen de revisiones concretas (`e2584b2698e3b88368854976e354af87ec9893c6` y `62878e2925e59b7a89ec14463ce89932624c490d`); usar otras revisiones puede romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mario12355/nexarm_lora_queenskiss_v1_so101_10k
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-so101
- Encoders base: https://huggingface.co/black-forest-labs/flux-3-action-base
- Dataset: https://huggingface.co/datasets/Mario12355/nexarm_queenskiss_v1_so101
- Licencia: https://huggingface.co/black-forest-labs/flux-3-action-so101/blob/main/LICENSE.md
