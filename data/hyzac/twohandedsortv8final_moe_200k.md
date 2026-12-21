# hyzac/twohandedsortv8final_moe_200k

## Resumen

`twohandedsortv8final_moe_200k` es un checkpoint de política robótica entrenado con una arquitectura de mezcla de expertos (MoE) sobre el linaje de clasificación bimanual de piezas LEGO (`twohandedsortv8`). Lo publica el usuario `hyzac` en Hugging Face bajo licencia Apache 2.0 y en el pipeline `robotics`. No es un modelo de lenguaje: es un modelo de control para un entorno simulado de manipulación con dos pinzas flotantes, tarea `sort_to_random`, a 30 fps y con un límite de 45 segundos por episodio.

El checkpoint corresponde al paso final (200k) de la versión v8, obtenido a partir de `v7_final@100k` sobre datos v8 con regularización de router-state-dropout 0.5 y state-noise 0.1. Se distribuye como un único `model.pt` acompañado de `config.json` en la raíz del repositorio (1,0 GB), en un formato propio de la familia Top1-MoE-ACT, y requiere el código del paquete `top1_moe_act` para evaluarlo localmente.

Su relevancia es acotada pero concreta: es un especialista de simulación con métricas publicadas y reproducibles (80% en semillas 0-19 y 95% en un conjunto aleatorio de 20 semillas, 35/40 combinadas). Sirve como referencia para quien trabaje en políticas MoE aplicadas a robótica bimanual o como base para experimentos de destilación y ajuste dentro del mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (mezcla de expertos con enrutado top-1 sobre política ACT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch) + `config.json` en la raíz del repositorio |

## Arquitectura y entrenamiento

La arquitectura declarada por el autor es un checkpoint Top1-MoE-ACT: una política de tipo ACT (Action Chunking Transformer) en la que se sustituye o complementa el bloque de decisión por una capa de mezcla de expertos con enrutado top-1, es decir, cada paso selecciona un único experto. El checkpoint se carga con `model.pt` y `config.json`, lo que implica que la topología concreta (número de expertos, dimensión de las capas, tamaño del estado de observación) está definida en ese `config.json` y no en la model card.

El entrenamiento parte de `v7_final@100k` y continúa sobre el conjunto de datos `twohandedsortv8` hasta el paso 200k. Durante ese ajuste se aplican dos técnicas de regularización: router-state-dropout con probabilidad 0,5 (apagado aleatorio de expertos para evitar colapso del enrutador) y state-noise 0,1 (ruido gaussiano sobre el estado de observación para mejorar la robustez de la política). No se especifican en la información disponible el número total de tokens, el tamaño del dataset ni si hubo etapas de RL o ajuste por preferencias.

## Capacidades

- Control de manipulación bimanual en simulación: dos pinzas flotantes operando de forma coordinada sobre piezas LEGO.
- Ejecución de la tarea `sort_to_random` con límite temporal de 45 segundos por episodio a 30 fps.
- Política de acción por chunks (ACT) con ensamblado temporal configurable (`temporal-ensemble-coeff 0.01`).
- Mecanismo de conmutación de experto con vaciado de buffer (`switch-after 5` con flush en el cambio), pensado para evitar discontinuidades al cambiar de experto del MoE.
- Enrutado top-1, lo que reduce el coste computacional por paso frente a un MoE denso.
- No dispone de generación de texto, razonamiento simbólico, código, visión general, tool calling ni capacidades multilingües: es un especialista de simulación.

## Casos de uso

- Evaluación reproducible de políticas MoE en robótica: el checkpoint incluye un protocolo cerrado (tarea, semillas, coeficiente de ensamblado temporal, `switch-after`) que permite reproducir los resultados 80% / 95% con el script `top1_moe_act.eval`.
- Línea base para comparar arquitecturas de enrutado: al ser un Top1-MoE-ACT con métricas por semilla, sirve para medir el efecto de cambiar a top-2, a un MoE denso o a un ACT sin MoE sobre el mismo dataset `twohandedsortv8`.
- Estudio de regularización de enrutadores: el checkpoint documenta router-state-dropout 0,5 y state-noise 0,1, por lo que es un punto de partida útil para ablaciones sobre colapso de expertos en políticas de manipulación.
- Destilación a políticas más pequeñas: al ser el paso final de la línea v8, puede usarse como profesor para destilar una política densa que quepa en hardware de borde o en un bucle de control de baja latencia.
- Investigación en manipulación bimanual con pinzas flotantes: el entorno de dos manos y la tarea de clasificación aleatoria permiten estudiar coordinación, colisiones y asignación de piezas entre manos.
- Generación de datos sintéticos de demostración: ejecutando la política en el simulador se pueden recolectar trayectorias etiquetadas para aumentar el dataset `twohandedsortv8` o para entrenar un modelo de mundo.
- Pruebas de integración en pipelines de robótica con LeRobot: el autor documenta la ejecución con `PYTHONPATH=. .venv-lerobot/bin/python`, lo que facilita integrarlo en un entorno de evaluación automatizado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del protocolo `sort_to_random` (pinzas flotantes, ambas manos, límite de 45 s, 30 fps, `temporal-ensemble-coeff 0.01`, `switch-after 5` con flush al cambiar):

| Conjunto de evaluacion | Resultado |
|---|---|
| Semillas 0-19 | 16/20 (80%) |
| Random20 (semillas 5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070, 94870) | 19/20 (95%) |
| Combinado | 35/40 (87,5%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, lo que da una cota superior del tamaño de los pesos en disco, pero no se indica el desglose entre pesos del MoE, optimizador u otros artefactos.
- GPU recomendadas: no disponible. Al ser una política de control en bucle cerrado a 30 fps, la restricción real es la latencia por paso, no la VRAM.
- Cabe en GPU de consumo: no disponible; no se especifica el modelo concreto de GPU usado en la evaluación.
- Opciones de despliegue: el autor documenta la evaluación local con el paquete `top1_moe_act` (`python -m top1_moe_act.eval`) dentro de un entorno `venv-lerobot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La evaluación se ejecuta a 30 fps con ensamblado temporal 0,01, pero no se publican tiempos de inferencia por paso.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencias internas de la propia línea, la model card cita `v7_final@100k` como punto de partida del ajuste, sin métricas comparativas publicadas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv8final_moe_200k` | no disponible | no aplica | 35/40 (87,5%) en `sort_to_random` | Apache 2.0 | Hugging Face |
| `v7_final@100k` | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otros especialistas de manipulación bimanual | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un especialista de simulación: no generaliza fuera del entorno `twohandedsortv8` ni de la tarea `sort_to_random`; no debe interpretarse como un modelo de propósito general.
- Las métricas publicadas (80% en semillas 0-19 y 95% en Random20) corresponden a un protocolo muy concreto; cambiar el ensamblado temporal, el `switch-after` o el límite de 45 s invalida la comparación.
- El conjunto Random20 tiene solo 20 semillas, por lo que la diferencia entre 80% y 95% tiene un intervalo de confianza amplio y no debe leerse como una mejora robusta sin más réplicas.
- El formato es propietario de la familia `top1_moe_act` (`model.pt` + `config.json`): no es cargable con transformers, vLLM ni llama.cpp, y requiere el código del paquete para cualquier uso.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución más allá de lo que implica un entorno simulado.
- La licencia Apache 2.0 permite uso comercial, pero el uso en un robot físico requeriría validación adicional que el autor no documenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de reproducibilidad independiente.
- La fecha de creación y actualización del repositorio es 2026-12-21, la misma que la de la evaluación; no hay historial de versiones que permita auditar cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyzac/twohandedsortv8final_moe_200k
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
