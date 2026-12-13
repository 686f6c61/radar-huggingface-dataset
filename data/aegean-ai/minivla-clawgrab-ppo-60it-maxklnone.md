# aegean-ai/minivla-clawgrab-ppo-60it-maxklnone

## Resumen

MiniVLA ClawGrab PPO 60it MaxKLNone es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida, desarrollado por aegean-ai, obtenido mediante ajuste fino con PPO (Proximal Policy Optimization) sobre una política de clonación de comportamiento previa (aegean-ai/minivla-clawgrab-bc@v1). El modelo está especializado en una tarea concreta de manipulación robótica denominada "clawgrab", en la que un agente debe ejecutar una política de agarre con una recompensa de entrega dispersa (sparse delivery reward).

El interés de esta ficha no reside en sus capacidades generales de lenguaje, sino en su valor como ejemplo reproducible de un pipeline de aprendizaje por refuerzo aplicado a un VLA de juguete: la model card documenta de forma explícita la configuración de entrenamiento (clip 0.2, gamma 0.99, lambda 0.95, 60 iteraciones, 128 entornos paralelos, minibatch 1024) y la evolución de métricas de entrega a lo largo del entrenamiento. La variante "maxklnone" indica que se desactiva la parada temprana por divergencia KL (max_kl = None).

El repositorio es extremadamente ligero (0.0 GB) y el recuento de parámetros reportado en safetensors es de 915.853, lo que sugiere un modelo de menos de un millón de parámetros, coherente con un VLA didáctico o de investigación más que con un modelo de lenguaje de propósito general. No se dispone de información sobre arquitectura interna, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action); arquitectura interna no disponible |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de su naturaleza VLA y de que parte de una política de clonación de comportamiento (BC). El entrenamiento consiste en un ajuste fino con PPO contra una recompensa de entrega dispersa, con los siguientes hiperparámetros: clip 0.2, critic_warmup 5, detach_critic True, 4 épocas por iteración, gamma 0.99, horizonte 64, lambda 0.95, learning rate 3e-05, minibatch 1024, 128 entornos paralelos, temperatura 0.5, semilla 0 y 60 iteraciones totales. La variante desactiva la parada temprana por KL (max_kl = None), lo que permite observar la evolución completa de approx_kl sin truncar el entrenamiento.

El historial de entrenamiento muestra una métrica de entrega (delivery) que oscila entre 0.497 y 0.744 en rollout y entre 0.62 y 0.756 en modo greedy, con una KL aproximada que se mantiene en el rango de 5.53e-08 a 0.0254. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Ejecución de una política de manipulación robótica concreta ("clawgrab") orientada a una recompensa de entrega.
- Toma de decisiones secuenciales en entornos simulados con horizonte de 64 pasos.
- Aprendizaje por refuerzo con PPO sobre una política de clonación de comportamiento previa.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por refuerzo para VLA: el modelo sirve como caso de estudio reproducible de ajuste PPO sobre una política BC, con configuración e historial de métricas públicos.
- Docencia y divulgación: adecuado para ilustrar el efecto de la recompensa dispersa y de la KL aproximada en un pipeline de RL de bajo coste computacional.
- Reproducción de experimentos: la semilla, los hiperparámetros y el punto de partida (minivla-clawgrab-bc@v1) están documentados, lo que facilita replicar el entrenamiento.
- Comparación de variantes de PPO: al desactivar la parada temprana por KL, permite analizar la estabilidad del entrenamiento frente a variantes con max_kl acotado.
- Prototipado de políticas de agarre en simulación: útil como línea base antes de escalar a políticas VLA mayores o a entornos reales.
- Evaluación de robustez de políticas BC frente a RL: permite medir si el ajuste PPO mejora la métrica de entrega greedy respecto a la política inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta el historial de entrenamiento con la métrica de entrega y la KL aproximada:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.633 | 0.66 | 5.53e-08 |
| 10 | 0.744 | 0.684 | 0.0161 |
| 20 | 0.565 | 0.62 | 0.0172 |
| 30 | 0.497 | 0.634 | 0.0126 |
| 40 | 0.595 | 0.674 | 0.0254 |
| 50 | 0.732 | 0.748 | 0.00564 |
| 60 | 0.663 | 0.756 | 0.00724 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el recuento de 915.853 parámetros; no se dispone de estimaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño; no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se documenta compatibilidad con herramientas concretas.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (VLA de escala reducida para la tarea clawgrab) con los que establecer una comparación fiable de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo altamente especializado en una única tarea ("clawgrab"); no es un modelo de lenguaje de propósito general.
- No se documentan sesgos conocidos, pero tampoco se ha realizado una evaluación de sesgos.
- Riesgo de alucinación no aplicable en el sentido habitual, pero la política puede generalizar mal fuera de la distribución de entrenamiento.
- Sin información sobre limitaciones de contexto o idioma; los idiomas figuran como no disponibles.
- Licencia apache-2.0, lo que permite uso comercial, pero sin garantías ni documentación sobre idoneidad para producción.
- El historial de métricas muestra oscilación en la entrega (mínimo 0.497 en rollout en la iteración 30), lo que sugiere inestabilidad del entrenamiento y aconseja validación adicional antes de cualquier uso.
- No se documenta el pipeline de inferencia ni el formato de observaciones/acciones esperado, lo que dificulta su integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-maxklnone
- Página del libro/lección: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Modelo base (clonación de comportamiento): aegean-ai/minivla-clawgrab-bc@v1 (referenciado en la model card; URL no proporcionada)
