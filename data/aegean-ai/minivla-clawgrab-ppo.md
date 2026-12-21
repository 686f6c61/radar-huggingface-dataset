# aegean-ai/minivla-clawgrab-ppo

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, orientado a tareas de manipulacion robotica. La variante `minivla-clawgrab-ppo` corresponde a un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica de clonacion de comportamiento (behavioral cloning) previa (`aegean-ai/picovla-d-clawgrab-bc@v3`), entrenada contra una recompensa dispersa de entrega en el entorno ClawGrab.

El entrenamiento se realizo durante 100 iteraciones con 128 entornos paralelos, horizonte de 64 pasos y una tasa de aprendizaje de 3e-05, con un presupuesto de divergencia KL limitado (`max_kl` 0.01) y clipping de 0.2. Los metadatos del Hub indican 915.853 parametros totales, lo que lo situa en la categoria de modelos ultraligeros aptos para inferencia en entornos con recursos muy limitados.

Su relevancia radica en que documenta de forma reproducible la comparativa entre clonacion de comportamiento y aprendizaje por refuerzo en politicas VLA pequenas, con metricas de entrenamiento publicadas que muestran una mejora de la tasa de entrega greedy desde 0.692 en la iteracion 1 hasta 0.82 en la iteracion 100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion), no se detalla la arquitectura interna |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de encoder visual, backbone de lenguaje o cabeza de accion). Se sabe que es un modelo VLA de la familia PicoVLA-D, con 915.853 parametros, y que la variante `clawgrab-ppo` parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3`, una politica entrenada por clonacion de comportamiento.

El ajuste se realizo con PPO durante 100 iteraciones, con los siguientes hiperparametros: `clip` 0.2, `critic_warmup` 5, `epochs` 4, `gamma` 0.99, `lam` 0.95, `lr` 3e-05, `max_kl` 0.01, `minibatch` 1024, `n_envs` 128, `horizon` 64 y `temp` 0.5. La recompensa empleada es una recompensa dispersa de entrega (`delivery`) en el entorno ClawGrab. El historial registra `rollout_delivery` y `greedy_delivery` cada 10 iteraciones.

La evolucion de `greedy_delivery` muestra un crecimiento no monotono: 0.692 (iteracion 1), 0.75 (10), 0.762 (20), 0.732 (30), 0.668 (40), 0.642 (50), 0.692 (60), 0.694 (70), 0.772 (80), 0.812 (90) y 0.82 (100). El `rollout_delivery` alcanza su maximo en la iteracion 90 con 0.807 y cae a 0.728 en la 100, lo que sugiere cierta varianza entre la politica estocastica y la greedy.

## Capacidades

- Generacion de acciones motoras para tareas de manipulacion robotica en el entorno ClawGrab.
- Procesamiento conjunto de observaciones visuales y de lenguaje (VLA), segun la denominacion del modelo.
- Politica entrenada para maximizar una recompensa de entrega (`delivery`) en un entorno de simulacion.
- Inferencia en modo greedy (`greedy_delivery`) y en modo estocastico con temperatura 0.5 (`rollout_delivery`).
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad generica; el modelo opera en episodios de horizonte 64.
- Capacidades multilingues: no disponible.
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el modelo sirve como referencia reproducible para comparar PPO frente a clonacion de comportamiento en politicas VLA pequenas, con hiperparametros y curvas de recompensa publicadas.
- Evaluacion de recompensas dispersas: permite estudiar como una politica de 915.853 parametros aprende una tarea de entrega con senal de recompensa escasa y un presupuesto KL acotado (`max_kl` 0.01).
- Despliegue en simulacion de bajo coste: al tratarse de un modelo sub-millon de parametros, puede ejecutarse en CPU o en GPU de gama baja para cerrar el bucle de control en entornos simulados.
- Linea base para experimentos de RL: util como punto de partida (`start`) para nuevos ajustes con PPO, dado que la configuracion completa esta documentada.
- Estudio de la brecha entre politica estocastica y greedy: los datos de `rollout_delivery` frente a `greedy_delivery` permiten analizar la varianza de la politica en tareas de manipulacion.
- Docencia y formacion: vinculado a la pagina de lecturas de aegean.ai sobre VLA y comparativa BC frente a RL, puede emplearse como ejemplo practico en cursos de robotica y aprendizaje profundo.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las metricas de entrenamiento del entorno ClawGrab (tasa de entrega, no benchmarks estandar como MMLU o HumanEval):

| Iteracion | rollout_delivery | greedy_delivery |
|---|---|---|
| 1 | 0.688 | 0.692 |
| 10 | 0.703 | 0.75 |
| 20 | 0.777 | 0.762 |
| 30 | 0.707 | 0.732 |
| 40 | 0.621 | 0.668 |
| 50 | 0.703 | 0.642 |
| 60 | 0.599 | 0.692 |
| 70 | 0.628 | 0.694 |
| 80 | 0.707 | 0.772 |
| 90 | 0.807 | 0.812 |
| 100 | 0.728 | 0.82 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 915.853 parametros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16), mas el coste de las observaciones visuales y del entorno de simulacion.
- GPU recomendadas: cualquier GPU consumer es suficiente; el cuello de botella sera el simulador, no el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: no se especifican en la model card; al usar safetensors, es compatible con cargadores estandar de PyTorch/Hugging Face. No hay indicios de soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El entrenamiento uso 128 entornos en paralelo con horizonte 64, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo | 915.853 | no disponible | greedy_delivery 0.82 (iter. 100, ClawGrab) | apache-2.0 | Hugging Face |
| aegean-ai/picovla-d-clawgrab-bc@v3 | no disponible | no disponible | politica base de clonacion de comportamiento | no disponible | Hugging Face (referenciado como `start`) |
| Otros modelos VLA de gran escala (p. ej. familias OpenVLA o RT-2) | orden de miles de millones | no disponible | no disponible en esta ficha | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; los modelos VLA publicos habituales son ordenes de magnitud mayores en parametros.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea y entorno (ClawGrab); no es un modelo de proposito general.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni evaluacion fuera de distribucion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede fallar en estados no vistos durante el entrenamiento.
- La curva de `greedy_delivery` no es monotona (caidas hasta 0.642 en la iteracion 50), lo que indica inestabilidad durante el entrenamiento; el checkpoint final no es necesariamente el mejor en todas las metricas (`rollout_delivery` maximo en la iteracion 90).
- No se especifican los idiomas ni si el modelo procesa instrucciones en lenguaje natural.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos del entorno de simulacion ClawGrab, que no se detallan.
- Para produccion en robotica real seria necesario validar la transferencia sim-a-real, no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo
- Pagina de la leccion (BC vs RL): https://aegean.ai/aiml-common/lectures/vla/bc-vs-rl
- Checkpoint base referenciado: aegean-ai/picovla-d-clawgrab-bc@v3 (en Hugging Face, sin URL directa en la informacion disponible)
