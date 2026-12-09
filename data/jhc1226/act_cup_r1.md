# JHC1226/act_cup_r1

## Resumen

`act_cup_r1` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el artículo arXiv 2304.13705. El modelo ha sido entrenado y subido al Hub mediante LeRobot, la librería de robótica de Hugging Face, por el usuario JHC1226. Su propósito es controlar un brazo robótico para ejecutar una tarea concreta de manipulación (aparentemente recoger o manipular una taza, a juzgar por el nombre del dataset `cup_r1`), aprendiendo a partir de datos de teleoperación.

ACT es una técnica de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo tiene 51.673.736 parámetros (unos 51,7 millones) en formato safetensors, un tamaño muy contenido que refleja su naturaleza de política especializada y no de modelo de lenguaje general.

Es relevante como ejemplo práctico del ecosistema LeRobot: muestra cómo un modelo pequeño, entrenado con datos propios, puede desplegarse para control robótico de bajo coste. No obstante, se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación más allá de la plantilla estándar de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para aprendizaje por imitación (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política robótica; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador visual y un transformer que predice chunks de acciones, es decir, secuencias de posiciones articulares o comandos de control para varios pasos futuros de una vez. Esta predicción por chunks mitiga el problema de acumulación de errores típico de las políticas que actúan paso a paso y permite comportamientos más suaves y coordinados.

El entrenamiento se realiza sobre datos de teleoperación recogidos con LeRobot y almacenados en el dataset `JHC1226/cup_r1`. La model card no detalla el número de episodios, la composición del dataset, la resolución de las cámaras ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta el uso de RLHF, DPO ni ningún proceso de ajuste posterior; ACT es puramente aprendizaje supervisado por imitación. No hay información sobre innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el paper.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para un brazo robótico (la model card menciona el robot `so100_follower` en el ejemplo de evaluación).
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales.
- Aprendizaje por imitación a partir de teleoperación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Integración con LeRobot: compatible con los comandos `lerobot-train` y `lerobot-record` para entrenamiento y evaluación.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es una política robótica, no un modelo de lenguaje.
- No dispone de visión generativa ni audio; la percepción visual, si existe, se limita a la codificación de imágenes de entrada para producir acciones.

## Casos de uso

- Recogida automatizada de objetos en línea de montaje: el modelo puede ejecutar la tarea de manipulación de una taza para la que fue entrenado, integrándose en una celda robotizada de bajo coste con un brazo SO-100.
- Prototipado de políticas de imitación en investigación: sirve como punto de partida para reproducir el flujo de entrenamiento de ACT con LeRobot y comparar hiperparámetros o datasets propios.
- Docencia y formación en robótica: al tener solo 51,7 millones de parámetros y licencia Apache 2.0, es adecuado para prácticas de aprendizaje por imitación en laboratorios con hardware asequible.
- Evaluación de pipelines de teleoperación: el comando `lerobot-record` permite grabar episodios de evaluación y medir la tasa de éxito de la política en el robot real.
- Base para fine-tuning en tareas similares: se puede reentrenar con un dataset propio de otra tarea de manipulación, reutilizando la arquitectura ACT.
- Demostraciones de robótica open source: su licencia permisiva y su tamaño reducido facilitan incluirlo en repositorios educativos o demos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros en safetensors (0,2 GB de repositorio), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, incluidas RTX 3060, RTX 4060, RTX 4090; también es viable en CPU para pruebas, aunque la latencia será mayor.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JHC1226/act_cup_r1` | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no aplica | tasas de éxito reportadas en el paper, no comparables directamente | no disponible | código y pesos de referencia en el repositorio del paper |
| Políticas Diffusion Policy | no disponible | no aplica | no disponible | no disponible | implementaciones open source en robótica |
| Políticas VLA tipo OpenVLA | miles de millones | sí (texto) | benchmarks publicados en su model card | licenses variables | Hugging Face |

La comparación con modelos de lenguaje no es pertinente: ACT es una política de control, no un modelo generativo de texto. Frente a otras políticas de imitación, la principal diferencia es su tamaño reducido y su integración nativa con LeRobot.

## Limitaciones y advertencias

- Especialización extrema: solo ejecuta la tarea para la que fue entrenado (`cup_r1`); no generaliza a otras tareas ni objetos sin reentrenamiento.
- Sin datos de rendimiento: no hay tasas de éxito ni métricas publicadas, por lo que no se puede evaluar su fiabilidad en producción.
- Dependencia del dataset: la calidad y diversidad de `JHC1226/cup_r1` condicionan el comportamiento; no se documenta su composición.
- Sin información sobre sesgos: al ser un modelo robótico no se aplican sesgos lingüísticos, pero sí posibles sesgos de recogida de datos (iluminación, posiciones, operador).
- Riesgo de fallo físico: en un robot real, una política poco validada puede provocar colisiones o daños; se recomienda supervisión y límites de seguridad.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Idiomas: no aplica; no procesa texto.
- Cero adopción: sin descargas ni likes, no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JHC1226/act_cup_r1
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas de imitación: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/JHC1226/cup_r1
