# Mast-LLM/PilotMast-1

## Resumen

PilotMast 1 es un agente de control entrenado por aprendizaje por refuerzo (PPO con self-play) que pilota cazas de combate en un simulador aereo. No es un modelo de lenguaje: se trata de una red neuronal recurrente de tipo GRU que lee el estado de la simulacion (107 dimensiones de observacion) y emite 8 controles continuos de vuelo y armamento a 10 Hz, ejecutandose en tiempo real sobre una CPU convencional. Lo desarrolla Mast-LLM (Enzo Rafael Casagrande) y se publica con pesos abiertos en diciembre de 2026.

El repositorio incluye dos checkpoints: un controlador principal para escenarios 1v1 y 2v1 (3.809.809 parametros, capa oculta de 512) y un controlador de enjambre multiagente (1.040.881 parametros, capa oculta de 256) con mensajeria aprendida entre companeros de escuadron mediante atencion de 4 cabezas y 32 dimensiones. Junto a los pesos se distribuye el simulador de combate completo, lo que permite reproducir y auditar los resultados.

Su relevancia radica en que demuestra que un modelo de menos de 4 millones de parametros, entrenado con miles de millones de decisiones de PPO, puede alcanzar tasas de victoria superiores al 85% frente a oponentes programados en misiones de ataque, dogfight y penetracion de defensas antiaereas, todo ello con un coste computacional minimo y sin dependencia de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente GRU (politica actor) con mensajeria por atencion en la variante de enjambre |
| Parametros totales | 3.809.809 (Principal) / 1.040.881 (Swarm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo es lo bastante pequeno para ejecutarse en precision completa) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE), SPDX-License-Identifier: LicenseRef-MITNC-1.0 |
| Formato de pesos | safetensors (PyTorch) |
| Dimension de observacion | 107 |
| Dimension de accion | 8 controles continuos en [-1, 1] |
| Frecuencia de decision | 10 Hz |
| Tamano en disco | 19,41 MB entre ambos checkpoints |

## Arquitectura y entrenamiento

PilotMast 1 utiliza una politica GRU (`PoliticaGRU`, definida en `treino/rede_v2.py`) que procesa observaciones de 107 dimensiones y produce 8 salidas continuas de control de vuelo y armamento. La variante de enjambre anade un mecanismo de comunicacion entre drones basado en atencion (32 dimensiones, 4 cabezas) que permite a los agentes compartir informacion sobre objetivos y amenazas. El entrenamiento se realizo con PPO en regimen de self-play, acumulando 6.080 millones de decisiones para el modelo principal y 2.760 millones para el de enjambre.

El entorno de simulacion es completamente vectorizado e incluye aerodinamica, misiles, bengalas, radar y SAM, chaff, guerra electronica, artilleria antiaerea, bombas guiadas y terreno. Los escenarios de enjambre cubren penetracion de defensas antiaereas, combate BVR 5v5 con AEW y defensa por saturacion. No se especifica en la informacion disponible la composicion exacta del dataset de entrenamiento ni si hubo fases adicionales de ajuste fino.

## Capacidades

- Control de vuelo continuo de cazas en simulacion a 10 Hz (8 salidas de control).
- Combate aire-aire con canones, misiles guiados y maniobras evasivas.
- Misiones de ataque a tierra con bombas guiadas (`bombardeio`).
- Penetracion de defensas antiaereas y misiones SEAD (`penetrar`).
- Intercepcion a larga distancia (`longa`).
- Coordinacion multiagente en enjambre con mensajeria aprendida entre drones.
- Escenarios BVR 5v5 con aviones de alerta temprana (AEW), chaff y guerra electronica.
- Defensa por saturacion frente a oleadas y senuelos.
- Ejecucion en tiempo real sobre CPU convencional.

## Casos de uso

- Evaluacion de investigacion en RL multiagente: el repositorio incluye el simulador completo y scripts de evaluacion (`rodar_prova_radar.py`, `enxame/medir.py`) que permiten reproducir los benchmarks y experimentar con nuevas politicas u oponentes.
- Entrenamiento de doctrina tactica en simulacion: las misiones de penetracion SEAD y ataque a tierra pueden usarse para estudiar el comportamiento de tacticas de supresion de defensas antes de trasladar lecciones a entornos reales de simulacion.
- Pruebas de coordinacion de enjambres: la variante Swarm con mensajeria por atencion sirve como banco de pruebas para algoritmos de comunicacion entre drones en escenarios de saturacion y BVR.
- Desarrollo de simuladores y videojuegos: los pesos y el visor de repeticion (`visor.html`) permiten integrar agentes controlados por IA en simuladores de vuelo o juegos de combate aereo con coste de inferencia minimo.
- Comparacion de algoritmos de RL: al publicarse los pesos finales y las metricas crudas (`benchmarks.json`), es una referencia util para contrastar PPO self-play frente a otros metodos en entornos de control continuo.
- Demostracion interactiva en navegador: el enlace de juego en `mastllm.com/pilotmast/play/` permite observar el comportamiento del agente sin instalacion local, util para validaciones rapidas de concepto.
- Investigacion en sistemas multiagente con comunicacion limitada: el modo silenciado (`--mudo`) permite medir el impacto real de la mensajeria en el rendimiento del enjambre.

## Benchmarks y rendimiento

Resultados oficiales medidos el 2026-12-22. El modelo principal se evaluo con `rodar_prova_radar.py` sobre terrenos fijos y oponentes programados (40 misiones por oponente en modos de ataque, 80 en modos aire-aire).

