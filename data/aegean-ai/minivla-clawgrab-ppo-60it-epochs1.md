# aegean-ai/minivla-clawgrab-ppo-60it-epochs1

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, orientado a tareas de manipulacion robotica. La variante `minivla-clawgrab-ppo-60it-epochs1` corresponde a un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica inicial entrenada por clonacion de comportamiento (behavioral cloning), partiendo del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3`. El objetivo del entrenamiento es optimizar una recompensa dispersa de entrega (`sparse delivery reward`) en el entorno de simulacion `clawgrab`.

El modelo se publica bajo licencia Apache 2.0 y en formato safetensors, con 915.853 parametros de pesos completos segun los metadatos del Hub. El entrenamiento consta de 60 iteraciones de PPO con 128 entornos paralelos, horizonte de 64 pasos y una tasa de aprendizaje de 3e-05. La recompensa de entrega pasa de 0.688 en la iteracion 1 a aproximadamente 0.74 en las iteraciones finales, lo que indica una mejora moderada pero consistente respecto a la politica inicial.

Su relevancia radica en que documenta de forma reproducible un pipeline completo de RL sobre un VLA compacto (menos de 1M de parametros), con hiperparametros, historial de metricas y enlace a material docente. Es un ejemplo util para investigadores que quieran replicar ajuste fino con PPO en entornos de robotica simulada sin requerir infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); arquitectura interna no disponible |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia PicoVLA-D, disenado para mapear observaciones visuales y consignas de tarea a acciones de manipulacion en el entorno `clawgrab`. La arquitectura concreta (backbone visual, encoder de lenguaje, cabeza de accion) no se detalla en la model card; solo se indica que el checkpoint parte de una politica de clonacion de comportamiento (`aegean-ai/picovla-d-clawgrab-bc@v3`) y se refina con PPO.

El entrenamiento de RL emplea los siguientes hiperparametros: `clip=0.2`, `gamma=0.99`, `lam=0.95`, `lr=3e-05`, `minibatch=1024`, `n_envs=128`, `horizon=64`, `iters=60`, `epochs=1`, `temp=0.5`, `max_kl=0.01`, `critic_warmup=5`, `detach_critic=True` y `seed=0`. La recompensa es dispersa y se mide como tasa de entrega (`delivery`). El historial registra `rollout_delivery`, `greedy_delivery` y `approx_kl` cada 10 iteraciones.

## Capacidades

- Control de politica para manipulacion robotica en el entorno `clawgrab` (tarea de agarre y entrega).
- Toma de decisiones secuenciales con horizonte de 64 pasos.
- Aprendizaje por refuerzo con recompensa dispersa (sparse reward) mediante PPO.
- Ejecucion en modo estocastico (`temp=0.5`) y modo greedy para evaluacion.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Investigacion en RL para robotica: el checkpoint sirve como punto de partida reproducible para estudiar PPO con recompensa dispersa sobre politicas VLA inicializadas por behavioral cloning, gracias a los hiperparametros y al historial de metricas publicados.
- Docencia y formacion: la model card enlaza a una pagina de libro (`aegean.ai/aiml-common/lectures/vla/ppo-vla`) que convierte el modelo en material didactico para explicar el ciclo BC -> PPO en VLA.
- Baseline para comparativas de algoritmos RL: al fijar `seed=0`, `n_envs=128` y 60 iteraciones, permite comparar variantes de PPO (distintos `clip`, `lam` o `epochs`) contra una referencia estable.
- Evaluacion de politicas de agarre y entrega en simulacion: la metrica `greedy_delivery` (en torno a 0.70-0.75) permite medir la calidad de la politica en tareas de `clawgrab` antes de transferir a entornos mas complejos.
- Prototipado de bajo coste: con menos de 1M de parametros, el modelo puede ejecutarse en CPU o en GPU de gama baja para iterar rapidamente sobre recompensas y configuraciones de entorno.
- Estudio de estabilidad de PPO: el registro de `approx_kl` (desde 1.69e-09 hasta ~0.006) y el uso de `max_kl=0.01` permiten analizar el comportamiento del clipping y la divergencia de politica en entrenamientos cortos.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son las metricas de entrenamiento publicadas en la model card:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 1.69e-09 |
| 10 | 0.722 | 0.724 | 0.00618 |
| 20 | 0.704 | 0.734 | 0.000559 |
| 30 | 0.744 | 0.748 | 0.000901 |
| 40 | 0.675 | 0.706 | 0.00222 |
| 50 | 0.71 | 0.702 | 0.00484 |
| 60 | 0.742 | 0.7 | 0.00358 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 915.853 parametros en safetensors, el peso en precision completa (fp32) ronda los 3,7 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (RTX 3060 o superior) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 1 GB de VRAM libre.
- Opciones de despliegue: no se documentan; al ser un VLA de robotica, el despliegue tipico seria via un entorno de simulacion o un stack de inferencia de robotica, no via vLLM, llama.cpp u Ollama (orientados a LLM de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna del propio proyecto, el checkpoint parte de `aegean-ai/picovla-d-clawgrab-bc@v3` (politica de behavioral cloning), pero no se han publicado metricas de ese checkpoint base en la informacion disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-epochs1 | 915.853 | no disponible | greedy_delivery ~0.70-0.75 en `clawgrab` | Apache 2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | referenciado como checkpoint base |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede producir acciones erroneas fuera de la distribucion de entrenamiento del entorno `clawgrab`.
- Limitaciones de contexto o idioma: no se especifican; el modelo no es un modelo de lenguaje general y no se documentan idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se indican restricciones adicionales.
- Caveats para produccion: el modelo esta entrenado y evaluado unicamente en el entorno `clawgrab`; no hay evidencia de transferencia a robots reales ni a otras tareas. Las metricas publicadas (greedy_delivery ~0.70-0.75) muestran un rendimiento moderado, no saturado, y el historial presenta fluctuaciones (por ejemplo, caida a 0.675 en la iteracion 40). El numero de descargas (58) y likes (0) indica una adopcion muy limitada, por lo que no existe validacion comunitaria. La arquitectura interna no esta documentada, lo que dificulta auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-epochs1
- Pagina del libro / material docente: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Checkpoint base referenciado: aegean-ai/picovla-d-clawgrab-bc@v3 (sin URL directa en la informacion disponible)
