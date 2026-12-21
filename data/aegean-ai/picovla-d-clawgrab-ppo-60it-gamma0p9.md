# aegean-ai/picovla-d-clawgrab-ppo-60it-gamma0p9

## Resumen

PicoVLA-D clawgrab PPO 60it gamma0p9 es un modelo de politica para robots (VLA, Vision-Language-Action) desarrollado por aegean-ai. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) del modelo base `aegean-ai/picovla-d-clawgrab-bc@v3`, que parte de una politica entrenada por clonacion de comportamiento (behavioral cloning). El objetivo es optimizar una recompensa dispersa de "delivery" en una tarea concreta de agarre (clawgrab).

El modelo tiene 915.853 parametros en sus pesos completos segun los metadatos del Hub, lo que lo situa en la categoria de modelos ultraligeros, adecuados para inferencia en entornos con recursos muy limitados. La variante publicada usa un factor de descuento gamma de 0.9 y 60 iteraciones de entrenamiento PPO con un horizonte de 64 pasos.

Su relevancia radica en documentar de forma reproducible el proceso de ajuste por RL sobre una politica de imitacion en el dominio de manipulacion robotica, con historial de metricas publico (rollout_delivery, greedy_delivery, approx_kl) que permite evaluar la estabilidad del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action); arquitectura interna no disponible |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de entrenamiento: 64 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por refuerzo (PPO) de la politica `aegean-ai/picovla-d-clawgrab-bc@v3`, entrenada previamente por clonacion de comportamiento. La arquitectura exacta (backbone visual, codificador de lenguaje, cabeza de accion) no se detalla en la informacion disponible; los metadatos indican un total de 915.853 parametros.

La configuracion de PPO publicada incluye: clip 0.2, critic_warmup 5, detach_critic activado, 4 epochs por iteracion, gamma 0.9, lambda 0.95, horizonte 64, 60 iteraciones, learning rate 3e-05, max_kl 0.01, minibatch 1024, 128 entornos paralelos (n_envs), semilla 0 y temperatura 0.5. El historial de entrenamiento registra `rollout_delivery` y `greedy_delivery` cada 10 iteraciones: la recompensa de rollout pasa de 0.688 en la iteracion 1 a 0.49 en la 60, y la greedy de 0.692 a 0.452, con approx_kl controlado por debajo de 0.04 en todo el proceso. Estos datos sugieren que el ajuste PPO no mejoro la recompensa respecto al punto de partida en esta configuracion concreta.

## Capacidades

- Generacion de acciones de manipulacion robotica en tareas de agarre (clawgrab), condicionadas por observaciones visuales y de estado.
- Politica estocastica con temperatura configurable (0.5 en entrenamiento) y modo greedy para evaluacion determinista.
- Entrenamiento con recompensa dispersa de "delivery" en un entorno simulado con 128 instancias paralelas.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision generalista fuera del dominio de la tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo aplicado a VLA: el modelo sirve como referencia reproducible de un pipeline PPO sobre una politica BC, con hiperparametros e historial de metricas publicados.
- Evaluacion comparativa de configuraciones PPO: al existir variantes con distintos valores de gamma (esta es gamma 0.9), permite estudiar el efecto del descuento en la recompensa dispersa de delivery.
- Tareas de agarre en simulacion: uso directo como politica de control en el entorno clawgrab para medir tasas de exito greedy y de rollout.
- Prototipado de pipelines de robotica en recursos limitados: con menos de un millon de parametros, es viable ejecutarlo en CPU o en GPUs de gama baja para pruebas rapidas.
- Docencia y formacion: el modelo acompana a una pagina de libro sobre PPO para VLA (https://aegean.ai/aiml-common/lectures/vla/ppo-vla), por lo que encaja como ejemplo practico en cursos de RL y robotica.
- Baseline para ajustes posteriores: al partir de una politica BC conocida, puede servir como punto de comparacion frente a nuevas variantes de PPO o de otros algoritmos de RL.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las metricas de entrenamiento de la model card:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 4.19e-09 |
| 10 | 0.648 | 0.65 | 0.0304 |
| 20 | 0.656 | 0.664 | 0.037 |
| 30 | 0.667 | 0.59 | 0.0127 |
| 40 | 0.601 | 0.656 | 0.00939 |
| 50 | 0.582 | 0.612 | 0.00987 |
| 60 | 0.49 | 0.452 | 0.00994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 915.853 parametros (menos de 4 MB en fp32).
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe incluso en CPU.
- Cabe en consumer GPU: si, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en hardware embebido.
- Opciones de despliegue: no se documentan servidores de inferencia especificos (vLLM, llama.cpp, Ollama, TGI); al ser un modelo de politica VLA en safetensors, su despliegue dependera del entorno de simulacion o robot para el que se use.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (VLA de menos de un millon de parametros para tareas de agarre). La unica referencia directa es el modelo base del que parte:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | Politica BC base |
| aegean-ai/picovla-d-clawgrab-ppo-60it-gamma0p9 | 915.853 | no disponible | apache-2.0 | Ajuste PPO, gamma 0.9 |

## Limitaciones y advertencias

- El historial de entrenamiento muestra un descenso de la recompensa de delivery entre la iteracion 1 (0.688) y la 60 (0.49), por lo que esta variante concreta no parece haber mejorado la politica base en la metrica publicada.
- El modelo esta especializado en una unica tarea (clawgrab con recompensa de delivery); no es un modelo generalista y no se debe esperar transferencia a otras tareas sin reentrenamiento.
- No se documentan sesgos, pero al ser una politica entrenada en simulacion, su comportamiento fuera de la distribucion de entrenamiento es incierto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe el riesgo de acciones erroneas fuera de la distribucion.
- No se especifican idiomas ni capacidades linguisticas; la informacion sobre el componente de lenguaje no esta disponible.
- La licencia apache-2.0 permite uso comercial, pero el autor no documenta condiciones adicionales ni garantias de idoneidad para produccion.
- El tamano del repositorio figura como 0.0 GB en los metadatos, lo que puede indicar que los pesos no estan completos o que el reporte del Hub es impreciso; conviene verificar antes de su uso.
- No hay pipeline declarado en el Hub, por lo que la integracion con herramientas estandar de inferencia no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-gamma0p9
- Modelo base: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
- Pagina del libro sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
