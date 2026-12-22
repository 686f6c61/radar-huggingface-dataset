# MARL-BattleGrounds/tdm-baselines-feedforward-mappo

## Resumen

`tdm-baselines-feedforward-mappo` es un conjunto de diez políticas entrenadas con Feedforward MAPPO (Multi-Agent PPO) para el banco de pruebas MARL-BattleGrounds (MARL-BGs), un entorno competitivo de Team Deathmatch implementado en JAX donde dos equipos de cinco agentes heterogéneos (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan. Lo publica el grupo MARL-BattleGrounds (Universidad de Edimburgo, según la afiliación del contacto) como línea base de referencia para comparar métodos de aprendizaje por refuerzo multiagente.

Cada política se ejecuta de forma descentralizada: el modelo decide la acción de cada agente por separado y sin mensajes entre compañeros de equipo. Se entrenaron diez semillas (20261201 a 20261210) durante 250.675.200 pasos de entorno cada una, y el repositorio incluye 528 checkpoints (el elegido por cada run, el último y uno aproximadamente cada 5 millones de pasos). El checkpoint elegido de cada semilla se seleccionó por margen de puntos en mapas de validación (42 a 46) y se evalúa contra los seis modelos de la temporada 0 del benchmark.

No es un modelo de lenguaje: es un artefacto de pesos de política para RL multiagente, con licencia Apache-2.0 y un tamaño de repositorio de 1,4 GB. Su relevancia radica en que fija una línea base reproducible y con diez semillas para un benchmark nuevo, algo poco habitual en la literatura MARL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política feedforward (red neuronal sin memoria recurrente) entrenada con MAPPO; implementación en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de RL por tick, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints del paquete `marl-battlegrounds`, organizados en carpetas `seed-<seed>/step-<step>/`; `saves.csv` incluye un digest de los pesos |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Método | Feedforward MAPPO (`ff_mappo`) |
| Ejecución | Descentralizada, sin mensajes entre compañeros |
| Semillas | 10 (20261201 a 20261210) |
| Pasos de entrenamiento por run | 250.675.200 |
| Checkpoints incluidos | 528 |
| Tamaño del repositorio | 1,4 GB |
| Librería | `marl-battlegrounds` |
| Pipeline | `reinforcement-learning` |

## Arquitectura y entrenamiento

La política es feedforward, es decir, no mantiene estado recurrente entre ticks del entorno: cada agente recibe su observación y emite su acción de forma independiente, sin canal de comunicación con el resto del equipo. El algoritmo de aprendizaje es MAPPO (PPO para múltiples agentes con crítico centralizado durante el entrenamiento), adaptado del código de Mava e incorporando ValueNorm del repositorio oficial de MAPPO (`marlbenchmark/on-policy`). El documento `method_sources.md` del proyecto detalla los commits exactos, licencias y modificaciones realizadas.

El entrenamiento cubre diez semillas con 250.675.200 transiciones de entorno cada una, donde un paso equivale a un tick de partida. Tras el entrenamiento, los dos mejores checkpoints de cada run y el último se evaluaron en 480 partidas adicionales sobre los mapas de validación 42 a 46; el checkpoint elegido es el de mayor margen de puntos en esa validación. El repositorio no incluye el optimizador ni el crítico, solo los pesos de la política desplegada. No se detalla en la información disponible la composición del dataset (no aplica: es RL sobre el simulador), ni hiperparámetros de PPO, ni detalles de la red más allá de ser feedforward.

## Capacidades

- Control descentralizado de un equipo de cinco agentes heterogéneos (Mage, Warrior, Hunter, Rogue, Priest) en Team Deathmatch.
- Toma de decisiones por agente sin comunicación entre compañeros (modo "no messages").
- Generalización a mapas de validación no vistos durante el entrenamiento (mapas 42 a 46).
- Evaluación frente a equipos guionizados integrados, como TDM-Alpha, y frente a los seis modelos de la temporada 0 del benchmark.
- Integración con el paquete `marl-battlegrounds` para carga de sistemas y evaluación mediante `training.load_system` y `marl_bgs.evaluate`.
- No dispone de generación de texto, razonamiento simbólico, visión, tool calling ni capacidades multilingües: es una política de RL numérica.

## Casos de uso

- Línea base para investigación en MARL: sirve como referencia reproducible (diez semillas, checkpoints intermedios y métricas de validación) contra la que comparar métodos nuevos en MARL-BattleGrounds.
- Estudio de la varianza entre semillas: al incluir diez runs con curvas de checkpoints cada ~5 millones de pasos, permite analizar estabilidad del entrenamiento y sensibilidad a la inicialización.
- Evaluación de agentes guionizados o heurísticos: el modelo puede usarse como oponente en `marl_bgs.evaluate(system, "tdm-alpha", num_episodes=20)` para medir el rendimiento de equipos scripted.
- Ablación de comunicación entre agentes: al ser la variante "sin mensajes", es el punto de partida natural para comparar frente a variantes con mensajería o con memoria recurrente en el mismo benchmark.
- Análisis de coordinación emergente en equipos heterogéneos: los registros de partidas permiten estudiar roles (tanque, daño, soporte) y su reparto entre las cinco clases.
- Reproducción de resultados del paper: los pesos permiten verificar las cifras de margen de puntos, kills y deaths publicadas en la model card sin reentrenar.
- Selección de checkpoints para despliegue en torneos del benchmark: `saves.csv` y `runs.csv` facilitan escoger el checkpoint con mejor margen validado.

## Benchmarks y rendimiento

Resultados de los checkpoints elegidos en 480 partidas de validación (mapas 42 a 46), promediados sobre mapas y oponentes, contra los seis modelos de la temporada 0. Un kill vale 1 punto, o 2 si el enemigo cae en la Zona Roja junto a su punto de aparición.

| Semilla | Paso elegido | Margen de puntos | Kills | Deaths |
|---|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 3,09 | 17,1 | 14,5 |
| 20261202 | 250.675.200 | 3,98 | 17,7 | 14,3 |
| 20261203 | 240.156.672 | 3,17 | 17,0 | 14,4 |
| 20261204 | 229.621.760 | 3,71 | 16,9 | 14,1 |
| 20261205 | 229.621.760 | 2,89 | 16,8 | 14,2 |
| 20261206 | 250.675.200 | 3,49 | 16,5 | 13,1 |
| 20261207 | 113.819.648 | 3,30 | 16,2 | 13,4 |
| 20261208 | 240.156.672 | 3,79 | 16,7 | 13,2 |
| 20261209 | 240.156.672 | 3,58 | 17,1 | 13,7 |
| 20261210 | 240.156.672 | 4,16 | 16,5 | 13,3 |

El margen de puntos oscila entre 2,89 y 4,16; las kills entre 16,2 y 17,7; y las deaths entre 13,1 y 14,5. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): no aplican a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (1,4 GB) corresponde a 528 checkpoints, no a un único modelo cargado.
- GPU recomendadas: no disponible. El paquete ofrece la extra `marl-battlegrounds[training,cuda13]` para GPU NVIDIA; la ejecución en JAX también puede realizarse en CPU.
- Cabe en GPU de consumo: no disponible; no se especifica el tamaño de la red ni el consumo de memoria por checkpoint.
- Opciones de despliegue: únicamente el paquete `marl-battlegrounds` (`pip install "marl-battlegrounds[training]"`), con carga vía `training.load_system` y evaluación vía `marl_bgs.evaluate`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.
- Nota operativa: la descarga debe hacerse checkpoint a checkpoint con `allow_patterns`, ya que el repositorio contiene miles de archivos pequeños y Hugging Face limita el número de peticiones en cinco minutos.

