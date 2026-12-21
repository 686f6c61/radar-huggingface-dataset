# aegean-ai/picovla-d-clawgrab-ppo-60it-maxklnone

## Resumen

PicoVLA-D clawgrab es un modelo de visión-lenguaje-acción (VLA) de tipo «pico» (pesos totales de 915.853 parámetros según los metadatos del Hub) desarrollado por aegean-ai. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una política inicial de clonación de comportamiento (behavioral cloning) denominada `aegean-ai/picovla-d-clawgrab-bc@v3`, entrenada para una tarea concreta de manipulación robótica: la recogida de objetos con una pinza («clawgrab»).

La variante publicada se identifica como «no KL early stop» (`max_kl=None`), es decir, el entrenamiento PPO no aplica parada temprana por divergencia de KL. El objetivo del modelo es aprender una política de actuación que maximice una recompensa dispersa de entrega («sparse delivery reward»), partiendo de la política de imitación. Con 60 iteraciones de PPO y 128 entornos en paralelo, el modelo reporta una tasa de entrega greedy de 0,642 en la iteración 60.

Su relevancia es acotada pero clara: sirve como referencia reproducible y ligera (menos de 1 M de parámetros) para investigar el ajuste por refuerzo de políticas VLA en tareas robóticas, y se acompaña de una página de libro/lecciones sobre PPO para VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 915.853 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una política de clonación de comportamiento (`picovla-d-clawgrab-bc@v3`) y se ajusta con PPO contra una recompensa dispersa de entrega. La configuración de entrenamiento reportada incluye: clip de 0,2, `critic_warmup` de 5, `detach_critic=True`, 4 épocas por iteración, gamma de 0,99, lambda (GAE) de 0,95, horizonte de 64 pasos, 60 iteraciones, 128 entornos paralelos, minibatch de 1024, tasa de aprendizaje 3e-05, temperatura 0,5 y semilla 0. La variante concreta tiene `max_kl=None`, por lo que no aplica parada temprana por KL.

La innovación destacable es metodológica más que arquitectónica: el modelo documenta la evolución de métricas por iteración (rollout_delivery, greedy_delivery y approx_kl), lo que permite reproducir y comparar el efecto del ajuste RL sobre una política de imitación en una tarea robótica concreta. No se especifican en la información disponible los datos de entrenamiento, el número de tokens ni si hubo etapas adicionales de RLHF/DPO.

## Capacidades

- Generación de acciones de manipulación robótica para la tarea «clawgrab» (recogida con pinza) a partir de observaciones, según el propósito declarado del modelo.
- Política de actuación ajustada por refuerzo (PPO) sobre una política de imitación previa.
- Optimización de una recompensa dispersa de entrega («sparse delivery reward»).
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos «thinking» en la información disponible.
- No se documenta soporte de function calling ni de razonamiento multi-paso.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el modelo sirve como punto de partida reproducible para estudiar cómo PPO modifica una política VLA de imitación en una tarea de agarre y entrega, gracias a su tamaño reducido (915.853 parámetros) y a la configuración de entrenamiento documentada.
- Evaluación de políticas VLA en entornos simulados: con 128 entornos paralelos y un horizonte de 64 pasos, puede integrarse en pipelines de evaluación que midan tasa de entrega (rollout y greedy) por iteración.
- Reproducción de experimentos de ablación: la variante `max_kl=None` permite comparar contra variantes con parada temprana por KL, usando `approx_kl` como métrica de seguimiento.
- Prototipado de control de pinza en tareas de pick-and-place: el modelo está entrenado específicamente para «clawgrab», por lo que es adecuado como política base en entornos de simulación con esa tarea.
- Docencia y formación: la model card enlaza a una lección sobre PPO para VLA, y el modelo puede usarse como ejemplo práctico en cursos de RL aplicado a robótica.
- Despliegue ligero en entornos con recursos muy limitados: al tratarse de un modelo de menos de 1 M de parámetros en safetensors, la inferencia puede ejecutarse en CPU o en GPU de gama baja, siempre que el entorno de simulación o control proporcione las observaciones adecuadas.
- Línea base para ajuste fino posterior: puede actuar como inicialización para nuevas rondas de PPO o para otras tareas de manipulación con recompensas dispersas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las métricas de entrenamiento reportadas en la model card:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0,688 | 0,692 | 4,19e-09 |
| 10 | 0,513 | 0,566 | 0,24 |
| 20 | 0,487 | 0,506 | 0,0271 |
| 30 | 0,531 | 0,572 | 0,015 |
| 40 | 0,516 | 0,562 | 0,00996 |
| 50 | 0,589 | 0,606 | 0,0138 |
| 60 | 0,597 | 0,642 | 0,0112 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores corresponden a la tasa de entrega de la tarea «clawgrab» durante el entrenamiento, no a benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros en safetensors, el peso del modelo es inferior a unos pocos megabytes, por lo que la VRAM necesaria para los pesos es mínima.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU sería suficiente para los pesos, aunque el cuello de botella real dependerá del entorno de simulación o del robot.
- Cabe en GPU consumer: sí, por el tamaño del modelo (menos de 1 M de parámetros).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo VLA de robótica y no un LLM de texto, esas herramientas no son aplicables directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia interna es la política base de clonación de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`, de la que este modelo es un ajuste fino por PPO.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-ppo-60it-maxklnone | 915.853 | no disponible | greedy_delivery 0,642 (iter. 60) | apache-2.0 | Hub de Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | Hub de Hugging Face (referenciado como punto de partida) |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de robótica entrenado en una tarea concreta, su comportamiento está sesgado hacia el entorno y la tarea «clawgrab».
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es la ejecución de acciones incorrectas o subóptimas en la tarea de manipulación.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el modelo no está orientado a tareas de lenguaje.
- Restricciones de licencia: licencia apache-2.0, permisiva para uso comercial, aunque el autor no documenta condiciones adicionales en la información disponible.
- Caveat de entrenamiento: la variante publicada usa `max_kl=None` (sin parada temprana por KL) y la métrica `approx_kl` alcanzó 0,24 en la iteración 10, lo que indica una divergencia notable respecto a la política base en esa fase; conviene tenerlo en cuenta al evaluar la estabilidad.
- Rendimiento no monótono: la tasa de entrega greedy cae de 0,692 en la iteración 1 a 0,506 en la iteración 20 y se recupera hasta 0,642 en la iteración 60, por lo que el checkpoint final no es necesariamente el mejor en todos los entornos.
- Uso en producción: no hay información sobre robustez fuera del entorno de entrenamiento, ni sobre seguridad física en un robot real; se recomienda validación exhaustiva antes de cualquier despliegue.
- Datos incompletos: no se documentan arquitectura interna, datos de entrenamiento, cuantizaciones ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-maxklnone
- Página de lección sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Política base de clonación de comportamiento referenciada: aegean-ai/picovla-d-clawgrab-bc@v3 (enlace directo no disponible en la información proporcionada)
