# ethanCSL/robotwin_lift_pot_lerobot_source_and_sim_aug_100_p04_smolvla

## Resumen

`robotwin_lift_pot_lerobot_source_and_sim_aug_100_p04_smolvla` es una política de visión-lenguaje-acción (VLA) compacta publicada por el usuario ethanCSL en Hugging Face, obtenida mediante ajuste fino de `lerobot/smolvla_base` con la librería LeRobot. Su tarea concreta es el control robótico bimanual del tipo ALOHA para levantar y sostener una olla de cocina, entrenada sobre un conjunto de 110 episodios y 12.840 fotogramas a 30 FPS que combina datos reales y aumentados en simulación (RobotWin).

El modelo se apoya en SmolVLA (arXiv:2506.01844), una arquitectura VLA de ~450 millones de parámetros diseñada para ejecutarse en hardware de consumo. En lugar de generar texto, la política consume el estado del robot (vector de 6 dimensiones) y tres cámaras RGB de 256x256, y emite un vector de acción de 14 dimensiones que corresponde a las articulaciones de los dos brazos ALOHA.

Su relevancia radica en que demuestra el flujo completo de imitación robótica con LeRobot: ajuste fino de un modelo base pequeño, entrenamiento con 20.000 pasos y despliegue mediante `lerobot-rollout` sobre un robot físico. No es un modelo de propósito general, sino una política especializada en una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion, transformer multimodal) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,9 GB) |
| Idiomas soportados | no disponible (el modelo no genera lenguaje; consume instrucciones de tarea en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un codificador de instrucciones textuales y un cabezal de acciones que produce comandos motores continuos. El modelo base `lerobot/smolvla_base` se ha ajustado fino durante 20.000 pasos con tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000, usando LeRobot 0.6.2. Los datos provienen del dataset `ethanCSL/robotwin_lift_pot_lerobot_source_and_sim_aug_100_p04`, con 110 episodios, 12.840 fotogramas a 30 FPS y diez variantes de instrucción en inglés para la misma tarea de levantar una olla.

La entrada de la política es `observation.state` (shape `(6,)`) más tres imágenes `observation.images.camera1`, `camera2` y `camera3` de `(3, 256, 256)`, que en el robot ALOHA corresponden a `cam_high`, `cam_left_wrist` y `cam_right_wrist`. La salida es una acción de shape `(14,)`, que codifica las articulaciones de los dos brazos. No se dispone de información sobre la composición exacta del dataset ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Control robótico bimanual: genera comandos de acción de 14 dimensiones para un robot ALOHA a partir de observaciones visuales y del estado articular.
- Condicionamiento por instrucción en lenguaje natural: acepta descripciones textuales de la tarea (diez variantes en inglés para levantar la olla).
- Percepción visual multimodal: procesa tres cámaras simultáneamente (vista superior y dos muñecas).
- Ejecución de políticas de imitación: pensado para despliegue en bucle cerrado con `lerobot-rollout`.
- No soporta tool calling, agentes multi-paso ni generación de texto libre.
- Capacidades multilingües: no aplica; las instrucciones de tarea están en inglés.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: la política ejecuta la secuencia de agarre y elevación de una olla usando las tres cámaras y el estado articular como entrada, lo que permite validar pipelines de imitación robótica sin desarrollar controladores ad hoc.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ajuste fino de SmolVLA con LeRobot, incluyendo hiperparámetros y dataset públicos.
- Evaluación de sim-to-real: al estar entrenada con datos reales y aumentados en simulación (RobotWin), permite medir la transferencia de políticas entrenadas parcialmente en simulador a un robot ALOHA físico.
- Prototipado de robots de bajo coste: con 450 millones de parámetros, la política cabe en GPUs de consumo, lo que facilita pruebas en estaciones de trabajo sin clúster.
- Generación de datos sintéticos para entrenamiento: el modelo puede ejecutarse en bucle para producir trayectorias adicionales que alimenten futuros ajustes finos.
- Docencia y formación en robótica: el flujo `lerobot-rollout` con una única instrucción de tarea simplifica la demostración práctica de políticas VLA en cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía y no reporta tasas de éxito en robot real ni en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,9 GB en safetensors, por lo que en fp16 el modelo ronda los 0,9-1 GB de pesos más el overhead de las tres cámaras de 256x256.
- GPU recomendadas: no disponible; SmolVLA se describe como desplegable en hardware de consumo, lo que sugiere GPUs tipo RTX 3060/4090 como mínimo razonable.
- Cabe en GPU de consumo: sí, según la descripción de SmolVLA como modelo compacto para hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con `--policy.path` apuntando al repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA ajustado) | 450 M | no disponible | Levantar olla con ALOHA | apache-2.0 | Hugging Face, 0 descargas |
| `lerobot/smolvla_base` | ~450 M | no disponible | Política VLA base | no disponible en la información | Hugging Face |
| Políticas ALOHA de LeRobot (p. ej. ACT/DP) | no disponible | no disponible | Tareas bimanuales ALOHA | no disponible | Hugging Face / LeRobot |

La comparación se limita al modelo base del que deriva y a otras políticas de la familia LeRobot; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea de levantar una olla; no generaliza a otras tareas sin nuevo ajuste fino.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de robustez en robot real.
- Dependencia del hardware: requiere un robot ALOHA con la configuración exacta de cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y nombres de observación coincidentes.
- Instrucciones solo en inglés: las diez variantes de tarea están en inglés; no se ha evaluado el comportamiento con instrucciones en castellano.
- Riesgo de alucinación motora: como política de imitación, puede producir acciones fuera de distribución ante configuraciones visuales o estados articulares no vistos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_lift_pot_lerobot_source_and_sim_aug_100_p04_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_lift_pot_lerobot_source_and_sim_aug_100_p04
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_lift_pot_lerobot_source_and_sim_aug_100_p04
