# JHC1226/act_cup_r3

## Resumen

`act_cup_r3` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método publicado en 2023 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado y publicado el usuario JHC1226 en el Hub de Hugging Face mediante LeRobot, la librería de robótica de Hugging Face, y está asociado al dataset `JHC1226/cup_r3`, presumiblemente una colección de demostraciones de teleoperación sobre una tarea con una taza.

No se trata de un modelo de lenguaje: es un controlador visuomotor compacto de unos 51,7 millones de parámetros (según los pesos en safetensors) que mapea observaciones visuales y de estado del robot a comandos de acción. Su relevancia es práctica y acotada: sirve como ejemplo reproducible de entrenamiento de políticas robóticas con LeRobot y como base para replicar la tarea concreta del dataset, no como modelo de propósito general.

La ficha se limita a lo que puede inferirse de la información publicada (tags, model card y pesos); el autor no documenta arquitectura detallada, datos de entrenamiento ni resultados, por lo que muchos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política visuomotora de aprendizaje por imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria / pipeline | lerobot / robotics |
| Dataset de entrenamiento | JHC1226/cup_r3 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT combina un codificador visual (típicamente ResNet preentrenado) con un transformer encoder-decoder que genera un chunk de acciones futuras a partir de las observaciones. La innovación central del método es predecir secuencias de acciones (chunks) en lugar de una acción por paso, lo que reduce el error de acumulación y mejora la estabilidad del control; además, el paper original introduce el *temporal ensembling*, que agrega predicciones solapadas de chunks consecutivos para suavizar la ejecución.

En este caso concreto no hay información pública sobre el número de episodios de teleoperación, la composición del dataset `cup_r3`, la resolución de las cámaras, la frecuencia de control ni si se aplicaron aumentos de datos. La model card solo indica que la política se entrenó con LeRobot y remite a la guía de entrenamiento (`lerobot-train --policy.type=act`). No se documenta RLHF, DPO ni ningún otro ajuste posterior.

## Capacidades

- Control visuomotor por imitación: genera comandos de acción para un robot a partir de observaciones de cámara y estado de las articulaciones.
- Predicción por chunks de acción, lo que permite movimientos más coherentes que el control paso a paso.
- Entrenamiento y evaluación reproducibles con el ecosistema LeRobot (comandos `lerobot-train` y `lerobot-record`).
- Integración con robots tipo SO-100 follower, según el ejemplo de evaluación de la model card.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No se documenta modo de razonamiento, audio ni ninguna capacidad especial adicional.

## Casos de uso

- Replicación de la tarea de manipulación de la taza: cargar la política con `--policy.path=JHC1226/act_cup_r3` y ejecutar episodios de evaluación con `lerobot-record` sobre un SO-100 follower para comprobar el comportamiento aprendido.
- Punto de partida para fine-tuning: usar los pesos como inicialización y reentrenar con un dataset propio de la misma tarea para adaptar la política a otra mesa, iluminación o posición de cámara.
- Docencia y formación en aprendizaje por imitación: el modelo y su dataset asociado sirven como ejemplo completo y ligero (0,2 GB) para explicar el flujo teleoperación-entrenamiento-despliegue en robótica.
- Benchmark interno de infraestructura: al ser un modelo pequeño, es útil para medir latencia de inferencia y throughput de un pipeline LeRobot antes de escalar a políticas mayores.
- Pruebas de integración continua en robótica: validar que un cambio en el entorno de simulación o en el código de control no rompe la carga del checkpoint ni la interfaz de observaciones.
- Base para experimentos de *temporal ensembling*: comparar la ejecución con y sin agregación de chunks para estudiar la suavidad del control en una tarea concreta y acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 51,7 millones de parámetros; en la práctica, el consumo lo dominan el codificador visual y los buffers de observación, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); para entrenamiento conviene al menos 8-12 GB de VRAM según el tamano de lote y la resolución de las cámaras.
- Cabe holgadamente en GPU consumer e incluso podría ejecutarse en CPU para inferencia de baja frecuencia, aunque no se documenta latencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es el flujo oficial; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JHC1226/act_cup_r3 | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT de referencia en LeRobot | variable | no aplica | no disponible | apache-2.0 | Hugging Face |
| Diffusion Policy (alternativa de imitación) | variable | no aplica | no disponible | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada; la comparación se limita a categoria (aprendizaje por imitación para robótica), licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado para una única tarea (manipulación de una taza) y un único montaje; no generaliza a otras tareas sin reentrenamiento.
- Sin documentación de sesgos, pero cualquier política de imitación hereda los sesgos y la distribución de las demostraciones de teleoperación del dataset `cup_r3`.
- Riesgo de fallo fuera de distribución: cambios de iluminación, fondo, posición de cámara o del objeto pueden degradar el comportamiento sin aviso.
- No hay métricas publicadas de tasa de éxito, por lo que no puede evaluarse su fiabilidad en producción.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación por terceros.
- No apto para aplicaciones de seguridad crítica sin validación exhaustiva en el entorno real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JHC1226/act_cup_r3
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: https://huggingface.co/datasets/JHC1226/cup_r3
