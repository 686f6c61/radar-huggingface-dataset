# chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_2.5k

## Resumen

`chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_2.5k` es un checkpoint de politicas de robotica (VLA, Vision-Language-Action) publicado en Hugging Face dentro de la libreria LeRobot. Se trata de un fine-tune de `lerobot/pi05_base` (familia pi0.5) con la extension FoveaVLA y prediccion de subtarea de alto nivel, entrenado sobre datos propios del autor para una tarea concreta de manipulacion bimanual: la primera insercion de cable de la tarea 2 (subtask 2) de un montaje denominado `hyundai_duet`.

El checkpoint corresponde a 2.500 actualizaciones de optimizador de un total de 15.000, y cubre exclusivamente el tramo "grasp to bring": desde el inicio del episodio hasta que el cable llega al puerto. No incluye la fase de insercion (align) ni fue entrenado con etiquetas de esa fase, por lo que no debe emplearse para insertar el cable. Su relevancia es acotada: es un artefacto de investigacion interno, con 0 descargas y 0 likes, sin licencia declarada y sin datos de benchmarks, pero ilustra una arquitectura VLA con atencion foveal y prediccion explicita de subtareas.

El modelo procesa tres vistas de camara completas (`d405_left`, `d405_right`, `zed_mini`) mas hasta dos recortes dependientes de la subtarea, junto con un vector de estado de 26 dimensiones, y produce una accion de 18 dimensiones en chunks de 30 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 con extension FoveaVLA y cabeza de prediccion de subtarea (flow matching + CE de subtarea + CE de bounding box) |
| Parametros totales | 4.145.521.424 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de accion, no de texto; chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con master weights fp32) |
| Idiomas soportados | no disponibles (las instrucciones de subtarea son en ingles: "grasp the cable with the right hand", "turn the head to the center", "pass the cable to the left hand", "bring the cable to the port", "align and insert the cable into the port") |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se entrena con el framework LeRobot 0.6.2, policy `pi05_foveavla_subtask` (rama `subtask2-only-new` del repositorio `HDR-SRL/lerobot_foveavla`), combinado con `lerobot_sirius`. La arquitectura predice primero la subtarea actual y despues genera las acciones condicionadas por ella. La funcion de perdida combina flow matching con dos terminos de entropia cruzada ponderados a 0,1: uno para la clasificacion de subtarea y otro para la prediccion de las ventanas de recorte (bounding boxes). El modelo predice por si mismo las ventanas de `zed_mini` y `d405_left` (tres valores cada una: centro x, centro y, lado) con 8 frames de anticipacion; el recorte de `d435` no se predice nunca.

La entrada consta de tres frames completos (`d405_left`, `d405_right`, `zed_mini`), recortes adicionales segun la subtarea previa (en entrenamiento, la etiqueta de 1 s antes) y un estado de 26 valores: 18 articulaciones, corriente actual del pulgar izquierdo y derecho en mA, y fuerza (N) y par (N m) de la muneca izquierda, compensados por gravedad, promediados por frame y puestos a cero con la media del segundo previo al inicio de la insercion. La salida es una accion de 18 dimensiones relativa al estado actual (`use_relative_actions=true`), salvo `right_index_joint2`, `right_index_joint3`, `left_index_joint2` y `left_index_joint3`, que se mantienen absolutas, con `n_action_steps=30`.

El entrenamiento usa 378 episodios, de los que solo se muestrean los 624.885 frames (5,8 h) etiquetados como grasp, turn, pass o bring: 37 demostraciones, 251 episodios DAgger de las rondas 1-6, 40 episodios del dataset `rl_handover_261216` y 50 episodios de `dagger_r7` (ejecuciones de la politica del checkpoint de partida con tomas de control por VR en el 28% de los frames). El muestreo por clase usa intervenciones 0,7, demostraciones 0,25 y frames de robot como maximo 0,05; dentro de intervenciones y robot, un frame de ronda 7 se muestrea tres veces mas a menudo, lo que lo convierte en aproximadamente el 24% de cada batch. Se entrena con batch efectivo de 128 (64 por GPU en 2 B200, DDP), AdamW con lr pico 1e-5, warmup de 1.000 pasos y decaimiento coseno hasta 2,5e-6 en 15.000 pasos, bf16 autocast, master weights en fp32 y gradient checkpointing. La perdida de entrenamiento en este paso es 0,006. Los recortes se desplazan hasta un 5% en entrenamiento y no hay crop dropout. Este checkpoint es un fine-tune del checkpoint `...handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k`.

## Capacidades

- Prediccion de subtarea de alto nivel (grasp, turn, pass, bring) antes de generar acciones.
- Generacion de acciones de manipulacion bimanual en chunks de 30 pasos, con espacio de accion mixto (relativo al estado actual salvo cuatro articulaciones de los indices).
- Atencion foveal: seleccion y prediccion de ventanas de recorte sobre las camaras `zed_mini` y `d405_left` segun la subtarea.
- Fusion multimodal de tres camaras RGB (`d405_left`, `d405_right`, `zed_mini`) mas estado propioceptivo de 26 dimensiones (articulaciones, corriente de pulgares, fuerza y par de muneca).
- Condicionamiento por instruccion textual de subtarea en ingles.
- Soporte de ejecucion en bucle cerrado con intervenciones humanas (patron DAgger), ya que los datos de entrenamiento incluyen tomas de control por VR.
- No dispone de capacidades de generacion de texto libre, codigo, matematicas, vision general ni tool calling: es un modelo de accion, no un LLM generalista.

