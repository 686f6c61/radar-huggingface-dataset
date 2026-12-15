# fastwalker1118/b1kcheckpoints

## Resumen

`b1kcheckpoints` es una coleccion de checkpoints de politicas robotica de tarea unica (single-task) publicada por el usuario `fastwalker1118`, orientada a la evaluacion offline en el benchmark Behavior-1K. Se trata de fine-tunes del checkpoint ganador de 2025 (`IliaLarchenko/behavior_submission`), concretamente de `checkpoint_2` para la tarea 1 (`picking_up_trash`) y de `checkpoint_1` para la tarea 2 (`putting_away_Halloween_decorations`), combinando las 200 demos humanas oficiales con episodios de recuperacion generados por un planificador de movimiento scriptado del dataset `fastwalker1118/B1k_Recovery`.

El modelo subyacente es una politica vision-language-action (VLA) del linaje pi-behavior, con configuracion `pi_behavior_b1k_fast` (FSDP en 4 GPUs, EMA, perdida auxiliar FAST) y espacio de tareas `B1K_TASK_SPACE=100`. Los checkpoints se distribuyen como parametros unicamente (sin `train_state`), por lo que sirven para inferencia y evaluacion, no para reanudar entrenamiento. El repositorio ocupa 1.226,1 GB.

Es relevante ahora porque documenta una receta reproducible de mejora de politicas robotica mediante datos de recuperacion (recovery data) y metadatos de fuente de datos al estilo pi0.7, con estadisticas de normalizacion corregidas (incluido el desbloqueo de `trunk_3` y el arreglo de `base_qvel` en el marco del robot) que son criticas para no degradar la articulacion de la cintura en evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica vision-language-action (VLA) del linaje pi-behavior, configuracion `pi_behavior_b1k_fast` con experto de acciones y tokens FAST auxiliares; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada multimodal imagen + estado + prompt de tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es robotica; el VLM subyacente menciona Gemma como tokenizador/embedding) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (checkpoints de parametros; estructura exacta de ficheros no especificada) |

## Arquitectura y entrenamiento

La politica sigue el esquema pi-behavior: un VLM que procesa tokens de imagen, tarea, etapa y estado, junto con un experto de acciones que genera acciones mediante flow matching normalizado, y tokens FAST auxiliares. El entrenamiento se realizo con FSDP en 4 GPU H200, batch de 128, EMA y una tasa de aprendizaje con calentamiento de 2,5e-7 a 2,5e-6 en el paso 500 y decaimiento coseno hasta 2,5e-7. Los objetivos de accion (flow matching normalizado) se recortan a ±10 sigma.

Para la tarea 1 (`picking_up_trash`) se parte de `checkpoint_2` y se entrena con 988 episodios (200 demos humanas + 788 recuperaciones scriptadas), 1.931.447 muestras por epoca, 5 epocas planificadas (una epoca = 15.089 pasos); se publican checkpoints en los pasos 15.000 (epoca 0,99, `action_loss` 0,0635), 30.000 (epoca 1,99, 0,0461) y 45.000 (epoca 2,98, 0,0368). Para la tarea 2 (`putting_away_Halloween_decorations`) se parte de `checkpoint_1` y se entrena con 743 episodios (200 demos + 543 recuperaciones), 4.001.658 muestras por epoca, 2 epocas (una epoca = 31.262 pasos); se publican checkpoints en los pasos 30.000 (epoca 0,96, `action_loss` 0,0476) y 62.523 (epoca 2,00, 0,0372). Los videos se re-codificaron a 224x224 con Lanczos y la cadena de opciones x265 del upstream (crf 28, keyint 8), verificando la alineacion de fotogramas.

Innovaciones destacables: correccion de `base_qvel` en el marco del robot (dimensiones de estado 0-2), desbloqueo de `trunk_3` solo en la tarea 1 (con estadisticas de normalizacion medidas sobre las recuperaciones, media 0 y desviacion 0,1315, porque las demos no rotan la cintura), y una variante `task2/..._srcmeta_...` que anade metadatos de fuente de datos al estilo pi0.7 (etiquetas de 7 tokens Gemma insertadas como bloque causal en el prefijo, con dropout del 15 % global y del 5 % por componente).

## Capacidades

