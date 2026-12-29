# MARL-BattleGrounds/tdm-baselines-recurrent-ippo

## Resumen

Recurrent IPPO (Team Deathmatch, Season 1) es un conjunto de diez equipos entrenados con aprendizaje por refuerzo multiagente (MARL) en MARL-BattleGrounds (MARL-BGs), un entorno de benchmark implementado en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. Lo publica la organizacion MARL-BattleGrounds y el repositorio de Hugging Face contiene 527 checkpoints procedentes de diez ejecuciones de entrenamiento independientes (semillas 20261201 a 20261210), de hasta 250.675.200 pasos de entorno.

El metodo es Recurrent IPPO (Independent Proximal Policy Optimization con politica recurrente), con ejecucion descentralizada: cada agente decide de forma independiente y sin mensajes entre companeros de equipo. El codigo del learner deriva de Mava, con ValueNorm tomado del codigo oficial de MAPPO. Es relevante ahora porque proporciona una linea base reproducible y de pesos abiertos para investigacion en MARL, con saves intermedios cada aproximadamente 5 millones de pasos que permiten usarlos como oponente, companero o inicializacion de nuevos entrenamientos.

El repositorio ocupa 1,6 GB repartidos en miles de ficheros pequenos. Los resultados de la temporada 1 se publican el 1 de enero de 2027; el modelo no es un modelo de lenguaje ni tiene capacidades de generacion de texto, vision o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica recurrente de aprendizaje por refuerzo (Recurrent IPPO), implementada en JAX; 5 agentes por equipo con roles Mage, Warrior, Hunter, Rogue y Priest |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de RL en el formato nativo de la libreria marl-battlegrounds) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo de la libreria `marl-battlegrounds` (carpetas `seed-<seed>/step-<step>/` con pesos y descripcion); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un metodo de policy gradient on-policy descentralizado (IPPO) con funcion de valor con normalizacion (ValueNorm) y politica recurrente. Cada uno de los cinco agentes del equipo actua de forma independiente y no intercambia mensajes con sus companeros, segun las reglas de ejecucion del leaderboard de MARL-BattleGrounds. El learner se adapta de Mava y de la implementacion oficial de MAPPO; los commits, licencias y cambios exactos estan documentados en `docs/method_sources.md` del repositorio GitHub.

El entrenamiento se realizo con diez semillas (20261201 a 20261210), una ejecucion por semilla, de hasta 250.675.200 pasos de entorno (un paso equivale a un tick de una partida). Se generaron 527 saves, aproximadamente uno cada 5 millones de pasos. Cada ejecucion se entrena contra si misma y contra sus propios saves pasados, con 36 saves de los seis modelos de la temporada 0 y tres equipos scripted anteriores como oponentes en los ficheros de lanzamiento del paper. La seleccion del save de temporada 1 se hace por validacion: los dos mejores saves y el ultimo de cada ejecucion juegan 480 partidas adicionales en los mapas de validacion 42 a 46 contra los seis modelos de temporada 0, y se elige el de mayor margen de puntos (`validation_point_margin`). No se libera el estado de entrenamiento (critico, mezclador, optimizador), por lo que no es posible reanudar las ejecuciones originales.

## Capacidades