## Casos de uso

- Ejecucion del tramo grasp-to-bring en la celda de montaje `hyundai_duet`: el modelo toma el cable con la mano derecha, gira la cabeza, lo pasa a la mano izquierda y lo aproxima al puerto; es adecuado porque fue entrenado exactamente con frames etiquetados grasp, turn, pass y bring de esa tarea.
- Politica de alto nivel en un pipeline jerarquico de manipulacion: al predecir la subtarea antes de las acciones, permite a un planificador externo decidir cuando cambiar de fase o cuando ceder el control a otro checkpoint especializado en insercion.
- Recoleccion de datos DAgger en robot real: al ejecutarse en bucle cerrado con tomas de control por VR, sirve para generar nuevos episodios de intervencion que alimenten rondas posteriores de entrenamiento.
- Evaluacion de atencion foveal en investigacion: las ventanas predichas de `zed_mini` (160x160 px alrededor del puerto) y `d405_left` (x 256-416, y 0-160 sobre 424x240) permiten analizar si el modelo aprende a mirar la region relevante sin supervisar las coordenadas.
- Validacion de estrategias de muestreo por clase (SIRIUS): la configuracion de pesos por clase (intervenciones 0,7, demostraciones 0,25, robot 0,05) es replicable y sirve como caso de estudio de balanceo de datos en fine-tuning de politicas.
- Integracion en cadenas de simulacion o gemelo digital del montaje: al aceptar estado de 26 dimensiones y devolver acciones de 18, puede conectarse a un entorno simulado que reproduzca la cinematica del robot y las camaras D405 y ZED Mini.
- Prototipado de politicas VLA con LeRobot 0.6.2: sirve como ejemplo reproducible de la policy `pi05_foveavla_subtask` para equipos que quieran adaptar la arquitectura a otra tarea de insercion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida de entrenamiento en el paso 2.500: 0,006.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.145.521.424 parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a los que hay que sumar activaciones y buffers de las tres camaras y los recortes. En fp32 serian unos 16,6 GB, coherente con el tamano del repo (16,6 GB).
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA B200 con 64 muestras por GPU y DDP; para inferencia se recomienda al menos una GPU con 16 GB o mas de VRAM, aunque no hay datos publicados de latencia por GPU.
- Cabe en GPU consumer: previsiblemente si en tarjetas de 16-24 GB (por ejemplo RTX 4090) en bf16, aunque no se ha verificado en la informacion disponible.
- Opciones de despliegue: LeRobot 0.6.2 con la policy `pi05_foveavla_subtask` y `lerobot_sirius` (rama `subtask2-only-new`); el autor indica explicitamente que el codigo no esta portado a la rama 0.6.1 del robot. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_2.5k` | 4.145.521.424 | chunk de 30 acciones | no disponible (loss 0,006 en el paso 2.500) | no disponible | publico en Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face (modelo base) |
| `chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k` | no disponible | chunk de 30 acciones | no disponible | no disponible | checkpoint de partida de este fine-tune |

No se dispone de datos de benchmarks ni de parametros de los modelos comparables mas alla de lo indicado, por lo que la comparativa se limita a la relacion de fine-tuning y al horizonte de accion.

## Limitaciones y advertencias

- El checkpoint no cubre la fase de insercion: no fue entrenado con frames etiquetados como align y no debe usarse para escribir la subtarea de insercion ni para insertar el cable en el puerto.
- Solo estan entrenadas las subtareas grasp, turn, pass y bring; las subtareas 1 y 3 de la tarea 2 no se entrenaron.
- Requiere LeRobot 0.6.2; no esta portado a la rama 0.6.1 del robot, lo que bloquea su despliegue directo en la pila existente del robot.
- Licencia no disponible: no hay autorizacion explicita de uso comercial ni condiciones de redistribucion.
- Sin datos de benchmarks, sin descargas ni likes: no hay evidencia publica de generalizacion fuera de la tarea `hyundai_duet`.
- Depende de una configuracion de sensores muy especifica (D405 izquierda y derecha, ZED Mini, corriente de pulgares, fuerza y par de muneca); cambiar el hardware invalida las normalizaciones y el espacio de estado.
- La normalizacion de fuerza y par se pone a cero con la media del segundo previo al inicio de la insercion, lo que introduce una dependencia temporal del episodio.
- El recorte de `d435` solo es visible en los frames de pass y en el 70% de los episodios durante el primer segundo de bring; el modelo no lo predice, por lo que su comportamiento fuera de ese patron no esta garantizado.
- Los datos de entrenamiento incluyen un 28% de frames con tomas de control por VR en la ronda 7, lo que puede sesgar la politica hacia trayectorias de recuperacion.
- Riesgo de alucinacion de subtarea: al predecir la subtarea antes de las acciones, un error de clasificacion propaga acciones incorrectas en bucle cerrado.
- Idiomas: las instrucciones de subtarea estan en ingles; no hay soporte multilingue declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_grasp2bring_r7_rel_chunk30_sirius_intv0.7_ftho10k_bs128_1217_2.5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en WandB: https://wandb.ai/meeroro56/hyundai_duet/runs/imfj4vfk
- Dataset `HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled`: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset `HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5`: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset `HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6`: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset `HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216`: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Dataset `HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7`: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r7
