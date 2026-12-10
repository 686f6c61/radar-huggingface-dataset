# kavin734/twohandedsortv4_act

## Resumen

`kavin734/twohandedsortv4_act` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el paper arXiv 2304.13705. El modelo ha sido entrenado y subido al Hub mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. Su propósito es controlar un robot manipulador (aparentemente un seguidor SO-100/SO-101, a juzgar por los comandos de ejemplo de la model card) para realizar una tarea de clasificación con dos manos, a partir del dataset `kavin734/twohandedsortv4`.

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo cuenta con 51.689.104 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB, lo que lo hace ligero y desplegable en hardware de consumo.

Es relevante ahora porque ejemplifica el flujo actual de robótica open source basada en aprendizaje por imitación: datasets teleoperados, entrenamiento reproducible con LeRobot y políticas pequeñas que pueden ejecutarse en tiempo real sobre GPUs modestas. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación más allá de la plantilla estándar de LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones con chunking |
| Parámetros totales | 51.689.104 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones visuales y estados proprioceptivos por paso) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación (imitation learning) que combina un backbone transformer con un esquema de predicción por chunks: en lugar de predecir una sola acción por paso, el modelo genera una secuencia corta de acciones futuras, lo que mitiga el error compounding típico de las políticas paso a paso. La arquitectura habitual de ACT incluye un codificador visual (típicamente ResNet) que procesa las imágenes de las cámaras, un codificador de estado proprioceptivo y un decodificador transformer que produce el chunk de acciones. El paper original introduce además una técnica de temporal ensembling para suavizar las predicciones entre chunks consecutivos.

El entrenamiento se realizó con LeRobot sobre el dataset `kavin734/twohandedsortv4`, compuesto por demostraciones teleoperadas de una tarea de clasificación con dos manos. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens de entrenamiento (concepto no aplicable en este dominio) ni sobre el uso de RLHF o DPO, que no forman parte del pipeline de ACT. Tampoco se documentan innovaciones adicionales más allá de las propias del método original.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para un robot seguidor (SO-100/SO-101 según los ejemplos de la model card) a partir de observaciones visuales y de estado.
- Predicción por chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la estabilidad del control.
- Aprendizaje por imitación a partir de demostraciones teleoperadas: reproduce la tarea de clasificación con dos manos para la que fue entrenado.
- Ejecución en tiempo real: el tamaño reducido (51,7 M de parámetros) permite inferencia de baja latencia en GPU de consumo.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo; es un modelo estrictamente de robótica.

## Casos de uso

- Clasificación automatizada de objetos con dos brazos: el modelo ejecuta la tarea de sorting para la que fue entrenado, recogiendo y colocando objetos en sus destinos correspondientes mediante el robot seguidor SO-100/SO-101.
- Reproducción de demostraciones teleoperadas en entornos de laboratorio: sirve como punto de partida para validar pipelines de imitación antes de escalar a tareas más complejas.
- Prototipado rápido de políticas robóticas: con 51,7 M de parámetros y 0,2 GB de pesos, permite iterar en una estación de trabajo con GPU de consumo sin infraestructura dedicada.
- Docencia y formación en robótica de imitación: útil para ilustrar el flujo completo de LeRobot (dataset, entrenamiento, evaluación) con un caso concreto y reproducible.
- Benchmark interno de referencia: puede emplearse como línea base de ACT en tareas de sorting de dos manos para comparar con nuevas políticas entrenadas sobre el mismo dataset.
- Evaluación de hardware de manipulación: al ser una política ligera, permite medir latencia y throughput de inferencia en distintas GPUs antes de comprometer hardware más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros, más el coste del codificador visual y de los buffers de entrada; en la práctica, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100); para inferencia en tiempo real de un robot, una RTX 4090 o superior ofrece margen amplio, aunque una GPU de gama media es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en algunas integradas con soporte adecuado.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch/CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/twohandedsortv4_act | 51,7 M | no aplica | sin benchmarks publicados | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable (típicamente decenas de millones) | no aplica | dependiente del dataset | apache-2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | dependiente del dataset | apache-2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho sin validación externa: cero descargas y cero likes en el momento de la consulta, sin benchmarks ni métricas de éxito publicadas.
- Especialización estrecha: solo reproduce la tarea de sorting con dos manos del dataset `kavin734/twohandedsortv4`; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dependencia del dataset de entrenamiento: la calidad y diversidad de las demostraciones teleoperadas condicionan directamente el comportamiento; no se documenta su composición.
- Riesgo de sobreajuste al entorno: cambios de iluminación, posición de cámara u objetos distintos a los del dataset pueden degradar el rendimiento.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo de control físico, los fallos pueden tener consecuencias materiales (colisiones, caídas de objetos).
- Licencia apache-2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Sin documentación de cuantización ni de despliegue en producción más allá del flujo estándar de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/twohandedsortv4_act
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/twohandedsortv4
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv 2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
