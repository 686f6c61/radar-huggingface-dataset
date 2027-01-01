# MARL-BattleGrounds/tdm-baselines-pqn-vdn

## Resumen

PQN-VDN (Team Deathmatch, Season 1) es un conjunto de políticas de aprendizaje por refuerzo multiagente (MARL) publicadas por MARL-BattleGrounds para el entorno competitivo MARL-BattleGrounds, un benchmark escrito en JAX en el que dos equipos de cinco agentes, cada uno perteneciente a una de cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan en partidas de Team Deathmatch.

El repositorio contiene diez equipos entrenados, uno por semilla (de 20261201 a 20261210), con 513 checkpoints intermedios que cubren desde el paso 0 hasta los 250,675,200 pasos de entorno. El método combina Q-learning con redes PQN (Parallelised Q-Network) y un mezclador VDN (Value-Decomposition Network), ejecutado de forma descentralizada sin mensajes entre compañeros de equipo.

Su relevancia es metodológica: sirve como línea base reproducible y como oponente o punto de partida para entrenamiento en MARL-BattleGrounds. En la tabla de la temporada 1 ocupa las posiciones 3 a 9 de 9, con un Elo que va de 947 a 1,332 según la semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes Q (PQN) con mezclador VDN para descomposición de valor, entrenadas en JAX sobre JaxMARL |
| Parametros totales | No disponible (no se publica el recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el estado lo define el entorno MARL-BattleGrounds) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Carpetas de checkpoint `seed-<seed>/step-<step>/` con pesos y descripcion; no se indica un formato estandar como safetensors o GGUF |

## Arquitectura y entrenamiento

Se trata de un método de aprendizaje por refuerzo multiagente con descomposición de valor. PQN (Parallelised Q-Network) se usa como aproximador de función Q por agente y VDN (Value-Decomposition Network) como mezclador para combinar los valores individuales en un valor de equipo. La ejecución es descentralizada: el modelo decide la acción de cada agente por separado y no hay intercambio de mensajes entre compañeros de equipo.

El código del learner está adaptado de JaxMARL, con commits, licencias y cambios documentados en el repositorio del benchmark. Se entrenaron diez ejecuciones, una por semilla (20261201 a 20261210), cada una de ellas de 250 millones de pasos de entorno (un paso equivale a un tick de juego). El entrenamiento es de tipo self-play contra el propio equipo y sus checkpoints pasados, con 36 checkpoints de los seis modelos de la temporada 0 y los tres equipos scripted anteriores como oponentes de entrenamiento y validación. No se informa de uso de RLHF o DPO, puesto que no es un modelo de lenguaje.

## Capacidades

