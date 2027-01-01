# MARL-BattleGrounds/tdm-season-1-qmix

## Resumen

`tdm-season-1-qmix` es un conjunto de 10 equipos entrenados con QMIX (una variante de aprendizaje por refuerzo multiagente con descomposicion de valor) para el entorno Team Deathmatch del banco de pruebas MARL-BattleGrounds (MARL-BGs). En cada partida dos equipos de cinco agentes, pertenecientes a cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), combaten entre si. Cada semilla de entrenamiento (de 20261201 a 20261210) produce un equipo independiente que actua de forma descentralizada, sin intercambio de mensajes entre companeros.

El modelo lo publica la organizacion MARL-BattleGrounds junto a `marl-battlegrounds`, una libreria de entrenamiento de refuerzo multiagente implementada en JAX, y forma parte de los resultados de la Season 1 del ranking de MARL-BGs, donde ocupa las posiciones 3 a 9 de un total de 9.

Su relevancia practica es acotada: no es un modelo de lenguaje, sino una coleccion de politicas de control que sirven como linea base reproducible de QMIX en un benchmark rapido, como oponente de entrenamiento o como punto de partida para nuevos experimentos con el mismo entorno. El repositorio ocupa 3,6 GB repartidos en miles de ficheros (524 checkpoints por semilla, uno cada aproximadamente 5 millones de pasos, hasta 250.675.200 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QMIX (aprendizaje por refuerzo multiagente con red de mezcla de valores, en JAX); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de paso a paso; no hay ventana de contexto) |
| Tipos de cuantizacion | no disponible (no hay cuantizacion publicada) |
| Idiomas soportados | no aplica (politica de control, no modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Directorios de save por paso (`seed-<seed>/step-<step>/`) con pesos y descripcion; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

QMIX es un metodo de aprendizaje por refuerzo multiagente descentralizado en ejecucion y centralizado en entrenamiento (CTDE). Cada agente decide por separado a partir de su propia observacion, mientras que durante el entrenamiento una red de mezcla combina los valores individuales de los agentes bajo una restriccion de monotonia para aproximar la funcion de valor global del equipo. La ejecucion es descentralizada y no existe paso de mensajes entre companeros. El codigo del learner se ha adaptado de Mava, con los commits, licencias y cambios detallados en `docs/method_sources.md`.

Se entrenaron 10 semillas (20261201 a 20261210), una ejecucion por semilla, con los ajustes de `training.tuned_config("qmix", seed=1)`. El entrenamiento completo equivale a 250 millones de pasos de entorno, donde un paso es una transicion: el juego avanza un tic. Las ejecuciones se entrenan contra si mismas y contra sus propios saves anteriores; los ficheros de lanzamiento de los experimentos del articulo anaden los mismos oponentes de validacion y entrenamiento para las 10 semillas (36 saves de los seis modelos de la Season 0 y los tres equipos con guion anteriores). Se publican 524 saves por semilla, desde el paso 0 hasta 250.675.200, aproximadamente cada 5 millones de pasos. El estado del entrenador (critico, mezclador, estado del optimizador) no se libera, por lo que no se puede continuar una ejecucion original; solo reiniciar desde un save. Para cada ejecucion se eligio como save de la Season 1 el de mayor margen de puntos sobre 480 partidas de validacion en los mapas 42 a 46 contra los seis modelos de la Season 0.

## Capacidades

- Control multiagente descentralizado en el entorno Team Deathmatch de MARL-BattleGrounds: 5 agentes por equipo con 5 clases especialistas.
- Toma de decisiones por agente sin comunicacion entre companeros.
- Uso como oponente o companero de entrenamiento en MARL-BGs (la ruta de la carpeta del save funciona como oponente o socio y en torneos).
- Punto de partida para nuevos entrenamientos: `training.tuned_config("qmix", seed=..., initial_actor=...)` inicializa los pesos del actor desde un save y reinicia el resto del learner.
- Evaluacion reproducible en el entorno `tdm-alpha-v2` mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso fuera del bucle de simulacion del juego.

## Casos de uso

- Linea base reproducible para investigacion en MARL: comparar nuevos metodos contra QMIX en el benchmark TDM de MARL-BGs con la misma configuracion y semillas.
- Oponente de entrenamiento en bucle de self-play: cargar una carpeta `seed-<seed>/step-<step>/` como oponente en `training.train` para generar curricula con oponentes de dificultad conocida (Elo de Season 1 entre 1.045 y 1.304).
- Warm start de actor en nuevos experimentos: inicializar el actor con un save de Season 1 y reiniciar critico, mezclador y optimizador para acelerar la convergencia con un metodo distinto.
- Validacion de infraestructura de evaluacion en JAX/CUDA: los equipos permiten comprobar que el pipeline de MARL-BGs, el loader de saves y la evaluacion funcionan extremo a extremo antes de lanzar entrenamientos largos.
- Analisis de politicas y ablaciones por clase: estudiar el comportamiento de cada clase (Mage, Warrior, Hunter, Rogue, Priest) en partidas de 5 contra 5 con metricas de kills, muertes y margen de puntos.
- Generacion de datos de partidas para analisis: ejecutar partidas con equipos fijos para construir conjuntos de trayectorias con etiquetas de recompensa.

## Benchmarks y rendimiento

Resultados de validacion por semilla (480 partidas en mapas 42-46 contra los seis modelos de Season 0; margen de puntos, bajas y muertes por partida) y Elo de Season 1:

| Semilla | Save de Season 1 (paso) | Margen de puntos | Kills | Deaths | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,75 | 17,0 | 14,9 | 1.299 |
| 20261202 | 250.675.200 | 1,79 | 16,6 | 15,8 | 1.105 |
| 20261203 | 113.811.456 | 2,46 | 15,3 | 13,7 | 1.082 |
| 20261204 | 219.095.040 | 0,91 | 16,5 | 16,3 | 1.169 |
| 20261205 | 250.675.200 | 1,94 | 14,6 | 14,5 | 1.117 |
| 20261206 | 250.675.200 | 2,05 | 16,5 | 15,2 | 1.174 |
| 20261207 | 250.675.200 | 4,59 | 17,8 | 14,2 | 1.304 |
| 20261208 | 219.095.040 | 1,71 | 16,7 | 16,1 | 1.188 |
| 20261209 | 208.576.512 | 1,61 | 15,3 | 15,0 | 1.045 |
| 20261210 | 250.675.200 | 2,85 | 16,9 | 15,1 | 1.187 |

En el ranking de Season 1 el equipo ocupa las posiciones 3 a 9 de 9. No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,6 GB en disco repartidos en miles de ficheros, pero un save individual es un subconjunto de esa cifra; no se publica el tamano exacto por save.
- GPU recomendadas: no disponible. La libreria ofrece un extra de instalacion para GPU NVIDIA: `pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`. El entrenamiento completo de 250 millones de pasos requiere GPU segun la model card.
- Compatibilidad con GPU de consumo: no disponible; no se especifican minimos de VRAM.
- Opciones de despliegue: paquete Python `marl-battlegrounds` con extras `[training]`, `[training,cuda13]` y `[training,hydra]`; carga via `huggingface_hub.snapshot_download` y `training.load_system`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Nota operativa: descargar un save cada vez; el repositorio tiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en ventanas de cinco minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MARL-BattleGrounds/tdm-season-1-qmix` | no disponible | no aplica | Elo 1.045-1.304; posiciones 3-9 de 9 en Season 1 | Apache 2.0 | Hugging Face (24 descargas) |
| Seis modelos de Season 0 de MARL-BGs | no disponible en la informacion proporcionada | no aplica | Usados como oponentes de validacion | no disponible | Referenciados en `docs/released_models.md` |
| Tres equipos con guion de MARL-BGs | no aplica (heuristica) | no aplica | Usados como oponentes de entrenamiento | no disponible | Referenciados en `docs/released_models.md` |

No se dispone de datos comparativos adicionales (por ejemplo, otros metodos MARL como MADDPG o MAPPO en este mismo entorno) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, codigo ni responde a instrucciones; solo actua en el entorno MARL-BGs.
- Rendimiento por debajo de la cabeza del ranking: ocupa las posiciones 3 a 9 de 9 en Season 1.
- Alta varianza entre semillas: el margen de puntos de validacion oscila entre 0,91 y 4,59 y el Elo entre 1.045 y 1.304.
- No hay comunicacion entre companeros: los agentes no pueden coordinar acciones explicar mediante mensajes.
- No se distribuye el estado de entrenamiento (critico, mezclador, optimizador), por lo que las ejecuciones no se pueden continuar; solo reiniciar desde un save.
- El save de Season 1 no siempre es el ultimo paso: en las semillas 20261203, 20261204, 20261208 y 20261209 se eligio un paso anterior.
- No se ha barrido sistematicamente el mejor save: la configuracion lanzada por defecto entrena contra si misma sin validacion, salvo que se indique `validation_opponents`.
- Riesgo de sobreajuste al pool de oponentes de validacion y entrenamiento (36 saves de Season 0 mas tres equipos con guion); el rendimiento frente a oponentes nuevos no esta medido.
- Descarga y carga fragmentadas: miles de ficheros pequenos y limites de peticiones de Hugging Face obligan a descargar un save por vez.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso; las licencias de los componentes adaptados de Mava y de los modelos de Season 0 deben revisarse en `docs/method_sources.md`.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-qmix
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de metodos y licencias: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos TDM: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Resultados de Season 1 (dataset): https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Ranking y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (Mava/InstaDeep): https://github.com/instadeepai/Mava
- Articulo asociado (arXiv 2610.14883): https://arxiv.org/abs/2610.14883
