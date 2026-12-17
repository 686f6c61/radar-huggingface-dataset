# chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_5k

## Resumen

Checkpoint intermedio (5.000 de 10.000 actualizaciones de optimizador) de un modelo de politica robotica basado en pi0.5 con la extension FoveaVLA y prediccion de subtareas de alto nivel. Lo desarrolla el usuario chomeed a partir de `lerobot/pi05_base` y esta especializado en la primera mitad de una tarea de insercion de cable (Task 2, subtarea 2): desde el inicio del episodio hasta el traspaso del cable de la mano derecha a la izquierda. No cubre el acercamiento ni la insercion.

El modelo consume tres vistas completas de camara (d405_left, d405_right y zed_mini) mas recortes dependientes de la subtarea, junto con un vector de estado de 26 dimensiones (18 articulaciones, corrientes de pulgar izquierdo y derecho, y fuerza y par de la muneca izquierda) y produce una accion de 18 dimensiones en fragmentos de 30 pasos. Se ha afinado sobre 328 episodios (37 demostraciones, 251 episodios DAgger de rondas 1-6 y 40 episodios de RL de handover) con un muestreo por clases fijado por el esquema SIRIUS.

Es relevante porque documenta un flujo completo de entrenamiento por imitacion mas DAgger mas RL para manipulacion bimanual con vision multi-camara y fuerza, y porque expone de forma explicita las limitaciones de alcance del checkpoint (solo cubre grasp, turn y pass).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) con extension FoveaVLA y cabeza de prediccion de subtarea; framework LeRobot 0.6.2 (`pi05_foveavla_subtask`) |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | no disponibles (modelo de robotica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se afina con la variante `pi05_foveavla_subtask`, que anade a la politica pi0.5 una cabeza de prediccion de subtarea y un mecanismo de recortes de atencion dependientes de la subtarea. Las tres vistas completas (d405_left, d405_right, zed_mini) son siempre entrada; segun la subtarea previa se anaden recortes: en el traspaso, una ventana fija de la camara d435 (x 400-1120 sobre 1280x720); en la insercion, un recorte de 160x160 px de zed_mini alrededor del puerto y otro fijo de d405_left (x 256-416, y 0-160 sobre 424x240). El modelo predice por si mismo las ventanas de zed_mini y d405_left (centro x, centro y, lado; 8 fotogramas por delante); la ventana de d435 nunca se predice.

El entrenamiento usa 328 episodios, de los que solo se muestrean los 453.057 fotogramas (4,2 h) etiquetados como grasp, turn y pass. La funcion de perdida combina flow matching con 0,1 x entropia cruzada de subtarea y 0,1 x entropia cruzada de caja. Se uso AdamW con lr pico 1e-5, warmup de 1.000 pasos y decaimiento coseno hasta 2,5e-6 en 10.000 pasos, batch efectivo de 128 (64 por GPU en 2 B200 con DDP), autocast bf16 con pesos maestros fp32 y gradient checkpointing. El muestreo por clases SIRIUS fija proporciones independientes del tamano de cada clase: 35% demostraciones humanas, 55% fotogramas de intervencion, 0% de los 3,0 s previos a cada intervencion y 10% de rollouts autonomas. Los recortes se desplazan hasta un 5% durante el entrenamiento, sin crop dropout. La perdida de entrenamiento en este paso es 0,005.

## Capacidades

- Prediccion de acciones robotica continua de 18 dimensiones en fragmentos de 30 pasos (`n_action_steps=30`), con espacio de acciones relativo al estado actual (se mantienen absolutas las articulaciones right_index_joint2, right_index_joint3, left_index_joint2 y left_index_joint3).
- Prediccion de subtarea de alto nivel antes de generar las acciones: grasp the cable with the right hand, turn the head to the center y pass the cable to the left hand (hand-over).
- Fusion multimodal de tres camaras (d405_left, d405_right, zed_mini) mas recortes dinamicos de atencion.
- Prediccion de ventanas de recorte (3 valores: centro x, centro y, lado) con 8 fotogramas de antelacion para zed_mini y d405_left.
- Consumo de estado de 26 valores, incluida fuerza y par de la muneca izquierda con compensacion de gravedad.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Control de agarre bimanual en linea de montaje: el modelo genera las acciones de agarre del cable con la mano derecha y el giro de cabeza hasta el traspaso, usando las tres vistas de camara y el estado de 26 valores como entrada en un bucle de control a 30 pasos por fragmento.
- Politica de traspaso de objeto entre manos: en tareas de cableado donde el objeto debe pasar de la mano derecha a la izquierda, el checkpoint cubre exactamente la fase grasp-turn-pass y puede encadenarse con otro checkpoint para la insercion.
- Entrenamiento por DAgger en robot real: al haber sido afinado con 251 episodios DAgger de rondas 1-6 y 40 episodios de RL con takeovers de VR en el 33% de los fotogramas, sirve como inicializacion para nuevas rondas de correccion humana en tareas de handover.
- Investigacion en atencion selectiva por subtarea: el mecanismo FoveaVLA permite estudiar el efecto de recortes dinamicos de imagen (predichos por el propio modelo) frente a vistas completas en tareas de manipulacion fina.
- Integracion con fuerza y par: al consumir fuerza y par de la muneca izquierda (compensados por gravedad y puestos a cero con la media del segundo previo a la insercion), es adecuado para tareas donde el contacto fisico importa, como el paso previo a una insercion.
- Generacion de datos sinteticos de rollout: puede ejecutarse en simulacion o en el robot para generar rollouts etiquetados como `robot` que alimenten el muestreo ponderado SIRIUS en futuras iteraciones.
- Estudio de esquemas de muestreo por clases: el checkpoint documenta ratios fijos (35/55/0/10) y sirve como referencia reproducible para comparar estrategias de balanceo en entrenamiento por imitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de entrenamiento de 0,005 en el paso 5.000. No hay metricas de exito en tarea, ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.145.521.424 parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. El repo completo ocupa 16,6 GB.
- GPU recomendadas: el entrenamiento se realizo en 2 x NVIDIA B200 con 64 muestras por GPU y batch efectivo de 128. Para inferencia no se especifican GPU recomendadas.
- GPU de consumo: no hay datos publicados sobre si cabe en RTX 4090 u otras GPU de consumo; por tamano de pesos en bf16 seria teoricamente posible en GPU con 16 GB o mas, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: LeRobot 0.6.2 con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=lerobot/pi05_base` y la rama `subtask2-only-new` de `HDR-SRL/lerobot_foveavla`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05_foveavla_subtask) | 4.145.521.424 | no disponible | perdida de entrenamiento 0,005; sin metricas de tarea | no disponible | Hugging Face, 0 descargas, 0 likes |
| lerobot/pi05_base | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint padre) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera de la familia de checkpoints del mismo autor.

## Limitaciones y advertencias

- Alcance restringido: solo cubre desde el inicio del episodio hasta el traspaso del cable (grasp, turn, pass). El acercamiento (bring, align) y la insercion no estan entrenados; ningun fotograma entrenado lleva la etiqueta `bring`, por lo que no debe usarse para generar esa subtarea tras el handover.
- Las subtareas 1 y 3 de la Task 2 no estan entrenadas.
- Es un checkpoint intermedio (5.000 de 10.000 actualizaciones), no el modelo final.
- Requiere LeRobot 0.6.2: el codigo no esta portado a la rama 0.6.1 del robot.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada. Al ser un modelo de accion robotica, el riesgo relevante es la ejecucion de acciones incorrectas fuera de la distribucion de entrenamiento.
- El estado incluye fuerza y par de la muneca izquierda puestos a cero con la media del segundo previo a la insercion; la calibracion de estas senales es dependiente de la tarea.
- Las ventanas de recorte de zed_mini y d405_left son predichas por el modelo con 8 fotogramas de antelacion; errores en esa prediccion degradan la atencion sobre la zona de interes.
- Los datos de entrenamiento provienen de un unico montaje (Hyundai Duet, camaras d405 y zed_mini); no hay evidencia de generalizacion a otras configuraciones.
- No hay informacion sobre idiomas ni sobre cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint padre: https://huggingface.co/chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k
- Codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Run de entrenamiento (W&B): https://wandb.ai/meeroro56/hyundai_duet/runs/pqa055jb
