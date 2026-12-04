# chenproject35/sarm_pick-and-place-b601-hil-72ep-yaw0_front_single

## Resumen

SARM (Success-Aware Reward Model) es un modelo de recompensa para robótica desarrollado por el usuario chenproject35 y publicado en Hugging Face mediante el ecosistema LeRobot. Su función no es generar texto ni actuar directamente sobre un robot, sino predecir una señal de recompensa densa a partir de observaciones, lo que permite entrenar políticas de refuerzo o hacer ajuste fino con intervención humana cuando el éxito de la tarea no es directamente observable en el entorno.

El modelo se ha entrenado sobre el dataset `chenproject35/pick-and-place-b601-hil-72ep-yaw0`, orientado a tareas de pick-and-place con 72 episodios de human-in-the-loop y una configuración de cámara frontal con yaw cero. Con 119.178.244 parámetros y pesos en formato safetensors, es un modelo de tamaño medio pensado para ejecutarse en GPU de consumo o de gama profesional dentro de pipelines de aprendizaje por refuerzo.

Es relevante porque aborda uno de los cuellos de botella clásicos en robótica con RL: la escasez de señales de recompensa fiables y densas. En lugar de depender de un indicador binario de éxito, SARM estima la recompensa a partir de las observaciones, lo que facilita el entrenamiento en tareas de manipulación donde el criterio de éxito es difuso o difícil de instrumentar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de recompensa para robótica basado en observaciones, integrado en LeRobot) |
| Parámetros totales | 119.178.244 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su función: es un modelo de recompensa que recibe observaciones (presumiblemente imágenes de la cámara frontal junto con el estado del robot) y produce una señal de recompensa densa. El nombre "Success-Aware" sugiere que el entrenamiento incorpora información sobre el éxito o fracaso de la tarea para calibrar la recompensa, aunque la model card no especifica el mecanismo concreto.

El entrenamiento se realizó con LeRobot sobre el dataset `pick-and-place-b601-hil-72ep-yaw0`, compuesto por 72 episodios de pick-and-place con human-in-the-loop. No se especifican en la información proporcionada el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card incluye instrucciones para reentrenar desde cero con `lerobot-train` usando `--reward_model.type=sarm`.

## Capacidades

- Predicción de recompensa densa a partir de observaciones en entornos de manipulación robótica.
- Integración con el ecosistema LeRobot para entrenamiento y despliegue.
- Uso como componente en pipelines de aprendizaje por refuerzo (RL) y ajuste fino con intervención humana (human-in-the-loop).
- Estimación de éxito de tarea cuando el indicador de éxito no es directamente observable.
- Carga en Python mediante `make_reward_model` y cálculo de recompensa con `compute_reward(batch)`.
- Entrenamiento reproducible desde cero con la CLI de LeRobot.
- No se documentan capacidades de generación de texto, código, visión general, tool calling ni agentes.

## Casos de uso

- Entrenamiento por refuerzo en manipulación: usar SARM como fuente de recompensa densa para entrenar políticas de pick-and-place donde el éxito solo se conoce al final del episodio, acelerando la convergencia del agente.
- Ajuste fino con human-in-the-loop: emplear las recompensas estimadas para filtrar o ponderar episodios de demostración humana y refinar políticas existentes sin etiquetado manual exhaustivo.
- Evaluación automática de políticas: calcular la recompensa media por episodio de una política candidata para comparar variantes antes de desplegarlas en el robot real.
- Recompensas en entornos con éxito difuso: en tareas donde el criterio de éxito no es binario (por ejemplo, colocación aproximada de objetos), SARM proporciona una señal gradual que guía el aprendizaje.
- Reentrenamiento específico de dominio: adaptar el modelo a un nuevo dataset de pick-and-place con `lerobot-train` para ajustar la señal de recompensa a una celda de trabajo concreta.
- Integración en pipelines de investigación en robótica: usar el modelo como bloque de recompensa dentro de experimentos de RL reproducible con LeRobot, facilitando la comparación entre algoritmos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 119 millones de parámetros, el peso en precisión completa ronda los 0,5 GB, por lo que la VRAM necesaria sería moderada, pero no se confirma el tamaño de las observaciones de entrada.
- GPU recomendadas: no disponible. La model card menciona `--reward_model.device=cuda` para entrenamiento, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero no confirmada en la documentación.
- Opciones de despliegue: LeRobot (carga mediante `lerobot.rewards.make_reward_model`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SARM (este modelo) | 119.178.244 | no disponible | apache-2.0 | Hugging Face, ecosistema LeRobot |
| Otros modelos de recompensa para robótica en LeRobot | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el dataset `pick-and-place-b601-hil-72ep-yaw0`; su generalización a otras tareas, objetos o configuraciones de cámara no está documentada.
- La calidad de la señal de recompensa depende de la distribución de los 72 episodios de entrenamiento; fuera de esa distribución puede producir recompensas poco fiables.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos humanos de una tarea concreta, puede heredar sesgos de las demostraciones.
- Riesgo de recompensa mal calibrada en estados poco representados del espacio de observación.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni agentes conversacionales.
- La licencia apache-2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el rendimiento en producción.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.
- El repositorio tiene 25 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenproject35/sarm_pick-and-place-b601-hil-72ep-yaw0_front_single
- Dataset de entrenamiento: https://huggingface.co/datasets/chenproject35/pick-and-place-b601-hil-72ep-yaw0
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
