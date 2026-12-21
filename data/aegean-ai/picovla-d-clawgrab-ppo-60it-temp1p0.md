# aegean-ai/picovla-d-clawgrab-ppo-60it-temp1p0

## Resumen

PicoVLA-D clawgrab PPO 60it temp1p0 es un modelo de vision-language-action (VLA) de la familia PicoVLA-D, desarrollado por aegean-ai y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de una política de comportamiento (behavioral cloning) previa, `aegean-ai/picovla-d-clawgrab-bc@v3`, entrenada para la tarea de manipulacion robótica "clawgrab" (agarre con pinza) con una recompensa dispersa de entrega.

El modelo es extremadamente pequeno: los metadatos del Hub indican 915.853 parametros totales, y el repositorio ocupa 0.0 GB, lo que sugiere pesos de muy baja precision o un checkpoint compacto en formato safetensors. Está pensado como material didactico y de investigacion para el aprendizaje por refuerzo aplicado a politicas VLA, segun la pagina de la asignatura enlazada en la model card.

Su relevancia radica en que documenta de forma transparente un pipeline completo de RL (BC -> PPO) sobre una politica VLA minima, con hiperparametros y curva de entrenamiento publicados, lo que facilita reproducir y estudiar el efecto del ajuste por refuerzo en tareas de control robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del backbone (no se especifica si es un transformer, un hibrido o una red convolutional con cabeza de accion). El modelo se presenta como una politica VLA de la familia PicoVLA-D, ajustada sobre un checkpoint de behavioral cloning (`aegean-ai/picovla-d-clawgrab-bc@v3`).

El entrenamiento se realizo con PPO durante 60 iteraciones (`iters: 60`) con los siguientes hiperparametros: `clip: 0.2`, `gamma: 0.99`, `lam: 0.95`, `lr: 3e-05`, `horizon: 64`, `minibatch: 1024`, `epochs: 4`, `n_envs: 128`, `max_kl: 0.01`, `critic_warmup: 5`, `detach_critic: True`, `temp: 1`, `seed: 0`. La recompensa es una senal dispersa de entrega ("sparse delivery reward"). No se detalla el numero de tokens, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO.

La curva de entrenamiento publicada muestra un incremento sostenido de `rollout_delivery` desde 0.0391 en la iteracion 1 hasta 0.679 en la iteracion 60, mientras que `greedy_delivery` se mantiene relativamente estable en torno a 0.68-0.72 (0.692 en la iteracion 1, 0.718 en la 50, 0.69 en la 60). La `approx_kl` se mantiene controlada por debajo de 0.01 en la mayoria de iteraciones, coherente con el limite `max_kl`.

## Capacidades

- Politica de control para la tarea robotica "clawgrab" (agarre con pinza) en un entorno simulado.
- Toma de decisiones secuenciales con horizonte de 64 pasos.
- Ajuste por refuerzo con recompensa dispersa de entrega.
- Generacion de acciones greedy (deterministas) y estocasticas (con temperatura 1.0).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni multilingues.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el modelo sirve como referencia reproducible de un pipeline BC + PPO sobre una politica VLA minima, con hiperparametros y curva de entrenamiento publicados.
- Docencia universitaria: la model card enlaza a una pagina de asignatura (`aegean.ai/aiml-common/lectures/vla/ppo-vla`), por lo que el modelo puede usarse como ejemplo practico en cursos de VLA y RL.
- Comparacion de variantes de PPO: al existir variantes con distinta temperatura (temp 1.0 en este caso), permite estudiar el efecto de la exploracion sobre `rollout_delivery` y `greedy_delivery`.
- Evaluacion de politicas de agarre en simulacion: puede desplegarse en el entorno "clawgrab" para medir tasas de exito de entrega antes de transferir a otros entornos.
- Baseline para fine-tuning: al partir de un checkpoint BC, sirve como punto de partida para experimentos con otras recompensas o tareas de manipulacion.
- Analisis de estabilidad de PPO: los registros de `approx_kl` y `greedy_delivery` permiten estudiar la relacion entre divergencia KL y rendimiento greedy en politicas pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la curva de entrenamiento de la tarea clawgrab:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.0391 | 0.692 | 2.21e-08 |
| 10 | 0.0809 | 0.684 | 0.0115 |
| 20 | 0.144 | 0.69 | 0.00673 |
| 30 | 0.24 | 0.678 | 0.00924 |
| 40 | 0.437 | 0.696 | 0.00889 |
| 50 | 0.662 | 0.718 | 0.00863 |
| 60 | 0.679 | 0.69 | 0.00691 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el modelo tiene 915.853 parametros y el repositorio ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos embebidos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo VLA de control, el despliegue habitual seria en el entorno de simulacion correspondiente a la tarea clawgrab.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma familia o categoria en la informacion proporcionada. Se puede mencionar como referencia interna el checkpoint base `aegean-ai/picovla-d-clawgrab-bc@v3`, del que este modelo es un fine-tune por PPO, pero no hay datos de rendimiento de ese checkpoint en la informacion disponible para comparar de forma cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-ppo-60it-temp1p0 | 915.853 | no disponible | rollout_delivery 0.679 (iter 60) | Apache 2.0 | Hugging Face |
| picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especifico para la tarea "clawgrab"; no es un modelo de proposito general y no debe usarse para generacion de texto, codigo o conversacion.
- No se documentan sesgos conocidos, pero al ser una politica entrenada en simulacion, puede presentar brecha sim-to-real no cuantificada.
- Riesgo de alucinacion no aplica en el sentido habitual, pero la politica puede producir acciones poco fiables fuera de la distribucion de entrenamiento.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta orientado a investigacion y docencia; no hay garantias de robustez en produccion.
- El rendimiento greedy (en torno a 0.69) es inferior al rollout con exploracion en la iteracion 60 (0.679), lo que sugiere que la politica aun no ha convergido completamente.
- El modelo tiene un numero muy bajo de parametros (915.853), lo que limita su capacidad de generalizacion a tareas o entornos distintos de clawgrab.
- No se proporcionan detalles sobre la arquitectura interna, lo que dificulta su integracion en pipelines estandar.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-temp1p0
- Pagina de la asignatura (model card): https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Checkpoint base referenciado: aegean-ai/picovla-d-clawgrab-bc@v3 (no se proporciona URL directa en la informacion disponible)
