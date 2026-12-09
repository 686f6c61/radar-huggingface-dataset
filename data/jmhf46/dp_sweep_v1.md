# jmhf46/dp_sweep_v1

## Resumen

dp_sweep_v1 es una política de control visuomotor entrenada con Diffusion Policy y empaquetada en el formato de LeRobot, la librería de Hugging Face para robótica de imitación. El modelo lo publica el usuario jmhf46 y está asociado al dataset de demostraciones jmhf46/so101_sweep_v1, orientado a tareas de barrido con un robot SO-101. No es un modelo de lenguaje: es un policy que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias de acciones motoras.

La arquitectura subyacente es Diffusion Policy, presentada en el paper arXiv:2303.04137, que trata el control visuomotor como un proceso generativo de difusión. En lugar de predecir una única acción, el modelo genera trayectorias de acción multimodales y suaves, lo que mejora el rendimiento en manipulación con contacto rico. El checkpoint contiene 78.027.428 parámetros en formato safetensors y ocupa 0,3 GB en el repositorio.

Su relevancia es acotada: se trata de un checkpoint experimental con cero descargas y cero likes en el momento de la consulta, entrenado sobre un dataset propio de un único robot. Resulta útil como referencia de cómo se publica una política de imitación con LeRobot y como punto de partida reproducible para tareas de barrido, pero no es un modelo generalista ni validado fuera de su entorno de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo por difusión) sobre LeRobot |
| Parámetros totales | 78.027.428 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo opera sobre ventanas de observación de la política) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que formula la generación de acciones como un proceso de difusión condicionado por observaciones visuales y propioceptivas. Durante la inferencia, el policy parte de ruido y aplica pasos de denoising para producir una secuencia de acciones coherente, lo que permite representar distribuciones multimodales de comportamiento y genera trayectorias suaves, adecuadas para tareas de manipulación con contacto. El checkpoint se ha entrenado con LeRobot, la librería de Hugging Face para aprendizaje por imitación, y se distribuye en su formato nativo.

Los datos de entrenamiento provienen del dataset jmhf46/so101_sweep_v1, un conjunto de demostraciones teleoperadas sobre el robot SO-101 para una tarea de barrido. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens o muestras vistas ni sobre si se aplicaron técnicas de RLHF o preferencias, ya que estos conceptos no aplican a un policy de imitación. La model card no documenta innovaciones adicionales más allá de las propias de Diffusion Policy.

## Capacidades

- Generación de trayectorias de acción multimodales y suaves para control visuomotor.
- Manipulación con contacto rico, el escenario para el que Diffusion Policy está diseñado.
- Ejecución de una tarea concreta de barrido sobre el robot SO-101, condicionada por observaciones visuales y de estado.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- No dispone de tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de visión general, de código ni de matemáticas.
- No incorpora modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de la tarea de barrido: cargar el checkpoint con lerobot-record sobre un SO-101 y ejecutar episodios de evaluación para comprobar si la política replica el comportamiento de las demostraciones.
- Base para fine-tuning con nuevas demostraciones: usar el checkpoint como inicialización y entrenar con lerobot-train sobre un dataset ampliado de la misma tarea para mejorar la robustez.
- Referencia de formato de publicación: sirve como ejemplo de estructura de repositorio LeRobot (safetensors, model card, enlace al dataset) para equipos que quieran publicar sus propias políticas.
- Experimentación académica con Diffusion Policy: comparar el comportamiento de esta política con variantes ACT o con otras configuraciones de difusión sobre el mismo robot y dataset.
- Evaluación de pipelines de imitación: integrar el modelo en un flujo de registro de episodios con prefijo eval_ para medir tasas de éxito de forma sistemática.
- Docencia y prototipado en robótica de bajo coste: el SO-101 es una plataforma asequible, y este checkpoint permite demostrar un ciclo completo de entrenamiento e inferencia sin grandes recursos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,3 GB en safetensors con 78 millones de parámetros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 4 GB de VRAM, incluyendo GTX 1650, RTX 3050 o superiores.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; para entrenamiento se recomienda al menos una RTX 3060 o superior, y para producción una RTX 4090 o A100 no aporta ventajas significativas dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida, aunque la latencia de control puede verse afectada.
- Opciones de despliegue: LeRobot (lerobot-record para inferencia y lerobot-train para entrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen del robot, de la frecuencia de control y del hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp_sweep_v1 (jmhf46) | Diffusion Policy | 78,0 M | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot | Transformer (Action Chunking) | variable según configuración | no aplica | Apache 2.0 | Hugging Face y repo LeRobot |
| Diffusion Policy original (Cheng et al.) | Diffusion Policy | variable | no aplica | MIT (código de referencia) | Repositorio oficial y paper |

La comparación con ACT es la más directa dentro del ecosistema LeRobot: ACT predice chunks de acciones con un transformer y suele ser más rápido de entrenar, mientras que Diffusion Policy tiende a rendir mejor en tareas con contacto y multimodalidad. No se dispone de métricas comparativas publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo específico de una única tarea (barrido) y un único robot (SO-101); no generaliza a otras tareas, morfologías ni entornos sin reentrenamiento.
- Sin validación externa: cero descargas y cero likes, sin evidencia de evaluación independiente.
- No hay información sobre sesgos, pero al entrenarse con demostraciones humanas puede heredar sesgos de estilo y preferencias del operador.
- Riesgo de fallo ante cambios de iluminación, posición de objetos o fondo distintos a los del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de documentación de rendimiento desaconseja su uso en producción sin evaluación previa.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.
- El repositorio tiene un tamaño de 0,3 GB y podría contener únicamente el checkpoint final, sin logs de entrenamiento ni métricas de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmhf46/dp_sweep_v1
- Dataset asociado: https://huggingface.co/datasets/jmhf46/so101_sweep_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
