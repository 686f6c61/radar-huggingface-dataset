# Mario12355/nexarm_pi05_queenskiss_base_vision_v4

## Resumen

`nexarm_pi05_queenskiss_base_vision_v4` es un ajuste fino completo (full fine-tune) del modelo vision-language-action Pi0.5 (`lerobot/pi05_base`) desarrollado por el usuario Mario12355. Está especializado en la tarea robótica "Queens Kiss" sobre un brazo manipulador Hiwonder NexArm de 6 grados de libertad (6-DoF), consistente en coger un peón blanco, derribar con él un rey negro y lanzar después el rey a una caja.

El modelo parte de la arquitectura Pi0.5, que combina un VLM PaliGemma (`gemma_2b`) con un experto de acciones (`gemma_300m`), sumando 4.143.404.816 parámetros (4,14B) entrenables en su totalidad. Se ha entrenado sobre el dataset `Mario12355/nexarm_queenskiss_clean108_so101` (108 episodios, 58.565 fotogramas a 30 Hz) durante 18.000 pasos, con un loss final de 0,016.

Es relevante porque documenta de forma exhaustiva un pipeline completo de fine-tuning de un modelo VLA sobre hardware de consumo profesional (2× NVIDIA L20 de 46 GB), incluyendo logs de entrenamiento, curvas de pérdida y notas de inferencia específicas para el robot real, lo que facilita su reproducción y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) Pi0.5: PaliGemma VLM (`gemma_2b`) + experto de acciones (`gemma_300m`) |
| Parametros totales | 4.143.404.816 (4,14B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en `bfloat16`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` (`model.safetensors`, 9,35 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Pi0.5 de LeRobot: un VLM PaliGemma (`gemma_2b`) que procesa las observaciones visuales y el prompt textual, acoplado a un experto de acciones (`gemma_300m`) que genera las acciones del robot. En este ajuste se entrenaron todos los parámetros (`train_expert_only=false`, `freeze_vision_encoder=false`), es decir, 4,14B parámetros, en `bfloat16` con `gradient_checkpointing=true`.

El entrenamiento se realizó sobre 108 episodios y 58.565 fotogramas a 30 Hz del dataset `Mario12355/nexarm_queenskiss_clean108_so101`, con aumentos de imagen (`ColorJitter`, `SharpnessJitter`, `RandomAffine`, `max_num_transforms=3`). Se usó AdamW fusionado con decaimiento coseno de LR de `2.5e-5` a `2.5e-6`, batch efectivo de 32 (microbatch 8 × 2 GPUs DDP × 2 acumulación) y 18.000 pasos (288.000 muestras, ≈4,92 épocas). El entrenamiento se ejecutó en 2× NVIDIA L20 (46 GB), con 41,48 GB de VRAM pico por GPU, mediana de 2,53 s/paso y una duración total de ≈13 h 26 min repartidas en dos jobs de Slurm (`417` y `421`). El loss medio final (pasos 15.001–18.000) fue 0,0162 (mínimo 0,013) y `grad_norm` medio 0,351.

## Capacidades

- Generación de acciones robóticas de manipulación (policy VLA) para un brazo Hiwonder NexArm de 6-DoF.
- Percepción visual multimodal mediante dos cámaras (`observation.images.scene` y `observation.images.wrist`, 640×480 a 30 Hz).
- Ejecución de una tarea concreta de manipulación ("Queens Kiss"): coger un peón blanco, derribar un rey negro y lanzar el rey a una caja.
- Generación de chunks de acciones (`chunk_size=50`, `n_action_steps=50`, `num_inference_steps=10`).
- Condicionamiento por prompt textual literal de la tarea.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo general.

## Casos de uso

- Automatización de tareas de pick-and-place sobre ajedrez: el modelo ejecuta la secuencia completa de "Queens Kiss" sobre el NexArm con las cámaras `scene` y `wrist`, sirviendo como demostración reproducible de manipulación de precisión.
- Investigación en fine-tuning de modelos VLA: el repositorio incluye logs completos (`training_job417.log`, `training_job421.log`), curvas de pérdida y configuración, lo que permite reproducir y auditar el pipeline de entrenamiento sobre 2× L20.
- Integración en pipelines de LeRobot: el checkpoint se carga directamente con `--policy.path=Mario12355/nexarm_pi05_queenskiss_base_vision_v4` y el tokenizador PaliGemma viene incluido, sin descargas con gating.
- Benchmark de referencia para tareas de manipulación con objetos pequeños: la tarea (peón y rey) implica agarre fino y precisión, útil como test de robustez de políticas VLA en hardware de bajo coste.
- Prototipado de robótica educativa: el NexArm de 6-DoF y el dataset SO-101 asociado facilitan reproducir el setup en laboratorios o aulas con hardware asequible.
- Validación de mapeo de coordenadas SO-101: el modelo documenta el uso de `calib/nexarm_to_so101.json` (k=1,0), lo que sirve como caso de estudio para calibrar políticas entrenadas en espacio SO-101 sobre un brazo NexArm real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento (loss medio final 0,0162, mínimo 0,013, `grad_norm` 0,351), sin evaluaciones de éxito de tarea ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint `safetensors` ocupa 9,35 GB en `bfloat16`, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y del runtime de LeRobot.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L20 (46 GB) con 41,48 GB pico por GPU; para inferencia se espera que quepa en GPUs de 24 GB o superiores, aunque no se documenta.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos (9,35 GB) sería viable en GPUs de 16–24 GB si el runtime de LeRobot lo permite, pero no hay datos publicados.
- Opciones de despliegue: LeRobot (carga directa vía `--policy.path` o `hf download`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento, mediana de 2,53 s/paso con batch efectivo de 32 en 2× L20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nexarm_pi05_queenskiss_base_vision_v4` | 4,14B | No disponible | VLA "Queens Kiss" en NexArm 6-DoF | Gemma | Hugging Face (LeRobot) |
| `lerobot/pi05_base` | 4,14B (según model card del autor) | No disponible | VLA base generalista | No disponible | Hugging Face (LeRobot) |
| `Mario12355/nexarm_pi05_queenskiss_expert_v2` | No disponible | No disponible | VLA "Queens Kiss" (solo experto de acciones) | No disponible | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea ("Queens Kiss") y un único robot (Hiwonder NexArm 6-DoF); no generaliza a otras tareas sin reentrenamiento.
- Requiere un mapeo de coordenadas SO-101 concreto (`calib/nexarm_to_so101.json`, k=1,0); usar `nexarm_to_so101_v2.json` produce resultados incorrectos según el autor.
- El prompt de tarea debe introducirse literalmente; no se documenta robustez ante variaciones del texto.
- Licencia Gemma Terms of Use: existen restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de producción.
- El entrenamiento se interrumpió en el paso 9.150 por un error de DataLoader SHM y se reanudó con `NCCL_SHM_DISABLE=1` y `--num_workers=0`; conviene revisar los logs incluidos.
- No se han publicado evaluaciones de tasa de éxito en el robot real ni benchmarks estandarizados.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de acciones, el riesgo se manifiesta como ejecuciones erróneas de la política.
- Idiomas soportados no disponibles; el condicionamiento textual es en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Mario12355/nexarm_pi05_queenskiss_base_vision_v4
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Mario12355/nexarm_queenskiss_clean108_so101
- Run previo (solo experto de acciones): https://huggingface.co/Mario12355/nexarm_pi05_queenskiss_expert_v2
- Repositorio LeRobot (pin `2f05d8f64d62a865c368a9fdf0ba3d8423e28035`): no disponible como URL en la información proporcionada
