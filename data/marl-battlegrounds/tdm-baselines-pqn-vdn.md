# MARL-BattleGrounds/tdm-baselines-pqn-vdn

## Resumen

PQN-VDN es un conjunto de diez equipos de agentes entrenados con aprendizaje por refuerzo multiagente (MARL) para el modo Team Deathmatch del benchmark JAX MARL-BattleGrounds. Cada equipo esta formado por cinco agentes con roles distintos (Mage, Warrior, Hunter, Rogue y Priest) que se coordinan sin intercambio de mensajes y con ejecucion descentralizada. El metodo combina PQN (Parallel Q-Network) con VDN (Value-Decomposition Networks), y el codigo del learner deriva de JaxMARL.

El repositorio agrupa 513 checkpoints (de 0 a 250.675.200 pasos de entorno, aproximadamente uno cada 5 millones) procedentes de diez semillas de entrenamiento (20261201 a 20261210) y ocupa 8,8 GB en miles de ficheros pequenos. Se trata de una linea base de referencia para la temporada 1 del benchmark, util para comparar algoritmos MARL y para arrancar nuevos entrenamientos desde pesos preentrenados.

Es relevante ahora porque publica checkpoints intermedios completos y una seleccion reproducible de un save por semilla, lo que permite reproducir resultados, reanudar experimentos partiendo de un actor entrenado y evaluar politicas descentralizadas en un entorno competitivo estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica Q descentralizada por agente con descomposicion de valor VDN (PQN-VDN); red neuronal en JAX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observaciones por tick de entorno, no ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | carpetas de checkpoints por semilla y paso (`seed-<seed>/step-<step>/`), no safetensors ni GGUF; descarga via `huggingface_hub.snapshot_download` |

## Arquitectura y entrenamiento

El metodo PQN-VDN entrena cinco agentes por equipo con politicas independientes que comparten la descomposicion de valor de VDN para asignar la recompensa global del equipo. La ejecucion es descentralizada: cada agente decide por separado y no hay mensajes entre companeros de equipo. El learner esta adaptado de JaxMARL y se ejecuta sobre JAX, con soporte de GPU NVIDIA mediante el extra `cuda13` del paquete `marl-battlegrounds`.

El entrenamiento consta de diez ejecuciones independientes, una por semilla (20261201 a 20261210), de 250 millones de pasos de entorno cada una. Cada paso corresponde a un tick de juego. Durante el entrenamiento el equipo se enfrenta a si mismo y a sus propios checkpoints anteriores; los ficheros de lanzamiento del paper anaden validacion y rivales (36 checkpoints de seis modelos de la temporada 0 y tres equipos scriptados anteriores). Los resultados de la temporada 1 se publican el 1 de enero de 2027. No se informa de numero de tokens, composicion de dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Control multiagente cooperativo en Team Deathmatch con cinco roles: Mage, Warrior, Hunter, Rogue y Priest.
- Politica descentralizada: cada agente decide de forma independiente a partir de su observacion.
- Coordinacion sin comunicacion: no hay mensajes entre companeros de equipo.
- Punto de partida para entrenamiento: cualquier checkpoint puede cargarse como `initial_actor` de una nueva ejecucion.
- Uso como oponente o companero en entrenamientos y torneos, pasando la ruta de la carpeta.
- Evaluacion reproducible con `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`.
- No dispone de generacion de texto, razonamiento, codigo, vision ni capacidades multilingues.

## Casos de uso

- Evaluacion de algoritmos MARL: usar los diez equipos como linea base fija contra la que medir nuevas variantes (por ejemplo, con comunicacion o atencion) en los mapas de validacion 42 a 46 y con el entorno `tdm-alpha-v2`.
- Arranque en caliente de nuevos entrenamientos: cargar un checkpoint como `initial_actor` mediante `training.tuned_config("pqn_vdn", seed=1, initial_actor=...)` para iniciar una ejecucion con pesos ya entrenados y un learner nuevo (critico, mezclador y optimizador desde cero).
- Generacion de rivales para curricula: emplear checkpoints en distintos pasos como oponentes de dificultad gradual en el entrenamiento de otras politicas, replicando el esquema de auto-juego contra checkpoints pasados.
- Torneos y benchmarking competitivo: inscribir las carpetas de checkpoints en torneos de MARL-BattleGrounds, ya que la carga por ruta funciona como oponente o companero.
- Analisis de rendimiento por paso de entrenamiento: comparar los 513 checkpoints (de 0 a 250.675.200 pasos, cada 5 millones) para estudiar curvas de aprendizaje, estabilidad entre semillas y sobreajuste a oponentes.
- Estudio de la varianza entre semillas: las diez ejecuciones presentan margenes de puntos en validacion entre -0,62 y 4,22 por partida, lo que permite analizar sensibilidad al seed y criterios de seleccion de checkpoint.
- Reproduccion de experimentos del paper: relanzar los entrenamientos con `tuned_config("pqn_vdn", seed=...)` y los ficheros de lanzamiento de `scripts/paper_experiments/tdm_baselines` para replicar las condiciones oficiales.