- Control descentralizado de un equipo de cinco agentes en Team Deathmatch, con cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest).
- Selección de acciones por agente sin mensajes entre compañeros.
- Aprendizaje por refuerzo multiagente (Q-learning con descomposición de valor VDN).
- Uso como oponente en torneos y evaluaciones del benchmark MARL-BattleGrounds.
- Uso como inicialización de pesos (`initial_actor`) para nuevos entrenamientos.
- Evaluación mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`.
- Reentrenamiento y extensión con el comando `python -m marl_battlegrounds.experiments.train method=pqn_vdn`.
- No dispone de capacidades de generación de texto, visión, audio ni tool calling.

## Casos de uso

- Benchmarking de algoritmos MARL: usar los diez checkpoints de la temporada 1 como línea base frente a la que medir nuevos métodos en el mismo entorno y con las mismas condiciones de ejecución descentralizada.
- Entrenamiento de oponentes: cargar una carpeta de checkpoint como oponente en `validation_opponents` o en el torneo para entrenar políticas más robustas contra equipos PQN-VDN reales.
- Inicialización de nuevos experimentos: partir de los pesos de un agente concreto con `tuned_config("pqn_vdn", seed=1, initial_actor=...)` para reducir el coste de las primeras fases del entrenamiento (crítico, mezclador y optimizador se inicializan de cero).
- Evaluación de robustez entre semillas: comparar el rendimiento de diez semillas distintas, con márgenes de puntos entre −0,62 y 4,22 y Elo entre 947 y 1,332, para analizar la varianza del método.
- Investigación sobre descomposición de valor: estudiar cómo se comporta el mezclador VDN en un entorno de cinco clases con cooperación competitiva, usando los 513 checkpoints intermedios para análisis de convergencia.
- Enseñanza y reproducción: reproducir desde cero la ejecución completa de 250 millones de pasos con `training.tuned_config("pqn_vdn", seed=1)` y los ficheros de lanzamiento del paper, con oponentes y validación fijados para las diez semillas.
- Selección de políticas por checkpoint: usar `saves.csv` para localizar el checkpoint con mejor margen de puntos de una semilla y desplegarlo como oponente en partidas de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible; los datos de partidas y Elo de la temporada 1 se listan a continuación tal como aparecen en la model card.

| Semilla | Checkpoint temporada 1 | Margen de puntos | Kills | Deaths | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 166,530,048 | −0,62 | 15,7 | 16,0 | 947 |
| 20261202 | 240,159,744 | 4,22 | 18,1 | 14,5 | 1.284 |
| 20261203 | 240,159,744 | 1,07 | 16,5 | 15,7 | 1.158 |
| 20261204 | 250,675,200 | 3,61 | 17,9 | 14,5 | 1.164 |
| 20261205 | 229,641,216 | 3,31 | 17,9 | 15,1 | 1.332 |
| 20261206 | 250,675,200 | 2,00 | 16,6 | 14,7 | 1.301 |
| 20261207 | 229,641,216 | 2,46 | 16,9 | 14,6 | 1.033 |
| 20261208 | 240,159,744 | 3,26 | 17,7 | 14,7 | 1.117 |
| 20261209 | 219,122,688 | 2,63 | 17,5 | 14,8 | 1.100 |
| 20261210 | 219,122,688 | 1,76 | 17,4 | 15,7 | 993 |

El margen de puntos, los kills y las muertes son por partida y provienen de la validación. Tras el entrenamiento, cada ejecución evalúa sus dos mejores checkpoints y el último con 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de la temporada 0; el checkpoint con mayor margen de puntos es el elegido para la temporada 1. En la tabla de la temporada 1, PQN-VDN comparte las posiciones 3 a 9 de 9.

## Requisitos de hardware

- No se publica una estimación de VRAM para inferencia. El repositorio completo ocupa 8,8 GB repartidos en miles de ficheros pequeños, lo que da una idea del orden de magnitud por checkpoint.
- Entrenamiento: requiere GPU. La model card recomienda `pip install "marl-battlegrounds[training,cuda13]>=1.1.0"` para GPU NVIDIA; no se especifica modelo de GPU concreto.
- Ejecución en CPU: no se indica soporte ni si es viable; el entorno y el learner están implementados en JAX con una ruta de instalación específica para CUDA 13.
- Opciones de despliegue: no hay vLLM, llama.cpp, Ollama ni TGI, puesto que no es un modelo de lenguaje. El despliegue se hace cargando `training.load_system(folder/save)` con el paquete `marl-battlegrounds[training]>=1.1.0`.
- Latencia y throughput: no disponibles.
- Advertencia operativa de la model card: descargar de un solo checkpoint a la vez, porque el repositorio tiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos.

## Comparativa con modelos similares

| Modelo | Método | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PQN-VDN (temporada 1) | Q-learning + VDN | No disponible | No disponible | Posiciones 3 a 9 de 9, Elo 947–1.332 | Apache-2.0 | Hugging Face, 10 semillas y 513 checkpoints |
| Modelos de temporada 0 del benchmark | No disponible | No disponible | No disponible | Usados como oponentes de validación | No disponible | Hugging Face vía MARL-BattleGrounds |
| Equipos scripted anteriores | Guiones | No disponible | No disponible | Usados como oponentes de entrenamiento | No disponible | MARL-BattleGrounds |

No hay comparativa numérica publicada frente a otras líneas base de la temporada 1 en el material disponible; los resultados de la temporada 1 están en el dataset `MARL-BattleGrounds/tdm-season-1-results`.

## Limitaciones y advertencias

- rango de rendimiento muy amplio entre semillas: el margen de puntos va de −0,62 a 4,22 y el Elo de 947 a 1.332; la semilla 20261201 tiene margen negativo.
- El estado de entrenamiento (crítico, mezclador y optimizador) no se publica, por lo que las ejecuciones originales no se pueden continuar; solo se puede entrenar una nueva ejecución inicializando los pesos del actor.
- La descarga del repositorio completo puede fallar por límite de peticiones de Hugging Face: hay que descargar un checkpoint cada vez con `allow_patterns`.
- Los equipos se cargan desde una carpeta concreta, no por nombre.
- Limitaciones de idioma y contexto no aplicables, pero no hay información disponible sobre generalización fuera de los mapas de validación 42 a 46 ni del entorno tdm-alpha-v2.
- No se informa de sesgos ni de riesgos de alucinación al no ser un modelo generativo de lenguaje.
- Licencia Apache-2.0: no se indican restricciones adicionales para uso comercial, pero tampoco se documenta la licencia de los datos o del código heredado de JaxMARL (remitirse a `method_sources.md`).
- En la model card aparece la dirección `MARL-BattleGrounds/tdm-season-1-pqn-vdn` en el ejemplo de descarga, mientras que el ID del repositorio es `MARL-BattleGrounds/tdm-baselines-pqn-vdn`; conviene verificar la ruta correcta antes de automatizar descargas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-pqn-vdn
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos del paper: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Dataset de resultados de la temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- arXiv: 2610.14883
