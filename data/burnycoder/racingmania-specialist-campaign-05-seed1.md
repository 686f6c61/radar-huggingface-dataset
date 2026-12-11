# BurnyCoder/racingmania-specialist-campaign-05-seed1

## Resumen

racingmania-specialist-campaign-05-seed1 es un agente de aprendizaje por refuerzo (reinforcement learning) desarrollado por BurnyCoder para RacingMania, un juego de carreras contrarreloj 3D original para navegador construido con three.js y el vehiculo `RaycastVehicle` de cannon-es. El modelo no es un modelo de lenguaje: es una politica neuronal que conduce un coche simulado, entrenada con PPO sobre una unica pista hecha a mano (campaign-05, denominada "Grand Tour", de 1.111 m con 2 saltos y hasta 12 grados de peralte).

El agente se entrena desde cero sobre un port en PyTorch de la misma fisica del coche que usa el juego, de modo que la politica aprendida puede transferirse directamente al navegador. La observacion combina el estado del coche con 20 puntos de look-ahead sobre la linea central de la pista, y el objetivo de recompensa es el progreso por la linea central. La relevancia practica esta en que sirve como referencia reproducible de un pipeline completo de RL para conduccion: entrenamiento, evaluacion estandarizada y despliegue en el navegador mediante ONNX.

Esta ficha corresponde a la semilla 1 de la variante "specialist" de la campana 05: un agente especializado en una sola pista, pensado para compararse con agentes generalistas entrenados sobre conjuntos de pistas. El modelo se publica bajo licencia MIT y con un repositorio de GitHub que incluye codigo, paper y resultados completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 con activacion tanh (actor y critico), dos cabezas de 3 vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion = estado del coche + 20 puntos de look-ahead) |
| Tipos de cuantizacion | no disponible (exportacion a ONNX con normalizador congelado) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`) y ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La politica es una red MLP de dos capas ocultas de 256 unidades con activacion tanh, compartida entre actor y critico, con dos cabezas de salida de 3 vias: una para direccion (izquierda, ninguna, derecha) y otra para pedales (acelerar, inercia, frenar). La observacion incluye el estado del coche y 20 puntos de look-ahead sobre la linea central de la pista, y la funcion de recompensa se basa en el progreso por la linea central.

El entrenamiento usa PPO con 200.278.016 pasos de agente, 16.384 entornos paralelos, 32 pasos por actualizacion, tasa de aprendizaje de 0,001 con ajuste adaptativo y estados de inicio mixtos (parado y posicion aleatoria sobre la linea central con probabilidad 0,5). El entrenamiento completo requirio 0,31 horas en una unica GPU. El checkpoint `final.pt` incluye los `state_dict` de `agent` y `norm`, la configuracion `ppo` y `env_cfg`, y `obs_dim`; el export `policy.onnx` integra en un solo grafo la funcion de observacion, el normalizador congelado y el actor, tal y como lo ejecuta el juego en el navegador.

## Capacidades

- Conduccion autonoma de un coche simulado en el juego RacingMania sobre la pista campaign-05.
- Control de direccion en tres acciones (izquierda, ninguna, derecha) y de pedales en tres acciones (acelerar, inercia, frenar).
- Generalizacion limitada a pistas generadas no vistas: se evalua sobre 971 pistas de test generadas proceduralmente.
- Inferencia determinista con la accion mas probable, reproducible mediante ONNX Runtime o PyTorch.
- Exportacion a ONNX con normalizador congelado para ejecucion en navegador.
- No soporta tool calling, agentes multi-paso, capacidades multilingues ni modalidades de vision o audio.

## Casos de uso

- Referencia reproducible de RL para conduccion: el par checkpoint PyTorch + export ONNX permite reproducir el entrenamiento y la evaluacion con el codigo del repositorio, util para docencia o investigacion sobre PPO.
- Demostracion jugable en navegador: el modelo se integra en la tabla de pilotos IA del juego y puede verse en directo ("Watch AI") o mediante replay de su evaluacion oficial ("Watch replay").
- Benchmark de especializacion frente a generalizacion: al ser un agente especialista en una sola pista, sirve para medir la brecha entre rendimiento en la pista de entrenamiento (SWS 0,648) y en pistas no vistas (SWS 0,687).
- Comparacion de semillas y variantes: al publicarse como seed 1 de la campana 05, permite estudiar la varianza entre semillas del mismo protocolo de entrenamiento.
- Base para transferencia a otras pistas: la politica y el normalizador pueden recargarse con `racingmania.runs.load_policy` para inicializar o evaluar variantes sobre otras pistas.
- Validacion de pipelines de exportacion ONNX: el grafo `policy.onnx` sirve como caso de prueba de un flujo PyTorch a ONNX Runtime con preprocesado embebido.
- Analisis de robustez de la fisica: al entrenarse sobre un port en PyTorch de la fisica de cannon-es, permite estudiar la fidelidad de la transferencia simulador a navegador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`). La metrica SWS (success-weighted speed) es la media sobre pistas de "terminada x (tiempo del piloto scriptado / tiempo del agente)"; 1,0 equivale a terminar todas las pistas tan rapido como el piloto de referencia. Una ejecucion determinista por pista desde parado con la accion mas probable; intervalos de confianza al 95 % por bootstrap percentil sobre pistas (una semilla).

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Tasa de finalizacion |
|---|---|---|---|
| Campaign (hechas a mano) | 5 | 0,648 [0,000, 1,332] | 40,0 % |
| Test (generadas no vistas) | 971 | 0,687 [0,640, 0,735] | 45,2 % |

