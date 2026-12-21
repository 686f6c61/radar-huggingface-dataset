# aegean-ai/picovla-d-clawgrab-ppo-60it

## Resumen

PicoVLA-D (variante `clawgrab-ppo-60it`) es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, entrenado mediante aprendizaje por refuerzo con PPO sobre una politica inicial obtenida por imitacion (behavioral cloning). El modelo parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y se optimiza contra una recompensa dispersa de entrega (`rollout_delivery`), en un entorno de manipulacion tipo "clawgrab" con horizonte de 64 pasos.

Con 915.853 parametros, es un modelo extremadamente compacto orientado a investigacion y experimentacion en robotica y control visual, no a generacion de texto general. Su relevancia radica en que documenta de forma reproducible un pipeline completo de RL (PPO con clipping, critic warmup, KL aproximada) sobre un VLA pequeno, con hiperparametros y curva de entrenamiento publicados.

La ficha se basa unicamente en los metadatos del Hub y la model card; no se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PicoVLA-D, un VLA de menos de un millon de parametros. La model card no describe la arquitectura interna (backbone visual, encoder de lenguaje, cabeza de accion), por lo que no se puede confirmar si es un transformer estandar o una variante hibrida. El checkpoint es una variante "baseline" con factor de descuento gamma = 0.99, entrenada con PPO durante 60 iteraciones sobre la politica de behavioral cloning `picovla-d-clawgrab-bc@v3`.

Los hiperparametros documentados incluyen clip = 0.2, critic_warmup = 5, detach_critic = True, epochs = 4, lam = 0.95, lr = 3e-05, max_kl = 0.01, minibatch = 1024, n_envs = 128, horizon = 64, temp = 0.5 y seed = 0. La recompensa es dispersa y se mide como tasa de entrega (`rollout_delivery` y `greedy_delivery`). La KL aproximada se mantiene mayoritariamente por debajo de 0.02 durante el entrenamiento, lo que sugiere actualizaciones conservadoras.

## Capacidades

- Control de politicas de manipulacion visual en entornos tipo "clawgrab" (agarre y entrega de objetos).
- Generacion de acciones condicionadas por observacion visual y, presumiblemente, instruccion de lenguaje (VLA), aunque la model card no detalla la interfaz exacta.
- Entrenamiento y evaluacion en regimen de recompensa dispersa mediante PPO.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento ni capacidades multilingues.
- No se documentan capacidades de vision general, audio ni generacion de texto libre.

## Casos de uso

- Investigacion en RL para robotica: el checkpoint sirve como referencia reproducible de un pipeline PPO sobre un VLA pequeno, con hiperparametros y curva de entrenamiento publicados, util para comparar variantes (gamma, clipping, warmup del critico).
- Experimentos de behavioral cloning + RL: permite estudiar cuanto mejora una politica BC al aplicar PPO con recompensa dispersa en un entorno de agarre, partiendo de `picovla-d-clawgrab-bc@v3`.
- Simulacion de bajo coste: con 915.853 parametros, el modelo puede ejecutarse en CPU o GPU de gama baja para barridos de hiperparametros y pruebas de semilla.
- Docencia y formacion: asociado a la pagina de lecturas de aegean.ai sobre VLA y PPO, sirve como ejemplo practico de entrenamiento por refuerzo en modelos de accion.
- Analisis de estabilidad de PPO: la curva publicada (con caidas de `greedy_delivery` entre iteraciones 30 y 60) permite estudiar colapso de politica y ajuste de `max_kl` o `lr`.
- Baseline para comparativas internas: al ser la variante "baseline: gamma 0.99", actua como punto de partida frente a otras variantes de PicoVLA-D con distintos hiperparametros.

## Benchmarks y rendimiento

La model card publica la evolucion de la recompensa de entrega durante el entrenamiento PPO (no son benchmarks estandar como MMLU o HumanEval):

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.688 | 0.692 | 4.19e-09 |
| 10 | 0.703 | 0.750 | 0.00839 |
| 20 | 0.744 | 0.776 | 0.011 |
| 30 | 0.792 | 0.768 | 0.00645 |
| 40 | 0.731 | 0.706 | 0.014 |
| 50 | 0.673 | 0.714 | 0.0159 |
| 60 | 0.656 | 0.710 | 0.00757 |

El mejor valor de `greedy_delivery` se alcanza en la iteracion 20 (0.776) y el de `rollout_delivery` en la iteracion 30 (0.792); a partir de ahi se observa degradacion. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (915.853 parametros), y del orden de decenas de MB en fp16/bf16; no disponible un dato oficial.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU.
- Cabe en consumer GPU: si, en cualquier GPU con al menos unos cientos de MB libres, e incluso en CPU.
- Opciones de despliegue: no se documentan; al estar en safetensors, es compatible con cargadores estandar de PyTorch/Hugging Face, pero no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. PicoVLA-D es un VLA de menos de un millon de parametros orientado a manipulacion; no se han facilitado referencias a alternativas como OpenVLA, Octo o RT-2 para establecer una comparativa con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PicoVLA-D clawgrab-ppo-60it | 915.853 | no disponible | apache-2.0 | Hugging Face |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado especificamente para la tarea "clawgrab" con recompensa de entrega; no es un modelo generalista de texto ni de vision.
- La curva de entrenamiento muestra degradacion tras la iteracion 30 (`greedy_delivery` baja de 0.776 a 0.710), por lo que el checkpoint final no es necesariamente el mejor de la serie.
- No se documentan datos de entrenamiento, composicion del dataset ni sesgos conocidos.
- No se documentan idiomas soportados; la interfaz de lenguaje, si existe, no esta descrita.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos, pero el modelo es de investigacion y no hay garantias de robustez en produccion.
- Riesgo de sobreajuste al entorno de simulacion concreto; no hay evidencia de transferencia a robot real.
- No se documenta el formato de observacion ni de accion, lo que dificulta su integracion directa sin consultar el codigo o la pagina del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it
- Checkpoint base (BC): https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
- Pagina de la leccion: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
