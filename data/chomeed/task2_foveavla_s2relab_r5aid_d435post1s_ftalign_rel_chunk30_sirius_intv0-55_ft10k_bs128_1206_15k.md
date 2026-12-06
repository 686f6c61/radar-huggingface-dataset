# chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k

## Resumen

Este repositorio contiene un checkpoint de política robótica denominado `task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k`, desarrollado por el usuario chomeed. Se trata de un ajuste fino (fine-tune) del modelo base `lerobot/pi05_base` (la política pi0.5 de Physical Intelligence integrada en LeRobot) enriquecido con la extensión FoveaVLA, que añade predicción de subtareas de alto nivel y atención sobre recortes (crops) de imagen centrados en regiones de interés. El modelo está especializado en una única tarea de manipulación robótica: la inserción de un cable (Task 2, subtarea 2) dentro de un pipeline de dos brazos sobre una plataforma Hyundai DUET.

El modelo no es un LLM de propósito general, sino una política visión-lenguaje-acción (VLA) que genera comandos motores de 18 dimensiones a partir de tres cámaras (d405_left, d405_right y zed_mini), un estado propioceptivo de 26 valores y una instrucción textual de subtarea. Su relevancia radica en la combinación de predicción explícita de subtarea con selección dinámica de recortes de imagen, una técnica que reduce el coste computacional al concentrar la atención en las zonas relevantes de la escena (el puerto de inserción y la pinza) en lugar de procesar el fotograma completo.

El checkpoint corresponde a la actualización de optimizador 15.000 de 20.000 (paso de bucle 15.000) de un ajuste fino sobre un entrenamiento previo de 10.000 pasos, con una pérdida de entrenamiento de 0,005 en ese punto. El repositorio ocupa 16,6 GB y contiene 4.145.521.424 parámetros en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (transformer visión-lenguaje-acción) con extensión FoveaVLA de predicción de subtareas y crops dinámicos |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la ventana temporal la define el chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de subtarea están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementación en LeRobot de la política pi0.5, y le superpone la arquitectura FoveaVLA. Esta extensión añade dos componentes: un cabezal de predicción de subtarea (clasificación entre cinco subtareas discretas: agarrar el cable, girar la cabeza, pasar el cable a la mano izquierda, acercar el cable al puerto y alinear/insertar) y un mecanismo de atención sobre recortes de imagen. El modelo predice primero la subtarea actual y, a partir de ella, genera las acciones. Los recortes se seleccionan de forma condicional: en las subtareas de hand-over se usa un recorte fijo del pecho (d435, ventana x 400-1120 sobre 1280x720), y en la subtarea de inserción se usan recortes de zed_mini (160x160 px alrededor del puerto) y d405_left (ventana fija x 256-416, y 0-160 sobre 424x240). El modelo predice él mismo los centros y el tamaño de los recortes de zed_mini y d405_left (3 valores cada uno, con 8 fotogramas de antelación); el recorte de d435 nunca se predice.

El entrenamiento se realizó con 328 episodios y 707.000 fotogramas, compuestos por 37 demostraciones humanas, 211 episodios de DAgger de las rondas 1-5 y 80 episodios de entrenamiento del dataset de alineación e inserción. El muestreo se hace por clase con ratios fijos independientes del tamaño de cada clase (SIRIUS sampling): 55% de fotogramas de intervención humana, 35% de demostraciones, 10% de rollouts autónomos y 0% de los 3 segundos previos a cada intervención. El optimizador es AdamW con learning rate máximo de 1e-5, warmup de 1000 pasos y decaimiento coseno hasta 2,5e-6 en 20.000 pasos, con precisión bf16 autocast y pesos maestros en fp32, gradient checkpointing y batch efectivo de 128 (64 por GPU en 2 B200 con DDP). La función de pérdida combina flow matching con 0,1 × entropía cruzada de subtarea y 0,1 × entropía cruzada de caja (box CE). Las ventanas de recorte se desplazan hasta un 5% durante el entrenamiento y no hay dropout de recortes.

## Capacidades

- Generación de acciones robóticas de 18 dimensiones (espacio de acción relativo al estado actual, con cuatro articulaciones mantenidas en absoluto: right_index_joint2, right_index_joint3, left_index_joint2, left_index_joint3) en chunks de 30 pasos.
- Predicción explícita de subtarea de alto nivel antes de generar acciones, lo que permite interpretar la intención del modelo en cada consulta.
- Procesamiento multimodal de tres cámaras (d405_left, d405_right, zed_mini) más estado propioceptivo de 26 valores (18 articulaciones, corriente de los pulgares en mA, fuerza y par del puño izquierdo en N y N·m compensados por gravedad).
- Selección dinámica de recortes de imagen (foveación) para concentrar el cómputo en regiones relevantes: predicción de centro y tamaño de ventana para zed_mini y d405_left con 8 fotogramas de antelación.
- Uso de fuerza y par en el prompt durante la subtarea de inserción, con puesta a cero respecto a la media del segundo previo al inicio de la inserción.
- Especialización en una tarea concreta de inserción de cable con dos brazos y coordinación bimanual (hand-over de derecha a izquierda).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni visión genérica; el modelo es una política cerrada a su tarea.

