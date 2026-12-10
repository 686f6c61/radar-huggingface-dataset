# chomeed/task2_foveavla_s2relab_r6aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1209_10k

## Resumen

El modelo `chomeed/task2_foveavla_s2relab_r6aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1209_10k` es un checkpoint de política robótica basado en pi0.5 (pi05) con la extensión FoveaVLA, desarrollado por el usuario chomeed sobre el modelo base `lerobot/pi05_base`. Está especializado en una tarea concreta de manipulación bimanual: la inserción de un cable (Task 2, subtask 2) en el entorno Hyundai Duet, que incluye agarre con mano derecha, giro de cabeza, traspaso a la mano izquierda e inserción en el puerto. El modelo predice primero la subtarea actual y de ahí derivan las acciones, un enfoque de predicción jerárquica de subtareas.

Técnicamente es un fine-tune con 4.145.521.424 parámetros (aproximadamente 4,1 mil millones) que combina tres cámaras de entrada (d405_left, d405_right, zed_mini) más recortes dinámicos dependientes de la subtarea, un estado de 26 dimensiones (articulaciones, corriente de pulgares, fuerza y par de muñeca) y una salida de acción de 18 dimensiones en chunks de 30 pasos. El modelo se entrenó con 368 episodios y unas 839.000 imágenes, mezclando demostraciones humanas, intervenciones y rollouts autónomos con ratios de muestreo fijos (SIRIUS).

Es relevante porque ilustra un patrón de fine-tuning muy específico para robótica de manipulación fina con fusión de visión foveal (recortes adaptativos alrededor del objeto de interés), predicción de subtareas y uso intensivo de datos DAgger. No obstante, es un checkpoint intermedio (10.000 de 20.000 actualizaciones), con licencia no disponible y sin benchmarks publicados, por lo que su evaluación pública es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (pi05) con extensión FoveaVLA y predicción de subtareas; transformer visión-lenguaje-acción |
| Parámetros totales | 4.145.521.424 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se entrena con el framework LeRobot 0.6.2 mediante la política `pi05_foveavla_subtask` (rama `subtask2-only-new` del repositorio `HDR-SRL/lerobot_foveavla`) junto con `lerobot_sirius`. La arquitectura es un transformer visión-lenguaje-acción que recibe tres imágenes completas (d405_left, d405_right, zed_mini) más hasta dos recortes dependientes de la subtarea predicha, y un vector de estado de 26 dimensiones. La salida es una acción de 18 dimensiones en chunks de 30 pasos (`n_action_steps=30`), con acciones relativas al estado actual salvo cuatro articulaciones de índice que se mantienen absolutas. La innovación FoveaVLA consiste en que el modelo predice él mismo las ventanas de recorte de zed_mini y d405_left (centro x, centro y, lado; 8 frames hacia delante), mientras que la ventana de d435 es fija.

El entrenamiento usó 368 episodios y aproximadamente 839.000 frames: 37 demostraciones y 251 episodios DAgger de rondas 1 a 6, más 80 episodios de entrenamiento de alineación e inserción. Se aplicó muestreo por clase con ratios fijos (intervenciones 55%, demostraciones 35%, frames de robot autónomo máximo 10%, pre-intervención 0%). El optimizador fue AdamW con lr pico 1e-5 y decaimiento coseno hasta 2,5e-6 en 20.000 pasos, batch efectivo de 128 (64 por GPU en 2× B200 con DDP), precisión bf16 con pesos maestros en fp32 y gradient checkpointing. La pérdida combina flujo más 0,1× entropía cruzada de subtarea más 0,1× entropía cruzada de caja (ventana de recorte). En el paso 10.000 la pérdida de entrenamiento era 0,007. Es un fine-tune del checkpoint 1204 de 10k, con normalización basada en cuantiles 1% y 99% sobre todos los frames.

## Capacidades

- Predicción de subtareas de manipulación: genera la subtarea actual (agarre, giro de cabeza, traspaso, aproximación, alineación e inserción) antes de emitir acciones.
- Generación de acciones robóticas de 18 dimensiones en chunks de 30 pasos, con acciones relativas al estado actual.
- Percepción multi-cámara: procesa tres flujos de imagen (d405_left, d405_right, zed_mini) más recortes adaptativos.
- Visión foveal: predice ventanas de recorte alrededor del objeto de interés para las cámaras zed_mini y d405_left.
- Fusión de estado propioceptivo y de fuerza/par: integra 18 articulaciones, corriente de pulgares y fuerza/par de muñeca compensados por gravedad.
- Control bimanual: coordinación de mano derecha e izquierda para el traspaso e inserción del cable.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües; es un modelo específico de robótica, no un LLM de propósito general.

