# aegean-ai/picovla-d-clawgrab-ppo-60it-detachcriticfalse

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, orientado a control robotico en tareas de manipulacion. En concreto, esta variante ha sido ajustada mediante aprendizaje por refuerzo con PPO (Proximal Policy Optimization) sobre una politica base entrenada por imitacion (behavioral cloning), optimizando una recompensa dispersa de "entrega" (delivery) en un entorno de agarre con pinza (clawgrab). El identificador indica que se trata de la variante `detachcriticfalse`, es decir, con el gradiente del critico propagandose al tronco del modelo durante el entrenamiento.

El modelo parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y ejecuta 60 iteraciones de PPO con horizonte de 64 pasos, 128 entornos en paralelo y un tamano de minibatch de 1024. Los metadatos del Hub indican 915.853 parametros en los pesos, lo que lo situa en la categoria de modelos muy ligeros, adecuados para inferencia en robotica embebida o simulacion a alta frecuencia.

La relevancia actual radica en que los modelos VLA de pequeno tamano que combinan imitacion y refuerzo permiten cerrar el bucle de control en tiempo real sobre hardware modesto, algo critico en robotica manipulativa donde la latencia de inferencia condiciona la estabilidad de la politica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion), no disponible el detalle interno |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA: recibe observaciones visuales y potencialmente instrucciones en lenguaje, y emite acciones de control. No se dispone en la informacion proporcionada de detalles sobre el backbone visual, el codificador de lenguaje ni la cabeza de accion. El entrenamiento se realiza en dos fases: primero un ajuste por imitacion (behavioral cloning) a partir del checkpoint `picovla-d-clawgrab-bc@v3`, y despues un ajuste con PPO contra una recompensa dispersa de entrega.

La configuracion de PPO incluye clip de 0.2, gamma 0.99, lambda 0.95, learning rate 3e-5, 4 epocas por iteracion, minibatch de 1024, 128 entornos paralelos, horizonte de 64 pasos, warmup del critico de 5 iteraciones y un limite de KL aproximado de 0.01. La variante `detachcriticfalse` implica que el gradiente del critico no se desacopla del tronco, lo que afecta a como se actualizan conjuntamente las representaciones compartidas entre politica y critico.

## Capacidades

- Control robotico de manipulacion: genera acciones de agarre y entrega en el entorno clawgrab.
- Aprendizaje por refuerzo con recompensa dispersa: la politica ha sido optimizada para maximizar la tasa de entrega.
- Inferencia en bucle cerrado: el modelo esta pensado para ser consultado en cada paso del episodio (horizonte de 64).
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento explicito.
- No se dispone de informacion sobre capacidades de vision mas alla de la observacion propia del entorno de simulacion.

## Casos de uso

- Manipulacion robotica simulada: el modelo puede controlar un brazo con pinza en tareas de agarre y entrega dentro del simulador clawgrab, aprovechando su baja huella de parametros para ejecutar rollouts a alta frecuencia.
- Investigacion en aprendizaje por refuerzo para VLA: sirve como referencia reproducible de un pipeline BC + PPO con recompensa dispersa y configuracion documentada, util para comparar variantes como `detachcritic`.
- Prototipado de politicas en robotica de bajo coste: con menos de un millon de parametros, es viable desplegarlo en placas embebidas o GPUs de gama baja para pruebas de concepto.
- Evaluacion de tecnicas de estabilizacion de PPO: los historicos de `approx_kl` y `delivery` permiten estudiar el colapso de la recompensa observado tras la iteracion 1.
- Benchmark de metodos de imitacion + refuerzo: util como linea base para comparar contra variantes con critico desacoplado (`detachcritictrue`) u otras configuraciones de PPO.
- Docencia en cursos de VLA: el modelo y su configuracion estan asociados a una pagina de curso publica, lo que facilita su uso como ejemplo practico en formacion.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de entrenamiento registradas en la model card:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.224 | 0.103 |
| 10 | 0 | 0 | 0.0139 |
| 20 | 0 | 0 | 0.00237 |
| 30 | 0 | 0 | 0.01 |
| 40 | 0 | 0 | 0.00705 |
| 50 | 0 | 0 | 0.00685 |
| 60 | 0 | 0 | 0.0048 |

No se han publicado resultados de benchmarks en la informacion disponible. Cabe senalar que la tasa de entrega cae a cero a partir de la iteracion 10, lo que sugiere un colapso de la politica durante el ajuste con PPO.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 915.853 parametros; no se dispone de datos oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se especifican requisitos oficiales.
- Cabe en GPU consumer: si, practicamente en cualquier GPU actual e incluso en CPU.
- Opciones de despliegue: no se documentan opciones oficiales; al ser safetensors, requeriria un cargador compatible con la arquitectura VLA concreta, no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la familia PicoVLA-D de aegean-ai, y la unica referencia interna es el checkpoint base `aegean-ai/picovla-d-clawgrab-bc@v3`, del que deriva.

## Limitaciones y advertencias

- Colapso de la politica: las metricas muestran `delivery` igual a 0 desde la iteracion 10 hasta la 60, tanto en rollout como en greedy, lo que indica que el checkpoint final probablemente no resuelve la tarea.
- Recompensa dispersa: el ajuste con recompensa dispersa en horizontes de 64 pasos es propenso a inestabilidad, como refleja la caida de rendimiento.
- Dominio muy restringido: el modelo esta especializado en el entorno clawgrab; no se espera generalizacion fuera de el.
- Sin informacion sobre sesgos, alucinacion o comportamiento linguistico: al no documentarse capacidades de lenguaje, no aplican las advertencias habituales de LLM, pero tampoco hay garantias.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias.
- Ausencia de documentacion de arquitectura: no se detalla el backbone visual ni el formato de observaciones, lo que dificulta la reutilizacion fuera del pipeline original.
- Uso en produccion: no recomendado sin una reevaluacion previa, dado el rendimiento nulo reportado en las ultimas iteraciones.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-detachcriticfalse
- Pagina del curso / documentacion: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
- Checkpoint base: aegean-ai/picovla-d-clawgrab-bc@v3 (referenciado en la model card, sin URL directa en la informacion proporcionada)
