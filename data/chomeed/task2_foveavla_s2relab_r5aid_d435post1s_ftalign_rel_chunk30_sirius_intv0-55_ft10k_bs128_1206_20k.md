# chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_20k

## Resumen

Este repositorio contiene un checkpoint de política robótica denominado `task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_20k`, publicado por el usuario `chomeed`. Se trata de un ajuste fino de `lerobot/pi05_base` (la política pi0.5 de Physical Intelligence integrada en LeRobot) con la extensión FoveaVLA, orientada a la predicción de subtareas de alto nivel y a la generación de acciones de control para un robot bimanual Hyundai Duet. El modelo resuelve la primera inserción de cable (tarea 2, subtarea 2): agarre del cable con la mano derecha, giro de la cabeza, traspaso a la mano izquierda e inserción en el puerto.

El modelo combina tres cámaras de entrada (dos d405 y una zed_mini), un estado de 26 dimensiones que incluye articulaciones, corriente en los pulgares y fuerza/par en la muñeca izquierda, y produce un vector de acción de 18 dimensiones en trozos de 30 pasos. La particularidad técnica es el mecanismo FoveaVLA: el modelo predice ventanas de recorte (crops) de atención sobre las imágenes de las cámaras zed_mini y d405_left, emulando una fóvea visual que se reorienta según la subtarea en curso.

