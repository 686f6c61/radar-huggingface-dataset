# ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04_act_b32

## Resumen

`ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04_act_b32` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario `ethanCSL` en el Hub de Hugging Face, entrenado y empaquetado con la librería LeRobot de Hugging Face, y está orientado a un robot bimanual de tipo ALOHA.

El modelo resuelve una tarea concreta de manipulación: con el brazo izquierdo coger un bloque rojo, pasarlo al brazo derecho y depositarlo sobre una almohadilla azul. Se entrenó sobre un conjunto de datos propio (`robotwin_handover_block_lerobot_source_and_sim_aug_100_p04`) con 110 episodios, 31.303 fotogramas a 30 FPS, que combina datos de origen y aumentación de simulación.

Con 51.685.006 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño, de licencia Apache 2.0, pensado para ejecutarse en hardware de consumo junto a un brazo robótico ALOHA, no como un modelo de lenguaje general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parámetros totales | 51.685.006 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no aplica ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot 0.6.2 |
| Tipo de robot | ALOHA (bimanual) |
| Cámaras de entrada | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada de estado | observation.state, forma (14,) |
| Salida de acción | action, forma (14,) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación (imitation learning) que predice chunks de acción de corta duración en lugar de acciones individuales, lo que reduce el error acumulado durante la ejecución y mejora las tasas de éxito en tareas de manipulación. La política consume tres cámaras RGB de 480x640x3 (una cenital y dos en las muñecas) junto a un vector de estado articular de 14 dimensiones, y produce un vector de acción de 14 dimensiones correspondiente a los dos brazos del robot ALOHA.

El entrenamiento se realizó con LeRobot 0.6.2 durante 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset de entrenamiento tiene 110 episodios y 31.303 fotogramas a 30 FPS, con 10 variantes de instrucción textual para la misma tarea de transferencia del bloque rojo. No se documenta el número total de tokens ni la composición exacta del dataset más allá de que combina datos de origen y aumentación de simulación. No se menciona RLHF ni DPO; es aprendizaje puramente supervisado por imitación a partir de datos de teleoperación.

## Capacidades

- Generación de acciones de control robótico bimanual (14 dimensiones) a partir de observaciones visuales y de estado.
- Percepción visual mediante tres cámaras RGB: cenital, muñeca izquierda y muñeca derecha.
- Ejecución de tareas de manipulación de objetos con dos brazos (transferencia de un bloque de un brazo a otro y colocación en una almohadilla).
- Condicionamiento por instrucción textual en lenguaje natural (10 variantes de prompt para la misma tarea).
- Aprendizaje por imitación con predicción de chunks de acción, lo que aporta estabilidad en la ejecución.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Automatización de transferencia de objetos entre brazos en un robot ALOHA: la política ejecuta la secuencia completa (coger con el brazo izquierdo, pasar al derecho, colocar en la almohadilla) a partir de las tres cámaras y el estado articular, sin necesidad de programar una secuencia de control explícita.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible (semilla 1000, hiperparámetros documentados) para comparar ACT frente a otros métodos de imitación en tareas bimanuales.
- Evaluación de aumentación con datos de simulación: el nombre del dataset indica que mezcla datos de origen con aumentación simulada, por lo que es útil para estudiar la transferencia sim-to-real en manipulación.
- Prototipado de pipelines de robótica con LeRobot: el repositorio incluye comandos `lerobot-rollout` y `lerobot-train` listos para usar, lo que permite integrar la política en un flujo de trabajo existente con ALOHA.
- Benchmark interno de tareas de handover: al estar condicionada por 10 variantes de instrucción, permite evaluar la robustez del condicionamiento textual en políticas de imitación.
- Docencia y demostraciones: el modelo es lo bastante pequeño (51,7 M de parámetros, 0,2 GB) para ejecutarse en un equipo de sobremesa con GPU de consumo junto a un robot ALOHA, lo que facilita demostraciones en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía, con una plantilla comentada para reportar tasas de éxito por tarea, pero no contiene datos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, la huella de memoria del modelo es pequeña (del orden de cientos de MB), aunque el consumo real depende del pipeline de visión y de las tres cámaras.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, pero el autor no documenta requisitos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (RTX 3060 o superior), aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que es la vía documentada. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de robótica ni con modelos ACT alternativos.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea concreta (transferencia de un bloque rojo entre brazos y colocación en una almohadilla azul); no generaliza a otras tareas sin reentrenamiento.
- Las entradas están fijadas a tres cámaras con nombres concretos (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y a un robot ALOHA; usar otra configuración de robot o de cámaras requiere adaptación.
- No hay resultados de evaluación publicados, por lo que no se conoce la tasa de éxito real en el robot físico.
- Riesgo de sobreajuste al dataset de 110 episodios y a las posiciones de objetos vistas en entrenamiento; no se documenta robustez ante cambios de iluminación, distractores o posiciones nuevas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04_act_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_100_p04
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
