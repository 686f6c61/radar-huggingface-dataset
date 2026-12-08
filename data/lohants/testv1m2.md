# LohanTS/TestV1M2

## Resumen

TestV1M2 es una política de robótica entrenada con el método ACT (Action Chunking with Transformers), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido desarrollado por el usuario LohanTS y publicado en Hugging Face mediante la librería LeRobot de Hugging Face, que facilita el entrenamiento y despliegue de políticas robóticas a partir de datos de teleoperación.

El modelo resuelve el problema del control robótico de precisión a partir de demostraciones humanas: en lugar de generar una acción por paso, ACT predice un chunk de acciones futuras, lo que reduce el error acumulado y mejora la estabilidad en tareas de manipulación. Con 51.668.614 parámetros, es un modelo compacto que puede ejecutarse en hardware modesto y desplegarse en robots de bajo coste como el SO-100.

Es relevante ahora porque forma parte del ecosistema LeRobot, que está democratizando el acceso a políticas robóticas open source con licencia Apache 2.0. Este modelo concreto parece ser una prueba de entrenamiento (TestV1M2) sobre el dataset TestV1 del mismo autor, por lo que su valor es principalmente como ejemplo reproducible del flujo de trabajo de LeRobot más que como política lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuración de observación y chunk size) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice chunks de acciones (secuencias cortas de acciones futuras) en lugar de una única acción por paso de tiempo. La arquitectura combina un codificador visual (típicamente ResNet) para procesar las observaciones de cámara con un transformer que modela la secuencia de acciones, e incorpora una técnica de "temporal ensembling" que promedia predicciones solapadas para suavizar la ejecución. El paper original (arXiv:2304.13705) reporta altas tasas de éxito en tareas de manipulación con datos de teleoperación.

El entrenamiento se realizó con LeRobot sobre el dataset LohanTS/TestV1, que contiene episodios de teleoperación. No se dispone de información sobre el número de episodios, la composición del dataset, el número de tokens de entrenamiento (no aplica en el sentido de LLM) ni si se aplicaron técnicas de RLHF o DPO, ya que ACT es un método de imitación supervisada. El nombre "TestV1M2" sugiere que se trata de una ejecución de prueba del pipeline de entrenamiento más que de un modelo final optimizado.

## Capacidades

- Control robótico por imitación: predice chunks de acciones a partir de observaciones visuales y de estado del robot.
- Manipulación de precisión: adecuado para tareas como agarre, colocación y ensamblaje simple, según el paper de ACT.
- Ejecución en robots de bajo coste: compatible con el ecosistema LeRobot y con robots tipo SO-100 (so100_follower).
- Aprendizaje a partir de teleoperación: se entrena con datasets de demostraciones humanas.
- Inferencia en tiempo real: el tamaño compacto (51,7 M de parámetros) permite ejecución en GPU de consumo e incluso CPU para ciertas configuraciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general ni audio; la visión se limita a las cámaras de observación del robot.

## Casos de uso

- Manipulación robótica de laboratorio: usar el modelo como política de referencia para reproducir el flujo de entrenamiento de LeRobot con el dataset TestV1 y validar la pipeline antes de entrenar políticas reales.
- Prototipado de robots de bajo coste: desplegar sobre un SO-100 con `lerobot-record` para evaluar la calidad de las políticas ACT en tareas de pick-and-place.
- Educación e investigación: servir como ejemplo didáctico de aprendizaje por imitación con transformers, dado su tamaño reducido y su integración con LeRobot.
- Benchmark interno de datasets: comparar el rendimiento de distintas versiones del dataset TestV1 entrenando políticas ACT con la misma configuración y midiendo tasas de éxito.
- Validación de infraestructura: probar pipelines de entrenamiento distribuido, logging con W&B y gestión de checkpoints en el Hub de Hugging Face antes de escalar a modelos mayores.
- Reproducibilidad de experimentos: al estar publicado con licencia Apache 2.0 y pesos en safetensors, permite reproducir exactamente el entrenamiento y la evaluación documentados en la model card.
- Base para fine-tuning: partir de estos pesos para adaptar la política a una tarea concreta con un dataset propio, aprovechando que ACT converge con relativamente pocos episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,7 M de parámetros ≈ 207 MB de pesos) más el codificador visual y los buffers de observación; en la práctica, menos de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte para CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el tamaño del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LohanTS/TestV1M2 (ACT) | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | ~80 M (según configuración) | no aplica | altas tasas de éxito en manipulación | MIT (código de referencia) | GitHub |
| Diffusion Policy | variable (decenas de M) | no aplica | competitivo en manipulación | MIT | GitHub |
| VQ-BeT | variable | no aplica | competitivo en manipulación | MIT | GitHub |

La comparación cuantitativa no está disponible porque este modelo no publica métricas. A nivel cualitativo, ACT destaca por su simplicidad y su buen rendimiento con datos de teleoperación, mientras que Diffusion Policy y VQ-BeT son alternativas que pueden superar a ACT en tareas multimodales complejas a costa de mayor complejidad computacional.

## Limitaciones y advertencias

- Modelo de prueba: el nombre TestV1M2 y la ausencia de métricas sugieren que no está validado para producción; no debe usarse en robots reales sin evaluación previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su tasa de éxito ni de su robustez ante variaciones de iluminación, posición de objetos o ruido sensorial.
- Dependencia del dataset: al entrenarse solo con LohanTS/TestV1, generaliza mal fuera de la distribución de esa tarea y ese robot.
- Sin capacidades de lenguaje: no procesa instrucciones en lenguaje natural ni mantiene conversaciones; cualquier uso como asistente es inviable.
- Riesgo de sobreajuste: con 51,7 M de parámetros y un dataset presumiblemente pequeño, es probable el sobreajuste a las trayectorias de demostración.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset TestV1 por separado.
- Sin información sobre sesgos: no se documentan sesgos de comportamiento, pero al ser un modelo de imitación hereda los sesgos de las demostraciones humanas.
- Sin cuantizaciones publicadas: no hay versiones GGUF, ONNX ni INT8 listas para usar; habría que generarlas manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LohanTS/TestV1M2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/LohanTS/TestV1
