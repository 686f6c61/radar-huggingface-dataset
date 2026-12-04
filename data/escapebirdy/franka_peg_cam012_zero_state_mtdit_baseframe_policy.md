# escapebirdy/franka_peg_cam012_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_cam012_zero_state_mtdit_baseframe_policy` es una política de control robótico entrenada con LeRobot y publicada por el usuario escapebirdy en Hugging Face. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que aprende a ejecutar una tarea de manipulación concreta, en este caso el ensartado de una clavija (peg) con un robot Franka, a partir de demostraciones teleoperadas. La arquitectura declarada es `multi_task_dit`, un transformer de difusión (DiT) orientado a políticas multi-tarea, con 277,4 millones de parámetros en formato safetensors.

El modelo se ha entrenado sobre el dataset `escapebirdy/franka_peg_cam012_baseframe` y está pensado para ejecutarse mediante el stack LeRobot, que gestiona tanto el entrenamiento como la inferencia sobre robots reales (por ejemplo, brazos SO-100 o Franka). La nomenclatura del identificador indica detalles operativos relevantes: cámaras 0, 1 y 2 (`cam012`), condición de estado cero (`zero_state`, probablemente ausencia de información de estado del robot en la entrada) y sistema de referencia de la base (`baseframe`) para las observaciones y acciones.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de aprendizaje por imitación con LeRobot sobre una tarea de precisión (peg-in-hole), y como punto de partida para quien quiera reentrenar o adaptar una política DiT multi-tarea en un Franka. La licencia Apache 2.0 permite reutilización comercial, aunque el rendimiento real depende fuertemente del dataset y del entorno físico de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para políticas, variante `multi_task_dit` |
| Parametros totales | 277.355.274 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

La política se basa en un transformer de difusión (`multi_task_dit`) que genera secuencias de acciones condicionadas por observaciones visuales de tres cámaras (`cam012`) y, presumiblemente, por el estado del robot. El sufijo `zero_state` sugiere que el estado proprioceptivo se ha anulado o no se utiliza como entrada, de modo que la política depende principalmente de la percepción visual y del marco de referencia de la base (`baseframe`) para definir el espacio de acciones. El entrenamiento se ha realizado con LeRobot sobre el dataset `franka_peg_cam012_baseframe`, compuesto por episodios de demostración de la tarea de ensartado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el número de episodios, ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste fino posterior. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), más allá del uso de difusión para modelar la distribución de acciones, habitual en políticas modernas de imitación.

## Capacidades

- Control robótico de manipulación: genera acciones de articulaciones o del efector final para ejecutar la tarea de inserción de una clavija (peg-in-hole) con un Franka.
- Política multi-tarea: la arquitectura `multi_task_dit` está diseñada para condicionarse a distintas tareas, aunque el checkpoint publicado se ha entrenado específicamente sobre el dataset de peg con cámaras 0, 1 y 2.
- Percepción visual multi-cámara: consume observaciones de tres cámaras simultáneamente.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas, sin refuerzo explícito documentado.
- Integración con LeRobot: compatible con `lerobot-train` y `lerobot-record` para reentrenamiento y evaluación en robot real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como checkpoint de referencia para reproducir o comparar pipelines de entrenamiento con LeRobot sobre tareas de precisión como peg-in-hole.
- Benchmark de políticas DiT: evaluar el rendimiento de una política de difusión multi-tarea frente a alternativas como ACT o Diffusion Policy en el mismo dataset y robot.
- Punto de partida para fine-tuning: reentrenar la política sobre un dataset propio de una tarea similar (inserción, ensamblaje) partiendo de estos pesos y adaptando el número de cámaras o el espacio de acciones.
- Validación de entornos simulados: usar la política como referencia para calibrar simuladores de Franka y comparar la brecha sim-to-real antes de desplegar en hardware.
- Automatización de tareas de ensamblaje en laboratorio: ejecutar la tarea de inserción de clavijas en un Franka real dentro de un entorno controlado, con supervisión humana.
- Docencia y formación: ilustrar un flujo completo de entrenamiento, evaluación y despliegue de una política robótica con herramientas open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 277,4 M de parámetros en safetensors (aproximadamente 1,1 GB en fp32), la inferencia requiere del orden de 2 a 4 GB de VRAM, incluyendo buffers de activaciones y observaciones de tres cámaras.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; se recomienda RTX 3090, RTX 4090, A100 o H100 para entrenamiento y evaluación a mayor velocidad.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con backend PyTorch sobre CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La latencia vendrá determinada por el bucle de control del robot y el coste de los pasos de difusión, no documentados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka_peg_cam012_zero_state_mtdit_baseframe_policy | 277,4 M | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| ACT (Action Chunking Transformer) | variable según configuración | no aplica | no disponible en esta ficha | MIT (implementación LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy | variable según configuración | no aplica | no disponible en esta ficha | MIT (implementación original) | Repositorios académicos |
| VQ-BeT / otros policies de LeRobot | variable | no aplica | no disponible en esta ficha | MIT / Apache 2.0 según implementación | Hugging Face / LeRobot |

La comparación cuantitativa no está disponible: no se han publicado métricas de éxito ni comparaciones directas con ACT o Diffusion Policy sobre el mismo dataset.

## Limitaciones y advertencias

- Especialización estrecha: entrenada exclusivamente para la tarea de peg con un Franka y las cámaras 0, 1 y 2; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del dataset: el rendimiento está condicionado por la calidad y variabilidad de `escapebirdy/franka_peg_cam012_baseframe`, cuyas características no se documentan.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero sí posibles sesgos de distribución en las demostraciones (posiciones iniciales, iluminación, fondo).
- Riesgo de fallo en entornos distintos: cambios en la cámara, la iluminación o la posición de la base pueden degradar la política; el sufijo `baseframe` implica una dependencia del sistema de referencia.
- Ausencia de métricas publicadas: no hay tasas de éxito ni curvas de aprendizaje, lo que dificulta evaluar su fiabilidad antes de desplegarla.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar la procedencia del dataset asociado.
- Requiere supervisión en producción: al ser una política de imitación sin mecanismos de seguridad documentados, su uso en robots reales debe hacerse con límites de par, paradas de emergencia y validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam012_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
