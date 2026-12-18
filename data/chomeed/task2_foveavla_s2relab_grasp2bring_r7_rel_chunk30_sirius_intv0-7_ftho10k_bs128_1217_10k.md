# chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_10k

## Resumen

`task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_10k` es un checkpoint de política robótica (visión-lenguaje-acción, VLA) publicado por el usuario `chomeed` en Hugging Face. Se trata de un fine-tune de `lerobot/pi05_base` (familia pi0.5 de Physical Intelligence, integrada en LeRobot) con la extensión FoveaVLA, orientado a la predicción de subtareas de alto nivel y a la generación de acciones de manipulación. El modelo está entrenado específicamente para la tarea 2, subtarea 2 del dataset Hyundai DUET: agarrar un cable, girar la cabeza, pasarlo a la mano izquierda y llevarlo hasta el puerto.

El checkpoint corresponde al paso 10.000 de 15.000 actualizaciones de optimizador de un fine-tune sobre el checkpoint previo `...handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k`. La política recibe tres vistas completas de cámara (d405_left, d405_right, zed_mini) más recortes dependientes de la subtarea anterior, junto con un vector de estado de 26 dimensiones, y produce un chunk de 30 pasos de acción de 18 dimensiones. Es relevante porque ilustra el pipeline completo de entrenamiento con DAgger, RL y reetiquetado de subtareas aplicado a un VLA de ~4.145 millones de parámetros, con detalles operativos poco habituales en model cards públicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 con extensión FoveaVLA y predicción de subtarea de alto nivel (`pi05_foveavla_subtask`) |
| Parámetros totales | 4.145.521.424 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observación por frame y chunk de acción de 30 pasos) |
| Tipos de cuantización | no disponible (pesos en safetensors, entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de subtarea son etiquetas discretas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tamaño del repositorio | 16,6 GB |
| Modelo base | `lerobot/pi05_base` |
| Framework | LeRobot 0.6.2 (`pi05_foveavla_subtask`, rama `subtask2-only-new` de `HDR-SRL/lerobot_foveavla`) + `lerobot_sirius` |
| Entrada | 3 frames completos (d405_left, d405_right, zed_mini) + hasta 2 recortes según subtarea + estado de 26 dimensiones |
| Salida | acción de 18 dimensiones, chunk de 30 pasos (`n_action_steps` = 30) |
| Espacio de acción | relativo al estado actual (`use_relative_actions=true`), salvo `right_index_joint2`, `right_index_joint3`, `left_index_joint2`, `left_index_joint2` que se mantienen absolutos |
| Pérdida de entrenamiento en este paso | 0,004 |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y añade la variante FoveaVLA con predicción explícita de subtarea: primero emite la subtarea actual y después genera las acciones condicionadas a ella. Las vistas de entrada dependen de la subtarea previa (en entrenamiento, la etiqueta de 1 segundo atrás): sin recortes para grasp y turn; recorte fijo del pecho `d435` (ventana x 400-1120 sobre 1280x720) para el hand-over; sin recortes para bring; y dos recortes (`zed_mini` de 160x160 px alrededor del puerto y `d405_left` en x 256-416, y 0-160 sobre 424x240) para la inserción. El modelo predice las ventanas de `zed_mini` y `d405_left` (centro x, centro y, lado; 8 frames hacia delante); la ventana de `d435` no se predice nunca. El estado de 26 valores combina 18 articulaciones, corriente del pulgar izquierdo y derecho en mA, y fuerza (N) y par (N·m) de la muñeca izquierda, compensados por gravedad y promediados por frame.

El entrenamiento usa 378 episodios, de los cuales solo se muestrean los 624.885 frames (5,8 h) etiquetados como grasp, turn, pass y bring: 37 demostraciones, 251 episodios DAgger de las rondas 1-6, 40 episodios de `hyundai_duet_task2_subtask2_rl_handover_261216` y 50 episodios de `hyundai_duet_task2_subtask2_dagger_r7` (con tomas de control VR en el 28% de los frames). El muestreo usa ratios fijos por clase: intervenciones 0,7, demostraciones 0,25 y frames de robot como máximo 0,05; dentro de intervención y robot, un frame de ronda 7 se muestrea tres veces más, lo que hace que la ronda 7 represente cerca del 24% de cada batch. El fine-tune dura 15.000 actualizaciones con AdamW, lr pico 1e-5 con warmup de 1.000 pasos y decaimiento coseno hasta 2,5e-6, batch efectivo de 128 (64 por GPU en 2x B200 con DDP), precisión bf16 con pesos maestros fp32 y gradient checkpointing. La pérdida combina flow matching más 0,1 de entropía cruzada de subtarea y 0,1 de entropía cruzada de caja; las ventanas de recorte se desplazan hasta un 5% en entrenamiento y no hay crop dropout. El recorte `d435` aparece en los frames de pass y en el 70% de los episodios durante el primer segundo de bring.

## Capacidades

- Predicción de subtarea de alto nivel (grasp, turn, pass, bring) antes de emitir acciones.
- Generación de acciones de manipulación en chunks de 30 pasos, con 18 dimensiones por paso.
- Fusión de tres cámaras RGB (d405_left, d405_right, zed_mini) con recortes atencionales dependientes de la subtarea (mecanismo FoveaVLA).
- Predicción autorregresiva de ventanas de atención (centro x, centro y, lado) sobre `zed_mini` y `d405_left` a 8 frames vista.
- Condicionamiento en estado propioceptivo y táctil: articulaciones, corriente de pulgares, fuerza y par de muñeca izquierda.
- Control con acciones relativas al estado actual, con cuatro articulaciones de índice mantenidas en absoluto.
- No cubre la subtarea de inserción (align): no hay frames etiquetados como align en este fine-tune.
- No hay soporte de tool calling, agentes textuales ni capacidades multilingües: es una política robótica, no un LLM de propósito general.

## Casos de uso

- Ejecución del ciclo grasp-to-bring en el robot Hyundai DUET: el modelo cubre desde el inicio del episodio hasta que el cable llega al puerto, generando chunks de 30 acciones a partir de las tres cámaras y el estado de 26 dimensiones.
- Investigación en VLA con atención foveal: sirve como referencia reproducible de cómo condicionar los recortes de imagen a la subtarea previa y predecir las ventanas de atención 8 frames hacia delante.
- Entrenamiento con DAgger y RL en robótica: el checkpoint documenta el pipeline completo (rondas 1-7 de DAgger, episodios RL de hand-over, ratios de muestreo por clase) y puede usarse como punto de partida para nuevos fine-tunes.
- Evaluación de políticas con acciones relativas: útil para comparar el efecto de `use_relative_actions` frente a acciones absolutas en tareas de manipulación con dos brazos.
- Integración en pipelines LeRobot 0.6.2: se carga con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=...` y puede desplegarse en el bucle de control del robot con la rama `subtask2-only-new`.
- Estudio de transferencia entre checkpoints: al ser un fine-tune del checkpoint `handover_rl1216`, permite medir la ganancia de añadir la ronda 7 de DAgger y el reetiquetado de subtareas sobre el rendimiento en bring.
- Base para extender la cobertura a la inserción: aunque este checkpoint no entrena align, su arquitectura y normalización son las del modelo base, por lo que puede servir de inicialización para un fine-tune que sí incluya frames de inserción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de entrenamiento en el paso 10.000 (0,004) y la URL del run de Weights & Biases (`meeroro56/hyundai_duet/runs/imfj4vfk`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.145 millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB, más el estado de las tres cámaras y los recortes.
- GPU de entrenamiento reportadas: 2x NVIDIA B200 con DDP y batch de 64 por GPU.
- GPU recomendadas para inferencia: no disponible en la información; por tamaño de pesos, cabría en GPUs con 16 GB o más en bf16, aunque no se documenta.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: LeRobot 0.6.2 con `pi05_foveavla_subtask` y `lerobot_sirius`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el código solo está portado a LeRobot 0.6.2; no está portado a la rama 0.6.1 del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`task2_foveavla_..._1217_10k`) | 4.145 M | chunk de 30 acciones | Grasp-to-bring en Hyundai DUET, subtarea 2 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | no disponible | no disponible | VLA base pi0.5 | no disponible | Hugging Face (modelo base) |
| `chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k` | no disponible | chunk de 30 acciones | Grasp-to-handover (checkpoint de partida) | no disponible | Hugging Face |
| `HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7` (dataset) | no aplica | no aplica | Datos DAgger ronda 7 | no disponible | Hugging Face Datasets |

No se dispone de comparativas con otros VLA (por ejemplo, OpenVLA o pi0) en la información proporcionada.

## Limitaciones y advertencias

- No cubre la inserción: no hay frames etiquetados como align en este fine-tune ni en el checkpoint del que parte; no debe usarse para escribir la subtarea de inserción ni para insertar el cable.
- Solo entrena las subtareas grasp, turn, pass y bring; las subtareas 1 y 3 de la tarea 2 no están entrenadas.
- El recorte `d435` solo aparece en pass y en el 70% de los episodios durante el primer segundo de bring, lo que puede introducir inconsistencia si el contexto difiere en producción.
- Dependencia de versión: requiere LeRobot 0.6.2; no está portado a la rama 0.6.1 del robot, lo que puede bloquear el despliegue en entornos existentes.
- Licencia no disponible: no se puede confirmar el uso comercial.
- El checkpoint es el paso 10.000 de 15.000; no es el modelo final del run.
- Riesgo de sobreajuste a la distribución del dataset Hyundai DUET (378 episodios, 5,8 h de frames muestreados) y a las condiciones de cámara y robot específicas.
- Sin benchmarks públicos ni métricas de éxito en tarea: el rendimiento real en el robot no está cuantificado en la información disponible.
- El muestreo por clase con ratios fijos (intervenciones 0,7, demostraciones 0,25, robot ≤0,05) y el sobremuestreo de la ronda 7 condicionan el comportamiento; cambios en la distribución de despliegue pueden degradar la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_10k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint de partida: https://huggingface.co/chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset DAgger r6: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset RL handover: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Dataset DAgger r7: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/imfj4vfk
