# MARL-BattleGrounds/tdm-baselines-recurrent-mappo

## Resumen

Recurrent MAPPO (Team Deathmatch, Season 1) es un conjunto de diez equipos entrenados con el algoritmo Recurrent MAPPO (Multi-Agent PPO con políticas recurrentes) para el entorno de investigación MARL-BattleGrounds (MARL-BGs), un benchmark de aprendizaje por refuerzo multiagente escrito en JAX en el que dos equipos de cinco agentes, cada uno perteneciente a una de cinco clases especializadas (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan en partidas de Team Deathmatch. Lo publica la organización MARL-BattleGrounds en Hugging Face bajo licencia Apache 2.0.

Cada uno de los diez equipos corresponde a una semilla de entrenamiento (de 20261201 a 20261210) y a un checkpoint de Season 1 seleccionado tras entre 155 y 250 millones de transiciones de entorno. La ejecución es descentralizada: el modelo decide la acción de cada agente por separado y no intercambia mensajes entre compañeros de equipo. El repositorio ocupa unos 1,6 GB repartidos en 527 checkpoints, de los cuales diez son los participantes de Season 1.

Su relevancia radica en que sirve como línea base reproducible y como oponente o compañero de entrenamiento en el benchmark: cualquiera puede cargar un checkpoint, evaluarlo contra el mapa `tdm-alpha-v2` o reanudar un entrenamiento nuevo desde sus pesos con la librería `marl-battlegrounds`. En la tabla de Season 1, los diez equipos ocupan las posiciones 3 a 9 de 9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas recurrentes (red neuronal recurrente) entrenadas con MAPPO (PPO multiagente con línea base centralizada y ValueNorm); implementación en JAX |
| Parametros totales | No disponible (no se publica el recuento de parámetros por agente ni por equipo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el horizonte de decisión es la observación del entorno en cada tick) |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de texto; las observaciones son del entorno de juego) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas de checkpoint con pesos y descripción (`seed-<seed>/step-<step>/`), más `config.json`, `saves.csv` y `runs.csv`; formato interno gestionado por la librería `marl-battlegrounds` |

## Arquitectura y entrenamiento

El método es Recurrent MAPPO, una variante de MAPPO con políticas recurrentes para el control de cada agente en un entorno parcialmente observable. El entrenamiento se realizó con código adaptado de Mava (InstaDeepAI) e incorpora ValueNorm tomado del repositorio oficial de MAPPO; la documentación del proyecto lista los commits, licencias y cambios exactos en `method_sources.md`. La ejecución en inferencia es descentralizada: cada agente decide con su propia política y no hay paso de mensajes entre compañeros.

Se entrenaron diez ejecuciones independientes, una por semilla (20261201 a 20261210), cada una de 250 millones de pasos de entorno, entendiendo «paso» como una transición de entorno (un tick de una partida). Los equipos se entrenan contra sí mismos y contra sus propios checkpoints anteriores, y en el lanzamiento del paper se añadieron como oponentes de entrenamiento y validación 36 checkpoints de los seis modelos de Season 0 más tres equipos scriptados previos. El repositorio conserva 527 checkpoints, aproximadamente uno cada 5 millones de pasos. Tras el entrenamiento, los dos mejores checkpoints y el último de cada ejecución jugaron 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de Season 0.

## Capacidades

