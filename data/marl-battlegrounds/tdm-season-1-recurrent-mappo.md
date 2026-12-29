# MARL-BattleGrounds/tdm-season-1-recurrent-mappo

## Resumen

Recurrent MAPPO (Team Deathmatch, Season 1) es un conjunto de diez equipos entrenados con aprendizaje por refuerzo multiagente (MARL) que compiten en MARL-BattleGrounds (MARL-BGs), un benchmark escrito en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. Lo publica la organizacion MARL-BattleGrounds y el codigo del entorno y del aprendiz es abierto en GitHub.

El problema que resuelve es disponer de lineas base reproducibles y evaluables para MARL cooperativo-competitivo descentralizado en entornos con parcial observabilidad: cada agente decide de forma independiente, sin mensajes entre companeros de equipo. Se liberan diez ejecuciones de entrenamiento (semillas 20261201 a 20261210) con 527 checkpoints en total, desde el paso 0 hasta el paso 250.675.200, aproximadamente uno cada 5 millones de pasos de entorno.

Su relevancia actual es practica: los pesos permiten cargar un equipo y evaluarlo o usarlo como oponente o companero en torneos, ademas de servir como inicializacion para nuevos entrenamientos. El repositorio ocupa 1,6 GB repartidos en miles de ficheros pequenos y se distribuye bajo licencia Apache 2.0, asociada al preprint arXiv:2610.14883.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica recurrente (memoria) entrenada con MAPPO, ejecucion descentralizada por agente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (politica recurrente; no se documenta ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible (no se describen formatos cuantizados) |
| Idiomas soportados | no disponible (modelo de control para entorno de juego, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas de checkpoint por `seed-<seed>/step-<step>/` con pesos y descripcion; formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

El metodo es Recurrent MAPPO: MAPPO (Multi-Agent PPO) con politicas recurrentes que aportan memoria a cada agente en un entorno parcialmente observable. La ejecucion es descentralizada, es decir, el modelo decide para cada agente por separado, y no se emplean mensajes entre companeros de equipo. El aprendiz deriva del codigo de Mava (InstaDeep) con ValueNorm tomado del repositorio oficial de MAPPO; el documento de fuentes de metodo del repositorio lista los commits, licencias y cambios exactos aplicados.

El entrenamiento se realizo en diez semillas independientes (20261201 a 20261210), una ejecucion por semilla, con hasta 250.675.200 transiciones de entorno por ejecucion (un paso equivale a un tick de partida). Se publican 527 checkpoints, aproximadamente uno cada 5 millones de pasos. Los pesos liberados contienen solo la politica: el estado del optimizador, el critico y el mixer no se distribuyen, por lo que no es posible reanudar una ejecucion original, aunque si inicializar una nueva desde cualquier checkpoint.

La seleccion del checkpoint de temporada se hizo por validacion: tras entrenar, los dos mejores checkpoints y el ultimo de cada ejecucion jugaron 480 partidas adicionales en los mapas de validacion 42 a 46 contra los seis modelos de la Season 0; se eligio el de mayor margen de puntos. Durante el entrenamiento completo de referencia, el equipo se enfrenta a si mismo y a sus propios checkpoints anteriores, y los ficheros de lanzamiento de los experimentos del articulo anaden la validacion y los 36 checkpoints de los modelos de Season 0 mas tres equipos scripted previos.

## Capacidades

- Control de agentes en un entorno de simulacion de combate por equipos (Team Deathmatch 5v5) con roles diferenciados: Mage, Warrior, Hunter, Rogue y Priest.
- Decisiones descentralizadas por agente con memoria recurrente para manejar observabilidad parcial.
- Coordinacion implicita entre companeros sin canal de comunicacion (no hay mensajes entre agentes).
- Evaluacion integrada mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- Uso como oponente de entrenamiento, companero de equipo o participante en torneos a partir de la ruta de la carpeta del checkpoint.
- Capacidad de inicializacion: se puede arrancar un nuevo entrenamiento MAPPO desde los pesos de cualquier checkpoint.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues: es un modelo de politica, no un modelo de lenguaje.

## Casos de uso

- Linea base reproducible para investigacion en MARL: sirve para comparar nuevos algoritmos contra un metodo publicado, con diez semillas y checkpoints intermedios que permiten trazar curvas de aprendizaje.
- Evaluacion de oponentes: cargar un checkpoint como oponente en `marl_bgs.evaluate` permite medir el rendimiento de un equipo propio frente a politicas entrenadas con MAPPO recurrente.
- Entrenamiento por curriculum o inicializacion: usar `initial_actor` para arrancar un nuevo run desde un checkpoint avanzado reduce el coste de exploracion en lugar de entrenar desde cero 250 millones de pasos.
- Estudios de robustez y generalizacion: los checkpoints intermedios (527 en total) permiten analizar como evoluciona la politica a lo largo del entrenamiento en los mapas de validacion 42 a 46.
- Torneos y competiciones internas: la carpeta del checkpoint funciona directamente como participante en torneos del benchmark, lo que facilita organizar ligas entre metodos.
- Analisis de coordinacion emergente: al no existir mensajes entre companeros, los equipos permiten estudiar como emergen roles y coordinacion solo a traves del entorno y la recompensa compartida.
- Referencia para ingenieria de entornos JAX: el paquete `marl-battlegrounds` con extra `training` (y `cuda13` para GPU NVIDIA) documenta el flujo completo de carga, evaluacion y reentrenamiento.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de validacion de cada ejecucion (480 partidas en mapas 42 a 46 contra los seis modelos de Season 0). El margen de puntos, las bajas y las muertes son por partida, promediados con igual peso por mapas y oponentes:

| Semilla | Checkpoint Season 1 | Margen de puntos | Kills | Deaths |
|---|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 4,22 | 17,7 | 13,7 |
| 20261202 | 187.514.880 | 3,36 | 16,4 | 12,6 |
| 20261203 | 198.033.408 | 4,65 | 16,9 | 12,8 |
| 20261204 | 229.621.760 | 3,99 | 16,6 | 13,5 |
| 20261205 | 219.103.232 | 5,03 | 17,7 | 13,4 |
| 20261206 | 240.156.672 | 4,08 | 15,9 | 13,6 |
| 20261207 | 155.926.528 | 4,49 | 12,7 | 11,8 |
| 20261208 | 250.675.200 | 5,39 | 17,3 | 12,4 |
| 20261209 | 250.675.200 | 2,71 | 17,2 | 15,1 |
| 20261210 | 250.675.200 | 3,69 | 17,7 | 14,9 |

Los resultados de la Season 1 se anuncian para el 1 de enero de 2027 y no estan en la informacion disponible. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el numero de parametros de las politicas no se especifica.
- Entrenamiento: la model card indica explicitamente que un run completo de 250 millones de pasos de juego requiere GPU; recomienda `pip install "marl-battlegrounds[training,cuda13]>=1.1.0"` para NVIDIA.
- GPU recomendadas concretas (A100, H100, RTX 4090, etc.): no disponible.
- Encaje en GPU de consumo: no disponible; la evaluacion de 20 episodios se documenta con el paquete `training`, sin detallar hardware.
- Opciones de despliegue: paquete Python `marl-battlegrounds[training]` o `[training,cuda13]`, con entrenamiento via `training.train` o la interfaz de linea de comandos con extra `hydra`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Como referencia de coste de datos, descargar un solo checkpoint es recomendable frente a descargar el repositorio completo (1,6 GB en miles de ficheros) por el limite de peticiones de Hugging Face.

## Comparativa con modelos similares

| Modelo | Familia | Entorno | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent MAPPO Season 1 | MARL-BGs Team Deathmatch | tdm-alpha-v2 / mapas 42-46 | MAPPO con politicas recurrentes, descentralizado, sin mensajes | Apache 2.0 | Paquete `marl-battlegrounds` |
| Seis modelos de Season 0 (MARL-BGs) | MARL-BGs Team Deathmatch | misma familia de mapas | no disponible en la informacion | no disponible | Referenciados y cargados por nombre desde el paquete |
| Tres equipos scripted previos (MARL-BGs) | MARL-BGs Team Deathmatch | misma familia de mapas | Politicas scripted | no disponible | Referenciados como oponentes de entrenamiento |

No se han proporcionado datos comparativos de parametros, contexto ni rendimiento de estos modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Estado del entrenamiento no distribuido: solo se liberan pesos de politica; no hay optimizador, critico ni mixer, por lo que no se puede continuar una ejecucion original, solo iniciar una nueva.
- Fragmentacion del repositorio: 1,6 GB en miles de ficheros pequenos; la model card advierte del limite de peticiones de Hugging Face en cinco minutos y recomienda descargar un unico checkpoint mediante `snapshot_download` con patrones.
- Carga por ruta, no por nombre: los equipos se cargan desde la carpeta del checkpoint, a diferencia de los modelos de Season 0 que se cargan por nombre.
- Sin comunicacion entre agentes: el metodo es descentralizado sin mensajes, lo que limita la coordinacion en escenarios que requieran planificacion conjunta explicita.
- Sensibilidad a la semilla: los margenes de puntos de validacion oscilan entre 2,71 y 5,39 por partida entre semillas, una dispersion considerable que debe tenerse en cuenta al comparar resultados.
- Seleccion de checkpoint sin mejor-guardado por defecto: el entrenamiento de referencia no elige best save; hay que configurar `validation_opponents` en `tuned_config` para comparar checkpoints.
- Alcance estrictamente ligado al entorno: el modelo no es reutilizable fuera de MARL-BG sin reentrenar; no es un modelo de lenguaje ni tiene capacidades generales.
- Uso comercial: la licencia Apache 2.0 lo permite en terminos generales, pero el aprendiz deriva de Mava y de codigo oficial de MAPPO, por lo que conviene revisar `docs/method_sources.md` con las licencias y commits exactos antes de redistribuir codigo derivado.
- Resultados de la Season 1 pendientes de publicacion (1 de enero de 2027), de modo que el rendimiento competitivo final no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-recurrent-mappo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes del metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Lanzamientos de experimentos de linea base: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Reglas y definiciones del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Preprint: arXiv:2610.14883
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
