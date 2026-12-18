# chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_12.5k

## Resumen

Checkpoint de robótica basado en pi0.5 (familia pi05 de LeRobot) con la extensión FoveaVLA, desarrollado por el usuario chomeed sobre el modelo base `lerobot/pi05_base`. El modelo está entrenado para una tarea concreta de manipulación bimanual: la inserción de un cable (Task 2, subtarea 2) en el entorno Hyundai Duet, concretamente la fase que va desde el agarre del cable hasta su aproximación al puerto (grasp, turn, pass y bring), excluyendo explícitamente la inserción final.

La arquitectura sigue el esquema de vision-language-action (VLA) de pi0.5, con 4.145.521.424 parámetros y un espacio de acciones de 18 dimensiones que se emite en chunks de 30 pasos. La innovación propia de FoveaVLA es el uso de recortes ("crops") dinámicos de las cámaras en función de la subtarea activa, además de la predicción de la propia subtarea antes de generar las acciones. El checkpoint corresponde al paso 12.500 de 15.000 actualizaciones de optimizador de un ajuste fino sobre datos de demostración, DAgger y RL handover.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación muy especializado, con 0 descargas y 0 likes en el Hub, pensado para reproducir o continuar un pipeline de entrenamiento robótico concreto. Es útil como referencia técnica de cómo se estructura un fine-tune de pi0.5 con subtareas y atención foveal, pero no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 con extensión FoveaVLA (predicción de subtarea + crops condicionados) |
| Parámetros totales | 4.145.521.424 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 frames completos + hasta 2 crops + estado de 26-D) |
| Tipos de cuantización | no disponible (pesos en safetensors, precisión de entrenamiento bf16 con master weights fp32) |
| Idiomas soportados | no disponibles (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y añade la capa FoveaVLA, que introduce dos mecanismos: predicción explícita de la subtarea actual (clasificación con pérdida CE ponderada 0.1) y selección de vistas recortadas según esa subtarea. Las entradas son siempre tres frames completos (`d405_left`, `d405_right`, `zed_mini`) más hasta dos crops: en la subtarea de hand-over se usa un recorte fijo de `d435` (ventana x 400-1120 sobre 1280x720), y en la de inserción se usan recortes de `zed_mini` (160x160 alrededor del puerto) y `d405_left` (x 256-416, y 0-160 sobre 424x240). El modelo predice los centros y tamaños de los crops de `zed_mini` y `d405_left` (3 valores cada uno, 8 frames hacia delante); el de `d435` es fijo y nunca se predice. El estado de entrada tiene 26 valores: 18 articulaciones, corriente de los pulgares izquierdo y derecho en mA, fuerza (N) y par (N·m) de la muñeca izquierda con compensación de gravedad. La salida es una acción de 18 dimensiones en chunks de 30 pasos, relativa al estado actual salvo cuatro articulaciones de índice que se mantienen absolutas.

El entrenamiento se realizó con LeRobot 0.6.2 (rama `subtask2-only-new` del repositorio `HDR-SRL/lerobot_foveavla`) usando `lerobot_sirius`, con batch efectivo de 128 (64 por GPU en 2 B200 con DDP), AdamW con lr pico 1e-05, warmup de 1000 pasos y decaimiento coseno hasta 2.5e-06 en 15.000 pasos, precisión bf16 con master weights fp32 y gradient checkpointing. La pérdida combina flow matching más 0.1 × CE de subtarea más 0.1 × CE de caja. Los datos son 378 episodios, de los que solo se muestrean los 624.885 frames (5,8 h) etiquetados como grasp/turn/pass/bring: 37 demostraciones, 251 episodios de DAgger de las rondas 1-6, 40 episodios de RL handover y 50 episodios de DAgger ronda 7 (con tomas de control VR en el 28 % de los frames). El muestreo por clase usa ratio de intervenciones 0,7, demostraciones 0,25 y frames de robot como máximo 0,05, con los frames de la ronda 7 muestreados 3 veces más a menudo (aproximadamente el 24 % de cada batch). Los crops se desplazan hasta un 5 % durante el entrenamiento y no hay crop dropout. La pérdida de entrenamiento en este paso es 0,003.

## Capacidades

- Predicción de subtarea de alto nivel antes de generar acciones (grasp, turn, pass, bring).
- Generación de acciones robóticas de 18-D en chunks de 30 pasos, relativas al estado actual salvo cuatro articulaciones de índice.
- Atención foveal condicionada por subtarea: selección y predicción de ventanas de recorte sobre cámaras `zed_mini` y `d405_left`, y recorte fijo de `d435` en la subtarea de hand-over.
- Fusión multimodal de tres cámaras (`d405_left`, `d405_right`, `zed_mini`) más estado proprioceptivo de 26 dimensiones (articulaciones, corriente de pulgares, fuerza y par de muñeca).
- Soporte de toma de control humano (intervenciones VR) en el pipeline de entrenamiento DAgger, no como capacidad de inferencia.
- No soporta tool calling, ni agentes multi-paso, ni capacidades multilingües, ni visión general fuera de las cámaras del robot.

## Casos de uso

- Investigación en manipulación bimanual: el modelo sirve como punto de partida para experimentos de inserción de cable en el entorno Hyundai Duet, ya que reproduce un pipeline completo de fine-tune de pi0.5 con subtareas y atención foveal.
- Reproducción de experimentos de DAgger y RL handover: los datos de entrenamiento y la configuración (batch 128, lr 1e-05, 15.000 pasos) están documentados, lo que permite replicar el ajuste fino y comparar curvas de pérdida.
- Estudio de atención foveal en VLA: la predicción de ventanas de recorte (3 valores por cámara, 8 frames hacia delante) es un mecanismo concreto y medible que se puede evaluar frente a baselines sin crops.
- Generación de políticas para la fase de aproximación: el checkpoint cubre desde el agarre hasta dejar el cable en el puerto, por lo que es adecuado para entrenar o evaluar políticas que terminen justo antes de la inserción.
- Análisis de muestreo por clase en entrenamiento robótico: la configuración de ratios (intervenciones 0,7, demostraciones 0,25, robot 0,05) y el sobremuestreo de la ronda 7 sirven como referencia para diseñar esquemas de muestreo en pipelines DAgger.
- Base para un fine-tune posterior de la fase de inserción: al estar entrenado solo hasta la aproximación, es el punto de partida natural para añadir los frames de align-insert, que este checkpoint no cubre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de entrenamiento en el paso 12.500 (0,003), que no es comparable con métricas de éxito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.145.521.424 parámetros, en bf16 serían aproximadamente 8,3 GB solo de pesos, más activaciones y buffers de las tres cámaras y los crops.
- GPU recomendadas: el entrenamiento se hizo en 2 × B200 con 64 muestras por GPU y DDP, lo que indica que el entrenamiento requiere hardware de datacenter.
- Cabe en GPU de consumo: no disponible; no se documenta inferencia en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: LeRobot 0.6.2 con `pi05_foveavla_subtask` y `lerobot_sirius` (rama `subtask2-only-new`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_12.5k | 4.145.521.424 | 3 frames + hasta 2 crops + estado 26-D | Inserción de cable, fase grasp-bring | no disponible | 0 descargas, 0 likes |
| lerobot/pi05_base | no disponible | no disponible | VLA base de propósito general | no disponible | modelo base público en el Hub |
| chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k | no disponible | misma arquitectura FoveaVLA | Grasp hasta hand-over | no disponible | checkpoint predecesor citado en la model card |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no cubre la inserción: no se entrenó con frames etiquetados como align y no debe usarse para escribir la subtarea "align and insert the cable into the port" ni para insertar el cable.
- Las subtareas 1 y 3 de Task 2 no están entrenadas.
- Solo es compatible con LeRobot 0.6.2; el código no está portado a la rama 0.6.1 del robot.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Sesgos conocidos: no disponibles; al ser un modelo entrenado con datos de un entorno y una tarea concretos, la generalización fuera de Hyundai Duet Task 2 no está documentada.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la predicción de subtarea y de ventanas de crop puede ser incorrecta fuera de la distribución de entrenamiento.
- Idiomas: no disponibles; el modelo no procesa lenguaje natural general, solo etiquetas de subtarea.
- Caveat de producción: 0 descargas y 0 likes, creado el 2026-12-18, con tamaño de repo de 16,6 GB; es un artefacto de investigación, no un modelo validado para despliegue.
- El muestreo de entrenamiento sobremuestrea la ronda 7 (aproximadamente 24 % de cada batch), lo que puede sesgar el comportamiento hacia las trayectorias de esa ronda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_12.5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en W&B: https://wandb.ai/meeroro56/hyundai_duet/runs/imfj4vfk
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Dataset 5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7
