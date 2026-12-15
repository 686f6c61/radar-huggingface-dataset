# chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_25k

## Resumen

Checkpoint intermedio (25.000 de 30.000 actualizaciones del optimizador) de un modelo de política robótica para manipulacion, derivado de `lerobot/pi05_base` (pi0.5) y aumentado con FoveaVLA, una extension que anade prediccion de subtareas de alto nivel y atencion basada en recortes (crops) de imagen seleccionados dinamicamente. Lo publica el usuario `chomeed` dentro del ecosistema LeRobot y esta especializado en una unica subtarea: la insercion de un cable en un puerto sobre el robot Hyundai DUET.

El modelo no es un modelo de lenguaje: es una política visuomotora que recibe tres vistas de camara completas (`d405_left`, `d405_right`, `zed_mini`), hasta dos recortes dependientes de la subtarea y un vector de estado de 26 dimensiones (18 articulaciones, corrientes de los pulgares, fuerza y par de la muneca izquierda), y emite una accion de 18 dimensiones en un chunk de 30 pasos. Con 4.145.521.424 parametros y 16,6 GB de pesos en safetensors, es relevante como ejemplo de fine-tuning especializado con datos de DAgger y muestreo por clases (SIRIUS) para tareas de manipulacion de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (pi05) con extension FoveaVLA para subtareas y crops; tipo de política `pi05_foveavla_subtask` en LeRobot 0.6.2 |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observacion por frames y chunk de accion de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el entrenamiento usa bf16 con pesos maestros en fp32) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se fine-tunea con la variante `pi05_foveavla_subtask` del repositorio `HDR-SRL/lerobot_foveavla` (rama `subtask2-only-new`). La política predice primero la subtarea actual y, a partir de ella, genera las acciones. Las tres vistas completas (`d405_left`, `d405_right`, `zed_mini`) son siempre entradas; los recortes dependen de la subtarea previa: en la subtarea de insercion se usan un recorte de `zed_mini` de 160x160 px alrededor del puerto y un recorte fijo de `d405_left` (x 256-416, y 0-160 sobre 424x240), y ademas se incluye fuerza y par en el prompt. El modelo predice el centro y el tamano de las ventanas de `zed_mini` y `d405_left` ocho frames por delante; la ventana de `d435` (pecho, x 400-1120 de 1280x720) es fija y nunca se predice.

El entrenamiento usa batch efectivo de 128 (64 por GPU en 2 B200 con DDP), AdamW con lr pico 2.5e-05, warmup de 1000 pasos y decaimiento coseno hasta 2.5e-06 en 30.000 pasos, precision bf16 con pesos maestros fp32 y gradient checkpointing. La funcion de perdida combina flow matching mas 0,1 x cross-entropy de subtarea mas 0,1 x cross-entropy de caja; la perdida de entrenamiento en este paso es 0,005. Los datos son los frames de insercion de 287 episodios (unos 282.000 frames, 2,61 h): 37 demostraciones y 250 episodios DAgger de las rondas 1 a 6, con muestreo SIRIUS por clases (intervenciones 70%, demostraciones 25%, frames autonomos como maximo 5%, pre-intervencion 0%). No se usan los 80 episodios de `hyundai_duet_task2_subtask2_align_insert_demo_r1` porque la pose del brazo derecho difiere entre 0,1 y 0,3 rad en cinco articulaciones. Durante el entrenamiento las ventanas de crop se desplazan hasta un 5% y no hay crop dropout.

## Capacidades

