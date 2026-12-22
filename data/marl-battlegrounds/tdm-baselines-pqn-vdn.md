# MARL-BattleGrounds/tdm-baselines-pqn-vdn

## Resumen

`MARL-BattleGrounds/tdm-baselines-pqn-vdn` es un conjunto de diez modelos de política entrenados con el algoritmo PQN-VDN (Parallel Q-Network con Value Decomposition Network) para entornos de Team Deathmatch de cinco contra cinco en el benchmark MARL-BattleGrounds. No es un modelo de lenguaje: es un artefacto de reinforcement learning multiagente nativo de JAX, con pesos entrenados para que cada agente (Mage, Warrior, Hunter, Rogue y Priest) decida de forma descentralizada sin intercambio de mensajes entre compañeros.

Lo publica el grupo MARL-BattleGrounds (Universidad de Edimburgo, según la afiliación del autor de contacto) y acompaña al artículo arXiv:2610.14883. Cada uno de los diez modelos corresponde a una semilla distinta (20261201 a 20261210) entrenada durante 250.675.200 pasos de entorno, con un total de 513 checkpoints publicados en el repositorio.

Es relevante porque sirve como línea base reproducible y pública para métodos de MARL cooperativo con descomposición de valor en entornos competitivos heterogéneos, y porque permite reproducir directamente las métricas de la tabla de líderes del benchmark sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PQN-VDN (Parallel Q-Network con descomposición de valor VDN), política descentralizada por agente en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entorno de juego; observación por tick) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de política, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | artefactos JAX por checkpoint (carpetas `seed-<seed>/step-<step>/`), con `saves.csv` y `runs.csv` de metadatos |

## Arquitectura y entrenamiento

El método es PQN-VDN: una Q-network paralela por agente combinada con Value Decomposition Network para aprender una función de valor conjunta a partir de valores individuales. La ejecución es descentralizada, es decir, cada agente decide a partir de su propia observación sin mensajes entre compañeros. El código del learner está adaptado de JaxMARL, con los commits, licencias y cambios documentados en `docs/method_sources.md` del repositorio del benchmark.

Se entrenaron diez ejecuciones independientes (semillas 20261201 a 20261210), cada una con 250.675.200 pasos de entorno, donde un paso equivale a un tick de partida. Tras el entrenamiento, los dos mejores checkpoints de cada ejecución y el último jugaron 480 partidas adicionales en los mapas de validación 42 a 46; el checkpoint elegido es el de mayor margen de puntos en validación. El repositorio publica 513 checkpoints en total (el elegido, el último y aproximadamente uno cada 5 millones de pasos). No se incluyen optimizador ni crítico, solo los pesos de la política y una descripción del checkpoint.

## Capacidades

- Control de políticas para equipos de cinco agentes heterogéneos (Mage, Warrior, Hunter, Rogue y Priest) en Team Deathmatch.
- Ejecución descentralizada: cada agente actúa con su propia observación, sin canal de comunicación entre compañeros.
- Aprendizaje cooperativo con descomposición de valor (VDN) para coordinar recompensas de equipo.
- Evaluación reproducible frente a equipos scriptados integrados (por ejemplo, TDM-Alpha) y frente a los seis modelos de Season 0.
- Compatible con el pipeline `reinforcement-learning` de Hugging Face y con la librería `marl-battlegrounds`.
- No soporta tool calling, agentes conversacionales, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Línea base para investigación en MARL cooperativo: usar los diez checkpoints como referencia numérica al comparar nuevos algoritmos en MARL-BattleGrounds, evitando reentrenar PQN-VDN desde cero.
- Evaluación de robustez entre semillas: comparar el margen de puntos de las diez ejecuciones (rango de -0,62 a 4,22) para medir la varianza del algoritmo antes de proponer mejoras.
- Desarrollo de equipos scriptados o heurísticos: enfrentar políticas nuevas contra estos checkpoints en `marl_bgs.evaluate` para calibrar la dificultad de oponentes.
- Estudio de descomposición de valor: analizar cómo VDN reparte la señal de recompensa entre los cinco roles y qué efecto tiene en el comportamiento emergente de cada clase.
- Benchmarking de infraestructura JAX: los checkpoints permiten medir throughput de inferencia y evaluación en GPU NVIDIA con `marl-battlegrounds[training,cuda13]` sin depender de entrenamiento.
- Reproducción de resultados del artículo: descargar un checkpoint concreto (`seed-20261201/step-166_530_048`, por ejemplo) y replicar las 480 partidas de validación en los mapas 42 a 46.
- Análisis de checkpoints intermedios: los 513 checkpoints publicados permiten estudiar curvas de aprendizaje cada ~5 millones de pasos.

## Benchmarks y rendimiento

Resultados de los checkpoints elegidos en 480 partidas de validación (mapas 42 a 46, media por partida sobre mapas y oponentes). Un kill vale 1 punto, o 2 si el enemigo cae en la Red Zone en el borde de su spawn.

| Semilla | Paso elegido | Margen de puntos | Kills | Muertes |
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

No se han publicado en la información disponible resultados comparativos frente a los seis modelos de Season 0 ni frente a los otros siete métodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 8,8 GB, pero cada checkpoint individual es una fracción de ese tamaño.
- GPU recomendadas: no se especifican modelos concretos; la documentación indica instalación con extra `cuda13` para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería `marl-battlegrounds` (extra `training` o `training,cuda13`), con `training.load_system` para cargar un checkpoint y `marl_bgs.evaluate` para evaluar.
- Latencia y throughput: no disponibles.
- Nota operativa: descargar un equipo cada vez mediante `snapshot_download` con `allow_patterns`, porque el repositorio contiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye métricas de los otros siete métodos entrenados en el mismo benchmark (solo se menciona que existen y que cada uno tiene su propio repositorio), ni de los seis modelos de Season 0.

## Limitaciones y advertencias

- Un checkpoint corresponde a un equipo entrenado para el mapa y conjunto de oponentes del benchmark; no hay garantía de generalización fuera de los mapas 42 a 46 ni frente a oponentes no vistos.
- La varianza entre semillas es alta: el margen de puntos va de -0,62 a 4,22, así que usar una sola semilla como referencia puede inducir conclusiones erróneas.
- Los pesos publicados son solo de la política: no incluyen optimizador ni crítico, por lo que no se puede reanudar el entrenamiento desde estos checkpoints.
- Ejecución descentralizada sin mensajes entre compañeros: no se debe esperar coordinación explícita entre agentes más allá de la que emerge del entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el código adaptado de JaxMARL tiene sus propias licencias y condiciones recogidas en `docs/method_sources.md`.
- El repositorio contiene miles de ficheros pequeños; descargar todo de golpe puede fallar por los límites de peticiones de Hugging Face.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento simbólico, visión ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-pqn-vdn
- Repositorio del benchmark: https://github.com/arm-2-lab/MARL-BattleGrounds
- Tabla de líderes y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes de métodos: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Modelos de Season 0: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Paper: https://arxiv.org/abs/2610.14883
- Contacto: t.hawili@sms.ed.ac.uk
