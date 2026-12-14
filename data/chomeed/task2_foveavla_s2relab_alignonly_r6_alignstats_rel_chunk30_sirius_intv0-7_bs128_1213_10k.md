# chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_10k

## Resumen

Este repositorio contiene un checkpoint intermedio (10.000 de 30.000 actualizaciones del optimizador) de un modelo de politica robotica construido sobre pi0.5 (pi05_base) y el framework FoveaVLA, desarrollado por el autor chomeed. El modelo esta disenado para una unica tarea de insercion de cable (Task 2, subtask 2) dentro de un entorno de manipulacion bimanual con el robot Hyundai Duet. Predice primero una subtarea de alto nivel y, a partir de ella, genera una secuencia de acciones de 18 dimensiones en chunks de 30 pasos.

La arquitectura parte de lerobot/pi05_base, un modelo vision-language-action (VLA) de aproximadamente 4.145 millones de parametros, y lo ajusta con un modulo de prediccion de subtareas y atencion foveal (crops de imagen seleccionados dinamicamente). El modelo consume tres vistas de camara completas (d405_left, d405_right, zed_mini), hasta dos recortes dependientes de la subtarea, y un vector de estado de 26 dimensiones que incluye articulaciones, corriente en pulgares y fuerzas/pares de la muneca izquierda.

