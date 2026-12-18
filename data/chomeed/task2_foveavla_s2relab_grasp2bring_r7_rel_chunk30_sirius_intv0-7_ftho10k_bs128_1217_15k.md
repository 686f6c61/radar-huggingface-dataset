# chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_15k

## Resumen

`task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_15k` es un checkpoint de política robótica (visión-lenguaje-acción) desarrollado por el usuario `chomeed`, consistente en un fine-tune de `lerobot/pi05_base` (pi0.5) con la extensión FoveaVLA y predicción de subtarea de alto nivel. El modelo está entrenado para la tarea 2, subtarea 2 de un montaje de cableado con el robot Hyundai DUET: coger el cable con la mano derecha, girar la cabeza, pasarlo a la mano izquierda y acercarlo al puerto. En concreto, este checkpoint cubre únicamente el tramo "grasp to bring" (desde el inicio del episodio hasta que el cable llega al puerto), excluyendo la inserción (etiqueta `align`).

El modelo consume tres vistas completas de cámara (`d405_left`, `d405_right`, `zed_mini`), hasta dos recortes dependientes de la subtarea y un vector de estado de 26 dimensiones (18 articulaciones, corriente de los pulgares, fuerza y par de muñeca), y produce una secuencia de 30 acciones de 18 dimensiones, en su mayoría relativas al estado actual. El entrenamiento se realizó sobre 624.885 fotogramas (5,8 h) etiquetados como grasp/turn/pass/bring, extraídos de 378 episodios que combinan demostraciones, rondas de DAgger (1-6 y 7) y episodios de RL de handover.