- Control multiagente descentralizado de cinco agentes por equipo, con una clase especializada distinta por agente (Mage, Warrior, Hunter, Rogue y Priest).
- Políticas recurrentes que mantienen memoria interna del historial de observaciones para afrontar observabilidad parcial.
- Comportamiento emergente de combate en Team Deathmatch: obtención de puntos y gestión de bajas, con márgenes de puntos por partida de entre 2,71 y 5,39 y entre 12,7 y 17,7 bajas por partida según la semilla.
- Evaluación estandarizada mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`.
- Uso como oponente o compañero de entrenamiento y en torneos, cargando la carpeta del checkpoint.
- Reinicio de entrenamientos nuevos desde los pesos de cualquier checkpoint (`initial_actor`), con crítico, mixer y estado del optimizador inicializados de cero.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, razonamiento lingüístico ni capacidades multilingües.

## Casos de uso

- Línea base reproducible para investigación en MARL: cargar los diez equipos de Season 1 y evaluarlos en `tdm-alpha-v2` permite comparar nuevos algoritmos con una referencia fija y con número de semillas suficiente (10) para medir varianza.
- Entrenamiento contra oponentes preentrenados: usar las carpetas de checkpoint como `validation_opponents` o como oponentes de entrenamiento reproduce el protocolo del paper, con 36 checkpoints de Season 0 y tres equipos scriptados.
- Inicialización de nuevos experimentos: `training.tuned_config("mappo", seed=..., initial_actor=...)` arranca un entrenamiento desde los pesos de un equipo ya entrenado, útil para estudiar ajuste fino o currículos de dificultad.
- Estudio de memoria en políticas recurrentes: al ser políticas recurrentes sin comunicación entre agentes, permiten aislar el efecto de la memoria individual frente a métodos con paso de mensajes.
- Referencia para sistemas de juego con clases asimétricas: el equilibrio entre cinco clases y la ejecución descentralizada sirven de banco de pruebas para políticas de equipo en juegos con roles.
- Pruebas de infraestructura JAX y GPU: el bucle de entrenamiento y la inferencia en JAX sobre CUDA 13 (`marl-battlegrounds[training,cuda13]`) permiten validar rendimiento de entrenamiento a escala de 250 millones de transiciones.

## Benchmarks y rendimiento

Resultados de Season 1 y validación publicados en el repositorio (Elo de Season 1; margen de puntos, bajas y muertes por partida en validación):

| Semilla | Checkpoint Season 1 (paso) | Margen de puntos | Bajas | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 4,22 | 17,7 | 13,7 | 1.269 |
| 20261202 | 187.514.880 | 3,36 | 16,4 | 12,6 | 1.064 |
| 20261203 | 198.033.408 | 4,65 | 16,9 | 12,8 | 1.090 |
| 20261204 | 229.621.760 | 3,99 | 16,6 | 13,5 | 1.077 |
| 20261205 | 219.103.232 | 5,03 | 17,7 | 13,4 | 1.263 |
| 20261206 | 240.156.672 | 4,08 | 15,9 | 13,6 | 981 |
| 20261207 | 155.926.528 | 4,49 | 12,7 | 11,8 | 832 |
| 20261208 | 250.675.200 | 5,39 | 17,3 | 12,4 | 1.178 |
| 20261209 | 250.675.200 | 2,71 | 17,2 | 15,1 | 1.216 |
| 20261210 | 250.675.200 | 3,69 | 17,7 | 14,9 | 1.190 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros): no aplican a este modelo. En la tabla de Season 1 de Team Deathmatch, los equipos Recurrent MAPPO ocupan las posiciones 3 a 9 de 9. La validación se realizó con 480 partidas por ejecución en los mapas 42 a 46 contra los seis modelos de Season 0.

## Requisitos de hardware

- Inferencia: el tamaño por checkpoint no está desglosado en la información disponible; el repositorio completo ocupa 1,6 GB repartidos en 527 checkpoints y miles de archivos pequeños, por lo que conviene descargar un único checkpoint.
- Entrenamiento completo: el autor indica explícitamente que una ejecución de 250 millones de transiciones requiere GPU; se ofrece la variante `marl-battlegrounds[training,cuda13]` para GPU NVIDIA.
- GPU concretas: no disponible; no se publican recomendaciones de modelos (A100, H100, RTX 4090, etc.) ni memoria mínima.
- Capacidad en GPU de consumo: no disponible; no se publica VRAM estimada.
- Despliegue: la librería `marl-battlegrounds` (extra `training`, y `hydra` para lanzar desde shell con `python -m marl_battlegrounds.experiments.train method=mappo seed=...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- Nota operativa: Hugging Face limita el número de peticiones de archivos en cinco minutos; se recomienda descargar un checkpoint por vez con `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Método | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Recurrent MAPPO (este) | MAPPO con políticas recurrentes | No disponible | No aplica (entorno por ticks) | Posiciones 3 a 9 de 9 en Season 1; Elo 832-1.269 | Apache 2.0 | Hugging Face (10 checkpoints de Season 1, 527 en total) |
| Modelos de Season 0 de MARL-BattleGrounds (seis modelos) | No disponible en la información proporcionada | No disponible | No aplica | Referencia de validación y oponentes de entrenamiento | No disponible | Listados en `docs/released_models.md` del repositorio |
| Equipos scriptados previos (tres) | Reglas | No aplica | No aplica | Oponentes de entrenamiento y validación | No disponible | Incluidos en el proyecto MARL-BattleGrounds |
| Otros métodos de la tabla de Season 1 | No disponible | No disponible | No aplica | Por encima de Recurrent MAPPO (posiciones 1 y 2) | No disponible | Tabla de Season 1 en el dataset `tdm-season-1-results` |

## Limitaciones y advertencias

- Alcance limitado al entorno: los equipos solo son válidos para MARL-BattleGrounds y, en concreto, para Team Deathmatch; no son reutilizables fuera de ese simulador.
- Rendimiento medio en la liga: ocupan las posiciones 3 a 9 de 9 en Season 1, por debajo de los dos métodos mejor situados, con Elo muy disperso entre semillas (de 832 a 1.269).
- Sin comunicación entre agentes: al no usar mensajes entre compañeros, la coordinación depende solo de la política individual y de la recurrencia.
- Estado de entrenamiento no incluido: los checkpoints no incluyen optimizador ni estado del crítico o del mixer, de modo que no se puede continuar la ejecución original; solo iniciar una nueva desde los pesos.
- Descarga fragmentada: el repositorio tiene miles de archivos pequeños y un límite de peticiones de Hugging Face; descargar todo de golpe puede fallar.
- Ausencia de cuantizaciones y de datos de hardware: no hay versiones cuantizadas ni estimaciones publicadas de VRAM, latencia o throughput, por lo que el despliegue en producción requiere medición propia.
- Sesgos: no se documentan análisis de sesgos; al ser un modelo de política en un simulador, el riesgo de alucinación no aplica en el sentido habitual, pero sí el de comportamientos no deseados emergentes en el juego.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el código adaptado de Mava y del repositorio oficial de MAPPO conserva sus propias licencias, detalladas en `method_sources.md`.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-recurrent-mappo
- Repositorio del proyecto: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos del paper: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Dataset de resultados de Season 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava: https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Paper: arXiv:2610.14883 (enlace directo no disponible en la información proporcionada)