El checkpoint corresponde al paso 20.000 de 20.000 actualizaciones del optimizador, con una pérdida de entrenamiento de 0,004. Es relevante por su enfoque en manipulación fina con realimentación de fuerza y por el esquema de muestreo por clases SIRIUS, que sobremuestrea intervenciones humanas (55%) frente a rollouts autónomos (10%) para mejorar la robustez en tareas de inserción. El tamaño del repositorio es de 16,6 GB y los pesos suman 4.145.521.424 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (base `lerobot/pi05_base`) con extensión FoveaVLA para predicción de subtareas y crops visuales |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal por fotograma; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | no disponible (modelo de robótica; las etiquetas de subtarea están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Framework | LeRobot 0.6.2, política `pi05_foveavla_subtask` (rama `subtask2-only-new` de `HDR-SRL/lerobot_foveavla`) |
| Entradas | 3 fotogramas completos (d405_left, d405_right, zed_mini) + hasta 2 crops por subtarea + estado de 26 dimensiones |
| Salida | Acción de 18 dimensiones, chunk de 30 pasos (n_action_steps 30) |
| Espacio de acciones | Relativo al estado actual, salvo 4 articulaciones absolutas (right_index_joint2/3, left_index_joint2/3) |
| Pasos de entrenamiento | 20.000 de 20.000 (loop step 20.000) |
| Pérdida de entrenamiento | 0,004 en este paso |
| Tamaño del repositorio | 16,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementación en LeRobot de la política pi0.5, y le añade la extensión FoveaVLA con predicción de subtarea de alto nivel. La arquitectura procesa tres flujos de imagen (dos cámaras d405 y una zed_mini) junto con un vector de estado de 26 valores: 18 articulaciones, corriente de los pulgares izquierdo y derecho en mA, y fuerza (N) y par (N·m) en la muñeca izquierda con compensación de gravedad, promediados por periodo de fotograma y puestos a cero con la media del segundo previo al inicio de la inserción. El modelo primero escribe la subtarea actual y después genera las acciones condicionadas a ella.

El mecanismo foveal consiste en que el modelo predice sus propias ventanas de recorte sobre zed_mini (160x160 px alrededor del puerto) y d405_left (x 256-416, y 0-160 de 424x240) para la subtarea de alineación e inserción, con 3 valores por ventana (centro x, centro y, lado) y 8 fotogramas de antelación. El crop de la cámara d435 (ventana fija x 400-1120 de 1280x720) solo se usa en el traspaso y nunca se predice. Los datos de entrenamiento suman 328 episodios y 707.000 fotogramas: 37 demostraciones y 211 episodios DAgger de las rondas 1-5, más 80 episodios de entrenamiento del dataset de alineación e inserción. El muestreo por clases SIRIUS fija proporciones independientes del tamaño de cada clase: 55% intervenciones, 35% demostraciones, 0% pre-intervención y como máximo 10% rollouts autónomos. La pérdida combina flow matching más 0,1 × entropía cruzada de subtarea más 0,1 × entropía cruzada de caja. Se entrenó con AdamW (lr pico 1e-5, warmup 1000, coseno hasta 2,5e-6), precisión bf16 con pesos maestros fp32 y checkpointing de gradientes, en 2 GPU B200 con batch efectivo de 128.

## Capacidades

- Predicción de subtarea de alto nivel antes de generar acciones, con cinco subtareas entrenadas: agarre del cable con la mano derecha, giro de la cabeza al centro, traspaso a la mano izquierda, aproximación del cable al puerto y alineación e inserción.
- Generación de acciones de control bimanual de 18 dimensiones en trozos de 30 pasos, con acciones relativas al estado actual salvo cuatro articulaciones absolutas.
- Percepción multimodal con tres cámaras (d405_left, d405_right, zed_mini) y realimentación propioceptiva y de fuerza/par.
- Predicción autorregresiva de ventanas de recorte (fóvea) sobre zed_mini y d405_left, con 8 fotogramas de antelación.
- Uso condicional de crops según la subtarea previa: sin crops en agarre, giro y aproximación; crop de d435 en el traspaso; crops de zed_mini y d405_left con fuerza/par en el prompt durante la inserción.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingües: no disponibles; las etiquetas de subtarea están en inglés.
- No se declaran modos de razonamiento extendido, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Inserción de cable en entorno de laboratorio: el modelo ejecuta la secuencia completa de agarre, traspaso e inserción sobre el robot Hyundai Duet, usando la realimentación de fuerza y par de la muñeca izquierda para detectar el contacto con el puerto y ajustar la alineación.
- Investigación en aprendizaje por imitación con DAgger: sirve como checkpoint de referencia para estudiar el efecto del muestreo por clases SIRIUS (55% intervenciones frente a 10% rollouts) en la robustez de políticas de manipulación fina.
- Estudio de atención foveal en políticas visuomotoras: el mecanismo de predicción de crops permite analizar cómo el modelo reorienta su atención visual según la subtarea, útil para trabajos sobre interpretabilidad y asignación dinámica de resolución.
- Manipulación bimanual con traspaso de objetos: la subtarea de hand-over entre mano derecha e izquierda, con crop de la cámara de pecho, es un banco de pruebas para políticas que coordinan dos brazos.
- Evaluación de políticas condicionadas por subtarea: el modelo escribe primero la subtarea y luego actúa, lo que permite comparar arquitecturas de planificación jerárquica frente a políticas planas en tareas de inserción.
- Reproducción de experimentos con LeRobot 0.6.2: al incluir los procesadores de normalización en safetensors separados, permite reproducir exactamente las estadísticas de entrenamiento (cuantiles 1% y 99% sobre todos los fotogramas) al cargar la política con sus procesadores.
- Base para ajuste fino en tareas de ensamblaje similares: al derivar de `pi05_base` y estar entrenado con datos relabelados, puede servir como inicialización para otras tareas de inserción con realimentación de fuerza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento en el paso 20.000 (0,004), sin métricas de éxito en robot ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.145.521.424 parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar el coste de los tres flujos de imagen y del estado, no cuantificado en la información disponible.
- GPU de entrenamiento declaradas: 2 × NVIDIA B200 con batch de 64 por GPU, acumulación de gradientes 1 y DDP.
- GPU recomendadas para inferencia: no disponibles en la información; por tamaño de pesos, una GPU con 16-24 GB de VRAM en bf16 sería el mínimo razonable, aunque no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 24 GB o más en bf16 (por ejemplo, RTX 4090), pero no se aporta confirmación ni cifras de latencia.
- Opciones de despliegue: la model card solo documenta el uso mediante LeRobot 0.6.2 con la política `pi05_foveavla_subtask` y el paquete `lerobot_policy_pi05_foveavla`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles. La model card indica que se debe consultar cada 30 pasos de control.
- Requisito de versión: el código solo funciona con LeRobot 0.6.2; no está portado a la rama 0.6.1 del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi0.5 + FoveaVLA, subtarea 2) | 4.145.521.424 | no disponible | Inserción de cable bimanual (Hyundai Duet) | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible en la información | no disponible | Política robótica generalista (base) | no disponible | Hugging Face (modelo base) |
| Políticas pi0.5 ajustadas para otras tareas | no disponible | no disponible | Manipulación robótica específica | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo está entrenado para la subtarea 2 de la tarea 2 (inserción de cable); las subtareas 1 y 3 de la misma tarea no están entrenadas y el modelo no las cubre.
- Dependencia de versión: el código solo funciona con LeRobot 0.6.2; no está portado a la rama 0.6.1 que usa el robot, lo que puede impedir el despliegue directo en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor antes de cualquier aplicación productiva.
- Riesgo de alucinación: no aplica en el sentido textual, pero el modelo puede predecir subtareas o ventanas de recorte incorrectas, especialmente fuera de la distribución de entrenamiento (328 episodios, 707.000 fotogramas).
- Dependencia de la cámara d435 en el traspaso: la model card indica que los checkpoints de 1204 no salían del traspaso en el robot sin el crop de d435, lo que sugiere fragilidad si esa cámara falla o cambia de calibración.
- Normalización sensible: las estadísticas de normalización (cuantiles 1% y 99%) están fijadas en los procesadores del repositorio; cargar la política sin ellos altera el comportamiento.
- Entrenamiento con datos relabelados y DAgger: la calidad depende de las etiquetas de subtarea y de las intervenciones humanas; el 55% de muestreo de intervenciones puede introducir sesgo hacia estados de corrección.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de rendimiento en robot más allá de la pérdida de entrenamiento.
- Idiomas no disponibles: las etiquetas de subtarea están en inglés y no se documenta soporte multilingüe.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_20k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Dataset de entrenamiento 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset de entrenamiento 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset de entrenamiento 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_align_insert_demo_r1
- Registro de entrenamiento (W&B): https://wandb.ai/meeroro56/hyundai_duet/runs/arb9trl5
