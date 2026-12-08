# mariofromars/dp_block_drawer_v1

## Resumen

`dp_block_drawer_v1` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en Hugging Face por el usuario `mariofromars`. No es un modelo de lenguaje: es un modelo de robótica que trata el control motor como un proceso generativo de difusión, produciendo trayectorias de acción multimodales y suaves, lo que resulta especialmente útil en tareas de manipulación con contacto físico rico (contact-rich manipulation).

El modelo se ha entrenado y publicado mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. El nombre del checkpoint (`block_drawer`) y el dataset asociado (`so101_block_drawer_v1`) sugieren una tarea concreta de manipulación sobre un robot SO-101 (variante del SO-100), consistente en interactuar con un bloque y un cajón. El repositorio ocupa 0,3 GB y contiene pesos en formato safetensors con 78.027.428 parámetros.

Su relevancia es acotada pero práctica: sirve como referencia reproducible de un pipeline completo de entrenamiento y evaluación de Diffusion Policy con LeRobot sobre un robot de bajo coste. No debe confundirse con un modelo fundacional de robótica; es una política especializada en una única tarea, con licencia Apache 2.0 y descargas nulas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora basada en difusión, condicionada por observaciones) |
| Parametros totales | 78.027.428 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el horizonte de acción lo define la configuración de Diffusion Policy) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La arquitectura sigue el planteamiento de Diffusion Policy (paper arXiv:2303.04137): en lugar de predecir directamente una acción, el modelo aprende a generar secuencias de acciones mediante un proceso de difusión condicionado por observaciones visuales y de estado del robot. Esto permite representar distribuciones multimodales de comportamiento y producir trayectorias suaves, lo que mejora el rendimiento en tareas que requieren contacto preciso.

El entrenamiento se ha realizado con LeRobot mediante aprendizaje por imitación a partir del dataset `mariofromars/so101_block_drawer_v1`. No se dispone de información sobre el número de episodios, la composición exacta del dataset, la resolución de las cámaras ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco hay datos sobre RLHF, DPO ni decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Generación de trayectorias de acción multimodales para control visuomotor.
- Manipulación con contacto físico rico (agarre, empuje, interacción con objetos y mecanismos como un cajón).
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución de una tarea específica (bloque y cajón) sobre la plataforma SO-101.
- Integración con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de un pipeline de Diffusion Policy: sirve como ejemplo completo de entrenamiento y evaluación con LeRobot, útil para quien quiera replicar el flujo en su propio robot.
- Manipulación de objetos en laboratorio: el modelo puede ejecutar la tarea de bloque y cajón sobre un SO-101 para validar hardware y calibración antes de escalar a tareas más complejas.
- Benchmark interno de aprendizaje por imitación: comparar el rendimiento de Diffusion Policy frente a otras políticas (ACT, etc.) sobre la misma tarea y dataset.
- Docencia y formación en robótica: ejemplo didáctico de entrenamiento de políticas visuomotoras con datos de demostración y evaluación por episodios.
- Prototipado de tareas de contacto: la naturaleza generativa del modelo lo hace adecuado para experimentar con manipulación que requiere precisión y suavidad en la trayectoria.
- Base para fine-tuning: punto de partida para adaptar la política a variantes de la misma tarea (distintos objetos o posiciones) con un dataset propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 78 millones de parámetros, la inferencia cabe holgadamente en GPUs de consumo, pero el requisito real depende de las cámaras y del preprocesado de observaciones.
- GPU recomendadas: no disponible; LeRobot permite entrenamiento e inferencia en CUDA (`--policy.device=cuda`), y por tamaño del modelo una RTX 4090 o incluso GPUs de gama media serían suficientes.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (78 M de parámetros), aunque el cuello de botella puede estar en las cámaras y la latencia del bucle de control.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con robots SO-100/SO-101.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp_block_drawer_v1 | 78.027.428 | no aplica | Manipulación bloque/cajón en SO-101 | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT en LeRobot | no disponible | no aplica | Aprendizaje por imitación genérico | Apache 2.0 (LeRobot) | Hugging Face |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | Manipulación con contacto | Apache 2.0 (LeRobot) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea y plataforma (SO-101, bloque y cajón); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Sin datos publicados sobre sesgos, tasa de éxito o robustez ante variaciones de iluminación, posición de objetos o calibración del robot.
- Riesgo de fallo en producción si el entorno difiere del dataset de entrenamiento; se recomienda evaluación exhaustiva antes de uso real.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento del modelo en entornos reales.
- Descargas y likes nulos en el momento de la consulta; sin validación comunitaria conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariofromars/dp_block_drawer_v1
- Dataset asociado: https://huggingface.co/datasets/mariofromars/so101_block_drawer_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
