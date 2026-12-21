# aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse

## Resumen

PicoVLA-D es un modelo de política para tareas de manipulación robótica (VLA, *vision-language-action*) desarrollado por aegean-ai, ajustado mediante PPO (Proximal Policy Optimization) sobre una política inicial de *behavioral cloning* (BC). La variante publicada en este repositorio, `minivla-clawgrab-ppo-60it-detachcriticfalse`, se caracteriza por no desacoplar el gradiente del crítico del tronco (*detach_critic = False*), es decir, el crítico propaga gradientes hacia el *trunk* compartido durante el entrenamiento. El entrenamiento se ejecutó durante 60 iteraciones con un horizonte de 64 pasos, 128 entornos en paralelo y una recompensa dispersa de tipo *delivery*.

El repositorio contiene únicamente pesos en formato safetensors (915,853 parámetros según los metadatos del Hub) y la model card documenta la configuración de PPO y la evolución de las métricas de entrenamiento. Es relevante como artefacto de investigación sobre estabilidad del entrenamiento RL en políticas VLA de pequeño tamaño: las métricas muestran que, tras la iteración 1, la tasa de *delivery* colapsa a 0 tanto en *rollout* como en modo *greedy*, lo que convierte a este checkpoint en un caso de estudio de fallo de optimización más que en un modelo listo para producción.

No se dispone de información sobre la arquitectura interna del modelo, los datos de entrenamiento, los idiomas soportados ni resultados de benchmarks; la model card solo incluye hiperparámetros de PPO y el historial de métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA; se desconoce la arquitectura interna) |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un ajuste de PicoVLA-D mediante PPO contra una recompensa dispersa de *delivery*, partiendo de una política de *behavioral cloning* (`aegean-ai/picovla-d-clawgrab-bc@v3`). La variante se distingue por `detach_critic = False`: el crítico no se desacopla del tronco, por lo que sus gradientes fluyen hacia la representación compartida. No se detalla la arquitectura del tronco (transformer, híbrida, etc.), el número de capas ni la composición del dataset de BC.

La configuración de PPO documentada incluye: `clip = 0.2`, `gamma = 0.99`, `lam = 0.95`, `lr = 3e-05`, `epochs = 4`, `minibatch = 1024`, `horizon = 64`, `iters = 60`, `n_envs = 128`, `max_kl = 0.01`, `critic_warmup = 5`, `temp = 0.5`, `seed = 0`. El historial de entrenamiento registra `iteration`, `rollout_delivery`, `greedy_delivery` y `approx_kl`: en la iteración 1 se alcanza `rollout_delivery = 0.688` y `greedy_delivery = 0.224` con `approx_kl = 0.103`; a partir de la iteración 10 ambas tasas de *delivery* son 0 y permanecen en 0 hasta la iteración 60, con `approx_kl` entre 0.00237 y 0.0139. Este patrón sugiere un colapso de la política tras las primeras actualizaciones.

## Capacidades

- Política de acción para tareas de manipulación robótica tipo *clawgrab* (agarre con pinza), entrenada con recompensa de *delivery*.
- Generación de acciones condicionadas por observación (VLA), aunque no se documenta el formato exacto de observaciones ni de acciones.
- Modo de evaluación *greedy* y modo *rollout* con temperatura (`temp = 0.5`).
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo *thinking*.

## Casos de uso

- Investigación sobre estabilidad de PPO en políticas VLA pequeñas: el checkpoint permite reproducir el colapso de `delivery` observado entre las iteraciones 1 y 10 y estudiar el efecto de `detach_critic = False` frente a variantes con crítico desacoplado.
- Análisis de la influencia del gradiente del crítico en el tronco compartido: al comparar esta variante con otras configuraciones del mismo autor, se puede medir cómo afecta la propagación de gradientes del crítico a la política.
- Reproducción de experimentos de RL con recompensa dispersa: la configuración completa (hiperparámetros, semilla, número de entornos) está documentada, lo que facilita replicar el entrenamiento en un entorno de simulación robótica.
- Estudio de la métrica `approx_kl` como indicador de colapso: el historial muestra KL bajo (0.002–0.014) mientras la recompensa cae a cero, útil para analizar diagnósticos de PPO.
- Punto de partida para *fine-tuning* adicional: al estar bajo licencia Apache 2.0 y en safetensors, puede cargarse como inicialización en experimentos posteriores, aunque su rendimiento actual es nulo en la tarea.
- Docencia y material de curso: la model card enlaza a una página de libro sobre PPO para VLA, por lo que el checkpoint sirve como ejemplo práctico en ese contexto formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es el historial de entrenamiento de PPO:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.224 | 0.103 |
| 10 | 0 | 0 | 0.0139 |
| 20 | 0 | 0 | 0.00237 |
| 30 | 0 | 0 | 0.01 |
| 40 | 0 | 0 | 0.00705 |
| 50 | 0 | 0 | 0.00685 |
| 60 | 0 | 0 | 0.0048 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parámetros, el modelo es muy pequeño y cabría en cualquier GPU consumer, pero no se documenta el coste de memoria del entorno de simulación asociado.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de los pesos, aunque no se especifica.
- Opciones de despliegue: no disponible; solo se publican pesos safetensors, sin integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (políticas VLA de pequeño tamaño para manipulación robótica) ni resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La política colapsa tras la iteración 1: `rollout_delivery` y `greedy_delivery` son 0 desde la iteración 10 hasta la 60, por lo que el checkpoint no es funcional para la tarea de *delivery*.
- No se documenta la arquitectura, el formato de observaciones/acciones ni el entorno de simulación, lo que dificulta su uso directo.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución.
- No se especifican idiomas soportados ni capacidades lingüísticas.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el estado del checkpoint lo hace inadecuado para producción.
- El nombre del repositorio indica `detachcriticfalse`, por lo que no debe confundirse con variantes con crítico desacoplado del mismo autor.
- Tamaño del repo indicado como 0.0 GB en los metadatos, lo que puede reflejar un redondeo; conviene verificar los archivos reales antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse
- Página del libro sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Política base de behavioral cloning: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
