# chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_2.5k

## Resumen

`chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_2.5k` es un checkpoint de politica robotica para manipulacion de precision, desarrollado por el usuario `chomeed` sobre la base `lerobot/pi05_base`. Implementa la arquitectura pi0.5 combinada con FoveaVLA (atencion con recortes guiados por fovea) y prediccion de subtareas de alto nivel, dentro del framework LeRobot 0.6.2. El modelo esta especializado en la primera insercion de cable (Tarea 2, subtarea 2) de un entorno Hyundai DUET, y este checkpoint cubre exclusivamente la fase de agarre, giro y traspaso (hand-over) del cable.

La relevancia de este checkpoint es que incorpora datos de RL y DAgger con reetiquetado de subtareas, muestreo balanceado por clases SIRIUS y una politica de acciones relativas al estado actual con chunk de 30 pasos. El repositorio pesa 16,6 GB y contiene 4.145.521.424 parametros. Las descargas y los likes son cero en el momento de la consulta, lo que indica que se trata de un artefacto de investigacion interno mas que de un modelo distribuido ampliamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 + FoveaVLA con prediccion de subtarea de alto nivel (transformer de politica robotica) |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, repo de 16,6 GB) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se afina con el framework LeRobot 0.6.2 bajo el tipo de politica `pi05_foveavla_subtask`. La arquitectura combina pi0.5 con FoveaVLA: el modelo recibe tres imagenes completas (`d405_left`, `d405_right`, `zed_mini`) mas hasta dos recortes condicionales segun la subtarea previa. La prediccion de subtarea se realiza antes que la de acciones, de modo que el chunk de acciones (30 pasos, 18 dimensiones) se condiciona a la subtarea activa. Las acciones se expresan en espacio relativo al estado actual, salvo cuatro articulaciones del indice izquierdo y derecho que permanecen absolutas.

El entrenamiento se realizo con batch efectivo 128 (64 por GPU en 2 B200 con DDP), optimizador AdamW con lr pico 1e-05, warmup de 1000 pasos y decaimiento coseno hasta 2.5e-06 en 10.000 pasos, precision bf16 con pesos maestros en fp32 y gradient checkpointing. Este checkpoint corresponde al paso 2.500 de 10.000, con perdida de entrenamiento 0,007. La funcion de perdida combina flow matching mas 0,1 de entropia cruzada de subtarea mas 0,1 de entropia cruzada de caja (ventana de recorte). Los datos provienen de 328 episodios, de los que solo se muestrean los 453.057 fotogramas (4,2 h) etiquetados como grasp, turn y pass: 37 demostraciones, 251 episodios DAgger de rondas 1-6 y 40 episodios de RL hand-over. El muestreo SIRIUS fija proporciones por clase: 35% demostraciones, 55% intervenciones humanas, 10% fotogramas de rollout autonomo y 0% los 3 s previos a cada intervencion. Las ventanas de recorte se desplazan hasta un 5% en entrenamiento, sin dropout de recorte.

## Capacidades

- Generacion de acciones robotica en espacio de 18 dimensiones con chunk de 30 pasos.
- Prediccion de subtarea de alto nivel (grasp, turn, pass) antes de emitir acciones.
- Prediccion de ventanas de recorte foveal (centro x, centro y, lado) para `zed_mini` y `d405_left`, 8 fotogramas hacia delante.
- Manejo de estado multimodal de 26 dimensiones: 18 articulaciones, corriente de pulgares izquierdo y derecho (mA), fuerza (N) y par (N m) de muneca izquierda compensados por gravedad.
- Condicionamiento por recortes segun subtarea previa (ventana fija `d435` en hand-over, ventana `zed_mini` y `d405_left` en insercion).
- No soporta tool calling, function calling, agentes de texto ni capacidades multilingues: es una politica robotica, no un modelo de lenguaje conversacional.
- No dispone de modo thinking ni de capacidades de vision general fuera del pipeline de robotica.

## Casos de uso

- Control de brazo robotico en tarea de insercion de cable: el modelo genera chunks de 30 acciones relativas al estado actual, adecuado para el tramo de agarre, giro y traspaso del cable en el entorno Hyundai DUET.
- Investigacion en aprendizaje por imitacion con DAgger: el checkpoint sirve como referencia para comparar rondas de DAgger (rondas 1-6) y datos de RL hand-over en la misma tarea.
- Evaluacion de atencion foveal en robotica: al predecir ventanas de recorte sobre `zed_mini` y `d405_left`, permite estudiar si la atencion guiada mejora el rendimiento en tareas de precision.
- Reentrenamiento o fine-tuning de politicas pi0.5: al ser un checkpoint intermedio (paso 2.500 de 10.000), es util como inicializacion para experimentos que necesiten partir de una politica ya adaptada a la tarea.
- Analisis de muestreo balanceado SIRIUS: las proporciones fijas por clase (35/55/10/0) permiten reproducir experimentos sobre el efecto del balanceo de clases en el aprendizaje de politicas.
- Integracion en pipelines LeRobot 0.6.2: el modelo se carga con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=...` en el branch `subtask2-only-new`, util para despliegues experimentales en laboratorio.
- Estudio de hand-over en robotica bimanual: el checkpoint esta entrenado especificamente para el tramo hasta que la mano izquierda toma el cable, por lo que es adecuado para analizar esa transicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de entrenamiento en el paso 2.500 (0,007), que no constituye un benchmark de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.145.521.424 parametros en bf16 se situa en torno a 8,3 GB solo de pesos, mas activaciones y buffers de vision.
- GPU recomendadas: el entrenamiento se realizo en 2 B200 con 64 muestras por GPU; para inferencia no se especifica GPU recomendada.
- Cabe en GPU consumer: no disponible; el tamano de pesos en bf16 (aproximadamente 8,3 GB) sugiere que podria caber en GPUs de 16 GB o superiores, pero no hay confirmacion en la informacion.
- Opciones de despliegue: LeRobot 0.6.2 con el branch `subtask2-only-new` de `HDR-SRL/lerobot_foveavla` y `lerobot_sirius`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| task2_foveavla_s2relab_handover_rl1216 (este) | 4.145.521.424 | no disponible | perdida de entrenamiento 0,007 en paso 2.500 | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base del fine-tune) |

No se dispone de datos de benchmarks ni de licencias para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Cobertura limitada: el checkpoint solo esta entrenado para grasp, turn y pass; no cubre approach (bring) ni insertion (align), y ningun fotograma entrenado lleva la etiqueta bring.
- No usar para escribir "bring the cable to the port" tras el hand-over: la model card lo advierte explicitamente.
- Solo LeRobot 0.6.2: el codigo no esta portado al branch 0.6.1 del robot, lo que puede bloquear el despliegue en entornos con esa version.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje natural, pero si existe riesgo de predicciones de accion incorrectas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; el contexto visual y de estado esta acotado a las entradas descritas (3 imagenes completas mas hasta 2 recortes, estado de 26 dimensiones).
- Caveat de produccion: es un checkpoint intermedio (2.500 de 10.000 pasos) con 0 descargas y 0 likes, sin benchmarks de evaluacion publicados; no hay evidencia de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_2.5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Repositorio de codigo: https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento (WandB): https://wandb.ai/meeroro56/hyundai_duet/runs/pqa055jb
- Checkpoint base del fine-tune: https://huggingface.co/chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k
