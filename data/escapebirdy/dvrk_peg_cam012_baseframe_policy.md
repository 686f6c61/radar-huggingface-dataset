# escapebirdy/dvrk_peg_cam012_baseframe_policy

## Resumen

`escapebirdy/dvrk_peg_cam012_baseframe_policy` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en el Hub mediante la librería LeRobot. El modelo resuelve una tarea concreta de manipulación robótica: el ensartado de una clavija (peg) en un orificio sobre el simulador quirúrgico dVRK (da Vinci Research Kit), usando las vistas de cámara `cam012` y expresando las acciones en el marco de referencia base del robot. No es un modelo de lenguaje ni un modelo multimodal generalista, sino un checkpoint de imitación para robótica.

La relevancia de este tipo de checkpoint es práctica: Diffusion Policy formula el control como un proceso generativo que produce trayectorias de acción multimodales y suaves, lo que mejora el rendimiento en tareas con contacto rico como el ensartado. El modelo tiene 426.609.994 parámetros y un tamaño de repositorio de 3,4 GB, lo que lo sitúa en el rango de políticas de imitación de tamaño medio, desplegables en una GPU de consumo.

Se trata de un artefacto muy específico, con 63 descargas y sin likes, orientado a reproducir un experimento concreto de manipulación. Su interés para desarrolladores e investigadores está en servir como referencia reproducible de un pipeline LeRobot completo (dataset, entrenamiento, evaluación) más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), empaquetado con LeRobot |
| Parametros totales | 426.609.994 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos de observación-acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue el enfoque Diffusion Policy (paper arXiv:2303.04137): en lugar de predecir una acción de forma directa, aprende una distribución sobre secuencias de acciones mediante un proceso de difusión condicionado por las observaciones visuales. En inferencia, el modelo parte de ruido y aplica un proceso de eliminación iterativo para generar una trayectoria de acciones coherente y multimodal, lo que favorece la suavidad y la robustez en tareas de contacto como el ensartado de una clavija.

El entrenamiento se realizó con LeRobot sobre el dataset `escapebirdy/dvrk_peg_cam012_baseframe`, que contiene demostraciones de la tarea recogidas con las cámaras `cam012` y acciones expresadas en el marco base del robot dVRK. La model card no detalla el número de episodios, el número de tokens o muestras, la composición exacta del dataset ni si se aplicaron etapas de refinamiento posteriores; esa información no está disponible. La configuración de entrenamiento indicada en la model card es genérica de LeRobot (comando `lerobot-train` con `--policy.type`), y el ejemplo mostrado usa `act` como tipo de política, no `diffusion`, por lo que debe adaptarse al tipo correcto al reproducir el entrenamiento.

## Capacidades

- Generación de trayectorias de acción multimodales para control visuomotor continuo.
- Manipulación con contacto rico: ensartado de clavija en orificio sobre el entorno dVRK.
- Política de imitación entrenada a partir de demostraciones, sin necesidad de recompensa explícita.
- Entrada basada en observaciones de cámara (`cam012`) y estado del robot; salida de acciones en el marco base.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como checkpoint de referencia para validar un pipeline LeRobot de entrenamiento y evaluación sobre la tarea de ensartado en dVRK, comparando resultados con nuevas ejecuciones.
- Investigación en manipulación con contacto: permite estudiar cómo la formulación generativa de la política maneja la multimodalidad de trayectorias en el ensartado, un escenario clásico de contacto rico.
- Evaluación de políticas de imitación en simulación quirúrgica: el modelo puede ejecutarse con `lerobot-record` sobre un robot `so100_follower` u homólogo para medir tasas de éxito en episodios controlados.
- Base para fine-tuning en tareas relacionadas: al ser un checkpoint apache-2.0 de tamaño medio, puede reentrenarse con nuevos datasets de ensartado o de manipulación fina con variaciones de cámara o de marco de referencia.
- Docencia y formación en robótica de imitación: permite mostrar de extremo a extremo el flujo dataset-entrenamiento-inferencia de LeRobot con un caso concreto y reproducible.
- Referencia para benchmarking interno: útil como línea base frente a políticas ACT u otras variantes en la misma tarea, siempre que se evalúe con el mismo protocolo y número de episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 426,6 M de parámetros en safetensors, el peso en precisión completa ronda 1,7 GB, y en fp16/bf16 aproximadamente 0,85 GB, más el coste de las iteraciones de difusión y del codificador visual.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU de consumo con 8-12 GB de VRAM debería ser suficiente para inferencia; para entrenamiento se recomienda al menos 16-24 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, aunque no hay confirmación oficial del autor.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte de `--policy.path` para checkpoints locales o del Hub. No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| escapebirdy/dvrk_peg_cam012_baseframe_policy | 426,6 M | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT de LeRobot | no disponible | no aplica | no disponible | según checkpoint | Hugging Face (LeRobot) |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | según checkpoint | Hugging Face (LeRobot) |

No se dispone de datos numéricos comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado para una única tarea (ensartado de clavija en dVRK) con una configuración concreta de cámaras (`cam012`) y marco base; no generaliza a otras tareas sin reentrenamiento.
- Sin métricas publicadas de éxito ni de robustez, por lo que no es posible evaluar su calidad en producción a partir de la información disponible.
- Riesgo de sobreajuste al dataset de demostraciones y a las condiciones de iluminación, posiciones y variaciones presentes en él.
- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones y no tiene capacidades multilingües ni de razonamiento simbólico.
- La model card es genérica y no documenta el número de episodios, la composición del dataset ni hiperparámetros; la reproducibilidad exacta no está garantizada.
- El ejemplo de entrenamiento de la model card usa `--policy.type=act`, lo que puede inducir a error si se intenta reproducir la política de difusión; debe verificarse el tipo correcto.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Escaso respaldo de la comunidad (63 descargas, 0 likes): no hay validación externa ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/dvrk_peg_cam012_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/dvrk_peg_cam012_baseframe
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
