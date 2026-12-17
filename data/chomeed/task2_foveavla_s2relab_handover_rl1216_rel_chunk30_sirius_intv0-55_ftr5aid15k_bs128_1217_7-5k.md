# chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_7.5k

## Resumen

`task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_7.5k` es un checkpoint de política robótica para manipulacion de cableado, desarrollado por el usuario `chomeed` sobre la base `lerobot/pi05_base`. Combina la arquitectura pi0.5 (visión-lenguaje-acción) con la extension FoveaVLA, que anade prediccion de subtareas de alto nivel y crops atencionales dinamicos sobre las imagenes de camara. El modelo produce acciones de 18 dimensiones en chunks de 30 pasos para un robot con dos brazos y sensores de fuerza/par.

Su relevancia tecnica radica en que es un ejemplo de fine-tuning por etapas sobre un VLA de proposito general: parte de un checkpoint intermedio (`r5aid 1206 15k`), se entrena exclusivamente con los frames etiquetados como `grasp`, `turn` y `pass` de la tarea de insercion de cable, y aplica un esquema de muestreo por clases (SIRIUS) que sobrepondera intervenciones humanas frente a rollouts autonomos. El checkpoint corresponde al paso 7.500 de 10.000 actualizaciones de optimizador, con una perdida de entrenamiento de 0,004.

El ambito de uso es deliberadamente acotado: cubre desde el inicio de un episodio hasta el hand-over del cable a la mano izquierda. No incluye las subtareas de aproximacion (`bring`) ni de insercion (`align`), por lo que no debe emplearse para completar la tarea mas alla del traspaso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 + FoveaVLA (`pi05_foveavla_subtask`), VLA con prediccion de subtarea y crops atencionales |
| Parametros totales | 4.145.521.424 (4,15 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 frames completos + hasta 2 crops + estado de 26 dimensiones) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | no disponibles (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot 0.6.2) |
| Espacio de acciones | 18-D, relativo al estado actual salvo `right_index_joint2`, `right_index_joint3`, `left_index_joint2`, `left_index_joint3` (absolutos) |
| Chunk de accion | 30 pasos (`n_action_steps=30`) |
| Tamano del repo | 16,6 GB |
| Modelo base | `lerobot/pi05_base` |

## Arquitectura y entrenamiento

El modelo es un VLA de tipo pi0.5 extendido con FoveaVLA. La entrada combina tres frames completos de camara (`d405_left`, `d405_right`, `zed_mini`), un vector de estado de 26 dimensiones (18 articulaciones, corriente de pulgares izquierdo y derecho en mA, fuerza en N y par en N·m de la muneca izquierda con compensacion gravitatoria) y, segun la subtarea previa, hasta dos crops de atencion. El modelo predice primero la subtarea actual y a continuacion las acciones; ademas estima las ventanas de recorte de `zed_mini` y `d405_left` (centro x, centro y, lado; 8 frames por delante). El crop de `d435` es fijo (ventana x 400-1120 sobre 1280x720) y no se predice.

El entrenamiento parte de `chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k` y se ejecuta durante 10.000 actualizaciones con AdamW (lr pico 1e-5, warmup 1.000 pasos, decaimiento coseno hasta 2,5e-6), batch efectivo de 128 (64 por GPU en 2x B200 con DDP), autocast bf16, pesos maestros fp32 y gradient checkpointing. La perdida combina flow matching con 0,1 x entropia cruzada de subtarea y 0,1 x entropia cruzada de caja. Los datos suman 328 episodios, de los cuales solo se muestrean los 453.057 frames (4,2 h) etiquetados como grasp/turn/pass: 37 demostraciones, 251 episodios de DAgger de rondas 1-6 y 40 episodios de rollouts con RL (`hyundai_duet_task2_subtask2_rl_handover_261216`, con takeovers de VR en el 33% de los frames). El muestreo SIRIUS fija proporciones por clase: 55% frames de intervencion humana, 35% demostraciones, 10% rollouts autonomos y 0% los 3 s previos a cada intervencion. Los crops se desplazan hasta un 5% durante el entrenamiento, sin crop dropout.

## Capacidades