Modelo principal (`pilotmast-1-512.safetensors`, 6.080 millones de decisiones):

| Modo | Oponente | Tasa de victoria | Supervivencia |
|---|---|---|---|
| Strike (`bombardeio`) | Pursuit | 85,0% | 87,5% |
| Strike (`bombardeio`) | Lead | 92,5% | 92,5% |
| Strike (`bombardeio`) | Lag | 90,0% | 92,5% |
| SEAD / Penetracion (`penetrar`) | Pursuit | 82,5% | 82,5% |
| SEAD / Penetracion (`penetrar`) | Lead | 72,5% | 75,0% |
| SEAD / Penetracion (`penetrar`) | Lag | 82,5% | 82,5% |
| Dogfight armado (`armado`) | Level / Turn / Pursuit / Lead / Lag / Scissors / Evasive | 88,8% / 81,3% / 85,0% / 87,5% / 85,0% / 87,5% / 91,3% | 88,8%–91,3% |
| Dogfight solo canones (`canhao`) | Level / Turn / Pursuit / Lead / Lag / Scissors / Evasive | 100% / 98,8% / 92,5% / 95,0% / 95,0% / 98,8% / 98,8% | 92,5%–100% |
| Intercepcion larga (`longa`) | Level / Turn | 100% / 100% | 100% / 100% |

Modelo de enjambre (`pilotmast-1-swarm-256.safetensors`, 2.760 millones de decisiones), medido con `enxame/medir.py` sobre 48 misiones fijas por escenario, comparando enlace activo frente a modo silenciado (`--mudo`):

| Escenario | Tasa de victoria (enlace activo) | Tasa de victoria (silenciado) | Objetivos / perdidas | Drones vivos | Tiempo medio |
|---|---|---|---|---|---|
| Penetracion de defensa antiaerea (16 drones vs 8 objetivos, 4 cazas, AAA, SAM, inhibidores) | 95,8% (46/48) | 97,9% (47/48) | 7,94 / 8 destruidos | 10,94 / 16 | 163,4 s |
| BVR 5v5 + AEW (4 cazas + 1 AEW por bando, misiles de radar, chaff, inhibicion) | 72,9% (35/48) | 66,7% (32/48) | No disponible | 2,90 / 5 | 64,6 s |
| Defensa por saturacion (10 defensores con 2 misiles IR + canones vs 15 oleadas + senuelos) | 56,2% (27/48) | 52,1% (25/48) | 2,00 / 6 perdidos | 9,96 / 10 | 168,7 s |

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo principal ocupa unos 15 MB en precision completa y el de enjambre unos 4 MB, por lo que cabe en memoria RAM de CPU.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU convencional en tiempo real a 10 Hz.
- Cabe en cualquier GPU consumer (y tambien en CPU sin GPU).
- Opciones de despliegue: PyTorch + safetensors mediante `infer.py`; el simulador se ejecuta con `PYTHONPATH=.:enxame:treino python enxame/testar_bvr.py` y `enxame/testar_saturacao.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de RL).
- Latencia y throughput: no se publican cifras explicitas; la model card indica ejecucion en tiempo real a 10 Hz sobre CPU.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. PilotMast 1 es un agente de RL para simulacion de combate aereo de muy bajo numero de parametros, una categoria muy especifica sin referencias directas en los datos proporcionados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PilotMast 1 (Principal) | 3.809.809 | No aplica | 72,5%–100% segun modo | MITNC-1.0 | Pesos abiertos en Hugging Face |
| PilotMast 1 (Swarm) | 1.040.881 | No aplica | 52,1%–97,9% segun escenario | MITNC-1.0 | Pesos abiertos en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el simulador incluido; no es un modelo de lenguaje ni un sistema generalista, y su comportamiento fuera de ese entorno no esta documentado.
- Los benchmarks se midieron frente a oponentes programados (scripted), no frente a otros agentes entrenados con RL, por lo que las tasas de victoria pueden sobreestimar el rendimiento frente a adversarios adaptativos.
- En el escenario de defensa por saturacion la tasa de victoria cae al 56,2%, lo que indica margen de mejora en escenarios de alta densidad de amenazas.
- El modo silenciado del enjambre rinde ligeramente mejor en penetracion de defensa antiaerea (97,9% frente a 95,8%), lo que sugiere que la mensajeria no siempre aporta ventaja y puede introducir ruido en ciertos escenarios.
- La licencia MITNC-1.0 (MIT + NO CLAUDE) anade una restriccion especifica sobre el uso con modelos o herramientas de Anthropic; conviene revisar el archivo LICENSE antes de un uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa texto.
- El autor no publica informacion sobre la composicion del dataset de entrenamiento, la semilla de entrenamiento ni la varianza entre ejecuciones, lo que limita la reproducibilidad completa.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mast-LLM/PilotMast-1
- Pesos principales: https://huggingface.co/Mast-LLM/PilotMast-1/resolve/main/pilotmast-1-512.safetensors
- Pesos de enjambre: https://huggingface.co/Mast-LLM/PilotMast-1/resolve/main/pilotmast-1-swarm-256.safetensors
- Demo en navegador: https://mastllm.com/pilotmast/play/
- Sitio del autor: https://mastllm.com
- YouTube: https://www.youtube.com/@MastLLM
- X (Twitter): https://x.com/MastLLM
