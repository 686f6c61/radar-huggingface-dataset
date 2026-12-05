# chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_20k

## Resumen

Este repositorio contiene un checkpoint de politica robotica para manipulacion fina, construido sobre `lerobot/pi05_base` (la variante 0.5 de pi0 de Physical Intelligence) y extendido con la arquitectura FoveaVLA para prediccion jerarquica de subtareas. Lo desarrolla el usuario `chomeed` en el contexto de las competiciones Hyundai Duet, y resuelve una tarea concreta de insercion de cable con dos brazos: agarre con la mano derecha, giro de cabeza, traspaso a la mano izquierda e insercion en un puerto. El modelo escribe primero la subtarea actual en texto y despues genera la accion, condicionando ademas que recortes de imagen (crops) se pasan al modelo en cada paso.

Tecnicamente es un transformer vision-language-action (VLA) de tipo pi0.5 con flujo de acciones (flow matching) y un cabezal auxiliar de clasificacion de subtarea. Tiene 4.145.521.424 parametros en safetensors (aproximadamente 4.150 millones, unos 4,15 B) y genera chunks de 30 acciones de 18 dimensiones a partir de tres camaras (dos D405 y una ZED Mini) mas una camara de pecho D435 opcional segun la subtarea. El estado de entrada son 26 valores que incluyen 18 articulaciones, corrientes de pulgar y fuerza/par de muneca.

Su relevancia es acotada pero clara: es un ejemplo reproducible de VLA con atencion foveal (crops guiados por subtarea), entrenamiento con DAgger y muestreo balanceado por clase (SIRIUS), sobre un dataset pequeno de 188 episodios y 492.765 frames. No es un modelo de proposito general ni un LLM conversacional: es un artefacto de investigacion robotica muy especializado, con licencia no disponible y sin benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (flow matching) + FoveaVLA con prediccion de subtarea y crops foveales |
| Parametros totales | 4.145.521.424 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por imagenes y prompt de tarea; chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con master weights fp32) |
| Idiomas soportados | no disponible (prompt de tarea en ingles en el ejemplo: "insert the cable into the control module") |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y anade el modulo FoveaVLA del repositorio `HDR-SRL/lerobot_foveavla` (rama `subtask2-only-new`), integrado en LeRobot 0.6.2 mediante el tipo de politica `pi05_foveavla_subtask`. La salida combina tres objetivos: perdida de flow matching para las acciones, entropia cruzada de subtarea (peso 0,1) y entropia cruzada de caja/crop (peso 0,1). El modelo predice el subtask actual y, a partir de el, selecciona que crops pasar al encoder visual: ninguna crop para agarre y giro de cabeza, una ventana fija de la D435 de pecho (x 400-1120 sobre 1280x720) para el traspaso, y crops de `zed_mini` (160x160 alrededor del puerto) y `d405_left` (x 256-416, y 0-160 sobre 424x240) para la insercion. Las ventanas de `zed_mini` y `d405_left` las predice el propio modelo (3 valores por ventana: centro x, centro y, lado; 8 frames por delante); la de `d435` nunca se predice.

El entrenamiento usa 188 episodios y 492.765 frames (37 demostraciones humanas y 151 episodios DAgger de las rondas 1-4), con batch efectivo de 128 (64 por GPU en 2 B200 con DDP), AdamW con lr pico 2,5e-05, warmup de 1000 pasos y decaimiento coseno hasta 2,5e-06 en 20.000 pasos. Precisión bf16 con autocast y master weights fp32, gradient checkpointing. La perdida de entrenamiento reportada en este checkpoint es 0,004. El muestreo SIRIUS reequilibra las clases: 50% demostraciones, 40% frames de intervencion humana, 0% los 3 s previos a cada intervencion y 10% rollouts autonomos, independientemente del tamano de cada clase. La normalizacion usa cuantiles exactos 1% y 99% sobre todos los frames del dataset, con acciones relativas al estado actual (salvo las articulaciones `right_index_joint2/3` y `left_index_joint2/3`, que se mantienen absolutas).

## Capacidades

- Generacion de acciones de manipulacion robotica bimanual en espacio de 18 dimensiones, en chunks de 30 pasos.
- Prediccion explicita de subtarea en texto antes de la accion (grasp, turn head, hand-over, approach, insertion).
- Atencion foveal: seleccion dinamica de crops de imagen en funcion de la subtarea, con prediccion de ventanas para `zed_mini` y `d405_left`.
- Entrada multimodal: tres camaras fijas (`d405_left`, `d405_right`, `zed_mini`) mas `d435` de pecho condicional, y estado de 26 valores (articulaciones, corrientes de pulgar, fuerza y par de muneca).
- Uso de fuerza/par (F/T) en el prompt solo durante la subtarea de insercion.
- Acciones relativas al estado actual para la mayoria de articulaciones, lo que facilita el control a bucle cerrado.
- No soporta tool calling, function calling, agentes de texto, vision general, audio ni modos de razonamiento tipo thinking: es un modelo VLA especifico de robotica.
- Capacidades multilingues: no disponible; el prompt de tarea del ejemplo esta en ingles.

