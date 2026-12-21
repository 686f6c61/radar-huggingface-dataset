# aegean-ai/minivla-clawgrab-ppo-60it-maxklnone

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, orientado a tareas de manipulacion robotica en el entorno simulado ClawGrab. Esta ficha concreta corresponde a la variante `minivla-clawgrab-ppo-60it-maxklnone`, obtenida tras 60 iteraciones de ajuste fino con PPO (Proximal Policy Optimization) sobre una recompensa dispersa de entrega, partiendo de una politica de clonacion de comportamiento (`aegean-ai/picovla-d-clawgrab-bc@v3`).

El modelo se publica en formato safetensors con licencia Apache 2.0 y un total de 915,853 parametros en los pesos, lo que lo situa en la categoria de modelos ultraligeros. Su interes radica en documentar el efecto de eliminar el corte temprano por divergencia KL (`max_kl = None`) durante el ajuste con PPO, un detalle relevante para investigadores que reproducen experimentos de RL sobre politicas VLA.

La model card incluye la configuracion completa del entrenamiento y la traza de metricas por iteracion, lo que permite auditar el proceso. No se proporcionan datos sobre arquitectura interna, contexto, idiomas ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; arquitectura interna no documentada) |
| Parametros totales | 915.853 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una politica VLA (vision-lenguaje-accion) ajustada mediante PPO sobre una recompensa dispersa de entrega en el entorno ClawGrab. El punto de partida es la politica de clonacion de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`. La configuracion de PPO registrada en la model card incluye: `clip = 0.2`, `gamma = 0.99`, `lam = 0.95`, `lr = 3e-05`, `epochs = 4`, `minibatch = 1024`, `n_envs = 128`, `horizon = 64`, `critic_warmup = 5`, `detach_critic = True`, `temp = 0.5` y `seed = 0`. La variante se distingue por fijar `max_kl = None`, es decir, sin corte temprano por divergencia KL.

La traza de entrenamiento muestra una caida inicial de la tasa de entrega entre la iteracion 1 (0.688 en rollout, 0.692 en greedy) y la iteracion 20 (0.487 y 0.506), seguida de una recuperacion progresiva hasta la iteracion 60 (0.597 en rollout, 0.642 en greedy). La KL aproximada se mantiene baja durante todo el proceso (maximo de 0.24 en la iteracion 10, descendiendo a 0.0112 en la iteracion 60), lo que sugiere que la ausencia de corte por KL no provoco divergencias severas en este caso concreto.

## Capacidades

- Generacion de acciones motoras en el entorno simulado ClawGrab a partir de observaciones visuales y de la tarea.
- Politica de control entrenada con refuerzo (PPO) sobre recompensa dispersa de entrega.
- Punto de partida de clonacion de comportamiento incluido en el linaje del modelo.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes multi-paso, vision general ni audio.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el modelo sirve como referencia reproducible de un ajuste PPO con `max_kl = None`, permitiendo comparar el efecto de eliminar el corte temprano por KL frente a variantes con limite.
- Reproduccion de experimentos VLA en simulacion: la configuracion completa y la traza de metricas permiten replicar el entrenamiento en el entorno ClawGrab con semilla fija (`seed = 0`).
- Estudio de estabilidad de PPO en politicas de clonacion de comportamiento: la evolucion de `approx_kl` y de la tasa de entrega documenta el comportamiento del algoritmo sin restriccion de divergencia.
- Linea base para comparativas de recompensas dispersas: la metrica `rollout_delivery` y `greedy_delivery` por iteracion facilita comparar variantes de recompensa o de hiperparametros.
- Evaluacion de politicas ultraligeras: con 915,853 parametros, el modelo es adecuado para pruebas de despliegue en entornos con recursos muy limitados.
- Docencia y formacion en VLA: la model card enlaza a una pagina de libro (`ppo-vla`) que sugiere uso como material didactico para explicar el ciclo PPO sobre politicas de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de entrega en el entorno ClawGrab:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 4.19e-09 |
| 10 | 0.513 | 0.566 | 0.24 |
| 20 | 0.487 | 0.506 | 0.0271 |
| 30 | 0.531 | 0.572 | 0.015 |
| 40 | 0.516 | 0.562 | 0.00996 |
| 50 | 0.589 | 0.606 | 0.0138 |
| 60 | 0.597 | 0.642 | 0.0112 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 915,853 parametros en safetensors el modelo es extremadamente pequeno y cabe con holgura en cualquier GPU consumer, aunque el coste real dependera del entorno de simulacion y de los componentes de vision no documentados.
- GPU recomendadas: no disponibles; por tamano de pesos, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) seria suficiente para la parte de red, pero el entorno ClawGrab puede imponer requisitos adicionales.
- Cabe en GPU consumer: si, segun el recuento de parametros.
- Opciones de despliegue: no disponibles; al ser un modelo de politica VLA y no un LLM de texto, las herramientas habituales (vLLM, llama.cpp, Ollama, TGI) no aplican directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLA para ClawGrab) ni datos de rendimiento de alternativas. El unico modelo relacionado mencionado es el punto de partida de clonacion de comportamiento `aegean-ai/picovla-d-clawgrab-bc@v3`, del que no se ofrecen especificaciones ni metricas comparativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo relevante es el fallo de la politica en la tarea de entrega (tasa greedy del 0.642 en la iteracion 60, es decir, aproximadamente un 36 % de fallos).
- Limitaciones de contexto o idioma: no disponibles; el modelo no documenta ventana de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo esta entrenado para un entorno simulado concreto (ClawGrab) y una tarea especifica (entrega); no hay evidencia de generalizacion a otros entornos o tareas. La ausencia de corte por KL (`max_kl = None`) implica que no hay salvaguarda automatica frente a divergencias en entrenamientos similares. La arquitectura interna y los requisitos de inferencia no estan documentados.
- El tamano del repo figura como 0.0 GB en los metadatos, lo que puede indicar un empaquetado minimo o una inconsistencia de metadatos a tener en cuenta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-maxklnone
- Pagina del libro (PPO-VLA): https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Modelo base de clonacion de comportamiento: aegean-ai/picovla-d-clawgrab-bc@v3 (referenciado en la model card; sin URL directa en la informacion disponible)
