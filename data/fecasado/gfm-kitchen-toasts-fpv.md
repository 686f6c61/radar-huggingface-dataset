# fecasado/gfm-kitchen-toasts-fpv

## Resumen

GFM Kitchen Toasts FPV es una política robótica de manipulación entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. El modelo, publicado por el usuario fecasado, implementa una arquitectura denominada gaze_flow_matching (flow matching guiado por mirada) y está especializado en una tarea concreta de cocina: trasladar tostadas a un plato, capturada en vídeo en primera persona (FPV) a resolución 320x240.

Con 75.248.330 parámetros y un peso de repositorio de 0,3 GB, no es un modelo de lenguaje generalista sino un policy de control motor que mapea observaciones visuales y de estado del robot a acciones de los actuadores. Su relevancia es la de los modelos robóticos de código abierto: demuestra cómo un dataset pequeño y una arquitectura de flow matching pueden producir políticas reproducibles y desplegables en robots de bajo coste como el SO-100.

La licencia Apache 2.0 permite uso comercial y modificación. El modelo se distribuye en formato safetensors y se integra en el ecosistema LeRobot para entrenamiento, evaluación y despliegue sobre hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gaze_flow_matching (política de imitación basada en flow matching con señal de mirada) |
| Parámetros totales | 75.248.330 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | fecasado/toasts-to-plate-v2-320x240 |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura gaze_flow_matching combina flow matching, una técnica generativa que aprende un campo vectorial continuo para transformar ruido en acciones, con una señal de mirada (gaze) que guía la política hacia las regiones relevantes de la escena. En lugar de predecir acciones de forma determinista, el modelo genera trayectorias de acción mediante integración de un ODE aprendido, lo que suele producir movimientos más suaves y multimodales que el comportamiento clonado clásico.

El entrenamiento se realizó con LeRobot sobre el dataset toasts-to-plate-v2-320x240, compuesto por demostraciones teleoperadas de la tarea de trasladar tostadas a un plato, capturadas a 320x240 píxeles en primera persona. No se dispone de información sobre el número exacto de episodios, tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). El modelo se entrenó desde cero con el flujo estándar de LeRobot, que escribe checkpoints en outputs/train/<repo_id>/checkpoints/.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para brazos robóticos tipo SO-100 follower a partir de observaciones visuales y de estado.
- Ejecución de tareas de pick-and-place en entornos de cocina, específicamente el traslado de tostadas a un plato.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones humanas teleoperadas.
- Flow matching generativo: produce trayectorias de acción continuas y multimodales.
- Señal de mirada: incorpora información de atención visual para focalizar la política en objetos relevantes.
- Integración con LeRobot: entrenamiento con lerobot-train y evaluación con lerobot-record.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de cocina doméstica: el modelo puede controlar un brazo robótico de bajo coste para recoger tostadas y depositarlas en un plato, una tarea repetitiva y de precisión moderada adecuada para políticas de imitación entrenadas con pocas demostraciones.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar flow matching aplicado a robótica, comparando su comportamiento frente a políticas ACT o diffusion policy sobre el mismo dataset.
- Prototipado rápido en robótica de bajo coste: al integrarse con LeRobot y el SO-100, permite validar pipelines completos de entrenamiento y despliegue en hardware asequible sin necesidad de GPUs de datacenter.
- Docencia y formación: útil en cursos de robótica y aprendizaje automático para ilustrar el ciclo completo de teleoperación, grabación de datos, entrenamiento y evaluación de una política.
- Benchmark de manipulación en primera persona: el dataset 320x240 FPV permite evaluar técnicas de percepción egocéntrica y su impacto en el control motor.
- Base para fine-tuning en tareas similares: con Apache 2.0 y pesos safetensors, puede adaptarse a otras tareas de manipulación de alimentos o pick-and-place reentrenando sobre nuevos datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 75 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,3 GB de VRAM, y en fp16 unos 0,15 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090) es suficiente; para entrenamiento se recomienda al menos 8-12 GB (RTX 3060, RTX 4070, A100 para lotes grandes).
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU para inferencia con latencia aceptable.
- Opciones de despliegue: LeRobot (lerobot-record con --policy.path), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp u Ollama, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; dependerán del hardware del robot, la frecuencia de control y la integración con el bucle de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GFM Kitchen Toasts FPV | 75,2 M | no disponible | Manipulación cocina (tostadas a plato) | Apache 2.0 | Hugging Face |
| ACT (Action Chunking Transformer) | ~50-80 M según configuración | no disponible | Imitación robótica general | MIT (LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy | ~30-100 M según configuración | no disponible | Imitación robótica general | MIT (LeRobot) | Hugging Face / LeRobot |
| SmolVLA | ~450 M | no disponible | Política visión-lenguaje-acción | Apache 2.0 | Hugging Face |

La comparación es orientativa: ACT y Diffusion Policy son arquitecturas de referencia en LeRobot, mientras que SmolVLA es un modelo visión-lenguaje-acción de mayor tamaño y propósito más general. No se dispone de cifras de rendimiento comparativas publicadas para este modelo concreto.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ha sido entrenado para la tarea de trasladar tostadas a un plato; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del entorno: el rendimiento puede degradarse ante cambios de iluminación, disposición de objetos, cámara o robot distintos a los del dataset de entrenamiento.
- Sesgos de los datos: al provenir de demostraciones teleoperadas de un único operador y entorno, hereda los sesgos de movimiento y las condiciones de ese entorno.
- Riesgo de fallo en producción: las políticas de imitación pueden fallar de forma impredecible ante situaciones fuera de distribución; se recomienda supervisión y paradas de seguridad en entornos reales.
- Sin capacidades lingüísticas ni de razonamiento: no es adecuado para tareas de texto, código o agentes conversacionales.
- Información incompleta: la model card no documenta número de episodios, métricas de éxito ni detalles de la arquitectura gaze_flow_matching, lo que dificulta la reproducibilidad.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia del dataset asociado antes de usos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fecasado/gfm-kitchen-toasts-fpv
- Dataset de entrenamiento: https://huggingface.co/datasets/fecasado/toasts-to-plate-v2-320x240
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
