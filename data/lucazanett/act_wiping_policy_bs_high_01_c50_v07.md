# lucazanett/act_wiping_policy_bs_high_01_c50_v07

## Resumen

`lucazanett/act_wiping_policy_bs_high_01_c50_v07` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), entrenada con LeRobot sobre el conjunto de datos `lucazanett/wiping_policy_bs_high_01`. El modelo aprende a ejecutar la tarea "Wipe the white board clean." (limpiar una pizarra blanca) sobre un robot `hrii_panda` equipado con dos cámaras RGB: una trasera (`behind_rgb`) y otra en la muñeca (`wrist_rgb`).

ACT predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de composición acumulado y suele mejorar las tasas de éxito en tareas de manipulación aprendidas por demostración. La política consume el estado del robot (18 dimensiones) y dos imágenes de 480x640 píxeles, y produce un vector de acción de 10 dimensiones.

El modelo tiene 51.633.802 parámetros, ocupa 0,2 GB en el repositorio y se distribuye en formato safetensors bajo la librería `lerobot`. Es relevante como ejemplo reproducible de entrenamiento de políticas de imitación con LeRobot, aunque carece de evaluación publicada y de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.633.802 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por fragmentos de acción, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Robot | hrii_panda |
| Cámaras | behind_rgb, wrist_rgb |
| Entrada `observation.state` | STATE (18,) |
| Entrada `observation.images.behind_rgb` | VISUAL (3, 480, 640) |
| Entrada `observation.images.wrist_rgb` | VISUAL (3, 480, 640) |
| Salida `action` | ACTION (10,) |
| Pasos de entrenamiento | 400.000 |
| Tamaño de batch | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.0 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (típicamente ResNet) con un transformer que modela secuencias de observaciones y predice fragmentos de acciones (action chunks). En lugar de emitir una acción por paso, el modelo genera un bloque de acciones futuras, lo que mitiga el problema de composición de errores propio de las políticas paso a paso y mejora la estabilidad en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.7.0 durante 400.000 pasos, con batch de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. El conjunto de datos `lucazanett/wiping_policy_bs_high_01` contiene 100 episodios, 119.041 fotogramas a 50 FPS, y una única tarea: "Wipe the white board clean.". No se documenta el número total de tokens ni la composición del dataset más allá de esas cifras, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Control robótico por imitación para la tarea de limpiar una pizarra blanca.
- Predicción de fragmentos de acción (action chunking) a partir de observaciones visuales y de estado.
- Procesamiento conjunto de dos cámaras RGB (vista trasera y vista de muñeca) a 480x640.
- Consumo de estado proprioceptivo del robot de 18 dimensiones.
- Generación de comandos de acción de 10 dimensiones compatibles con el robot `hrii_panda`.
- Integración con el ecosistema LeRobot para entrenamiento, despliegue y evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Limpieza automatizada de pizarras blancas en entornos de laboratorio o aula: la política ejecuta la tarea aprendida sobre el robot `hrii_panda` usando las dos cámaras configuradas, sin necesidad de programación explícita de trayectorias.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustes de hiperparámetros o cambios en el dataset, dado que se documentan pasos, batch, optimizador y semilla.
- Evaluación de pipelines de LeRobot: el modelo permite probar el flujo completo `lerobot-rollout` y `lerobot-train` con un caso real y un dataset público asociado.
- Generación de datos sintéticos o aumentados: al ejecutar la política sobre el robot se pueden recolectar nuevas trayectorias para ampliar el dataset de entrenamiento.
- Benchmark interno de manipulación: aunque no hay métricas publicadas, el modelo puede utilizarse como línea base local para medir tasas de éxito en la tarea de limpieza frente a nuevas políticas.
- Docencia y formación en robótica: ejemplo práctico de entrenamiento de una política de imitación con datos teleoperados y despliegue en hardware real.
- Prototipado de tareas de wiping en robots manipuladores: la arquitectura ACT y la configuración de cámaras pueden transferirse a tareas análogas (limpiar superficies, borrar pizarras, pulir) reentrenando con nuevos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet.".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 millones de parámetros y dos imágenes de 480x640, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda`, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (51,6 M) y tamaño del repositorio (0,2 GB), aunque no se indica un modelo concreto verificado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=lucazanett/act_wiping_policy_bs_high_01_c50_v07`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 50 FPS y el ejemplo de rollout usa cámaras a 30 FPS, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucazanett/act_wiping_policy_bs_high_01_c50_v07 | ACT (LeRobot) | 51.633.802 | no aplica | no disponible | Hugging Face |
| Otras políticas ACT en LeRobot Hub | ACT (LeRobot) | no disponible | no aplica | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | Diffusion Policy | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas, ya que no hay evaluación publicada. La comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política en la tarea.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de utilizarlo en producción.
- Entrenada para una única tarea ("Wipe the white board clean.") y un robot concreto (`hrii_panda`); no se espera generalización a otras tareas, robots o configuraciones de cámara sin reentrenamiento.
- Depende de la correspondencia exacta de las claves de observación (`behind_rgb`, `wrist_rgb`) y de las dimensiones de estado (18) y acción (10); cambios en el hardware o en la calibración pueden degradar el rendimiento.
- Riesgo de sobreajuste al dataset de 100 episodios y a las condiciones de iluminación, posiciones de objetos y entorno de grabación.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-15) es posterior a la fecha actual en algunos contextos; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lucazanett/act_wiping_policy_bs_high_01_c50_v07
- Dataset: https://huggingface.co/datasets/lucazanett/wiping_policy_bs_high_01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_bs_high_01
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
