# aegean-ai/picovla-d-clawgrab-ppo-60it-temp0p3

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, orientado a tareas de manipulacion robotica. En concreto, esta variante es un ajuste fino mediante PPO (Proximal Policy Optimization) de una politica de clonacion de comportamiento (behavioral cloning) sobre la tarea "clawgrab" (agarre con pinza), optimizando una recompensa dispersa de entrega. El modelo parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y se entrena con temperatura 0.3 durante 60 iteraciones.

La relevancia de esta ficha radica en que documenta un caso concreto de aplicacion de aprendizaje por refuerzo sobre politicas VLA, un area emergente donde los modelos combinan percepcion visual, comprension del lenguaje y generacion de acciones motoras. El modelo es extremadamente pequeno (915.853 parametros segun los metadatos del Hub), lo que lo hace adecuado para experimentacion y despliegue en entornos simulados o hardware de bajo coste.

No se dispone de informacion sobre arquitectura detallada, idiomas soportados ni pipeline en el Hub. La licencia es Apache 2.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA, probablemente transformer pequeno; no se detalla) |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible (horizonte de entrenamiento: 64 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA (Vision-Language-Action) ajustado mediante PPO sobre una politica inicial de clonacion de comportamiento. El entrenamiento se realizo con los siguientes hiperparametros: 60 iteraciones, 128 entornos paralelos, minibatch de 1024, learning rate 3e-05, gamma 0.99, lambda 0.95, clip 0.2, 4 epocas por iteracion, warmup del critico de 5 iteraciones con critico separado (detach_critic=True), max_kl 0.01 y horizonte de 64 pasos. La temperatura de muestreo fue 0.3 y la semilla 0.

La recompensa optimizada es una recompensa dispersa de entrega ("sparse delivery reward") en la tarea clawgrab. El historial de entrenamiento muestra la tasa de entrega en rollout y en modo greedy, junto con la KL aproximada. Los valores de `rollout_delivery` oscilan entre 0.671 y 0.814 a lo largo de las 60 iteraciones, y `greedy_delivery` entre 0.666 y 0.748. La KL aproximada se mantiene controlada (maximo 0.0235 en la iteracion 20), lo que sugiere un ajuste estable sin divergencia respecto a la politica base. No se detalla la composicion del dataset de entrenamiento ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica en tareas de agarre (clawgrab).
- Percepcion visual integrada (VLA) para interpretar el entorno y decidir acciones.
- Ajuste por refuerzo con PPO sobre politica de clonacion de comportamiento.
- Operacion en modo estocastico (rollout con temperatura 0.3) y modo greedy.
- Entrenamiento con recompensa dispersa de entrega, lo que implica capacidad de aprendizaje a partir de senales de recompensa poco frecuentes.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingue ni thinking mode.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el modelo sirve como referencia reproducible de un pipeline PPO sobre una politica VLA, con hiperparametros y metricas documentados, util para comparar tecnicas de RL en manipulacion.
- Simulacion de tareas de agarre en entornos controlados: puede desplegarse en simuladores roboticos para evaluar politicas de clawgrab antes de transferir a hardware real.
- Educacion y docencia en VLA y RL: el modelo acompania una pagina de libro (`aegean.ai/aiml-common/lectures/vla/ppo-vla`), por lo que es adecuado como ejemplo practico en cursos sobre vision-lenguaje-accion.
- Prototipado rapido de politicas de manipulacion: con menos de un millon de parametros, permite iterar en hardware modesto (CPU o GPU consumer) sin infraestructura pesada.
- Evaluacion de tecnicas de estabilidad en PPO: las metricas de KL aproximada y la separacion del critico permiten estudiar el efecto de `detach_critic`, `max_kl` y `critic_warmup` en tareas con recompensa dispersa.
- Base para fine-tuning en tareas de agarre especificas: al partir de un checkpoint BC y estar bajo Apache 2.0, puede reentrenarse con PPO para nuevas variantes de clawgrab o entornos similares.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son las metricas de entrenamiento de la model card:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.711 | 0.692 | 7.93e-09 |
| 10 | 0.77 | 0.72 | 0.015 |
| 20 | 0.728 | 0.738 | 0.0235 |
| 30 | 0.814 | 0.718 | 0.0135 |
| 40 | 0.741 | 0.748 | 0.0106 |
| 50 | 0.671 | 0.666 | 0.0203 |
| 60 | 0.761 | 0.714 | 0.0178 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp32 dado el tamano de 915.853 parametros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16), mas el coste de las entradas visuales no especificadas.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: no se especifican en la model card; al estar en safetensors, puede cargarse con `transformers` o `safetensors` en Python. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los VLA tipicos de la literatura (como RT-2, OpenVLA o Octo) tienen ordenes de magnitud mas de parametros (miles de millones) y no son directamente comparables con este modelo de 915.853 parametros. Se indica "no disponible" para una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de robotica entrenado en una tarea concreta (clawgrab), su comportamiento fuera de esa distribucion es impredecible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas o inestables en entornos no vistos.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el horizonte de entrenamiento es de 64 pasos, por lo que tareas mas largas pueden degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo es un experimento de investigacion (60 iteraciones de PPO, semilla unica, sin evaluacion en hardware real documentada). Las metricas de entrega no superan el 0.814 en rollout, lo que indica que la tarea no esta resuelta de forma fiable. No hay informacion sobre robustez, seguridad ni validacion externa. El repo tiene 0.0 GB y 57 descargas, lo que sugiere un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-temp0p3
- Pagina del libro (documentacion del pipeline PPO-VLA): https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Checkpoint base de clonacion de comportamiento: aegean-ai/picovla-d-clawgrab-bc@v3 (referenciado en la model card; no se proporciona URL directa)