Su relevancia es acotada pero técnica: documenta un pipeline completo de entrenamiento de VLA con recortes foveales aprendidos, muestreo estratificado por clase (SIRIUS) y normalización heredada del checkpoint base, lo que lo convierte en una referencia útil para quienes reproducen fine-tunes de pi0.5 en robótica de manipulación. No es un modelo de propósito general: es un artefacto de investigación con 0 descargas y licencia no especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA pi0.5 (lerobot) + extensión FoveaVLA con predicción de subtarea; framework LeRobot 0.6.2 (`pi05_foveavla_subtask`) |
| Parametros totales | 4.145.521.424 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje conversacional; ventana de observación definida por frames y chunk de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponibles (el prompt de subtarea es texto en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y añade FoveaVLA: un mecanismo de atención foveal que selecciona recortes de imagen según la subtarea activa. Las vistas completas de `d405_left`, `d405_right` y `zed_mini` son siempre entradas; además, en la subtarea de handover se añade un recorte fijo de la cámara de pecho `d435` (ventana x 400-1120 sobre 1280x720), y en la subtarea de inserción se añaden dos recortes (`zed_mini` de 160x160 px alrededor del puerto y `d405_left` en x 256-416, y 0-160 sobre 424x240). El modelo predice él mismo las ventanas de `zed_mini` y `d405_left` (tres valores cada una: centro x, centro y, lado) con 8 frames de anticipación; la ventana de `d435` nunca se predice.

La salida es un chunk de 30 acciones de 18 dimensiones (`n_action_steps=30`), relativas al estado actual salvo cuatro articulaciones de índice que se mantienen absolutas (`right_index_joint2`, `right_index_joint3`, `left_index_joint2`, `left_index_joint3`). La función de pérdida combina flow matching con dos términos de entropía cruzada ponderados a 0,1: uno para la subtarea y otro para las cajas de recorte. El entrenamiento usó AdamW con lr pico 1e-5, warmup de 1000 pasos y decaimiento coseno hasta 2,5e-6 en 15.000 actualizaciones, batch efectivo de 128 (64 por GPU en 2x B200 con DDP), precisión bf16 con pesos maestros en fp32 y gradient checkpointing. La pérdida de entrenamiento en el paso 15.000 fue 0,003.

Los datos provienen de 378 episodios, de los que solo se muestrean los 624.885 fotogramas etiquetados grasp/turn/pass/bring: 37 demostraciones, 251 episodios de DAgger de rondas 1-6, 40 episodios de RL de handover (que terminan antes de completar el handover) y 50 episodios de DAgger ronda 7 (ejecuciones de la política con tomas de control por VR en el 28% de los fotogramas, terminando cada episodio justo antes de su primer frame `align`). El muestreo estratificado SIRIUS asigna pesos de 0,7 a intervenciones, 0,25 a demostraciones y como máximo 0,05 a fotogramas de robot; dentro de intervenciones y robot, un frame de ronda 7 se muestrea tres veces más a menudo, lo que hace que la ronda 7 represente aproximadamente el 24% de cada batch. Los recortes se desplazan hasta un 5% durante el entrenamiento, sin crop dropout.

## Capacidades

- Generación de acciones robóticas de manipulación en espacio articular (18-D) a partir de observaciones multimodales (tres cámaras y estado propioceptivo de 26 valores).
- Predicción de subtarea de alto nivel antes de emitir acciones: el modelo escribe primero la subtarea actual y luego genera las acciones condicionadas a ella.
- Atención foveal aprendida: predicción de ventanas de recorte (centro x, centro y, lado) sobre `zed_mini` y `d405_left` con 8 frames de anticipación.
- Condicionamiento por fuerza y par de muñeca (compensados por gravedad y puestos a cero con la media del segundo previo al inicio de la inserción), lo que permite reaccionar a contactos.
- Ejecución de chunks de 30 acciones por inferencia, con acciones relativas al estado actual (excepto cuatro articulaciones de índice en absoluto).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido de un LLM; el prompt es una etiqueta de subtarea en inglés.
- No incluye visión generalista ni audio: las cámaras son específicas del montaje (Intel RealSense D405 izquierda/derecha, ZED Mini, D435).

## Casos de uso

- Automatización del tramo de aproximación en una celda de montaje de cableado: el modelo ejecuta grasp, giro de cabeza, handover y aproximación al puerto sobre el robot Hyundai DUET, deteniéndose antes de la inserción; es adecuado porque fue entrenado exactamente con los fotogramas de esas cuatro etiquetas.
- Generación de datos sintéticos de intervención para DAgger: al ser un checkpoint de ronda 7 con tomas de control por VR, puede usarse como política base para recolectar nuevos episodios con correcciones humanas en el 28% de los frames, alimentando rondas posteriores.
- Evaluación de atención foveal en robótica: las ventanas predichas por el modelo (3 valores por cámara, 8 frames de anticipación) permiten medir la calidad de la selección de región de interés frente a recortes fijos, útil en investigación sobre VLA con presupuesto de cómputo visual limitado.
- Estudio de condicionamiento por fuerza en handover: el vector de estado incluye fuerza y par de muñeca compensados por gravedad, lo que permite analizar cómo la política reacciona al contacto durante el paso de mano a mano.
- Referencia reproducible de fine-tuning de pi0.5: el checkpoint documenta hiperparámetros completos (lr, warmup, batch, precisión, pérdida, pesos de muestreo SIRIUS) y enlaza el run de W&B, por lo que sirve como punto de partida para replicar el pipeline en otras tareas.
- Integración en pipelines de LeRobot 0.6.2: al cargarse con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=...`, puede desplegarse en el bucle de control del robot para pruebas de regresión del tramo grasp-to-bring antes de entrenar la inserción.
- Análisis de la brecha entre subtareas: al no incluir frames `align`, el modelo permite cuantificar el error acumulado al final de la aproximación y diseñar el handover a un segundo checkpoint especializado en inserción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de entrenamiento en el paso 15.000 (0,003), que no es comparable con métricas de evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.145.521.424 parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar activaciones de las tres cámaras y los recortes; en fp32 serían unos 16,6 GB solo de pesos. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: el entrenamiento se realizó en 2x NVIDIA B200 con 64 muestras por GPU y DDP; para inferencia no se especifica GPU objetivo.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos (≈8,3 GB en bf16) cabría en GPUs de 16-24 GB (RTX 4090, RTX A5000), pero no hay validación publicada.
- Opciones de despliegue: LeRobot 0.6.2 con el tipo de política `pi05_foveavla_subtask` (rama `subtask2-only-new` de `HDR-SRL/lerobot_foveavla`) y `lerobot_sirius`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Restricción de versión: el código no está portado a la rama LeRobot 0.6.1 del robot, solo funciona en 0.6.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`chomeed/task2_foveavla_..._15k`) | 4,15 B | chunk 30 acciones, 18-D | Grasp-to-bring en Hyundai DUET (Task 2, subtask 2) | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | Política VLA base de LeRobot | no disponible | Hugging Face (modelo base) |
| `chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k` | no disponible | chunk 30 | Checkpoint previo start-to-handover del que deriva este fine-tune | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a linaje y ámbito de tarea.

## Limitaciones y advertencias

- Ámbito muy restringido: solo cubre grasp, turn, pass y bring. No ha visto ningún frame con etiqueta `align`, por lo que no debe usarse para escribir la subtarea "align and insert the cable into the port" ni para insertar el cable.
- El checkpoint previo del que parte tampoco incluía la inserción; las subtareas 1 y 3 de la Task 2 no están entrenadas en absoluto.
- Los episodios de RL de handover incluidos en el entrenamiento terminan antes de completar el handover, lo que puede dejar el comportamiento de transición incompletamente cubierto.
- Dependencia estricta de LeRobot 0.6.2: el código no está portado a la rama 0.6.1 del robot, por lo que no es desplegable en el stack actual sin migración.
- Normalización heredada del checkpoint base y del checkpoint start-to-handover; cambiar la escala de las entradas (corrientes, fuerza, par) invalidaría el condicionamiento.
- El recorte de `d435` solo es visible en los frames de pass y en el 70% de los episodios durante el primer segundo de bring; fuera de esas ventanas el modelo no lo recibe.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sesgos y riesgo de alucinación en el sentido de LLM no aplican; el riesgo equivalente es la predicción errónea de subtarea, que condiciona las acciones posteriores y puede propagar errores.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de tasa de acierto en el robot real.
- Repositorio con 0 descargas y 0 likes; creado y actualizado el 2026-12-18, sin historial de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_15k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint previo (start-to-handover 1217 10k): https://huggingface.co/chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7
- Código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento (W&B): https://wandb.ai/meeroro56/hyundai_duet/runs/imfj4vfk