En su propia pista (campaign-05), la evaluacion oficial registrada en `results/specialist-campaign-05/seed1/eval_campaign.csv` termino en 32,79 s frente a los 56,07 s del piloto scriptado, es decir, 1,71 veces su velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una MLP de dos capas de 256 unidades cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU sin problema.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para la inferencia. El entrenamiento se completo en 0,31 horas en una unica GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch (checkpoint `final.pt`) y ONNX Runtime (`policy.onnx`), este ultimo tal y como lo ejecuta el juego en el navegador.
- Latencia y throughput estimados: no disponibles de forma numerica; por el tamano de la red y la ejecucion en navegador, la inferencia por paso es de orden de microsegundos a milisegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| racingmania-specialist-campaign-05-seed1 | Agente RL (PPO, MLP 2x256) | no disponible | no aplica | SWS 0,687 en test generado; 45,2 % de finalizacion | MIT | Hugging Face + GitHub |
| Otras semillas de la misma campana (p. ej. seed 2, seed 3) | Agente RL (PPO, MLP 2x256) | no disponible | no aplica | no disponible en esta ficha | MIT (presumible, no confirmado) | Repositorio del autor |
| Agentes generalistas de RacingMania | Agente RL (PPO) | no disponible | no aplica | no disponible en esta ficha | MIT (presumible, no confirmado) | Repositorio del autor |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especialista: entrenado unicamente sobre campaign-05; su rendimiento en pistas no vistas cae a una tasa de finalizacion del 45,2 %.
- Tasa de finalizacion baja incluso en pistas hechas a mano (40,0 %), con un intervalo de confianza muy amplio (0,000 a 1,332) por el reducido numero de pistas (5).
- Resultados no verificados (`verified: false`) y basados en una unica semilla; los intervalos son bootstrap sobre pistas, no sobre semillas.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, vision, audio ni tool calling.
- Dependencia del entorno: la politica asume la fisica v1 y la configuracion `env_cfg` del repositorio; cambios en la fisica o en la observacion invalidan el modelo.
- Riesgo de sobreajuste a la pista de entrenamiento, evidenciado por la diferencia entre el rendimiento en campaign-05 y la tasa de finalizacion en test.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar los terminos del repositorio para el uso de los assets del juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-campaign-05-seed1
- Repositorio (codigo, paper y resultados): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos oficiales de evaluacion: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
- Documentacion de formatos (`docs/formats.md`, seccion "Policy model"): no disponible como enlace directo en la informacion proporcionada
