# MARL-BattleGrounds/tdm-baselines-qmix

## Resumen

QMIX (Team Deathmatch, Season 1) es un conjunto de diez políticas de aprendizaje por refuerzo multiagente (MARL) entrenadas por MARL-BattleGrounds para el escenario Team Deathmatch de MARL-BattleGrounds (MARL-BGs), un banco de pruebas en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan. Cada repositorio contiene 524 checkpoints por ejecución, desde el paso 0 hasta el paso 250.675.200, espaciados aproximadamente cada 5 millones de pasos.

El método es QMIX, un algoritmo de aprendizaje de valores con descomposición monotónica de la función de valor conjunta, ejecutado de forma descentralizada: cada agente decide por separado y no existe intercambio de mensajes entre compañeros de equipo. El código del aprendiz deriva de Mava. Los diez entrenamientos emplean semillas 20261201 a 20261210 y se publican con el objetivo de servir de línea base reproducible para la temporada 1 de Team Deathmatch, cuyos resultados oficiales se publican el 1 de enero de 2027.

El repositorio tiene 3,6 GB repartidos en miles de ficheros pequeños y no admite carga por nombre: se descarga un save concreto y se carga desde su carpeta con el paquete `marl-battlegrounds`. No se libera el estado del optimizador ni el crítico, por lo que no se puede reanudar el entrenamiento original; solo se puede iniciar una ejecución nueva desde los pesos de un save.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas por agente entrenadas con QMIX (descomposición monotónica de valor, QMIX learner adaptado de Mava) sobre JAX; ejecución descentralizada sin mensajes entre compañeros |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Carpetas de save del paquete `marl-battlegrounds` (no safetensors ni GGUF); descarga con `snapshot_download` y carga con `training.load_system` |

## Arquitectura y entrenamiento

QMIX es un método de aprendizaje por refuerzo multiagente con crítico centralizado y ejecución descentralizada: entrena una función de valor conjunta Q_tot descompuesta en valores individuales Q_i mediante una red de mezcla con restricción monotónica, de forma que la maximización de Q_tot es coherente con la maximización individual de cada agente. En este caso la ejecución es totalmente descentralizada (cada agente decide por separado) y no hay mensajes entre compañeros de equipo. El código del aprendiz está adaptado de Mava, con los commits, licencias y cambios exactos documentados en el repositorio de MARL-BattleGrounds.

Cada una de las diez ejecuciones (semillas 20261201 a 20261210) se entrenó durante 250 millones de pasos de entorno, donde un paso es un tick de avance del juego. Se publican 524 saves por ejecución, con un save aproximadamente cada 5 millones de pasos. La validación posterior usa los dos mejores saves de cada ejecución y el último, cada uno jugando 480 partidas en los mapas 42 a 46 contra los seis modelos de la temporada 0; el save con mayor margen de puntos se designa como save de la temporada 1. El margen de puntos no equivale a bajas menos muertes, porque una baja vale 1 punto, o 2 si el enemigo cae en la zona roja junto a su punto de aparición. Los diez entrenamientos incluían 36 saves de los seis modelos de la temporada 0 y tres equipos programados anteriores como oponentes, y cada equipo se entrenó contra sí mismo y contra sus propios saves pasados.

## Capacidades

- Control multiagente de equipos de cinco agentes con roles diferenciados: Mage, Warrior, Hunter, Rogue y Priest.
- Toma de decisiones descentralizada por agente en el entorno Team Deathmatch de MARL-BattleGrounds.
- Evaluación integrada con `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`, donde `tdm-alpha-v2` es el escenario de evaluación.
- Uso como oponente o compañero de equipo durante el entrenamiento y en torneos, mediante la ruta de la carpeta del save.
- Reentrenamiento desde los pesos de un save con `training.tuned_config("qmix", seed=..., initial_actor=...)`; el crítico, la red de mezcla y el estado del optimizador arrancan desde cero.
- Reproducción del entrenamiento completo con `training.tuned_config("qmix", seed=1)` o la línea de comandos `python -m marl_battlegrounds.experiments.train method=qmix seed=1 output_dir=runs/qmix`.
- No disponible: generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes de propósito general, multilingüismo, modo de pensamiento y audio.

## Casos de uso

- Línea base de comparación para nuevos métodos MARL: cualquier equipo del escenario Team Deathmatch se puede evaluar contra estos saves de QMIX con `marl_bgs.evaluate` en `tdm-alpha-v2`, lo que permite situar métodos (VDN, QTRAN, MAPPO u otros) frente a diez seeds de referencia con el mismo presupuesto de 250 millones de pasos.
- Arranque en caliente de experimentos propios: `training.tuned_config("qmix", seed=1, initial_actor=f"{folder}/{save}")` inicializa una ejecución nueva desde los pesos de un save concreto, útil para estudiar fine-tuning o currículos de oponentes sin partir de pesos aleatorios.
- Entrenamiento contra oponentes de calidad: la ruta de la carpeta del save funciona como oponente o compañero en `training.train`, lo que permite construir ligas, autoejecución y adversarios de dificultad calibrada entre 113 millones y 250 millones de pasos.
- Análisis de dinámica de aprendizaje: los 524 saves por seed, espaciados cada ~5 millones de pasos, permiten trazar curvas de rendimiento, detectar mesetas, colapsos o cambios de estrategia y estudiar la estabilidad entre seeds.
- Evaluación comparativa de ligas y torneos: los diez equipos se pueden enfrentar entre sí y con los modelos de la temporada 0 para medir variabilidad entre seeds, dado que el margen de puntos de validación varía de 0,91 a 4,59 entre ejecuciones.
- Investigación sobre coordinatión sin comunicación: al tener "Teammate Messages: None", es una referencia para contrastar métodos que sí usan mensajes o mecanismos de comunicación entre agentes.
- Reproducibilidad de resultados de la temporada 1: las tablas `runs.csv` y `saves.csv` (con digest de pesos) permiten reproducir la selección de saves y verificar qué checkpoint jugó la temporada, además de las cifras de `validation_point_margin`, `validation_kills` y `validation_deaths`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los datos de validación por ejecución (480 partidas en los mapas 42 a 46, promedio equiponderado sobre mapas y oponentes contra los seis modelos de la temporada 0) son los siguientes:

