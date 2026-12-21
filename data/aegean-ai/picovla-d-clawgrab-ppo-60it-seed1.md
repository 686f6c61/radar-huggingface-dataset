# aegean-ai/picovla-d-clawgrab-ppo-60it-seed1

## Resumen

PicoVLA-D (variante `clawgrab`, checkpoint `ppo-60it-seed1`) es un modelo de vision-lenguaje-accion (VLA) desarrollado por Aegean AI, ajustado mediante aprendizaje por refuerzo con PPO sobre una recompensa dispersa de entrega (`delivery`). El punto de partida es una política entrenada por imitación (`aegean-ai/picovla-d-clawgrab-bc@v3`), y este checkpoint corresponde a la variante base con semilla 1 tras 60 iteraciones de PPO.

El modelo resuelve el problema de mejorar una política de manipulación robótica más allá del comportamiento clonado, optimizando directamente la tasa de éxito en la tarea de agarre/entrega (`clawgrab`) en entornos simulados paralelizados (128 entornos). Es relevante porque documenta de forma reproducible (hiperparámetros, historial de métricas, semilla) el efecto del ajuste con RL sobre una política BC en un VLA de tamaño muy reducido.

Con 915.853 parámetros en los pesos, se trata de un modelo extremadamente compacto, pensado para investigación y prototipado en robótica más que para despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PicoVLA-D es un modelo de visión-lenguaje-acción orientado a control robótico. La información disponible no detalla la arquitectura interna (backbone visual, encoder de lenguaje, cabeza de acciones), por lo que no se puede confirmar si usa un transformer estándar, un híbrido o un diseño específico para políticas. Lo que sí se documenta es el procedimiento de ajuste: se parte de la política de clonación de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3` y se aplica PPO durante 60 iteraciones con recompensa dispersa de entrega.

Los hiperparámetros de PPO publicados son: `clip=0.2`, `gamma=0.99`, `lam=0.95`, `lr=3e-05`, `epochs=4`, `minibatch=1024`, `n_envs=128`, `horizon=64`, `critic_warmup=5`, `detach_critic=True`, `temp=0.5`, `max_kl=0.01` y `seed=1`. El historial de entrenamiento registra `rollout_delivery`, `greedy_delivery` y `approx_kl` cada 10 iteraciones, lo que permite auditar la estabilidad del ajuste (por ejemplo, `approx_kl` alcanza 0.173 en la iteración 30 frente a valores inferiores a 0.02 en la mayoría de las demás).

## Capacidades

- Control robótico basado en políticas: genera acciones a partir de observaciones, entrenado específicamente para la tarea `clawgrab` con recompensa de entrega.
- Aprendizaje por refuerzo con PPO sobre una política de imitación (BC), con recompensa dispersa.
- Evaluación reproducible: métricas de éxito de entrega (`rollout_delivery` y `greedy_delivery`) registradas durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generalista).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el nombre indica componente visual (VLA), pero no hay detalle en la información proporcionada.

## Casos de uso

- Investigación en RL para robótica: reproducir el ajuste PPO desde la política BC `aegean-ai/picovla-d-clawgrab-bc@v3` con los hiperparámetros y la semilla publicados para estudiar la varianza entre semillas en tareas de agarre y entrega.
- Benchmarking de algoritmos de RL sobre VLA: usar este checkpoint como línea base (`variant: baseline`) frente a otras variantes del mismo modelo en la misma tarea `clawgrab`.
- Prototipado de políticas de manipulación en simulación: el modelo es lo bastante pequeño (menos de 1 millón de parámetros) para iterar rápidamente en entornos paralelizados (128 entornos) sin gran coste de cómputo.
- Estudio de recompensas dispersas: analizar cómo la señal `delivery` guía la política desde un rendimiento inicial de 0.692 (greedy, iteración 1) hasta valores en torno a 0.638 en la iteración 60, útil para diagnosticar problemas de estancamiento o inestabilidad en PPO.
- Docencia y formación: el modelo acompaña a una página de libro sobre VLA y PPO (`aegean.ai/aiml-common/lectures/vla/ppo-vla`), por lo que sirve como ejemplo didáctico reproducible de ajuste con RL.
- Evaluación de estabilidad del entrenamiento: el historial de `approx_kl` y las métricas de entrega permiten calibrar técnicas de control de KL (`max_kl=0.01`) en políticas pequeñas.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de entrenamiento de la tarea `clawgrab` (tasa de éxito de entrega), no benchmarks estándar de lenguaje o visión:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.727 | 0.692 | 5.42e-09 |
| 10 | 0.704 | 0.598 | 0.0192 |
| 20 | 0.662 | 0.628 | 0.0146 |
| 30 | 0.600 | 0.676 | 0.173 |
| 40 | 0.681 | 0.682 | 0.0147 |
| 50 | 0.667 | 0.668 | 0.00621 |
| 60 | 0.656 | 0.638 | 0.0114 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros en safetensors, el peso en precisión estándar (fp32) ocupa aproximadamente 3,7 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente para la inferencia del modelo por tamaño; no hay recomendaciones oficiales publicadas.
- Cabe en GPU consumer: sí, con margen amplio (el cuello de botella real será el entorno de simulación robótica, no el modelo).
- Opciones de despliegue: no disponibles en la información proporcionada (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la información disponible. Como referencia interna del mismo proyecto, el checkpoint parte de `aegean-ai/picovla-d-clawgrab-bc@v3` (política BC) y se compara con otras variantes y semillas del mismo PicoVLA-D, pero no hay datos de terceros comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento (delivery) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-ppo-60it-seed1 | 915.853 | no disponible | 0.638 greedy (it. 60) | Apache 2.0 | Hugging Face |
| picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para la tarea `clawgrab` en un entorno concreto; no es un modelo de propósito general y no se debe esperar capacidad de lenguaje, visión general ni razonamiento fuera de esa tarea.
- Rendimiento no creciente: las métricas de entrenamiento muestran que `greedy_delivery` baja de 0.692 en la iteración 1 a 0.638 en la iteración 60, y `rollout_delivery` cae de 0.727 a 0.656. El ajuste PPO con esta semilla no mejora la política BC en la métrica de entrega; conviene tratarlo como resultado experimental, no como checkpoint listo para producción.
- Inestabilidad de KL: en la iteración 30 `approx_kl` sube a 0.173, muy por encima de `max_kl=0.01`, lo que indica un episodio de divergencia entre política y referencia durante el entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo relevante es que la política ejecute acciones incorrectas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no hay información sobre ventana de contexto ni capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; no obstante, el uso en robótica física requiere validación propia, ya que el entrenamiento es en simulación.
- Caveat para producción: el repositorio ocupa 0.0 GB y el modelo tiene menos de un millón de parámetros; es un artefacto de investigación, no un sistema desplegable sin un pipeline de simulación/control adicional.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-seed1
- Página del libro sobre VLA y PPO: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Política BC de partida (referenciada en la model card): https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
