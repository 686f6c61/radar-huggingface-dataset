# Juro2008/act_jenga_panel_marked

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales. Este repositorio concreto, `Juro2008/act_jenga_panel_marked`, es una política entrenada con LeRobot sobre un dataset propio (`Juro2008/so101_jenga_panel_marked`) para una tarea de manipulación con el brazo SO-101, presumiblemente relacionada con el montaje o marcado de piezas de un panel de Jenga.

El modelo no es un LLM ni un modelo de lenguaje: es una política visomotora que mapea observaciones (imágenes de cámara y estado de las articulaciones) a comandos de actuadores. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en safetensors, está pensado para ejecutarse en hardware modesto junto al robot. Su relevancia es práctica: demuestra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación en brazos robóticos de bajo coste.

La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face y en el paper de ACT (arXiv:2304.13705). No hay datos publicados de benchmarks, idiomas ni evaluación cuantitativa en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones con chunking |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice un chunk de acciones futuras a partir de la observación actual, en lugar de una sola acción. Esto reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación fina. La arquitectura combina un backbone visual (encoder de imágenes de cámara) con un transformer que fusiona observaciones y estado de las articulaciones para emitir la secuencia de comandos.

El entrenamiento se realizó con LeRobot sobre el dataset `Juro2008/so101_jenga_panel_marked`, compuesto por demostraciones teleoperadas del brazo SO-101. No se especifican en la model card el número de episodios, la composición del dataset ni si hubo aumentos de datos. El método original de ACT se entrena con supervisión directa sobre las acciones demostradas (behavior cloning), sin RLHF ni DPO, que no aplican a este dominio.

## Capacidades

- Control visomotor de un brazo robótico SO-101 a partir de observaciones de cámara y estado de articulaciones.
- Predicción de chunks de acciones para tareas de manipulación (montaje, marcado o colocación de piezas de un panel de Jenga).
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de una tarea de ensamblaje concreta: la política reproduce la secuencia de movimientos aprendida para colocar o marcar piezas del panel de Jenga con el SO-101, adecuada porque el chunking de acciones reduce la acumulación de error en secuencias finas.
- Prototipado rápido en laboratorio: sirve como punto de partida para validar el pipeline de LeRobot (grabación, entrenamiento y evaluación) antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite comparar variantes de ACT, datasets o hiperparámetros sobre una tarea reproducible y de bajo coste.
- Educación y formación en robótica: el modelo y el dataset asociado permiten demostrar el ciclo completo de teleoperación a despliegue en un brazo asequible.
- Evaluación de robustez visomotora: útil para estudiar cómo afectan cambios de iluminación, posición de cámara o fondo a una política entrenada en un entorno controlado.
- Base para fine-tuning en tareas relacionadas: al estar en formato LeRobot y con licencia Apache 2.0, puede reentrenarse con nuevos datasets de manipulación del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros en safetensors, el modelo ocupa del orden de 0,2 GB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090 o superiores; también es viable en CPU para inferencia a baja frecuencia.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA o CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_panel_marked | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible en la información | no aplica | reportado en el paper, no en esta ficha | según implementación | paper y repositorios de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | según repositorio | Hugging Face (LeRobot) |

No se dispone de datos comparativos cuantitativos en la información proporcionada.

## Limitaciones y advertencias

- Es una política específica para una tarea y un robot concretos (SO-101 y dataset `so101_jenga_panel_marked`); no generaliza a otras tareas sin reentrenamiento.
- Sensible a cambios en el entorno respecto al dataset de entrenamiento (iluminación, posición de cámara, fondo, objetos), lo que puede degradar el éxito.
- Riesgo de fallos por acumulación de error o por distribución de estados no vista durante el entrenamiento.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos ni capacidades de generación de texto, pero puede heredar sesgos de las demostraciones teleoperadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de rendimiento ni soporte.
- No hay información sobre número de episodios, evaluación ni tasa de éxito; conviene validar en el entorno real antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_panel_marked
- Dataset asociado: https://huggingface.co/datasets/Juro2008/so101_jenga_panel_marked
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