| Seed | Save temporada 1 (paso) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,75 | 17,0 | 14,9 |
| 20261202 | 250.675.200 | 1,79 | 16,6 | 15,8 |
| 20261203 | 113.811.456 | 2,46 | 15,3 | 13,7 |
| 20261204 | 219.095.040 | 0,91 | 16,5 | 16,3 |
| 20261205 | 250.675.200 | 1,94 | 14,6 | 14,5 |
| 20261206 | 250.675.200 | 2,05 | 16,5 | 15,2 |
| 20261207 | 250.675.200 | 4,59 | 17,8 | 14,2 |
| 20261208 | 219.095.040 | 1,71 | 16,7 | 16,1 |
| 20261209 | 208.576.512 | 1,61 | 15,3 | 15,0 |
| 20261210 | 250.675.200 | 2,85 | 16,9 | 15,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de cada save no se detalla; el repositorio completo ocupa 3,6 GB en miles de ficheros y los pesos se cargan mediante `training.load_system`.
- GPU recomendadas: no disponibles. El paquete ofrece extras para NVIDIA con `pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`, lo que indica soporte CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; el autor no documenta requisitos de VRAM ni de CPU.
- Entrenamiento: se indica que una ejecución completa de 250 millones de pasos "es grande, así que usa una GPU".
- Opciones de despliegue: integración nativa con el paquete `marl-battlegrounds` (`pip install "marl-battlegrounds[training]>=1.1.0"` y extra `cuda13` para NVIDIA), carga desde carpeta local con `training.load_system`, evaluación con `marl_bgs.evaluate` y entrenamiento con `training.train` o la CLI `marl_battle-grounds.experiments.train`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Advertencia operativa: el repositorio contiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos; descargue un save a la vez y use `allow_patterns` para filtrar.

## Comparativa con modelos similares

No se dispone de resultados publicados de otros métodos del propio benchmark MARL-BattleGrounds (por ejemplo, VDN, QTRAN o MAPPO) que permitan una comparativa numérica. Los únicos puntos de referencia citados son los seis modelos de la temporada 0 y los tres equipos programados, usados como oponentes, sin métricas publicadas en la información disponible.

| Modelo | Método | Parámetros | Contexto | Rendimiento (margen de puntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QMIX (Team Deathmatch, Season 1) | QMIX descentralizado, sin mensajes | No disponible | No disponible | 0,91 a 4,59 entre seeds (validación) | Apache-2.0 | Hugging Face, 10 seeds, 524 saves por seed |
| Season 0 models (6) | No disponible | No disponible | No disponible | No disponible | No disponible | Repositorio MARL-BattleGrounds, citados como oponentes |
| Equipos programados (3) | Guiones | No aplica | No disponible | No disponible | No disponible | Repositorio MARL-BattleGrounds |

## Limitaciones y advertencias

- No se pueden generar políticas nuevas: el repositorio solo libera pesos de equipos entrenados; cargar un save requiere la carpeta y no el nombre del modelo.
- No se libera el estado de entrenamiento (crítico, red de mezcla, optimizador): no es posible reanudar la ejecución original; solo iniciar una nueva desde los pesos.
- Variabilidad alta entre semillas: el margen de puntos de validación varía de 0,91 (seed 20261204) a 4,59 (seed 20261207), por lo que una única seed no es una medida fiable del rendimiento del método.
- Restricción de oponentes en el entrenamiento: cada equipo se entrenó contra sí mismo, sus saves pasados y un conjunto fijo de oponentes (36 saves de la temporada 0 y tres equipos programados); el rendimiento frente a estrategias fuera de esa distribución no está caracterizado.
- No hay evaluación a nivel de agente individual ni desglose por rol (Mage, Warrior, Hunter, Rogue, Priest); las métricas son de equipo y por partida.
- No hay datos sobre sesgos ni comportamientos emergentes fuera del entorno del juego; el modelo no está destinado a tareas de lenguaje, visión u otras.
- El idioma y la cobertura multilingüe no aplican y no están disponibles.
- Licencia Apache-2.0 permite uso comercial, pero cualquier uso en producción fuera del entorno MARL-BattleGrounds no está cubierto por la documentación ni validado.
- Masas de ficheros: las descargas masivas chocan con los límites de tasa de Hugging Face; conviene descargar saves de uno en uno.
- Reproducibilidad: el estado del optimizador no se publica, de modo que los resultados exactos de reentrenamiento pueden diferir; `saves.csv` incluye un digest de pesos para verificar la integridad de cada save.
- Los resultados oficiales de la temporada 1, que podrían añadir evaluación adversaria, están anunciados para el 1 de enero de 2027 y aún no están disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-qmix
- Repositorio MARL-BattleGrounds en GitHub: https://github.com/Ulixes-8/MARL-BattleGrounds
- Sitio web y reglas de la clasificación: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes y licencias de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Lanzadores de experimentos del artículo: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava (código del aprendiz adaptado): https://github.com/instadeepai/Mava
- Artículo arXiv: 2610.14883 (sin URL directa en la información proporcionada)
