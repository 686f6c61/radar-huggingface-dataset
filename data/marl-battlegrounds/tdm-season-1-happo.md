# MARL-BattleGrounds/tdm-season-1-happo

## Resumen
HAPPO (Team Deathmatch, Season 1) es un conjunto de diez equipos entrenados con Heterogeneous-Agent Proximal Policy Optimization (HAPPO) para el entorno Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un simulador en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan. Lo publica el proyecto MARL-BattleGrounds y resuelve el problema de coordinación descentralizada en juegos multiagente heterogéneos, con observabilidad parcial y sin intercambio de mensajes entre compañeros.

El repositorio reúne 526 checkpoints procedentes de diez semillas de entrenamiento (20261201 a 20261210), cada una con una ejecución de 250 millones de pasos de entorno, y una instantánea seleccionada por semilla como "Season 1 save" según su margen de puntos en validación. El modelo no es un LLM: es una política neuronal recurrente que actúa por agente, por lo que su interés para desarrolladores e investigadores está en el pipeline completo de entrenamiento y evaluación en JAX, no en generación de texto.

El avance relevante es la reproducibilidad: se publica el código del learner (MAPPO recurrente de Mava con ValueNorm y actualización secuencial de HAPPO contrastada contra HARL), las tablas completas de checkpoints y los resultados de validación por ejecución, lo que permite reentrenar desde cualquier save o usar los equipos como oponentes en torneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal recurrente por agente (RNN) con ValueNorm y actualización secuencial HAPPO sobre base MAPPO |
| Parametros totales | no disponible (el repo ocupa 7,8 GB pero reparte 526 saves; el tamaño por checkpoint no se indica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos serializados para JAX, sin versiones GGUF ni cuantizadas anunciadas |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros del framework `marl-battlegrounds`, cargados mediante `training.load_system` desde un directorio `seed-<semilla>/step-<paso>/`; se describe como cargable por ruta de carpeta, no por nombre |

## Arquitectura y entrenamiento
El método es HAPPO: dentro de PPO, la actualización de las políticas de los agentes se realiza de forma secuencial (un agente tras otro, condicionando la actualización del siguiente al nuevo estado de los anteriores), lo que maneja la heterogeneidad natural de los cinco roles del equipo. La ejecución es descentralizada: la política decide para cada agente de forma independiente y no hay mensajes entre compañeros. El learner parte del baseline MAPPO recurrente adaptado de Mava, incorpora ValueNorm tomado del código oficial de MAPPO y añade la actualización secuencial de HAPPO escrita a partir del artículo, cotejada con el código de referencia de HARL; el repositorio documenta los commits, licencias y cambios exactos.

El entrenamiento se hizo en JAX con diez semillas, una ejecución por semilla, 250 millones de pasos de entorno (un paso = un tick de juego), con saves aproximadamente cada 5 millones de pasos. Las ejecuciones se entrenaron contra el propio equipo y contra sus saves pasados, sin selección automática de mejor checkpoint; las partidas de validación posteriores (480 por candidato, mapas 42 a 46, frente a seis modelos de Season 0) sí se usaron para elegir el save definitivo de cada semilla.

## Capacidades
- Control multiagente en tiempo real de un equipo de cinco agentes heterogéneos con roles distintos (Mage, Warrior, Hunter, Rogue y Priest).
- Ejecución descentralizada: cada agente decide con su propia política, sin mensajes entre compañeros.
- Política recurrente, apta para entornos con estado parcialmente observable y decisiones secuenciales por tick.
- Uso como oponente o compañero de entrenamiento ("sparring partner") en pipelines de RL: la ruta de una carpeta de save funciona como rival o aliado dentro de `training` y en torneos.
- Reinicio de entrenamiento desde el actor de cualquier save: `training.tuned_config("happo", initial_actor=...)` reutiliza los pesos de la política y reinicia crítico, mixer y optimizador.
- Evaluación integrada mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=N)`.
- No ofrece generación de texto, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso
- Evaluación de algoritmos de RL multiagente: cargar un save de Season 1 como referencia fija y medir contra él nuevas variantes (seeded) de MAPPO, QMIX, COMA u otros, usando `marl_bgs.evaluate` con un número fijo de episodios.
- Entrenamiento competitivo con auto-juego: usar los diez equipos publicados como oponentes en `validation_opponents` para comparar saves y evitar que una nueva ejecución sobreajuste a un único rival.
- Investigación sobre centralización frente a descentralización: este repositorio fija "decentralized" y "no teammate messages", de modo que sirve de control limpio frente a configuraciones funcionar-por-agente o con mensajería del leaderboard.
- Docencia y reproducción de resultados: con `tuned_config("happo", seed=1)` se reproduce exactamente la configuración de las diez ejecuciones del artículo, y los ficheros de lanzamiento en `scripts/paper_experiments/tdm_baselines` añaden validación y oponentes.
- Fine-tuning de políticas heterogéneas: arrancar un nuevo run desde `seed-20261205/step-229_621_760` y adaptar el actor a mapas o reglas distintas sin partir de cero.
- Análisis de selección de checkpoints: `saves.csv` (digest por save) y `runs.csv` (margen de puntos, bajas y muertes por ejecución) permiten estudiar estabilidad del entrenamiento entre semillas, con márgenes que van de 3,96 a 6,44 y unos 16-18,4 bajas por partida.
- Torneos internos: encadenar los diez saves de Season 1 en enfrentamientos cruzados (diez contra diez mutuamente excluyentes, uno por semilla) para obtener una clasificación antes de publicar resultados de temporada.

## Benchmarks y rendimiento
No hay tablas de benchmarks tipo MMLU, HumanEval o GSM8K porque no es un modelo de lenguaje. Los resultados disponibles son las métricas de validación por ejecución que publica la model card (por partida, sobre mapas 42 a 46 frente a los seis modelos de Season 0, 480 partidas por candidato):

| Semilla | Save de Season 1 (pasos) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 229.621.760 | 6,27 | 18,4 | 12,3 |
| 20261202 | 250.675.200 | 4,56 | 17,7 | 13,4 |
| 20261203 | 229.621.760 | 5,17 | 17,7 | 12,7 |
| 20261204 | 250.675.200 | 5,35 | 17,6 | 12,9 |
| 20261205 | 229.621.760 | 6,44 | 18,4 | 12,4 |
| 20261206 | 250.675.200 | 5,73 | 17,8 | 12,1 |
| 20261207 | 240.156.672 | 5,56 | 18,0 | 12,3 |
| 20261208 | 208.568.320 | 5,67 | 18,0 | 12,3 |
| 20261209 | 176.979.968 | 3,96 | 16,3 | 12,7 |
| 20261210 | 250.675.200 | 5,52 | 17,9 | 12,6 |

Los resultados oficiales de Season 1 se publican el 1 de enero de 2027 y no están disponibles a fecha de esta ficha. No se han publicado curvas de aprendizaje ni comparativas numéricas frente a otros métodos en la información disponible.

## Requisitos de hardware
- Inferencia: el tamaño por checkpoint no se declara, por lo que la VRAM no puede estimarse con rigor; el procedimiento recomendado es descargar un único save (`allow_patterns=["config.json", f"{save}/*"]`) en lugar del repositorio completo.
- Entrenamiento desde cero: 250 millones de pasos de entorno en JAX; la model card indica explícitamente que hace falta GPU.
- GPU recomendadas: no disponible. El extra de instalación `cuda13` sugiere compilación con CUDA 13 para NVIDIA; no se listan modelos concretos (A100, H100, RTX 4090).
- Ejecución en GPU de consumo: no confirmado en la documentación disponible; el entorno de inferencia es simbólico y no usa cuantización de modelos de lenguaje.
- Despliegue: paquetes `pip install "marl-battlegrounds[training]>=1.1.0"` (o `[training,cuda13]`), extra `[training,hydra]` para lanzar experimentos por consola con `python -m marl_battlegrounds.experiments.train method=happo seed=1`.
- Latencia y throughput: no disponible. Sí se conoce el coste de almacenamiento: repositorio de 7,8 GB con miles de ficheros pequeños y un límite de peticiones a Hugging Face por ventana de cinco minutos, por lo que se debe descargar save a save.

## Comparativa con modelos similares

| Modelo | Método | Parámetros / arquitectura | Contexto | Rendimiento publicado en la card | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HAPPO (TDM, Season 1) | HAPPO sobre MAPPO recurrente | Política recurrente por agente; tamaño no disponible | no disponible | Margen 3,96-6,44; bajas 16,3-18,4; muertes 12,1-13,4 | Apache 2.0 | Hugging Face y GitHub |
| MAPPO recurrente (baseline del repo) | MAPPO con ValueNorm, actualización simultánea | Mismo entorno y equipo; tamaño no disponible | no disponible | Curvas de aprendizaje publicadas en la figura 1 del proyecto; cifras no disponibles | no disponible en esta búsqueda | Código en MARL-BattleGrounds |
| HAPPO de HARL (implementación de referencia) | HAPPO | No aplica, es código de learner | No aplica | No aplica | no disponible en esta búsqueda | GitHub (PKU-MARL/HARL) |
| Seis modelos de Season 0 | Diversos métodos de MARL en MARL-BGs | no disponible | no disponible | Resultados de temporada publicados en el proyecto | no disponible en esta búsqueda | docs/released_models.md |

No hay comparativas con modelos de lenguaje ni de visión, porque la categoría es RL multiagente en un entorno de juego; las alternativas relevantes son otros métodos del mismo benchmark y las implementaciones de referencia del algoritmo.

## Limitaciones y advertencias
- No es un modelo generativo: no responde a prompts en lenguaje natural ni admite cuantización GGUF; solo se carga a través de `training.load_system` desde una ruta local de carpeta.
- No se publica el estado de entrenamiento (optimizador, crítico, mixer): una ejecución no puede continuarse; solo puede iniciarse una nueva run desde los pesos del actor.
- La ejecución es descentralizada y sin mensajes entre compañeros, lo que limita la coordinación frente a variantes con comunicación permitida en el leaderboard.
- Resultados de validación obtenidos sobre mapas 42 a 46 frente a seis modelos concretos de Season 0: el rendimiento fuera de esa distribución de oponentes y mapas no está garantizado.
- Los resultados oficiales de Season 1 se publican el 1 de enero de 2027; cualquier cifra de temporada distinta de la tabla de validación no está disponible aún.
- Dispersión notable entre semillas (margen de 3,96 a 6,44): la política no es robusta al cambio de semilla y conviene evaluar varios equipos antes de fijar uno en producción.
- El repositorio contiene 526 carpetas de save y miles de ficheros pequeños; descargarlo entero puede chocar con los límites de peticiones de Hugging Face y consume 7,8 GB de disco.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias heredadas (Mava, código de MAPPO, HARL) tienen sus propias condiciones, detalladas en `docs/method_sources.md`, que conviene revisar antes de redistribuir.

## Enlaces
- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-happo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Leaderboard de MARL-BattleGrounds: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos y licencias: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos TDM: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Artículo HAPPO: https://arxiv.org/abs/2109.11251
- Artículo referenciado por el proyecto (arXiv:2610.14883): https://arxiv.org/abs/2610.14883
- Mava: https://github.com/instadeepai/Mava
- MAPPO (código oficial): https://github.com/marlbenchmark/on-policy
- HARL (implementación de referencia de HAPPO): https://github.com/PKU-MARL/HARL