## Casos de uso

- Automatización de inserción de cables en líneas de montaje: el modelo ejecuta la secuencia completa de agarre, giro de cabeza, hand-over e inserción sobre la plataforma Hyundai DUET, con un chunk de 30 acciones por consulta que permite control a 30 pasos de intervalo.
- Investigación en aprendizaje por imitación con DAgger: el checkpoint incorpora 211 episodios de DAgger de cinco rondas, por lo que sirve como referencia para estudiar cómo el muestreo ponderado de intervenciones humanas (55%) frente a demostraciones (35%) afecta a la robustez en tareas de contacto.
- Estudio de foveación en políticas VLA: al predecir recortes de imagen en lugar de procesar el fotograma completo, el modelo es un banco de pruebas para medir el ahorro computacional y la pérdida de precisión asociada a la atención selectiva.
- Coordinación bimanual en robótica: la tarea requiere pasar el cable de la mano derecha a la izquierda, lo que convierte al modelo en un caso de estudio para políticas que gestionan transferencia de objetos entre efectores.
- Control con realimentación de fuerza: el estado incluye fuerza y par del puño izquierdo, de modo que el modelo puede emplearse en escenarios donde la inserción exige detectar contacto y ajustar la trayectoria, como el alineado fino en el puerto.
- Base para ajuste fino en tareas de inserción análogas: al estar construido sobre pi05_base y usar LeRobot 0.6.2, puede servir como punto de partida para reentrenar con nuevos datasets de subtareas manteniendo la arquitectura FoveaVLA.
- Evaluación de checkpoints intermedios: al ser el paso 15.000 de 20.000, es útil para comparar curvas de aprendizaje frente al checkpoint de 10.000 pasos del que parte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida de entrenamiento en el paso 15.000 (0,005) y enlaza a una ejecución de Weights & Biases, pero no incluye métricas de éxito en robot, tasas de inserción ni comparaciones cuantitativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.145 millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar el coste de los tres flujos de cámara y los recortes, no cuantificado en la información.
- GPU recomendadas: el entrenamiento se realizó en 2 × B200 con 64 muestras por GPU y DDP. Para inferencia no se especifica un mínimo; por el tamaño de pesos, una GPU con 16-24 GB de VRAM en bf16 sería suficiente en teoría, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bf16, pero no hay confirmación del autor.
- Opciones de despliegue: LeRobot 0.6.2 con el paquete `lerobot_policy_pi05_foveavla` y la rama `subtask2-only-new` de `lerobot_foveavla`, más `lerobot_sirius`. El código no está portado a la rama LeRobot 0.6.1 del robot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi0.5 + FoveaVLA) | 4.145 M | chunk de 30 acciones | Inserción de cable, subtarea 2 | no disponible | Hugging Face, LeRobot 0.6.2 |
| lerobot/pi05_base | no disponible en la informacion | no disponible | Política VLA general base | no disponible | Hugging Face |
| Checkpoint previo de 10k pasos (mismo pipeline) | mismo orden | chunk de 30 acciones | Misma tarea, menos entrenamiento | no disponible | Referenciado en la model card |
| Otros VLA de robótica (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | Manipulación general | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible: la model card no ofrece métricas frente a otros modelos y solo referencia el checkpoint de 10.000 pasos del que parte este ajuste.

## Limitaciones y advertencias

- Modelo altamente especializado: solo está entrenado para la subtarea 2 de la tarea 2 (inserción de cable); las subtareas 1 y 3 de la misma tarea no están entrenadas y no deben esperarse comportamientos correctos en ellas.
- Dependencia de la plataforma: los recortes, el estado de 26 valores y las cámaras (d405_left, d405_right, zed_mini) están definidos para el robot Hyundai DUET; trasladarlo a otro hardware requiere reentrenamiento.
- Compatibilidad de software restringida: requiere LeRobot 0.6.2; el código no está portado a la rama 0.6.1 del robot, lo que puede bloquear el despliegue directo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor antes de cualquier explotación productiva.
- Riesgo de alucinación de subtarea: el modelo predice la subtarea antes de actuar; una clasificación errónea propaga el error a todo el chunk de 30 acciones.
- Sin datos de robustez: no se reportan tasas de éxito, ni en simulación ni en robot, ni curvas de evaluación, por lo que no hay evidencia pública de fiabilidad en producción.
- Sesgos de datos: el entrenamiento se apoya en gran medida en intervenciones humanas (55% del muestreo) y en un único entorno; el comportamiento fuera de la distribución de las demostraciones (posiciones iniciales, iluminación, cable) no está caracterizado.
- Idiomas: las instrucciones de subtarea están en inglés; no se documenta soporte multilingüe.
- Checkpoint intermedio: al ser el paso 15.000 de 20.000, no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al checkpoint de 20.000 pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_align_insert_demo_r1
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/arb9trl5
