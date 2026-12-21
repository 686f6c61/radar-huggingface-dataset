# aegean-ai/picovla-d-clawgrab-ppo-400k

## Resumen

PicoVLA-D clawgrab PPO 400k es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, especializado en la tarea de manipulacion robotica "clawgrab" (agarre con pinza). Se trata de un ajuste fino mediante aprendizaje por refuerzo con PPO (Proximal Policy Optimization) durante 400.000 pasos de entorno, partiendo de una politica previamente entrenada por clonacion de comportamiento (behavioral cloning) identificada como `aegean-ai/picovla-d-clawgrab-bc@v3`.

El modelo resuelve el problema de la entrega dispersa de recompensas (sparse delivery reward) en tareas de control robotico, donde la senal de exito es poco frecuente y dificil de aprender con metodos supervisados. Con aproximadamente 915.853 parametros de pesos completos segun los metadatos del Hub, se trata de un modelo muy compacto orientado a despliegue en entornos de simulacion o robotica de bajo coste computacional. Su relevancia radica en demostrar que politicas VLA pequenas pueden mejorar de forma medible mediante RL: la tasa de exito greedy pasa de 0,692 en el paso 0 a 0,764 en el paso 401.408.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de backbone visual, codificador de lenguaje o cabecera de accion). Lo que si se documenta es el procedimiento de entrenamiento por refuerzo: PPO con los siguientes hiperparametros: clip 0,2, critic_warmup 5, epochs 4, eval_every 8, gamma 0,99, horizon 64, lambda 0,95, learning rate 1e-5, max_kl 0,01, minibatch 1024, 128 entornos en paralelo, temperatura 0,5 y un maximo de 400.000 pasos.

El entrenamiento parte de la politica `aegean-ai/picovla-d-clawgrab-bc@v3` (clonacion de comportamiento) y optimiza contra una recompensa de entrega dispersa. La historia de entrenamiento registra metricas de `rollout_delivery` y `greedy_delivery`: la tasa greedy progresa desde 0,692 hasta 0,764-0,77 en los ultimos puntos de control, mientras que la tasa de rollout oscila entre 0,667 y 0,821, lo que sugiere cierta varianza en la evaluacion estocastica.

## Capacidades

- Control robotico de manipulacion: tarea especifica de agarre con pinza ("clawgrab").
- Politica de accion entrenada por refuerzo (PPO) sobre una politica base de clonacion de comportamiento.
- Evaluacion en entorno con 128 instancias paralelas y horizonte de 64 pasos.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision general ni tool calling.
- No se documenta soporte multilingue ni modo de razonamiento.
- No se documenta soporte de agentes multi-paso fuera del bucle de control del entorno.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo actua como politica de control para tareas de agarre con pinza, ejecutando acciones a partir de observaciones visuales y de estado; su tamano reducido (menos de un millon de parametros) permite ejecutarlo en bucles de control de alta frecuencia.
- Investigacion en aprendizaje por refuerzo para robotica: sirve como referencia reproducible de un pipeline PPO sobre una politica BC, con hiperparametros y curva de aprendizaje documentados, util para comparar tecnicas de RL en tareas de recompensa dispersa.
- Entrenamiento de politicas base (warm-start): el checkpoint puede emplearse como inicializacion para experimentos posteriores de RL o fine-tuning en tareas de agarre relacionadas.
- Evaluacion de robustez de politicas VLA: la metrica `greedy_delivery` frente a `rollout_delivery` permite analizar la brecha entre comportamiento determinista y estocastico en despliegue.
- Docencia y formacion: vinculado a la pagina de libro/curso de aegean.ai sobre VLA y GRPO, puede usarse como ejemplo practico en materiales educativos de robotica y RL.
- Despliegue en robotica de bajo coste: al ser un modelo de menos de 1M de parametros, es viable en hardware embebido o en entornos simulados con recursos limitados, siempre que la arquitectura completa (codificadores incluidos) lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de exito de la tarea `delivery` durante el entrenamiento:

| Pasos | Segundos | rollout_delivery | greedy_delivery |
|---|---|---|---|
| 0 | 0 | n/a | 0,692 |
| 65.536 | 59,8 | 0,700 | 0,704 |
| 131.072 | 138 | 0,667 | 0,740 |
| 196.608 | 216 | 0,732 | 0,760 |
| 262.144 | 301 | 0,752 | 0,772 |
| 327.680 | 390 | 0,718 | 0,756 |
| 393.216 | 477 | 0,821 | 0,770 |
| 401.408 | 494 | 0,697 | 0,764 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parametros de pesos, el modelo en si ocupa unos pocos megabytes en fp32 (aproximadamente 3,7 MB), pero la arquitectura completa (codificadores visuales y de lenguaje) no esta documentada.
- GPU recomendadas: no disponible; por el tamano declarado, cualquier GPU consumer moderna deberia ser suficiente para los pesos del modelo.
- Cabe en GPU consumer: previsiblemente si, dado el numero de parametros, aunque no se especifica el coste de los componentes auxiliares.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de politica robotica, el despliegue tipico seria mediante un runtime de simulacion o control robotico no especificado.
- Latencia y throughput estimados: no disponible. El entrenamiento completo de 400.000 pasos con 128 entornos paralelos tardo 494 segundos segun la historia de entrenamiento, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de politicas VLA para manipulacion robotica, pero no se han facilitado datos de alternativas como OpenVLA, Octo, RT-2 ni similares para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoVLA-D clawgrab PPO 400k | 915.853 | no disponible | greedy_delivery 0,764 | Apache 2.0 | Hugging Face |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea muy especifica: el modelo esta entrenado exclusivamente para la tarea "clawgrab" con recompensa de entrega; no es un modelo generalista de lenguaje ni de vision.
- Varianza en evaluacion: `rollout_delivery` oscila entre 0,667 y 0,821 a lo largo del entrenamiento, lo que indica sensibilidad a la estocasticidad de la politica.
- Sin documentacion de arquitectura: no se detalla el backbone visual, el codificador de lenguaje ni la interfaz de observacion/accion, lo que dificulta su reproduccion o integracion.
- Sin datos de idiomas ni de cuantizacion: no se especifica soporte multilingue ni formatos de cuantizacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de sobreajuste al entorno de entrenamiento: al entrenarse con 128 entornos paralelos y una recompensa especifica, el comportamiento fuera de la distribucion de entrenamiento no esta caracterizado.
- Sin benchmarks estandar: no hay evaluaciones independientes que validen el rendimiento fuera de la metrica interna de entrega.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-400k
- Pagina del libro/curso: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
- Politica base (clonacion de comportamiento): aegean-ai/picovla-d-clawgrab-bc@v3 (referenciada en la model card; URL no proporcionada)
