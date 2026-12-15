# chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_30k

## Resumen

Checkpoint de robótica basado en `lerobot/pi05_base` (política pi0.5 de LeRobot) con la extensión FoveaVLA para predicción de subtareas de alto nivel y atención visual por recortes (*crops*) dependientes de la subtarea. Lo publica el usuario `chomeed` y está entrenado sobre datos del robot Hyundai DUET (tarea 2, subtarea 2: inserción de cable). El modelo tiene 4.145.521.424 parámetros y un repositorio de 16,6 GB en formato safetensors.

Este checkpoint concreto está especializado únicamente en la fase de inserción: se entrenó solo con los fotogramas etiquetados como "align and insert the cable into the port" y normalizado con las estadísticas de esos fotogramas. Genera primero la subtarea actual y, a continuación, una acción de 18 dimensiones en *chunks* de 30 pasos (`n_action_steps=30`), con espacio de acciones relativo al estado actual salvo cuatro articulaciones del índice que se mantienen absolutas.

Es relevante porque documenta una receta completa de *fine-tuning* con datos de DAgger (rondas 1 a 6, 250 episodios) y *sampling* estratificado por clase (SIRIUS), además de un esquema de visión foveal que predice ventanas de recorte sobre las cámaras `zed_mini` y `d405_left`. No obstante, es un artefacto de investigación con 0 descargas y 0 *likes*, sin licencia declarada y dependiente de una rama concreta de código no portada a la versión de LeRobot del robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (política robótica de LeRobot) con extensión FoveaVLA para subtareas y recortes visuales; detalles internos de capas no disponibles |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con ventana de contexto textual; entrada multimodal de imágenes y estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria / framework | LeRobot 0.6.2, `pi05_foveavla_subtask` (rama `subtask2-only-new` de `lerobot_foveavla`) + `lerobot_sirius` |
| Modelo base | lerobot/pi05_base (fine-tuning) |
| Tamano del repositorio | 16,6 GB |
| Entradas | 3 fotogramas completos (`d405_left`, `d405_right`, `zed_mini`) + hasta 2 recortes según subtarea + estado de 26 dimensiones |
| Salida | accion de 18 dimensiones, chunk de 30 pasos |
| Paso de entrenamiento | 30.000 de 30.000 actualizaciones de optimizador (loop step 30.000) |
| Perdida de entrenamiento | 0,004 en este paso |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y añade la capa FoveaVLA, que condiciona la observación visual a la subtarea previa: según la subtarea, se añaden recortes de `d435` (ventana fija x 400-1120 sobre 1280x720 en el *hand-over*), de `zed_mini` (160x160 px alrededor del puerto) y de `d405_left` (x 256-416, y 0-160 sobre 424x240) en la inserción. El propio modelo predice las ventanas de `zed_mini` y `d405_left` (centro x, centro y, lado; 8 fotogramas hacia delante); la ventana de `d435` nunca se predice. El estado de 26 valores combina 18 articulaciones, corriente de los pulgares izquierdo y derecho en mA, y fuerza (N) y par (N·m) de la muñeca izquierda con compensación gravitatoria.

El entrenamiento usa AdamW con lr pico 2,5e-05, *warmup* de 1000 pasos y decaimiento coseno hasta 2,5e-06 en 30.000 pasos, en precisión bf16 con pesos maestros fp32 y *gradient checkpointing*, con lote efectivo de 128 (64 por GPU en 2x B200, DDP). La función de pérdida es flujo + 0,1 x CE de subtarea + 0,1 x CE de caja. Los datos son los fotogramas de inserción de 287 episodios (unos 282.000 fotogramas, 2,61 h de las 757.000 totales): 37 demostraciones y 250 episodios DAgger de las rondas 1 a 6. El muestreo SIRIUS fija proporciones por clase independientemente del tamaño: 70% intervenciones, 25% demostraciones, 5% máximo de *rollouts* autónomos y 0% para los 3,0 s previos a cada intervención. Los recortes se desplazan hasta un 5% en entrenamiento y no hay *crop dropout*.

## Capacidades

- Predicción de subtarea de alto nivel: el modelo escribe primero la subtarea actual y después genera las acciones condicionadas a ella.
- Generación de acciones robóticas de 18 dimensiones en *chunks* de 30 pasos (`n_action_steps=30`).
- Espacio de acciones relativo al estado actual (`use_relative_actions=true`), con cuatro articulaciones absolutas: `right_index_joint2`, `right_index_joint3`, `left_index_joint2`, `left_index_joint3`.
- Visión foveal: predicción de ventanas de recorte (centro x, centro y, lado) sobre `zed_mini` y `d405_left` con 8 fotogramas de antelación.
- Fusión multimodal de tres cámaras (`d405_left`, `d405_right`, `zed_mini`) más estado propioceptivo y de fuerza/par.
- Condicionamiento por fuerza y par en el *prompt* únicamente durante la subtarea de inserción.
- Especialización estricta en inserción: no cubre *grasp*, giro de cabeza, *hand-over* ni aproximación.
- Soporte de *tool calling*, agentes, razonamiento multi-paso o capacidades multilingües: no disponible (no aplica a este tipo de modelo).

