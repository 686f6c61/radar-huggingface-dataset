# aegean-ai/minivla-clawgrab-grpo-g4

## Resumen

`aegean-ai/minivla-clawgrab-grpo-g4` es un checkpoint de un modelo de vision-lenguaje-accion (VLA) denominado PicoVLA-D, desarrollado por Aegean AI y publicado en Hugging Face bajo licencia Apache 2.0. Se trata del resultado de afinar la política de imitación por comportamiento (behavioral cloning) `aegean-ai/picovla-d-clawgrab-bc@v3` mediante GRPO (Group Relative Policy Optimization) con un grupo de 4 muestras, durante 400 000 pasos de entorno, optimizando una recompensa dispersa de entrega ("sparse delivery reward") en una tarea de agarre y entrega ("clawgrab").

El modelo está orientado a control robótico: recibe observaciones del entorno y genera acciones, y su entrenamiento se ha realizado con 128 entornos paralelos, minibatch de 1024, learning rate 1e-5, clipping de 0,2 y una penalización KL máxima de 0,01. El checkpoint muestra una mejora de la tasa de entrega greedy desde 0,692 en el paso 0 hasta 0,796 en el paso 370 022, con una tasa de episodios completamente entregados que sube del 0,43 al 0,594 y una tasa de fallo total que baja hasta el 0,043.

Su relevancia actual radica en que documenta de forma abierta y reproducible la aplicación de RL con GRPO a políticas VLA en tareas de manipulación con recompensa dispersa, incluyendo la configuración completa y el historial de métricas de entrenamiento. El repositorio ocupa 0,0 GB y los metadatos del Hub indican 915 853 parámetros de pesos completos; el tamaño real de los ficheros no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion), política de control; arquitectura interna no disponible |
| Parametros totales | 915 853 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia PicoVLA-D, afinado con GRPO sobre la política de behavioral cloning `picovla-d-clawgrab-bc@v3`. La arquitectura interna (backbone visual, codificador de lenguaje, cabeza de acciones) no se detalla en la información disponible. El entrenamiento de RL utiliza un grupo de 4 muestras por prompt, 4 épocas por paso de optimización, minibatch de 1024, 128 entornos paralelos, semilla 7, temperatura 0,5, learning rate 1e-5, clipping de 0,2 y una restricción KL máxima de 0,01, durante 400 000 pasos de entorno (402 636 pasos registrados en el historial).

La recompensa es dispersa y se define por la entrega completa del objeto en la tarea "clawgrab". El historial de entrenamiento registra `rollout_delivery`, `greedy_delivery`, `all_delivered_share` y `all_failed_share`. La innovación destacable es la aplicación de GRPO, un algoritmo de optimización de política sin crítico basado en ventajas relativas dentro de un grupo, a una política VLA preentrenada por imitación, con seguimiento explícito de la tasa de éxito greedy y de la fracción de episodios completamente entregados.

## Capacidades

- Control robótico de manipulación: generación de acciones para tareas de agarre y entrega de objetos ("clawgrab").
- Política entrenada por RL con recompensa dispersa de entrega, lo que permite optimizar el éxito de la tarea completa en lugar de solo la imitación local.
- Evaluación greedy y por muestreo (rollout) con temperatura 0,5.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo, modo thinking ni audio.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica en simulación: usar el checkpoint como política de referencia para tareas de agarre y entrega en entornos compatibles con el simulador de entrenamiento, aprovechando la tasa de entrega greedy de ~0,79.
- Investigación en RL para VLA: servir de baseline reproducible para comparar variantes de GRPO (tamaño de grupo, clipping, KL, número de entornos) sobre la misma tarea y política base.
- Destilación o inicialización de políticas: partir de este checkpoint para afinar con recompensas más densas o para transferir la política a un entorno real mediante ajuste fino adicional.
- Evaluación de robustez: medir la diferencia entre éxito greedy (0,796) y éxito por rollout (0,758-0,859) para analizar la varianza de la política y el efecto de la temperatura.
- Estudio de recompensas dispersas: analizar cómo evolucionan `all_delivered_share` y `all_failed_share` a lo largo del entrenamiento para diseñar esquemas de recompensa alternativos.
- Docencia y reproducción: el modelo card enlaza una página de libro sobre GRPO para VLA, por lo que el checkpoint sirve como ejemplo práctico de entrenamiento de RL sobre políticas de imitación.
- Integración en pipelines de evaluación offline: cargar los pesos safetensors en un bucle de evaluación por lotes con 128 entornos paralelos para medir tasas de éxito de forma estadísticamente significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica el historial de métricas de la tarea de entrenamiento:

