# Mario12355/nexarm_pi05_queenskiss_expert_v2

## Resumen

NexArm Queens Kiss — Pi0.5 Action-Expert (`nexarm_pi05_queenskiss_expert_v2`) es un modelo de vision-language-action (VLA) para robótica desarrollado por Mario12355. Consiste en un fine-tuning de `lerobot/pi05_base` (PaliGemma VLM de 2B parámetros como backbone visual y un action expert de 300M) especializado en la tarea de manipulación "Queens Kiss" sobre un brazo robótico Hiwonder NexArm de 6 grados de libertad.

El entrenamiento se realizó con el modo `train_expert_only=true`, congelando el backbone visual y lingüístico y ajustando únicamente el action expert (693,4M parámetros entrenables de un total de 4,14B). El dataset empleado, `Mario12355/nexarm_queenskiss_v1_so101`, contiene 93 episodios y 53.743 frames a 30 Hz en convenciones SO-101.

Es relevante porque muestra un patrón práctico de adaptación de bajo coste de un modelo VLA generalista a una tarea robótica concreta: entrenamiento de 11h 33m en una única GPU NVIDIA L20, con pérdida final de 0,042 y un checkpoint directamente cargable en LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (Pi0.5): PaliGemma VLM (`gemma_2b`) + action expert (`gemma_300m`) |
| Parametros totales | 4.143.404.816 (4,14B) |
| Parametros activos | 693.422.112 (693,4M) entrenables en el fine-tuning (action expert) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (`model.safetensors`, 9,35 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pi0.5 de LeRobot: un VLM PaliGemma (`gemma_2b`) que procesa observaciones visuales (`observation.images.scene` y `observation.images.wrist`, 640×480 a 30 Hz) y el prompt de tarea, junto con un action expert (`gemma_300m`) que genera chunks de acciones de 50 pasos. El fine-tuning congela el VLM y entrena únicamente el action expert con `bfloat16` y `gradient_checkpointing=true`.

El entrenamiento usó AdamW (`betas=(0.9, 0.95)`, `weight_decay=0.01`, `grad_clip_norm=1.0`) con decaimiento coseno de `2.5e-5` a `2.5e-6` y 500 microsteps de warmup. Se ejecutaron 15.000 microsteps (7.500 actualizaciones de optimizador, ~4,47 épocas sobre 240.000 muestras) con batch efectivo de 32. La pérdida media final (pasos 12.001–15.000) fue 0,0424 (mínimo 0,039) con `grad_norm` medio de 0,379. El entrenamiento se ejecutó en 1× NVIDIA L20 (46 GB) con 15,33 GB de VRAM pico, 2,75 s/step y 11h 33m totales (job Slurm 374, pin de LeRobot `2f05d8f64d62a865c368a9fdf0ba3d8423e28035`).

## Capacidades

- Generación de acciones robóticas de manipulación (chunks de 50 pasos, `num_inference_steps=10`) para el brazo Hiwonder NexArm de 6-DoF.
- Condicionamiento por prompt de tarea en lenguaje natural (prompt literal: "Queens Kiss - Pick up the white pawn, knock over the black king with it, then pick up the king and toss it into the box.").
- Percepción visual dual: cámara de escena fija y cámara de muñeca.
- Ejecución de una secuencia multi-paso (coger peón, derribar rey, coger rey, lanzar a caja) en un único prompt.
- Mapeo de coordenadas SO-101 mediante `calib/nexarm_to_so101.json` para traducir estados y acciones entre el espacio del dataset y el del brazo real.
- No dispone de tool calling, agentes, capacidades multilingües generales ni modo de razonamiento explícito: es un modelo especializado de política robótica.

## Casos de uso

- Automatización de tareas de pick-and-place sobre mesa: el modelo genera chunks de 50 acciones que LeRobot ejecuta en bucle cerrado, adecuado para manipulación de piezas pequeñas con cámara cenital y de muñeca.
- Demostración de fine-tuning de VLA en hardware modesto: sirve como plantilla reproducible para adaptar `lerobot/pi05_base` a una tarea propia con una sola GPU de 46 GB y ~12 horas de entrenamiento.
- Investigación en manipulación de precisión con objetos pequeños: la tarea Queens Kiss (derribar un rey con un peón) exige control fino de orientación y fuerza, útil como benchmark de destreza.
- Integración en pipelines de robótica educativa o de laboratorio con brazos Hiwonder NexArm: el checkpoint se carga directamente con `--policy.path=Mario12355/nexarm_pi05_queenskiss_expert_v2`.
- Replanificación cerrada cada 15–25 pasos (`n_action_steps=20`) para tareas con contacto físico incierto, como empujar o lanzar objetos.
- Base para destilación o comparación con el modelo relacionado `Mario12355/nexarm_lora_queenskiss_v1_so101_10k` (LoRA sobre FLUX 3 Action) en el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss media (pasos 12.001–15.000) | 0,0424 |
| Loss mínima | 0,039 |
| Loss final (paso 15.000) | 0,041 |
| `grad_norm` medio | 0,379 |
| VRAM pico de entrenamiento | 15,33 GB |
| Tiempo por step | 2,75 s |
| Duración total | 11h 33m |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en bfloat16 ocupa 9,35 GB en disco, por lo que se espera un consumo en el rango de 10–16 GB en GPU, similar al pico de entrenamiento (15,33 GB).
- GPU recomendadas: NVIDIA L20 (46 GB) fue la usada en entrenamiento; cualquier GPU con ≥16 GB debería poder cargar el checkpoint en bfloat16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y RTX 4080/5080 (16 GB) en bfloat16; en GPUs de 8–12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: LeRobot (`--policy.path=Mario12355/nexarm_pi05_queenskiss_expert_v2`), descarga local con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un VLA de robótica).
- Latencia y throughput: no disponibles; el entrenamiento reporta 2,75 s/step con microbatch 16, no inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mario12355/nexarm_pi05_queenskiss_expert_v2` (este) | 4,14B (693,4M entrenables) | no disponible | loss 0,0424 en entrenamiento | gemma | Hugging Face, 16 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| `Mario12355/nexarm_lora_queenskiss_v1_so101_10k` | no disponible | no disponible | no disponible | no disponible | Hugging Face (LoRA sobre FLUX 3 Action) |

No hay datos públicos de benchmarks que permitan comparar el rendimiento de manipulación con otras políticas VLA (OpenVLA, Octo, RT-2, etc.) en la información disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo ejecuta la tarea Queens Kiss sobre NexArm; no generaliza a otras tareas ni a otros brazos sin reentrenamiento.
- Requiere el mapeo de coordenadas SO-101 (`calib/nexarm_to_so101.json`) y el prompt literal de tarea; usar otro prompt o no aplicar la transformación produce acciones inválidas.
- La licencia `gemma` (Gemma Terms of Use) impone restricciones de uso comercial y de redistribución; revisar los términos antes de desplegar en producción.
- El dataset de entrenamiento es pequeño (93 episodios, ~4,47 épocas), con riesgo de sobreajuste a la configuración exacta de cámaras, iluminación y posición de las piezas.
- No se han publicado evaluaciones de tasa de éxito en el brazo real; la única evidencia es la curva de pérdida de entrenamiento.
- Riesgo de alucinación en el sentido de generar acciones plausibles pero incorrectas cuando la escena difiere de la distribución de entrenamiento (por ejemplo, piezas en posiciones no vistas o rey ya caído).
- No hay información sobre sesgos, idiomas soportados ni cuantizaciones disponibles.
- Replanificación recomendada cada 15–25 pasos para control cerrado; con `n_action_steps=50` el lazo abierto puede degradar la precisión en contacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mario12355/nexarm_pi05_queenskiss_expert_v2
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Mario12355/nexarm_queenskiss_v1_so101
- Modelo relacionado (LoRA FLUX 3 Action): https://huggingface.co/Mario12355/nexarm_lora_queenskiss_v1_so101_10k
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Backbone PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