Es relevante como ejemplo de entrenamiento VLA con DAgger a gran escala (287 episodios, unas 282.000 frames de insercion) y de muestreo ponderado por clase (SIRIUS), pero su alcance es muy restringido: solo esta entrenado para el tramo de alineacion e insercion, no para el agarre, giro de cabeza, traspaso de mano ni aproximacion. No es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (pi05_base) con modulo FoveaVLA de subtareas y crops foveales |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp32) |
| Idiomas soportados | no disponibles (modelo robotico, sin interfaz de lenguaje natural documentada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Framework | LeRobot 0.6.2 (`pi05_foveavla_subtask`), rama `subtask2-only-new` de lerobot_foveavla |
| Modelo base | lerobot/pi05_base |
| Entradas | 3 frames completos (d405_left, d405_right, zed_mini) + hasta 2 crops + estado 26-D |
| Salida | accion 18-D, chunk de 30 pasos (n_action_steps 30) |
| Espacio de acciones | relativo al estado actual (use_relative_actions=true), salvo 4 articulaciones absolutas |
| Tamano del repo | 16.6 GB |

## Arquitectura y entrenamiento

El modelo es un VLA basado en pi0.5 con una extension FoveaVLA que anade prediccion de subtarea de alto nivel y atencion foveal mediante recortes de imagen seleccionados dinamicamente. La red recibe tres vistas completas de camara y, segun la subtarea predicha, incorpora hasta dos crops: para el hand-over, una ventana fija de la camara d435 (x 400-1120 sobre 1280x720); para la insercion, un recorte de 160x160 px alrededor del puerto en zed_mini y una ventana fija de d405_left (x 256-416, y 0-160 sobre 424x240). El modelo predice el centro y tamano de las ventanas de zed_mini y d405_left (3 valores cada una, 8 frames hacia delante); la ventana de d435 nunca se predice.

El entrenamiento se realizo por ajuste fino desde lerobot/pi05_base con AdamW (lr pico 2.5e-05, warmup 1000, cosine hasta 2.5e-06 en 30.000 pasos), batch efectivo de 128 (64 por GPU en 2x B200 con DDP), precision bf16 con pesos maestros en fp32 y gradient checkpointing. La perdida combina flow matching mas 0.1 x entropia cruzada de subtarea mas 0.1 x entropia cruzada de caja (crop). Los datos de entrenamiento son las frames de insercion de 287 episodios (37 demostraciones y 250 episodios DAgger de rondas 1-6), unas 282.000 frames (2,61 h) de las 757.000 totales, con muestreo SIRIUS ponderado por clase: intervenciones 70%, demostraciones 25%, frames de robot autonomo 5%, y 0% para los 3 s previos a cada intervencion. La perdida de entrenamiento en este paso es 0.014.

## Capacidades

- Prediccion de subtarea de alto nivel: el modelo escribe primero la subtarea actual (en este checkpoint, siempre la de alineacion e insercion) y deriva las acciones de ella.
- Generacion de acciones roboticas: salida de 18 dimensiones en chunks de 30 pasos, con acciones relativas al estado actual salvo cuatro articulaciones absolutas (right_index_joint2, right_index_joint3, left_index_joint2, left_index_joint3).
- Percepcion multi-camara: procesa tres vistas simultaneas (d405_left, d405_right, zed_mini) mas crops foveales dependientes de subtarea.
- Prediccion de ventanas de atencion foveal: estima centro y tamano de los recortes de zed_mini y d405_left con 8 frames de antelacion.
- Integracion de senales de fuerza y par: usa fuerza (N) y par (N m) de la muneca izquierda, compensados por gravedad y promediados por frame, ademas de corriente de los pulgares (mA).
- Control bimanual: el vector de estado incluye 18 articulaciones de ambos brazos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues documentadas.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Insercion de precision en linea de montaje: el modelo esta entrenado especificamente para alinear e insertar un cable en un puerto; se arranca cuando el cable ya esta en la mano izquierda junto al puerto, y genera la secuencia de insercion con feedback de fuerza y par.
- Encadenamiento con un modelo de tarea completa: se puede usar como subpolitica invocada por un modelo de tarea completa que escriba la subtarea de alineacion, aprovechando que este checkpoint siempre emite esa subtarea.
- Investigacion en aprendizaje por imitacion con DAgger: sirve como referencia de ajuste fino VLA con 250 episodios DAgger y muestreo ponderado por clase, util para estudiar el efecto de las intervenciones humanas en el rendimiento final.
- Estudio de atencion foveal en politicas roboticas: el modulo FoveaVLA permite analizar como la seleccion dinamica de crops afecta a la precision de insercion en tareas de contacto.
- Evaluacion de politicas con senales de fuerza: el uso de fuerza y par de la muneca izquierda como entrada lo hace adecuado para experimentos sobre control de fuerza en insercion.
- Prototipado en laboratorio con robot Hyundai Duet: permite reproducir el pipeline completo (LeRobot 0.6.2, rama subtask2-only-new) para validar la integracion de subtareas y crops antes de escalar a tareas completas.
- Benchmark interno de subpoliticas: al ser un checkpoint intermedio con perdida conocida (0.014) y configuracion documentada, sirve como linea base para comparar variantes de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de entrenamiento en este paso (0.014), que no es comparable con metricas estandar de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.145 millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, y en fp32 unos 16,6 GB, a lo que hay que sumar activaciones de las tres camaras y los crops.
- GPU de entrenamiento documentadas: 2x NVIDIA B200 con batch 64 por GPU, bf16 y gradient checkpointing.
- GPU recomendadas para inferencia: no disponible; por tamano, una GPU con 24 GB o mas (RTX 4090, A100, H100) seria el minimo razonable en bf16.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) en bf16, aunque no esta confirmado en la informacion disponible.
- Opciones de despliegue: LeRobot 0.6.2 con `--policy.type=pi05_foveavla_subtask` y `--policy.pretrained_path`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo VLA robotico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA, insercion) | 4.145 M | no disponible | Insercion de cable (subtask 2) | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA general base | no disponible | Hugging Face (modelo base) |
| Otros checkpoints de la misma familia (rondas DAgger) | no disponible | no disponible | Subtareas de Task 2 | no disponible | Referenciados en la model card |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Alcance muy restringido: solo esta entrenado para el tramo de alineacion e insercion; el agarre, giro de cabeza, traspaso de mano y aproximacion no estan entrenados y sus rangos articulares quedan fuera de la normalizacion.
- Siempre escribe la subtarea de alineacion, independientemente del estado real; no debe usarse como politica de tarea completa.
- Checkpoint intermedio: corresponde a 10.000 de 30.000 actualizaciones, por lo que no es el modelo final de la ejecucion.
- Dependencia de version: requiere LeRobot 0.6.2; el codigo no esta portado a la rama 0.6.1 del robot.
- Dependencia de datos excluidos: los 80 episodios de `align_insert_demo_r1` no se usaron porque el brazo derecho descansa en una pose distinta (0,1-0,3 rad de desviacion en cinco articulaciones), lo que puede introducir sesgo hacia la pose de entrenamiento.
- Primera segundo de cada insercion entrenada sin crops ni fuerza/par en el prompt, replicando el comportamiento tras `policy.reset()`; puede haber degradacion en ese tramo inicial.
- Riesgo de sobreajuste al entorno Hyundai Duet y a la camara/iluminacion de los datasets concretos; no se documenta robustez ante cambios de setup.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sin datos de benchmarks ni evaluacion en robot real publicada; el riesgo de fallo en produccion es alto sin validacion propia.
- Sesgos conocidos y riesgos de alucinacion en el sentido de generacion de texto: no aplicables, al ser un modelo de acciones; el riesgo equivalente es la generacion de acciones invalidas fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_10k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido ronda 5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset DAgger ronda 6: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Repositorio de codigo (rama subtask2-only-new): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecucion de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/goczf9s4