| steps | seconds | rollout_delivery | greedy_delivery | all_delivered_share | all_failed_share |
|---|---|---|---|---|---|
| 0 | 0 | n/a | 0.692 | n/a | n/a |
| 52826 | 69 | 0.852 | 0.718 | 0.477 | 0.0859 |
| 106648 | 135 | 0.742 | 0.734 | 0.43 | 0.0898 |
| 160226 | 213 | 0.812 | 0.756 | 0.453 | 0.0859 |
| 213168 | 292 | 0.859 | 0.748 | 0.48 | 0.0547 |
| 266332 | 368 | 0.75 | 0.794 | 0.508 | 0.0625 |
| 318310 | 444 | 0.852 | 0.78 | 0.594 | 0.043 |
| 370022 | 521 | 0.758 | 0.796 | 0.543 | 0.0703 |
| 402636 | 567 | 0.789 | 0.762 | 0.512 | 0.0875 |

El mejor `greedy_delivery` registrado es 0,796 en el paso 370 022; el mejor `all_delivered_share` es 0,594 en el paso 318 310; el menor `all_failed_share` es 0,043 en el paso 318 310. El checkpoint publicado corresponde al paso final (402 636), con `greedy_delivery` de 0,762.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con ~915 853 parámetros, el peso en precisión completa (FP32) sería de aproximadamente 3,7 MB y en FP16 de aproximadamente 1,8 MB, pero el tamaño real del repo figura como 0,0 GB y no se detalla el formato de precisión.
- GPU recomendadas: no disponible. Por tamaño de parámetros, cualquier GPU consumer podría alojar los pesos; el cuello de botella sería el entorno de simulación, no el modelo.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no hay confirmación del autor.
- Opciones de despliegue: pesos en safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser una política de control, el despliegue requiere un bucle de entorno compatible con la tarea "clawgrab".
- Latencia y throughput estimados: no disponibles. El historial indica 402 636 pasos de entorno en 567 segundos con 128 entornos paralelos, lo que supone aproximadamente 710 pasos de entorno por segundo en el hardware de entrenamiento, dato que no debe extrapolarse a inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es la política base de la que parte:

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minivla-clawgrab-grpo-g4 | 915 853 | no disponible | greedy_delivery 0,692 (paso 0) -> 0,796 (mejor) / 0,762 (final) | Apache 2.0 | Hugging Face |
| picovla-d-clawgrab-bc@v3 | no disponible | no disponible | greedy_delivery 0,692 en el paso 0 del RL | no disponible | Hugging Face (referenciado) |
| Otros VLA (OpenVLA, RT-2, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint final (paso 402 636) tiene `greedy_delivery` de 0,762, inferior al mejor valor registrado (0,796 en el paso 370 022); conviene evaluar si el checkpoint final es el más adecuado para producción.
- La varianza entre `rollout_delivery` (0,742-0,859) y `greedy_delivery` (0,692-0,796) indica sensibilidad a la temperatura de muestreo.
- `all_failed_share` sube de 0,043 en el paso 318 310 a 0,0875 en el paso final, lo que sugiere inestabilidad en la política al final del entrenamiento.
- La recompensa es dispersa y específica de la tarea "clawgrab"; no hay evidencia de generalización a otras tareas de manipulación.
- No se documentan sesgos, idiomas ni capacidades de lenguaje natural; el modelo no debe usarse como modelo de texto o visión general.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni garantías de idoneidad.
- El tamaño del repo figura como 0,0 GB y los parámetros como 915 853, datos que deben verificarse antes de integrar el modelo en un pipeline.
- No hay información sobre el entorno de simulación, la distribución de observaciones ni la interfaz de acciones, por lo que la reproducibilidad fuera del entorno del autor no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g4
- Página del libro sobre GRPO para VLA: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
- Política base referenciada: aegean-ai/picovla-d-clawgrab-bc@v3 (en Hugging Face)