- Generacion de acciones robotica de tarea unica a partir de observaciones visuales (camara de cabeza a 720x720 y camaras de muneca a 480x480 en origen, re-codificadas a 224x224) y estado del robot.
- Ejecucion de politicas entrenadas para dos tareas concretas de Behavior-1K: `picking_up_trash` y `putting_away_Halloween_decorations`.
- Manejo de recuperacion ante fallos: los datos de recuperacion provienen de fotogramas de fallo detectados en rollouts, lo que permite al modelo reaccionar a estados fuera de distribucion de las demos humanas.
- Condicionamiento por metadatos de fuente de datos (variante `srcmeta`): el prompt puede etiquetarse como `human teleoperation` o `scripted motion planner`.
- Soporte de inferencia con estadisticas de normalizacion propias por checkpoint (cada checkpoint incluye `assets/`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision generalista, audio ni thinking mode; el uso es exclusivamente robotico.

## Casos de uso

- Evaluacion offline de politicas en Behavior-1K: cargar cada checkpoint con sus estadisticas de normalizacion de `assets/` y ejecutar rollouts en el simulador para medir el exito en `picking_up_trash` y `putting_away_Halloween_decorations`, sin necesidad de reentrenar.
- Comparativa de recetas de datos de recuperacion: los checkpoints por epoca (pasos 15.000, 30.000, 45.000 en tarea 1; 30.000 y 62.523 en tarea 2) permiten analizar el efecto del numero de epocas sobre `action_loss` y sobre el comportamiento en rollouts.
- Estudio de metadatos de fuente de datos: la variante `srcmeta` permite evaluar con etiqueta `human` o `planner` y comparar el impacto de condicionar la politica por el origen de los datos, siguiendo el enfoque de pi0.7.
- Base para fine-tuning posterior en robotica de manipulacion: al ser checkpoints de parametros sin `train_state`, sirven como inicializacion para nuevas tareas o para ajustar con datos propios de un brazo robotico con espacio de acciones compatible.
- Analisis de fallos y recuperacion: los episodios de recuperacion parten de fotogramas de fallo de `checkpoint_1` y variantes editadas, utiles para estudiar la robustez de la politica ante estados fuera de distribucion.
- Investigacion en normalizacion de estados roboticos: la correccion de `base_qvel` y el desbloqueo de `trunk_3` documentan un caso practico de estadisticas de normalizacion mal escaladas que degradan la articulacion de la cintura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta `action_loss` en conjunto de entrenamiento (sin split de validacion ni rollouts): 0,0635 / 0,0461 / 0,0368 en los pasos 15.000 / 30.000 / 45.000 de la tarea 1, y 0,0476 / 0,0372 en los pasos 30.000 / 62.523 de la tarea 2.

## Requisitos de hardware

- Entrenamiento: 4 GPU H200 con FSDP, batch 128 (dato de la model card).
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1.226,1 GB, por lo que el despliegue completo requiere almacenamiento y memoria considerables.
- GPU recomendadas: no disponible de forma explicita; por el regimen de entrenamiento (H200) se espera que la inferencia sea viable en GPU de centro de datos, pero no se confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline declarado es `robotics`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastwalker1118/b1kcheckpoints` | no disponible | no disponible | `action_loss` de entrenamiento 0,0368-0,0635 (sin rollouts) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `IliaLarchenko/behavior_submission` (`checkpoint_1`, `checkpoint_2`) | no disponible | no disponible | ganador de 2025 en Behavior-1K segun la model card | no disponible | Hugging Face |
| `IliaLarchenko/behavior_50t_checkpoint` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los checkpoints son solo de parametros: no incluyen `train_state`, por lo que no se pueden reanudar entrenamientos desde ellos; uso limitado a inferencia y evaluacion.
- `action_loss` es exclusivamente de entrenamiento, sin split de validacion ni rollouts publicados; no hay evidencia de rendimiento en evaluacion.
- Es imprescindible cargar las estadisticas de normalizacion de `assets/` de cada checkpoint y no las de `checkpoint_2` de 2025: con las antiguas, la entrada y salida de la cintura (`trunk_3`) quedan mal escaladas.
- En la tarea 2, `trunk_3` permanece congelado porque las recuperaciones no rotan la cintura; en la tarea 1 se desbloquea con estadisticas medidas sobre recuperaciones (std 0,1315), lo que implica comportamiento distinto entre tareas.
- La variante `srcmeta` requiere aplicar el parche `task2/source_meta.py` y fijar la etiqueta en inferencia; sin el parche, los pesos se ejecutan sin bloque de etiqueta.
- Los objetivos de accion se recortan a ±10 sigma porque las recuperaciones del planificador tienen inicios de chunk ocasionalmente muy alejados; esto puede limitar la expresividad en estados extremos.
- El modelo es de tarea unica y especifico de Behavior-1K; no se documentan capacidades generales de lenguaje, vision, tool calling ni multilingues.
- Sesgos conocidos, riesgo de alucinacion en sentido linguistico y restricciones comerciales adicionales: no disponibles; la licencia declarada es Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastwalker1118/b1kcheckpoints
- Checkpoint tarea 1, epoca 1: https://huggingface.co/fastwalker1118/b1kcheckpoints/tree/main/task1/task1_demo_recovery_epoch1_15000
- Checkpoint tarea 1, epoca 2: https://huggingface.co/fastwalker1118/b1kcheckpoints/tree/main/task1/task1_demo_recovery_epoch2_30000
- Checkpoint tarea 1, epoca 3: https://huggingface.co/fastwalker1118/b1kcheckpoints/tree/main/task1/task1_demo_recovery_epoch3_45000
- Checkpoint tarea 2, epoca 1: https://huggingface.co/fastwalker1118/b1kcheckpoints/tree/main/task2/task2_demo_recovery_video_r0a_epoch1_30000
- Checkpoint tarea 2, epoca 2: https://huggingface.co/fastwalker1118/b1kcheckpoints/tree/main/task2/task2_demo_recovery_video_r0a_epoch2_62523
- Parche de metadatos de fuente: https://huggingface.co/fastwalker1118/b1kcheckpoints/blob/main/task2/source_meta.py
- Dataset de recuperacion: https://huggingface.co/fastwalker1118/B1k_Recovery
- Modelo base: https://huggingface.co/IliaLarchenko/behavior_50t_checkpoint
- Envio ganador de 2025: https://huggingface.co/IliaLarchenko/behavior_submission
- Referencia pi0.7 citada en la model card: arXiv 2604.15483
