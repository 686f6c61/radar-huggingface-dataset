# ilab2021136/task3_act_fast_v3

## Resumen

`ilab2021136/task3_act_fast_v3` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), una arquitectura de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado el usuario `ilab2021136` utilizando LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real.

La política está especializada en una única tarea: mover todos los cubos de una cesta a un papel. Se entrenó sobre un conjunto de datos de 50 episodios y 41.543 fotogramas a 30 FPS, grabados con un robot `so_follower` y dos cámaras (superior y de muñeca). El modelo consume el estado del robot (6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones.

Con 77,9 millones de parámetros y un tamaño de repositorio de 0,3 GB, es una política compacta pensada para ejecutarse en tiempo real sobre hardware de robótica de bajo coste. Su relevancia radica en que demuestra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 77.938.694 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Cámaras de entrada | top y wrist, 3x480x640 |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Tarea | "Move all cubes from the basket to the paper" |
| Dataset de entrenamiento | ilab2021136/pick-cube_20261210_095414_20261211_152017 |
| Episodios / fotogramas | 50 / 41.543 a 30 FPS |
| Versión de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice secuencias cortas de acciones (chunks) en lugar de una única acción por paso. Esto reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación. La política combina dos codificadores visuales (uno por cámara) con un transformer que fusiona las representaciones visuales y el estado propioceptivo del robot para generar el chunk de acciones.

El entrenamiento se realizó con 150.000 pasos, tamaño de lote 16, optimizador AdamW, tasa de aprendizaje 2e-05 y semilla 1000, sobre 50 episodios teleoperados de la tarea de mover cubos. No se indica en la información disponible si se aplicó RLHF, DPO ni ninguna técnica de refinamiento posterior; al tratarse de aprendizaje por imitación supervisado, el entrenamiento consiste en ajustar la política a las trayectorias de demostración.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones a partir de observaciones multimodales (estado + dos cámaras).
- Aprendizaje por imitación de una tarea concreta de manipulación: mover cubos de una cesta a un papel.
- Predicción de chunks de acción, lo que aporta estabilidad en la ejecución.
- Fusión de información visual de dos vistas (superior y de muñeca) con el estado propioceptivo del robot.
- Ejecución en tiempo real a 30 FPS sobre el robot `so_follower`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de pick-and-place: la política ejecuta la tarea de mover cubos de la cesta al papel sobre un robot `so_follower`, sustituyendo la teleoperación manual en tareas repetitivas de laboratorio.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, hiperparámetros o estrategias de aumento de datos en una tarea acotada.
- Prototipado rápido de políticas robóticas: con `lerobot-rollout` y `--strategy.type=base` se puede desplegar la política en minutos sobre un robot ya calibrado, lo que acelera la validación de ideas.
- Benchmark interno de manipulación: al tener una tarea y un dataset bien definidos (50 episodios, 41.543 fotogramas), se puede usar como línea base para medir el impacto de cambios en cámaras, iluminación o posiciones de objetos.
- Educación y formación en robótica: el flujo completo de LeRobot (instalación, grabación de datos, entrenamiento y despliegue) permite enseñar el ciclo de vida de una política de imitación con hardware asequible.
- Base para fine-tuning en tareas relacionadas: al estar bajo Apache 2.0 y en formato safetensors, se puede reentrenar con nuevos datos de tareas de manipulación similares (por ejemplo, recoger otros objetos) partiendo de estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 77,9 millones de parámetros en safetensors (0,3 GB de repositorio), la huella en memoria es reducida y cabe holgadamente en GPUs de consumo, pero no se especifica una cifra oficial.
- GPU recomendadas: no disponible. La model card no indica GPU objetivo; el entrenamiento se realizó con `--policy.device=cuda`.
- GPU de consumo: por el tamaño del modelo (77,9 M de parámetros), es razonable esperar que quepa en cualquier GPU consumer moderna con unos pocos GB de VRAM, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=ilab2021136/task3_act_fast_v3`), y el flujo de entrenamiento con `lerobot-train`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La política está pensada para ejecutarse a 30 FPS (frecuencia del dataset), pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para la tarea de pick-cube) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es una política especializada en una única tarea ("Move all cubes from the basket to the paper") y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni robots sin reentrenamiento.
- No se han publicado resultados de evaluación en robot real, por lo que no hay evidencia cuantitativa de su tasa de éxito.
- El dataset de entrenamiento es pequeño (50 episodios), lo que puede limitar la robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y las condiciones del dataset asociado.
- El repositorio tiene 0 descargas y 0 likes, y se creó en diciembre de 2026; se trata de un modelo reciente y sin validación comunitaria.
- La model card no documenta sesgos ni riesgos específicos más allá de los inherentes al aprendizaje por imitación (dependencia de la calidad de las demostraciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_fast_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261210_095414_20261211_152017
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261210_095414_20261211_152017
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