## Comparativa con modelos similares

No se dispone de datos numéricos de las otras siete familias de métodos del benchmark (solo se indica que se entrenaron ocho métodos, diez semillas cada uno, y que cada método tiene su propio repositorio). Comparativa cualitativa con alternativas del mismo benchmark:

| Modelo | Método | Ejecución | Mensajes | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-baselines-feedforward-mappo | Feedforward MAPPO | Descentralizada | No | 10 | Apache-2.0 | Hugging Face (este repo) |
| Otros métodos del benchmark (7 familias) | no disponible | no disponible | no disponible | 10 | no disponible | Repositorios separados en Hugging Face |
| Modelos temporada 0 (6 modelos) | no disponible | no disponible | no disponible | no disponible | no disponible | Listados en `docs/released_models.md` del proyecto |

No se conocen modelos comparables fuera del benchmark en la información proporcionada.

## Limitaciones y advertencias

- Política feedforward sin memoria: no puede recordar el estado de la partida más allá de la observación actual, lo que limita la coordinación a largo plazo y las estrategias que dependen de historial.
- Sin comunicación entre compañeros: no puede negociar roles ni compartir información en tiempo real; los equipos con mensajería deberían superarla en escenarios que la requieran.
- Varianza entre semillas: el margen de puntos varía entre 2,89 y 4,16 según la semilla, y el paso elegido varía entre 113,8 y 250,7 millones, lo que indica sensibilidad al entrenamiento y a la selección de checkpoint.
- Sesgo de selección: los checkpoints elegidos se escogieron por margen en los mapas de validación 42 a 46, por lo que las métricas reportadas están optimizadas sobre esa misma validación y pueden sobreestimar el rendimiento en mapas nuevos.
- Solo se incluyen pesos de política: sin optimizador ni crítico, no es posible reanudar el entrenamiento desde estos checkpoints.
- Específica del simulador: no tiene ninguna aplicación fuera de MARL-BattleGrounds ni capacidades de lenguaje, visión o razonamiento general.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- La fecha de creación (2026-12-22) y el arXiv 2610.14883 son los datos declarados por el autor; conviene verificar la disponibilidad del paper antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-feedforward-mappo
- Repositorio del benchmark: https://github.com/arm-2-lab/MARL-BattleGrounds
- Fuentes de métodos: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Modelos publicados: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Paper: https://arxiv.org/abs/2610.14883
- Mava (base del código de aprendizaje): https://github.com/instadeepai/Mava
- MAPPO oficial (ValueNorm): https://github.com/marlbenchmark/on-policy
- Contacto: t.hawili@sms.ed.ac.uk
