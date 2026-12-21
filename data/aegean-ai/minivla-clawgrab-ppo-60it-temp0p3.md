# aegean-ai/minivla-clawgrab-ppo-60it-temp0p3

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, orientado a tareas de manipulacion robotica. La variante `minivla-clawgrab-ppo-60it-temp0p3` corresponde a un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica previamente entrenada por imitacion (behavioral cloning) para la tarea de agarre con garra (clawgrab). El entrenamiento optimiza una recompensa dispersa de entrega, con 60 iteraciones, temperatura de muestreo 0.3 y un horizonte de 64 pasos.

El modelo parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y aplica un bucle de refuerzo con 128 entornos paralelos, minibatch de 1024 y una tasa de aprendizaje de 3e-5. Los pesos ocupan un total de 915.853 parametros, lo que lo situa en la categoria de modelos muy compactos, adecuados para inferencia en entornos con recursos limitados o despliegue embebido en plataformas roboticas.

Su relevancia radica en documentar un flujo completo de entrenamiento VLA: desde la politica de imitacion hasta el refinamiento con RL, con hiperparametros y metricas de entrenamiento publicadas de forma transparente. La licencia Apache 2.0 facilita su reutilizacion en investigación y aplicaciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de encoder visual, backbone de lenguaje o cabezal de accion). Se trata de un modelo VLA de tipo PicoVLA-D, disenado para mapear observaciones visuales y posiblemente instrucciones de lenguaje a acciones de control en un entorno de manipulacion robotica. El tamano de 915.853 parametros sugiere un diseno muy compacto, probablemente con encoders reducidos o destilados.

El entrenamiento consta de dos fases: una politica inicial de behavioral cloning (`picovla-d-clawgrab-bc@v3`) y un ajuste posterior con PPO durante 60 iteraciones. Los hiperparametros publicados incluyen clip 0.2, gamma 0.99, lambda 0.95, epochs 4, critic warmup 5, detach critic activado, max KL 0.01, minibatch 1024, 128 entornos, horizonte 64 y learning rate 3e-5. La recompensa es dispersa y se mide como tasa de entrega (`delivery`). Las metricas de entrenamiento muestran una tasa de entrega en rollout que oscila entre 0.671 y 0.814, y una tasa greedy entre 0.666 y 0.748, con un KL aproximado maximo de 0.0235.

## Capacidades

- Control de manipulacion robotica para la tarea de agarre con garra (clawgrab) y entrega.
- Politica entrenada por refuerzo (PPO) sobre una base de imitacion.
- Inferencia tanto en modo estocastico (rollout, temperatura 0.3) como greedy.
- Procesamiento de observaciones visuales (por su naturaleza VLA), aunque los detalles de entrada no estan disponibles.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.
- No se documenta soporte de vision general fuera del bucle de control.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo puede ejecutar la politica de agarre y entrega en entornos simulados con 128 instancias paralelas, aprovechando el horizonte de 64 pasos para tareas de pick-and-place.
- Despliegue en robotica de bajo coste: con menos de un millon de parametros, es viable ejecutarlo en controladores embebidos o GPUs de gama baja para tareas de agarre en linea.
- Investigacion en RL para VLA: sirve como referencia reproducible de un flujo BC + PPO con hiperparametros y metricas publicadas, util para comparar tecnicas de ajuste fino.
- Benchmark de recompensas dispersas: el modelo permite estudiar el efecto de recompensas sparse en tareas de entrega, con curvas de delivery documentadas por iteracion.
- Base para ajuste fino en tareas de agarre especificas: al partir de un checkpoint BC, se puede reentrenar con PPO para nuevas variantes de objeto o garra.
- Evaluacion de politicas greedy frente a estocasticas: las metricas publicadas permiten comparar el rendimiento de ambos modos en la misma tarea.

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

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 915.853 parametros; no disponible un calculo exacto por falta de detalles de arquitectura.
- GPU recomendadas: no disponible; por el tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente, e incluso CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPUs modernas.
- Opciones de despliegue: no se documentan frameworks especificos (vLLM, llama.cpp, Ollama, TGI). Al ser safetensors, requeriria un runtime compatible con el codigo del proyecto PicoVLA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (VLA compactos para manipulacion) en la informacion proporcionada. No disponible.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (clawgrab con recompensa de entrega); no es un modelo generalista.
- La tasa de entrega greedy final es 0.714, lo que implica aproximadamente un 28,6% de fallos en la tarea objetivo.
- La varianza entre iteraciones es notable (rollout_delivery oscila entre 0.671 y 0.814), lo que sugiere inestabilidad en el entrenamiento RL.
- No se documentan sesgos, pero al ser un modelo de control fisico, los fallos pueden traducirse en danos materiales o comportamiento inseguro en robots reales.
- No se especifican idiomas ni capacidades de lenguaje; no debe asumirse soporte multilingue.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni soporte.
- El modelo card indica que parte de un checkpoint BC concreto (`@v3`); la reproducibilidad depende de la disponibilidad de ese checkpoint.
- No se documenta el entorno de simulacion ni la distribucion de objetos, por lo que la generalizacion fuera del dominio de entrenamiento es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp0p3
- Pagina del libro/curso: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Checkpoint base: aegean-ai/picovla-d-clawgrab-bc@v3 (referenciado en la model card)
