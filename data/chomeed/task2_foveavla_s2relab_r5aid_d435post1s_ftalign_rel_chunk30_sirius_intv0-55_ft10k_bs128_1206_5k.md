# chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_5k

## Resumen

Este repositorio contiene un checkpoint de política robótica denominado `task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_5k`, desarrollado por el usuario chomeed. Se trata de un ajuste fino (fine-tune) del modelo base `lerobot/pi05_base` (pi0.5) combinado con la extensión FoveaVLA, orientado a una tarea concreta de manipulación bimanual: la inserción de un cable en un puerto sobre el robot Hyundai DUET. No es un modelo de lenguaje general, sino una política visión-lenguaje-acción (VLA) que predice acciones de 18 dimensiones a partir de tres cámaras y un vector de estado de 26 valores.

El modelo incorpora predicción explícita de subtareas de alto nivel: primero escribe el subtarea actual y después genera las acciones condicionadas a ella. Esta versión corresponde al paso 5.000 de 20.000 actualizaciones del optimizador, y solo entrena la subtarea 2 de la tarea 2 (agarre, giro de cabeza, traspaso de mano e inserción). El checkpoint se distribuye en formato safetensors con 4.145.521.424 parámetros y un tamaño de repositorio de 16,6 GB.

Su relevancia es acotada: es un artefacto de investigación muy especializado, con 0 descargas y 0 likes en el momento de la consulta, y depende de una rama específica del framework LeRobot (0.6.2) que aún no ha sido portada a la versión del robot (0.6.1). Resulta útil como referencia para quienes trabajan en políticas VLA con foveación (crops dinámicos por subtarea) y entrenamiento con DAgger e intervenciones humanas ponderadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción basada en pi0.5 con extensión FoveaVLA (predicción de subtarea y crops dinámicos) |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponibles (modelo robótico, no lingüístico general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` (pi0.5) y añade la extensión FoveaVLA con predicción de subtarea de alto nivel. La entrada combina tres imágenes completas (d405_left, d405_right y zed_mini) más hasta dos recortes (crops) que dependen de la subtarea previa: un recorte fijo del pecho con cámara d435 durante el traspaso de mano, y recortes de zed_mini (160x160 alrededor del puerto) y d405_left (ventana fija x 256-416, y 0-160) durante la inserción. El modelo predice él mismo las ventanas de zed_mini y d405_left (tres valores cada una: centro x, centro y, lado; con 8 fotogramas de antelación), mientras que la ventana de d435 nunca se predice. El estado de entrada tiene 26 valores: 18 articulaciones, corriente de los pulgares izquierdo y derecho en mA, y fuerza y par de la muñeca izquierda en N y N·m, compensados por gravedad.

El entrenamiento se realizó sobre 328 episodios y 707.000 fotogramas, combinando 37 demostraciones y 211 episodios DAgger de las rondas 1-5, más 80 episodios de entrenamiento de un dataset de alineación e inserción. El muestreo se hace por clase con ratios fijos (SIRIUS): 35% demostraciones, 55% intervenciones humanas, 0% los 3 s previos a una intervención y como máximo 10% de rollouts autónomos. Se usó AdamW con lr pico de 1e-05, calentamiento de 1.000 pasos y decaimiento coseno hasta 2,5e-06 en 20.000 pasos, precisión bf16 con pesos maestros fp32 y checkpointing de gradientes. La función de pérdida combina flujo más 0,1 por entropía cruzada de subtarea y 0,1 por entropía cruzada de caja. Las ventanas de recorte se desplazan hasta un 5% en entrenamiento, sin dropout de recorte. La pérdida de entrenamiento en este paso es 0,008.

## Capacidades

- Predicción de acciones robóticas de 18 dimensiones en espacio relativo al estado actual (con cuatro articulaciones mantenidas en absoluto: right_index_joint2, right_index_joint3, left_index_joint2, left_index_joint3).
- Generación de secuencias de acción en chunks de 30 pasos (n_action_steps 30), consultando cada 30 pasos de control.
- Predicción explícita de la subtarea de alto nivel antes de generar las acciones.
- Percepción multimodal con tres cámaras (d405_left, d405_right, zed_mini) y recortes condicionados por subtarea.
- Predicción de ventanas de atención (foveación) sobre zed_mini y d405_left con 8 fotogramas de antelación.
- Uso de señales de fuerza y par de la muñeca izquierda, así como corriente de los pulgares, como parte del estado.
- Ejecución de una tarea bimanual concreta: agarre, giro de cabeza, traspaso de mano e inserción de cable.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni capacidades multilingües en el sentido de un LLM; es una política robótica especializada.

## Casos de uso

- Investigación en políticas VLA bimanuales: sirve como referencia reproducible de cómo combinar pi0.5 con foveación y predicción de subtarea para tareas de inserción fina.
- Automatización de inserción de cables en entornos de laboratorio: el modelo ejecuta la secuencia completa de agarre, traspaso e inserción sobre el robot Hyundai DUET, con realimentación de fuerza y par.
- Estudio de entrenamiento con DAgger e intervenciones ponderadas: el esquema SIRIUS con ratios fijos por clase permite analizar cómo afecta el peso de las intervenciones humanas al comportamiento final.
- Evaluación de foveación dinámica: los recortes condicionados por subtarea y la predicción de ventanas permiten estudiar atención selectiva en tareas de precisión.
- Base para ajuste fino en tareas análogas: al derivar de `lerobot/pi05_base`, puede servir de punto de partida para otras tareas de manipulación con múltiples cámaras y señales de fuerza.
- Análisis de robustez en traspaso mano a mano: el modelo cubre explícitamente el traspaso al brazo izquierdo con un recorte fijo de la cámara de pecho, útil para estudiar coordinación bimanual.
- Reproducción de experimentos con LeRobot 0.6.2: integrable en pipelines de investigación que usen la rama `subtask2-only-new` del repositorio lerobot_foveavla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento en este paso (0,008) y enlaza a una ejecución de Weights & Biases, sin métricas de éxito en robot ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.145.521.424 parámetros en bf16 se requieren aproximadamente 8,3 GB solo para pesos, más memoria para activaciones y las tres cámaras de entrada.
- GPU recomendadas: el entrenamiento se realizó con 2 GPU B200 (batch de 64 por GPU, DDP). Para inferencia se recomienda al menos una GPU con 16 GB o más.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 16-24 GB (por ejemplo RTX 4090) en bf16, aunque no se ha verificado en la información disponible.
- Opciones de despliegue: LeRobot 0.6.2 con la política `pi05_foveavla_subtask` (paquete `lerobot_policy_pi05_foveavla`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pi05_base + FoveaVLA) | 4.145.521.424 | no disponible | Inserción de cable bimanual (subtarea 2) | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Política VLA general base | no disponible | Hugging Face |
| Otras políticas VLA robóticas | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo entrena la subtarea 2 de la tarea 2; las subtareas 1 y 3 no están entrenadas.
- Dependencia de versión: requiere LeRobot 0.6.2 y la rama `subtask2-only-new`; el código no está portado a la rama 0.6.1 del robot.
- Checkpoint intermedio: corresponde al paso 5.000 de 20.000, por lo que no es el modelo final de la ejecución.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de alucinación y fallo de política: como política robótica, puede generar acciones incorrectas o secuencias de subtarea erróneas; no se reportan tasas de éxito en robot.
- Dependencia de calibración: el estado incluye fuerza y par compensados por gravedad y puestos a cero con la media del segundo previo al inicio de la inserción, lo que exige un procedimiento de calibración reproducible.
- Sensible al hardware: entrenado para el robot Hyundai DUET con cámaras d405_left, d405_right, zed_mini y d435; no es transferible sin más a otra configuración.
- Idiomas no disponibles: no es un modelo lingüístico general y no ofrece soporte multilingüe.
- Sin métricas publicadas de robustez, sesgo o generalización fuera de la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido r5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset de alineación e inserción: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_align_insert_demo_r1
- Repositorio de código (rama subtask2-only-new): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/arb9trl5