- Generacion de acciones roboticas de 18 dimensiones en chunks de 30 pasos para control de brazo dual.
- Prediccion de subtareas de alto nivel (`grasp`, `turn`, `pass`) antes de emitir acciones.
- Prediccion de ventanas de atencion (crops) sobre las camaras `zed_mini` y `d405_left`, con 8 frames de anticipacion.
- Fusion multimodal de tres camaras RGB, estado articular y sensores de fuerza/par.
- Condicionamiento por prompt de texto con informacion de fuerza/par en las subtareas de insercion (aunque esta parte no se entrena en este checkpoint).
- No soporta tool calling, agentes de texto ni capacidades multilingues: es un modelo de robotica, no un LLM conversacional.

## Casos de uso

- Hand-over de cable en linea de montaje: el modelo ejecuta la secuencia completa de agarre, giro de cabeza y traspaso a la mano izquierda, que es exactamente el tramo entrenado; se usaria como politica de la primera mitad del ciclo y se encadenaria con un segundo checkpoint para la insercion.
- Recogida de datos con DAgger: al estar entrenado con 251 episodios de DAgger y un 55% de muestreo de intervenciones, es adecuado como politica inicial en un bucle de aprendizaje por intervencion humana, donde el operador corrige y los frames corregidos alimentan la siguiente ronda.
- Evaluacion de tecnicas de atencion visual en robotica: FoveaVLA predice crops dinamicos sobre `zed_mini` y `d405_left`; el checkpoint sirve para comparar el rendimiento de atencion foveal frente a entrada de imagen completa en la misma tarea.
- Investigacion en muestreo por clases: el esquema SIRIUS con proporciones fijas (55/35/10/0) es replicable y este checkpoint documenta el efecto de esas proporciones en un caso real de manipulacion fina.
- Control de robots con sensores de fuerza: el estado de 26 dimensiones incluye fuerza y par de la muneca izquierda con compensacion gravitatoria, lo que permite integrar el modelo en lazos que reaccionan a contacto durante el traspaso.
- Banco de pruebas de generalizacion a perturbaciones: los crops se desplazan hasta un 5% en entrenamiento, lo que da cierta robustez a desalineaciones de camara; util para validar pipelines de calibracion antes de desplegar.
- Prototipado en simulacion o gemelo digital: al ser un checkpoint de LeRobot 0.6.2 con safetensors, se puede cargar en entornos de evaluacion offline antes de transferir a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de entrenamiento en el paso 7.500: 0,004.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,15 mil millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a lo que hay que sumar activaciones de las tres camaras y los crops.
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA B200; para inferencia no se especifica GPU concreta.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 16-24 GB en bf16, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: LeRobot 0.6.2 con `pi05_foveavla_subtask` y `lerobot_sirius` (rama `subtask2-only-new` de `lerobot_foveavla`); el codigo no esta portado a la rama 0.6.1 del robot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (`task2_foveavla_..._7.5k`) | 4,15 mil millones | 3 frames + hasta 2 crops + estado 26-D | no disponible | Hugging Face, LeRobot 0.6.2 |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | Hugging Face |
| Checkpoint previo `..._r5aid_..._15k` | misma familia | misma arquitectura | no disponible | Hugging Face (referenciado como base del fine-tune) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura funcional restringida: solo cubre desde el inicio del episodio hasta el hand-over; no incluye `bring` ni `align`, y ningun frame entrenado lleva la etiqueta `bring`, por lo que no debe usarse para completar la insercion.
- Las subtareas 1 y 3 de la tarea 2 no estan entrenadas.
- Requiere LeRobot 0.6.2; el codigo no esta portado a la rama 0.6.1 del robot, lo que bloquea el despliegue directo en instalaciones existentes.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinacion de subtarea: el modelo predice la subtarea antes de las acciones, y errores en esa prediccion condicionan los crops y la politica posterior.
- Dependencia fuerte de la calibracion de camaras y de la normalizacion del checkpoint base; los crops se desplazan hasta un 5% en entrenamiento, pero no hay datos de robustez fuera de ese rango.
- El estado incluye fuerza y par con puesta a cero basada en la media del segundo previo al inicio de la insercion; cambios en ese procedimiento pueden degradar el comportamiento.
- Checkpoint intermedio (7.500 de 10.000 actualizaciones): no es el modelo final de la ejecucion.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_7.5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Run de entrenamiento (W&B): https://wandb.ai/meeroro56/hyundai_duet/runs/pqa055jb