## Casos de uso

- Insercion de cable en modulo de control con dos brazos: el modelo esta entrenado exactamente para esta tarea (Task 2, subtask 2) y genera chunks de 30 acciones con las que un controlador puede ejecutar el agarre, el traspaso y la insercion.
- Investigacion en atencion foveal para VLA: sirve como referencia reproducible de como condicionar los crops visuales a la subtarea predicha y reducir el coste computacional del encoder visual.
- Estudio de entrenamiento con DAgger: el dataset mezcla 37 demostraciones y 151 episodios DAgger, y el muestreo SIRIUS permite analizar como afecta el reequilibrado por clase al rendimiento en insercion.
- Benchmark interno de politicas bimanuales: util para comparar variantes de pi0.5 con y sin FoveaVLA sobre el mismo conjunto de tareas Hyundai Duet.
- Base para fine-tuning en tareas de insercion similares: al partir de `lerobot/pi05_base` y estar implementado en LeRobot 0.6.2, se puede reentrenar con otro dataset de insercion ajustando `--policy.type=pi05_foveavla_subtask`.
- Analisis de sensores de fuerza/par en VLA: el modelo incorpora F/T de muneca solo en la fase de insercion, lo que permite estudiar el efecto de esta senal en tareas de contacto.
- Docencia y divulgacion: ejemplo completo de pipeline VLA con LeRobot, incluyendo pre/postprocesadores, normalizacion por cuantiles y ejecucion en bucle cerrado cada 30 pasos de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de entrenamiento en el paso 20.000 (0,004), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,15 B parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar activaciones del encoder visual (tres camaras, una de ellas a 720x1280) y del decodificador de acciones.
- GPU recomendadas: el autor entreno en 2x B200; para inferencia cabe en A100 80 GB, H100 y probablemente en GPUs consumer de 24 GB o mas si se reduce precision o se limita el batch.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) con bf16 y batch 1; no confirmado por el autor. En GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: LeRobot 0.6.2 con `lerobot_policy_pi05_foveavla` y `PI05FoveaVLASubtaskPolicy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de politica).
- Latencia y throughput: no disponibles. El autor indica consultar cada 30 pasos de control y ejecutar los 30 pasos del chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA subtask) | 4,15 B | chunk 30 acciones, 18-D | Insercion de cable bimanual, subtask 2 | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA base de proposito general para robotica | no disponible | Hugging Face (modelo base) |
| Otras variantes pi0.5 en LeRobot | no disponible | no disponible | Manipulacion robotica general | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Modelo extremadamente especializado: solo entrena la subtask 2 de la Task 2 (insercion de cable); las subtasks 1 y 3 no estan entrenadas.
- Requiere LeRobot 0.6.2; el autor indica que el codigo no esta portado a la rama 0.6.1 del robot, lo que limita su uso directo en produccion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Dataset pequeno (188 episodios, 492.765 frames) y muy ligado a la configuracion fisica concreta (dos D405, una ZED Mini, una D435 de pecho, robot Hyundai Duet); la generalizacion a otros robots o camaras no esta demostrada.
- Dependencia fuerte de la calibracion de camaras y de los crops: el modelo predice ventanas foveales y, si el puerto no aparece donde se espera, la insercion puede fallar.
- Riesgo de alucinacion en la prediccion de subtarea: una subtarea mal clasificada cambia los crops y el prompt, pudiendo degradar la accion en cadena.
- La normalizacion usa cuantiles exactos del dataset de entrenamiento; usar los pre/postprocesadores del repo es imprescindible para reproducir el comportamiento.
- Sin benchmarks publicados ni evaluaciones independientes; el unico indicador es la perdida de entrenamiento.
- Idiomas soportados no disponibles; el prompt de tarea del ejemplo esta en ingles y no hay evidencia de soporte multilingue.
- Sesgos conocidos: no documentados por el autor; al ser un modelo de robotica, los sesgos relevantes serian de distribucion de datos (posiciones, iluminacion, objetos) mas que sociales.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_20k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Repositorio de codigo (rama subtask2-only-new): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en W&B: https://wandb.ai/meeroro56/hyundai_duet/runs/ewmcgko3