- Control de politicas multiagente en el entorno Team Deathmatch de MARL-BattleGrounds: cada agente decide su accion de forma descentralizada.
- Coordinacion implicita de equipo sin mensajes entre companeros (restriccion del metodo, no una capacidad de comunicacion).
- Uso como oponente o companero de entrenamiento en configuraciones de MARL y torneos del entorno.
- Inicializacion de nuevos entrenamientos mediante `initial_actor` en `training.tuned_config`, cargando los pesos de un save concreto.
- Evaluacion mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=N)`.
- Reproduccion completa del entrenamiento con `training.tuned_config("ippo", seed=...)` y `training.train(...)`, o via Hydra: `python -m marl_battlegrounds.experiments.train method=ippo seed=1 output_dir=runs/ippo`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Linea base de referencia en investigacion MARL: ejecutar `marl_bgs.evaluate` sobre los saves de temporada 1 y comparar margen de puntos, kills y deaths frente a metodos propios en los mismos mapas de validacion.
- Entrenamiento por self-play con oponentes fijos: usar los 36 saves de temporada 0 y los tres equipos scripted, o los saves de este repositorio como `validation_opponents`, para medir progreso de forma consistente entre experimentos.
- Inicializacion de nuevos experimentos: cargar un save concreto con `initial_actor=f"{folder}/{save}"` para estudiar ajuste fino de politicas recurrentes desde un punto intermedio de entrenamiento en lugar de desde cero.
- Reproduccion academica del paper (arXiv:2610.14883): relanzar las diez semillas con los ficheros de lanzamiento de `scripts/paper_experiments/tdm_baselines` y verificar las tablas de `runs.csv`.
- Estudio de robustez y generalizacion: evaluar saves de distintos pasos (de 0 a 250.675.200) sobre los mapas 42 a 46 para analizar como evoluciona el rendimiento y la estabilidad entre semillas.
- Comparacion de metodos de agregacion de equipo: confrontar IPPO descentralizado sin mensajes con metodos con comunicacion o con ejecucion centralizada bajo las reglas del leaderboard.
- Torneos y competiciones internas: cargar el directorio del save como participante en torneos de MARL-BattleGrounds para evaluar politicas frente a otros equipos publicados.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los resultados de validacion por ejecucion recogidos en `runs.csv`, promediados sobre mapas y oponentes (480 partidas por save, mapas 42 a 46, contra los seis modelos de temporada 0):

| Semilla | Save de temporada 1 | Margen de puntos | Kills | Deaths |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,96 | 17,2 | 14,0 |
| 20261202 | 240.156.672 | 4,11 | 16,8 | 13,8 |
| 20261203 | 208.568.320 | 4,10 | 17,0 | 13,3 |
| 20261204 | 250.675.200 | 4,95 | 18,0 | 13,4 |
| 20261205 | 208.568.320 | 3,64 | 16,7 | 13,5 |
| 20261206 | 250.675.200 | 2,54 | 16,9 | 14,4 |
| 20261207 | 240.156.672 | 3,90 | 17,4 | 13,4 |
| 20261208 | 198.033.408 | 3,47 | 16,5 | 12,9 |
| 20261209 | 219.103.232 | 3,92 | 17,1 | 14,0 |
| 20261210 | 219.103.232 | 3,89 | 17,3 | 13,5 |

El margen de puntos es la diferencia de puntos del equipo frente a su oponente por partida; una baja otorga 1 punto. Los resultados oficiales de la temporada 1 se publican el 1 de enero de 2027. No hay datos de MMLU, HumanEval ni GSM8K: no son aplicables a este modelo.

## Requisitos de hardware

- Inferencia y evaluacion: la model card no indica VRAM concreta. Las politicas recurrentes de cinco agentes tienen pocos parametros en comparacion con un LLM; el cuello de botella es la simulacion del entorno en JAX, no el tamano de los pesos.
- GPU recomendadas: la documentacion recomienda GPU para entrenar; existe extra de CUDA 13 (`pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`). No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Entrenamiento completo: 250 millones de pasos de entorno por ejecucion; la model card indica explicitamente "use a GPU".
- Despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI. El despliegue se hace con la libreria `marl-battlegrounds[training]>=1.1.0` mediante `training.load_system`, y los equipos se cargan desde una carpeta, no por nombre.
- Descarga: el repositorio pesa 1,6 GB en miles de ficheros pequenos; se recomienda descargar un solo save cada vez con `snapshot_download` y `allow_patterns`, ya que Hugging Face limita el numero de peticiones por ventana de cinco minutos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Comunicacion | Saves liberados | Licencia |
|---|---|---|---|---|---|
| Recurrent IPPO (este repositorio) | IPPO recurrente | Descentralizada | Sin mensajes | 527 (10 semillas) | Apache-2.0 |
| Modelos de temporada 0 de MARL-BattleGrounds | No disponible en la informacion | No disponible | No disponible | 36 saves (6 modelos) | No disponible en la informacion |
| Equipos scripted de MARL-BattleGrounds | Guiones | No disponible | No disponible | 3 equipos | No disponible en la informacion |

Los modelos de temporada 0 y los equipos scripted se usan como oponentes de referencia en los lanzamientos de este repositorio, pero sus especificaciones detalladas no estan en la informacion proporcionada. No se dispone de otros modelos MARL comparables en el material consultado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier expectativa de ese tipo es incorrecta.
- Dominio restringido: solo funciona en el entorno Team Deathmatch de MARL-BattleGrounds (`tdm-alpha-v2` y mapas de validacion 42 a 46); no hay evidencia de transferencia a otros entornos o juegos.
- Ejecucion descentralizada sin mensajes: los agentes no se comunican, lo que limita la coordinacion explicita de equipo frente a metodos con comunicacion.
- Sin estado de entrenamiento: no se liberan critico, mezclador ni optimizador, por lo que no se puede reanudar una ejecucion; solo iniciar una nueva desde un save.
- Variabilidad entre semillas: el margen de puntos de validacion oscila entre 2,54 (semilla 20261206) y 4,95 (semilla 20261204); no asumir un rendimiento uniforme entre saves.
- Carga desde carpeta: `load_system` requiere una ruta local, no el nombre del repositorio; usar el nombre directamente produce error.
- Riesgo de saturacion de descargas: el repositorio tiene miles de ficheros pequenos y Hugging Face limita las peticiones en cinco minutos; descargar un save cada vez.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; el codigo del learner adapta Mava y MAPPO, cuyas licencias y commits exactos figuran en `docs/method_sources.md` y deben revisarse antes de redistribuir.
- Los resultados de la temporada 1 no se publican hasta el 1 de enero de 2027; las cifras de `runs.csv` son validacion interna sobre mapas 42 a 46, no resultados de torneo.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-recurrent-ippo
- Repositorio GitHub de MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Paper (arXiv): https://arxiv.org/abs/2610.14883
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de los metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Ficheros de lanzamiento del paper: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
