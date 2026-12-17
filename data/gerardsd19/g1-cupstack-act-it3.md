# GerardSD19/g1-cupstack-act-it3

## Resumen

`g1-cupstack-act-it3` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario GerardSD19 en Hugging Face Hub y entrenada con el framework LeRobot. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica que mejora la estabilidad y la tasa de éxito en tareas de manipulación aprendidas a partir de datos de teleoperación.

El checkpoint contiene 51.673.736 parámetros (aproximadamente 51,7 M) almacenados en formato safetensors, con un tamaño de repositorio de 0,2 GB. Está asociado al dataset `GerardSD19/g1-cupstack-it3`, lo que sugiere que fue entrenado para una tarea concreta de apilamiento de tazas (cup stacking) sobre una plataforma robótica denominada g1. El pipeline declarado es `robotics` y la licencia es Apache 2.0.

Su relevancia es acotada: no es un modelo de propósito general sino una política especializada para un entorno y una tarea específicos. Resulta útil como ejemplo reproducible de un flujo completo de entrenamiento e inferencia con LeRobot, y como punto de partida para quien quiera adaptar ACT a una tarea de manipulación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.673.736 (≈ 51,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; opera sobre observaciones e historial de acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación descrito en el paper arXiv:2304.13705. La política combina un backbone de visión (codificador de imágenes de las observaciones) con un transformer que actúa como decodificador de una secuencia de acciones. En lugar de predecir una única acción por paso, el modelo genera un chunk de k acciones futuras, lo que reduce el error de acumulación y suaviza el comportamiento en tareas de manipulación de precisión.

El entrenamiento se realizó con LeRobot sobre el dataset `GerardSD19/g1-cupstack-it3`, compuesto presumiblemente por episodios de teleoperación de la tarea de apilamiento de tazas. No se dispone de información sobre el número de episodios, el número de tokens o frames, la composición exacta del dataset ni sobre si se aplicó algún tipo de ajuste posterior (RLHF, DPO u otro). Tampoco se documentan innovaciones adicionales más allá del propio mecanismo de action chunking.

## Capacidades

- Predicción de acciones robóticas en forma de chunks para control de manipuladores.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones visuales mediante codificador de imágenes.
- Ejecución de una tarea específica de apilamiento de tazas (cup stacking) sobre la plataforma g1.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) e inferencia/evaluación (`lerobot-record`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Apilamiento de tazas en laboratorio: el modelo ejecuta la política entrenada sobre la plataforma g1 para completar la tarea de cup stacking, sirviendo como referencia de éxito en un entorno controlado.
- Reproducción de experimentos de imitación: investigadores pueden cargar el checkpoint con `lerobot-record` y evaluar la tasa de éxito sobre el dataset de evaluación, comparando con sus propias políticas.
- Punto de partida para fine-tuning: el checkpoint puede reentrenarse con `lerobot-train` sobre un dataset propio de una tarea similar, aprovechando los 51,7 M de parámetros como inicialización.
- Docencia y formación en robótica: sirve como ejemplo completo y reproducible del flujo LeRobot (dataset, entrenamiento, checkpoint, evaluación) para cursos o talleres.
- Benchmark interno de políticas ACT: al ser un checkpoint público con licencia permisiva, puede usarse como línea base en comparativas internas de políticas de manipulación.
- Integración en pipelines de evaluación automatizada: el modelo puede invocarse desde scripts que registren episodios y métricas de éxito, facilitando la evaluación continua de políticas robóticas.
- Prototipado de control por chunks: desarrolladores que quieran validar el mecanismo de action chunking en su propio robot pueden inspeccionar y adaptar este checkpoint como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del checkpoint (0,2 GB en safetensors, ≈ 51,7 M de parámetros), la inferencia en fp32 ocuparía del orden de 200 MB de pesos, más el coste del codificador visual y los buffers de observación.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `--policy.device=cuda`, por lo que se espera ejecución en GPU NVIDIA, pero no se especifica modelo mínimo.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs consumer con CUDA (por el reducido tamaño del checkpoint), aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento, `lerobot-record` para inferencia/evaluación). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g1-cupstack-act-it3 | ≈ 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face Hub (GerardSD19) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | no disponible | variable | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | no disponible | variable | Hugging Face Hub |
| Políticas VLA (p. ej. SmolVLA) | cientos de M | variable | no disponible | variable | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una tarea concreta (cup stacking) y una plataforma concreta (g1); no generaliza a otras tareas sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni benchmarks que permitan evaluar su calidad objetiva.
- Dataset no documentado en detalle: se desconoce el número de episodios, la variabilidad de condiciones y la cobertura de escenarios.
- Riesgo de sobreajuste al entorno de entrenamiento: cambios en iluminación, posición de objetos o calibración del robot pueden degradar el rendimiento.
- Sin capacidades lingüísticas ni de razonamiento: no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y la licencia del dataset asociado, que no se detalla en la información disponible.
- Caveat de producción: al tratarse de una política de imitación sin validación publicada, no es recomendable desplegarla en entornos reales sin una evaluación exhaustiva previa en condiciones controladas.

## Enlaces

- Hugging Face: https://huggingface.co/GerardSD19/g1-cupstack-act-it3
- Dataset asociado: https://huggingface.co/datasets/GerardSD19/g1-cupstack-it3
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