## Benchmarks y rendimiento

Resultados de validacion por semilla publicados en `runs.csv` (media por partida sobre mapas 42 a 46 contra los seis modelos de temporada 0, 480 partidas por checkpoint candidato):

| Semilla | Save temporada 1 (pasos) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 166.530.048 | -0,62 | 15,7 | 16,0 |
| 20261202 | 240.159.744 | 4,22 | 18,1 | 14,5 |
| 20261203 | 240.159.744 | 1,07 | 16,5 | 15,7 |
| 20261204 | 250.675.200 | 3,61 | 17,9 | 14,5 |
| 20261205 | 229.641.216 | 3,31 | 17,9 | 15,1 |
| 20261206 | 250.675.200 | 2,00 | 16,6 | 14,7 |
| 20261207 | 229.641.216 | 2,46 | 16,9 | 14,6 |
| 20261208 | 240.159.744 | 3,26 | 17,7 | 14,7 |
| 20261209 | 219.122.688 | 2,63 | 17,5 | 14,8 |
| 20261210 | 219.122.688 | 1,76 | 17,4 | 15,7 |

No se han publicado resultados de benchmarks comparativos con otros algoritmos en la informacion disponible. La puntuacion oficial de la temporada 1 se publica el 1 de enero de 2027.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano y numero de parametros de las redes no se detallan.
- GPU recomendadas: el paquete ofrece el extra `cuda13` para GPU NVIDIA; no se especifican modelos concretos.
- Entrenamiento: el autor indica explicitamente que una ejecucion completa de 250 millones de pasos requiere GPU.
- Ejecucion en CPU: no se menciona soporte ni rendimiento.
- Opciones de despliegue: no aplican los servidores de inferencia de lenguaje (vLLM, llama.cpp, Ollama, TGI); la carga se realiza con `marl_battlegrounds.training.load_system` y la evaluacion con `marl_bgs.evaluate`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 8,8 GB en miles de ficheros pequenos; se recomienda descargar un solo checkpoint con `snapshot_download` y `allow_patterns` por los limites de peticiones de Hugging Face.

## Comparativa con modelos similares

| Modelo | Metodo | Agentes por equipo | Ejecucion | Comunicacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PQN-VDN (este) | PQN + VDN | 5 | Descentralizada | No | Apache 2.0 | Hugging Face, 513 checkpoints |
| Modelos temporada 0 | no disponible | no disponible | no disponible | no disponible | no disponible | Repositorio MARL-BattleGrounds (36 checkpoints) |
| Equipos scriptados anteriores | Scriptados | no disponible | no disponible | no disponible | no disponible | Incluidos en los ficheros de lanzamiento |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones. Solo actua como politica de control en el entorno Team Deathmatch.
- Resultados dependientes de la semilla: el margen de puntos en validacion oscila entre -0,62 y 4,22 segun la ejecucion, con una semilla negativa.
- Sin estado de optimizador: los checkpoints no incluyen optimizador ni estado de entrenamiento completo, por lo que no se puede reanudar la ejecucion original; solo iniciar una nueva desde los pesos.
- Repositorio dividido en miles de ficheros: descargarlo completo puede chocar con los limites de peticiones de Hugging Face en ventanas de cinco minutos.
- Evaluacion dependiente del entorno: el rendimiento solo es valido en el entorno `tdm-alpha-v2` y los mapas de validacion 42 a 46 con los oponentes y reglas del benchmark.
- Seleccion de checkpoint sesgada a los oponentes de validacion: el save elegido por semilla se escoge por margen de puntos contra los modelos de temporada 0, lo que puede sobreajustar a ese conjunto de rivales.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; revisar las licencias de los componentes derivados de JaxMARL listados en `method_sources.md`.
- Sin soporte multilingue ni capacidades multimodales: los campos de idiomas no estan disponibles y no aplican al dominio del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-pqn-vdn
- Repositorio GitHub: https://github.com/Ulixes-8/MARL-BattleGrounds
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Fuentes del metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Ficheros de lanzamiento del paper: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Paper (arXiv 2610.14883): no se proporciona URL directa en la informacion disponible