## Casos de uso

- Inserción de cables en líneas de montaje: el modelo ejecuta la secuencia completa de agarre, traspaso e inserción, adecuado por su entrenamiento específico en esta tarea con 368 episodios y datos DAgger de seis rondas.
- Manipulación bimanual con traspaso de objeto: la política coordina ambas manos para pasar el cable de la derecha a la izquierda, usando el recorte fijo de d435 para la fase de hand-over.
- Tareas de precisión con realimentación de fuerza: la inclusión de fuerza y par de muñeca en el estado permite ajustar la inserción cuando hay contacto, útil en alineación fina de conectores.
- Investigación en políticas VLA con atención foveal: sirve como referencia para estudiar predicción de ventanas de recorte y su efecto en tareas de inserción.
- Entrenamiento con DAgger e intervenciones humanas: el modelo documenta ratios de muestreo por clase (SIRIUS), útil como caso de estudio para pipelines de aprendizaje por refuerzo con intervención.
- Prototipado en robótica de investigación con LeRobot: al estar integrado en LeRobot 0.6.2, se puede cargar con sus procesadores para reproducir la normalización y evaluar en el entorno Hyundai Duet.
- Base para fine-tuning adicional: al ser un checkpoint intermedio de un fine-tune mayor, puede servir de punto de partida para experimentos sobre subtareas 1 y 3 de Task 2, que no están entrenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de entrenamiento en el paso 10.000 (0,007), que no es comparable con benchmarks estándar de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,1 mil millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB, más memoria para activaciones y procesadores de imagen.
- GPU de entrenamiento documentadas: 2× B200 con DDP, batch de 64 por GPU, bf16 autocast y gradient checkpointing.
- GPU recomendadas para inferencia: no disponibles; por tamaño, cabría en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en bf16, aunque no está verificado en la información.
- ¿Cabe en GPU de consumo? Probablemente sí en bf16 por tamaño de pesos, pero no se documenta ni se garantiza.
- Opciones de despliegue: LeRobot 0.6.2 con la política `pi05_foveavla_subtask` y `lerobot_sirius`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política robótica).
- Latencia y throughput: no disponibles. El modelo consulta cada 30 pasos de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA) | 4,1 mil M | no disponible | Inserción de cable bimanual (Task 2, subtask 2) | no disponible | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible en la información | no disponible | Política VLA base de propósito general | no disponible | Hugging Face (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 10.000 de 20.000 actualizaciones; no es el modelo final del entrenamiento.
- Tarea muy restringida: solo entrena la subtarea 2 de Task 2 (inserción de cable); las subtareas 1 y 3 no están entrenadas.
- Dependencia de hardware específico: requiere las cámaras d405_left, d405_right y zed_mini, además de sensores de fuerza/par y el robot Hyundai Duet; no es portable a otros robots sin reentrenamiento.
- Solo LeRobot 0.6.2: el código no está portado a la rama 0.6.1 del robot, lo que limita el despliegue directo.
- Licencia no disponible: no se puede confirmar el uso comercial; se debe contactar con el autor.
- Sin benchmarks públicos: no hay evaluación estandarizada que permita comparar su rendimiento con otras políticas.
- Riesgo de alucinación y fallos en inserción: al ser un modelo de acción, puede generar trayectorias incorrectas; el uso de DAgger e intervenciones sugiere que hubo fallos durante el entrenamiento.
- Idiomas no disponibles: no aplica como modelo de lenguaje general, pero no se documenta soporte de instrucciones en lenguaje natural.
- Normalización dependiente de los procesadores incluidos: cargar los pesos sin `policy_preprocessor_*` / `policy_postprocessor_*` rompe la reproducibilidad de las estadísticas.
- Sesgos: no documentados; el dataset proviene de un entorno y operador concretos, por lo que el modelo puede sobreajustarse a esa configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_r6aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1209_10k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código (rama subtask2-only-new): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en WandB: https://wandb.ai/meeroro56/hyundai_duet/runs/zjwj5ydl
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_align_insert_demo_r1
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