- Prediccion de subtarea de alto nivel y generacion de acciones de 18 dimensiones en chunks de 30 pasos (`n_action_steps=30`).
- Acciones relativas al estado actual (`use_relative_actions=true`), manteniendo absolutas `right_index_joint2`, `right_index_joint3`, `left_index_joint2` y `left_index_joint3`.
- Seleccion dinamica de region de atencion (FoveaVLA): prediccion de ventanas de crop en `zed_mini` y `d405_left` ocho frames hacia delante.
- Fusion multimodal de tres camaras, estado articular de 18 articulaciones, corrientes de pulgares y fuerza/par de muneca izquierda (26 dimensiones de estado).
- Uso condicionado de fuerza y par en el prompt solo durante la subtarea de insercion.
- Especializacion exclusiva en la subtarea `align and insert the cable into the port`; no cubre agarre, giro de cabeza, traspaso de mano ni aproximacion.
- No dispone de generacion de texto, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Insercion de cable en puerto con robot Hyundai DUET: el checkpoint se arranca cuando el cable ya esta en la mano izquierda frente al puerto (por ejemplo, tras la subtarea de alineacion escrita por el modelo de tarea completa) y produce el chunk de 30 acciones de insercion.
- Control de precision con realimentacion de fuerza: al incluir fuerza y par de la muneca izquierda en el prompt durante la insercion, el modelo puede modular la accion ante contactos, algo util en ensamblaje de conectores.
- Politica de segunda etapa en una arquitectura jerarquica: se combina con un modelo de tarea completa que decide la subtarea y este checkpoint ejecuta solo la insercion, reduciendo el espacio de estados que debe cubrir cada política.
- Entrenamiento por imitacion con datos DAgger: sirve como referencia para reproducir el pipeline de rondas 1-6 con muestreo SIRIUS (70% intervenciones, 25% demostraciones, 5% autonomo) en tareas de insercion.
- Evaluacion de atencion foveal en robótica: permite medir el efecto de predecir ventanas de 160x160 px alrededor del puerto frente a usar la imagen completa en tareas de alta precision espacial.
- Investigacion en normalizacion por subtarea: el checkpoint esta normalizado solo con las estadisticas de los frames de insercion, por lo que es un caso de estudio de politicas con rangos articulares acotados a una fase concreta.
- Integracion en LeRobot 0.6.2: se carga con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=...` para experimentos de despliegue en el robot, siempre que el entorno use esa version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de entrenamiento de 0,005 en el paso 25.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.145.521.424 parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar activaciones de tres camaras y crops.
- GPU de entrenamiento reportadas: 2 x B200 con batch de 64 por GPU, DDP, bf16 y gradient checkpointing.
- GPU recomendadas para inferencia: no disponibles en la informacion; por tamano de pesos, caben en GPUs de 16-24 GB en bf16 si las activaciones lo permiten, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el repo pesa 16,6 GB, por lo que en cuantizacion de 8 bits o inferior podria caber en GPUs de 24 GB, sin datos publicados.
- Opciones de despliegue: LeRobot 0.6.2 con la rama `subtask2-only-new` de `HDR-SRL/lerobot_foveavla` y el paquete `lerobot_sirius`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`chomeed/task2_foveavla_..._25k`) | 4.145.521.424 | chunk de 30 pasos | Solo insercion de cable (subtarea 2 de tarea 2) | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | Politica base pi0.5, sin fine-tuning de tarea | no disponible | Hugging Face (modelo base) |
| Checkpoints de tarea completa de la misma familia | no disponible | no disponible | Subtareas 1 a 5 de la tarea 2 (agarre, giro, traspaso, aproximacion, insercion) | no disponible | Referenciados en la model card, sin enlace directo |

## Limitaciones y advertencias

- Solo esta entrenado con los frames etiquetados `align and insert the cable into the port`; usarlo en otras subtareas produce acciones fuera de su normalizacion.
- Es un checkpoint intermedio (25.000 de 30.000 actualizaciones), no el modelo final.
- La normalizacion se calcula solo con las estadisticas de los frames de insercion; los rangos articulares de agarre, giro, traspaso y aproximacion quedan fuera.
- El primer segundo de cada insercion se entrena sin crops y sin fuerza/par en el prompt, igual que en la primera consulta tras `policy.reset()`.
- Requiere LeRobot 0.6.2; el codigo no esta portado a la rama 0.6.1 del robot.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No se han publicado benchmarks ni evaluaciones de exito en robot.
- Riesgo de sobreajuste a la configuracion de camaras y al robot Hyundai DUET concretos (d405 izquierda/derecha, zed_mini, d435).
- El dataset `hyundai_duet_task2_subtask2_align_insert_demo_r1` se excluyo por diferencias de pose de 0,1-0,3 rad en cinco articulaciones; mezclar datos con esa configuracion puede degradar el rendimiento.
- Un episodio de la ronda 6 nunca alcanza la insercion, lo que introduce ruido en esa parte de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_25k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido ronda 5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset DAgger ronda 6: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Repositorio de codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecucion de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/goczf9s4