## Casos de uso

- Inserción de cable en el puerto (Hyundai DUET, tarea 2, subtarea 2): el checkpoint está entrenado solo con los fotogramas de "align and insert the cable into the port", por lo que debe arrancarse cuando el cable ya está en la mano izquierda junto al puerto, por ejemplo cuando el modelo de tarea completa emite la subtarea de alineación.
- Encadenamiento con un modelo de tarea completa: usar el modelo completo para *grasp*, giro de cabeza, *hand-over* y aproximación, y transferir el control a este checkpoint al entrar en la fase de inserción, aprovechando que ambos comparten arquitectura e entradas.
- Control con realimentación de fuerza: el estado incluye fuerza (N) y par (N·m) de la muñeca izquierda con compensación gravitatoria y puesta a cero con la media del segundo previo al inicio de la inserción, lo que permite detectar contacto y ajustar la inserción en tareas de ensamblaje de precisión.
- Integración en pipelines DAgger: el checkpoint se entrenó con 250 episodios DAgger de las rondas 1 a 6 y un muestreo que prima las intervenciones humanas (70%), por lo que es adecuado como política inicial para recolectar nuevas rondas de corrección sobre el mismo escenario.
- Evaluación de atención visual foveal: al predecir las ventanas de `zed_mini` (160x160 px alrededor del puerto) y `d405_left`, sirve para estudiar si el recorte condicionado por subtarea mejora la precisión frente a usar el fotograma completo.
- Investigación en robótica de manipulación con datos relabelados: los datasets de entrenamiento están relabelados y extendidos con `d435` (rondas 5 y 6), lo que permite reproducir experimentos sobre etiquetado de subtareas y normalización por fase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado en la model card es la pérdida de entrenamiento en el paso 30.000: 0,004.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.145.521.424 parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; el repositorio completo ocupa 16,6 GB. La memoria adicional para las tres cámaras, los recortes y el estado de 26 dimensiones no está cuantificada.
- GPU de entrenamiento reportadas: 2x B200 con 64 de lote por GPU, DDP y acumulación de gradiente 1.
- GPU recomendadas para inferencia: no disponible. Por tamaño de pesos, cabría en GPUs de 16 GB o más en bf16, pero no hay datos publicados de despliegue.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: LeRobot 0.6.2 con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=lerobot/pi05_base` y la rama `subtask2-only-new` de `lerobot_foveavla` más `lerobot_sirius`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (`chomeed/task2_foveavla_..._30k`) | 4.145.521.424 | 3 camaras + hasta 2 recortes + estado 26-D | no disponible | 0 descargas, 0 likes; rama de codigo especifica |
| lerobot/pi05_base | no disponible | no disponible en la informacion proporcionada | no disponible | modelo base publico en Hugging Face |
| Otros checkpoints de la misma familia FoveaVLA | no disponible | misma arquitectura descrita | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización extrema: solo está entrenado con fotogramas de inserción; las subtareas de *grasp*, giro de cabeza, *hand-over* y aproximación no están entrenadas y sus rangos articulares quedan fuera de la normalización del modelo.
- Debe inicializarse en el momento correcto: cuando el cable está en la mano izquierda junto al puerto; usarlo en otra fase produce salidas fuera de distribución.
- El modelo siempre escribe la subtarea de alineación, independientemente de la situación real.
- Dependencia de versión: requiere LeRobot 0.6.2 y la rama `subtask2-only-new`; el código no está portado a la rama 0.6.1 de LeRobot del robot.
- Sesgo de datos: el 70% del muestreo son intervenciones humanas y solo el 5% *rollouts* autónomos, lo que puede limitar la robustez en ejecución autónoma prolongada.
- Se excluyeron 80 episodios de `hyundai_duet_task2_subtask2_align_insert_demo_r1` porque el brazo derecho descansa en una pose distinta durante la inserción (0,1-0,3 rad de desviación en cinco articulaciones), lo que introduce una dependencia implícita de la pose del brazo derecho.
- El primer segundo de cada inserción se entrena sin recortes y sin fuerza/par en el *prompt*, igual que en la primera consulta tras `policy.reset()`.
- Un episodio de la ronda 6 nunca alcanza la inserción.
- Licencia no disponible: no hay autorización explícita para uso comercial.
- Sin resultados de benchmarks ni métricas de éxito publicadas; el único indicador es la pérdida de entrenamiento (0,004).
- Repositorio sin descargas ni *likes*: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset de entrenamiento 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset de entrenamiento 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Repositorio de codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecucion de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/goczf9s4
