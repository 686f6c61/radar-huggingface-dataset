# aegean-ai/minivla-clawgrab-ppo-60it-epochs1

## Resumen

MiniVLA-clawgrab-ppo-60it-epochs1 es un modelo de visión-lenguaje-acción (VLA) de pequeña escala desarrollado por aegean-ai, entrenado mediante aprendizaje por refuerzo (PPO) sobre una política de clonación de comportamiento previa (aegean-ai/minivla-clawgrab-bc@v1). El modelo está diseñado para ejecutar tareas de manipulación robótica en un entorno concreto ("clawgrab") y optimiza una recompensa de entrega dispersa (sparse delivery reward). Con 915.853 parámetros totales, es un modelo extremadamente compacto orientado a experimentación docente y prototipado rápido.

La relevancia de esta ficha radica en que ilustra el flujo completo de entrenamiento de una política VLA: partir de una política de imitación (behavioral cloning) y refinarla con PPO durante 60 iteraciones, con un horizonte de 64 pasos, 128 entornos paralelos y un minibatch de 1024. La variante "epochs1" aplica una sola época por batch, lo que limita el sobreajuste y mantiene la actualización de política conservadora (clip 0.2, max_kl 0.01).

No se dispone de información sobre la arquitectura interna, los idiomas soportados ni la composición del dataset de entrenamiento más allá de lo indicado en la model card. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA, política de aprendizaje por refuerzo) |
| Parámetros totales | 915.853 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (transformer, CNN, híbrida, etc.) ni la composición del dataset de entrenamiento. Lo que sí se documenta es el proceso de entrenamiento por refuerzo: el modelo parte de la política de clonación de comportamiento `aegean-ai/minivla-clawgrab-bc@v1` y se refina con PPO (Proximal Policy Optimization) contra una recompensa de entrega dispersa en el entorno "clawgrab". La configuración emplea 60 iteraciones, horizonte de 64 pasos, 128 entornos paralelos, minibatch de 1024, learning rate 3e-05, clip 0.2, gamma 0.99, lambda 0.95, warmup del crítico de 5 pasos y crítico separado (detach_critic=True). La variante "epochs1" aplica una sola época por batch.

La innovación técnica destacable es el uso de un límite de divergencia KL (max_kl 0.01) junto con una sola época por batch, lo que mantiene las actualizaciones de política próximas a la política de comportamiento y favorece la estabilidad del entrenamiento con recompensas dispersas. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Ejecución de políticas de manipulación robótica en el entorno "clawgrab" (tarea de agarre y entrega).
- Refinamiento de una política de imitación mediante aprendizaje por refuerzo (PPO).
- Toma de decisiones secuenciales con horizonte de 64 pasos.
- Entrenamiento con recompensa dispersa (sparse delivery reward).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el modelo sirve como punto de partida reproducible para estudiar cómo PPO refina una política de clonación de comportamiento en una tarea de agarre y entrega con recompensa dispersa.
- Docencia y materiales formativos: la model card enlaza a una página de libro (aegean.ai/aiml-common/lectures/vla/ppo-vla), por lo que el modelo puede usarse como ejemplo práctico en cursos sobre VLA y RL.
- Prototipado de políticas de manipulación en simulación: con 915.853 parámetros, puede ejecutarse en entornos simulados ligeros para validar pipelines de entrenamiento antes de escalar a modelos mayores.
- Comparación de variantes de entrenamiento: la variante "epochs1" permite contrastar el efecto de una época por batch frente a otras configuraciones de PPO sobre la misma política base.
- Reproducción de experimentos: la configuración completa (clip, gamma, lam, lr, seed, etc.) está documentada, lo que facilita replicar los resultados de entrenamiento.
- Integración en pipelines de evaluación de recompensas dispersas: útil para medir la estabilidad de PPO con max_kl bajo y crítico separado en tareas de entrega.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye métricas de entrenamiento propias del entorno "clawgrab":

| Iteración | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.633 | 0.66 | 2.69e-08 |
| 10 | 0.788 | 0.778 | 0.000597 |
| 20 | 0.803 | 0.774 | 0.000302 |
| 30 | 0.774 | 0.778 | 0.00167 |
| 40 | 0.789 | 0.794 | 0.00041 |
| 50 | 0.819 | 0.768 | 0.000777 |
| 60 | 0.787 | 0.764 | 0.000951 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parámetros y pesos safetensors, el modelo es extremadamente pequeño y cabría en cualquier GPU consumer, aunque no se documenta el formato exacto de los tensores ni el runtime de inferencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna (incluidas integradas) sería suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se especifica el entorno de ejecución.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA, requeriría un entorno de simulación específico).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa sería con su política base `aegean-ai/minivla-clawgrab-bc@v1`, pero no se han publicado sus especificaciones en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minivla-clawgrab-ppo-60it-epochs1 | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| minivla-clawgrab-bc@v1 | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros modelos VLA | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("clawgrab") y no es generalizable a otras tareas de manipulación sin reentrenamiento.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser una política entrenada en simulación, puede heredar sesgos del entorno y de la política de clonación de comportamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede producir acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; el modelo no procesa lenguaje natural de forma documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de un entorno de simulación concreto cuyo uso puede tener sus propias restricciones.
- Caveat para producción: con 915.853 parámetros y entrenado solo 60 iteraciones, no está pensado para despliegue en producción real; su valor es experimental y docente.
- Métricas de entrega moderadas: la tasa de entrega ronda 0.76-0.82 al final del entrenamiento, sin mejora monotónica clara, lo que sugiere variabilidad y posible necesidad de más iteraciones o ajuste de hiperparámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-epochs1
- Página del libro (PPO para VLA): https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Política base (referenciada): aegean-ai/minivla-clawgrab-bc@v1
