# MARL-BattleGrounds/tdm-season-0-feedforward-mappo

## Resumen

Feedforward MAPPO (TDM Season 0) es un modelo de aprendizaje por refuerzo multiagente entrenado para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. Lo desarrolla la organizacion MARL-BattleGrounds, que publica en el mismo repositorio un fichero de modelo portable por cada guardado del entrenamiento (642 guardados desde el paso 0 hasta el paso 250.675.200).

El modelo resuelve una tarea de control multiagente descentralizado: cada agente decide de forma independiente, sin mensajes entre companeros de equipo, basandose unicamente en su observacion local. Emplea el algoritmo Feedforward MAPPO (`ff_mappo`), una variante de PPO multiagente con normalizacion de valor (ValueNorm) adaptada del codigo de Mava y del repositorio oficial de MAPPO.

Es relevante en el contexto actual de investigacion en MARL porque ofrece un punto de referencia reproducible y versionado: cada fichero exportado con `jax.export` ejecuta la misma funcion de decision bajo `jit` y `vmap` sin necesitar el codigo de entrenamiento, y se valido en 1.080 partidas contra los modelos TDM-Alpha, TDM-Beta y TDM-Gamma en los mapas de test 47-51 (coincidencia exacta con los guardados originales). El repositorio ocupa unos 2,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica feedforward descentralizada (algoritmo Feedforward MAPPO, `ff_mappo`) en JAX |
| Parametros totales | No disponible (la model card no publica el recuento de parametros; el repo completo ocupa 2,3 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo feedforward sin memoria; no gestiona secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos exportados con `jax.export`, sin cuantizacion documentada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; salida numerica de acciones en un entorno de simulacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros ZIP por guardado (`models/step-XXX_XXX_XXX.zip`) con programa exportado via `jax.export`, acompanados de `steps.csv` y `config.json` |

## Arquitectura y entrenamiento

El sistema usa MAPPO (Multi-Agent PPO) en su variante feedforward. La ejecucion es descentralizada: cada agente mantiene su propia funcion de decision y actua a partir de su observacion local, sin intercambio de mensajes con sus companeros de equipo. El codigo del learner esta adaptado de Mava (de InstaDeep) e incorpora ValueNorm del repositorio oficial de MAPPO. El entrenamiento se realizo en dos tramos encadenados: el primero cubre los pasos 0 a 40.108.032 y el segundo continua desde 40.108.032 hasta 250.675.200, con una semilla fija (12259871). En total se publican 642 guardados. El guardado que disputo la Season 0 es el paso 208.568.320 (`models/step-208_568_320.zip`), donde un paso equivale a una transicion del entorno (un tick de juego).

La validacion durante el entrenamiento se hizo contra un panel fijo compuesto por Recurrent MAPPO (modelo `recurrent-mappo-combat-support-pooled-step-250675200`), `tdm-alpha`, `tdm-beta` y `tdm-gamma`, con 128 partidas por comprobacion sobre los mapas de validacion 42, 43, 44 y 46; las metricas registradas son margen de puntos por partida, bajas y muertes por partida, promediadas con igual peso entre mapas y oponentes. La reproducibilidad se verifico con un fichero que coincidio con el guardado original en las 1.080 partidas de test (mapas 47-51) sobre una RTX 5090 en modo GPU normal con las mismas semillas. En CPU o en GPU en modo deterministico y con la misma version de MARL-BGs, la misma entrada y configuracion reproducen las mismas partidas; una version distinta de JAX juega el mismo modelo pero no las mismas partidas.

## Capacidades

- Toma de decisiones multiagente descentralizada en el entorno Team Deathmatch de MARL-BGs, con cinco roles por equipo (Mage, Warrior, Hunter, Rogue y Priest).
- Politica feedforward sin estado recurrente, apta para ejecucion bajo `jit` y `vmap` sin el codigo de entrenamiento.
- Exportacion portable con `jax.export`, compatible con versiones de JAX hasta 6 meses posteriores a la que genero el fichero.
- Uso como oponente, companero de equipo, objeto de evaluacion o cliente de batalla dentro de la libreria `marl-battlegrounds`.
- Reanudacion de nuevos entrenamientos a partir de cualquier guardado (pesos del actor), con critic, mixer y optimizador inicializados de cero.
- No soporta tool calling, generacion de texto, vision, audio ni capacidades multilingues; no es un modelo de lenguaje.
- No emplea mensajes entre companeros de equipo.

## Casos de uso

- Benchmark de referencia para nuevos algoritmos MARL: cargar el modelo como oponente (`marl_bgs.load_method(name)`) en partidas evaluadas con `num_episodes` fijos sobre los mapas `tdm-alpha-v2` y comparar puntuaciones frente a TDM-Alpha, TDM-Beta y TDM-Gamma.
- Entrenamiento de politicas rivales contra una escalera de guardados: usar `@100M`, `@final` u otros pasos concretos como curriculum de adversarios y medir la mejora del agente en formacion.
- Investigacion de aprendizaje descentralizado sin comunicacion: comparar el rendimiento de politicas sin mensajes (como esta) frente a variantes con intercambio de mensajes en el mismo entorno y con las mismas semillas.
- Validacion de pipelines de entrenamiento reproducibles: verificar que un entorno, version de MARL-BGs y semilla deterministas reproducen exactamente las mismas partidas que el guardado original, usando `steps.csv` y los SHA-256 como control de integridad.
- Transferencia de peso inicial (warm start): iniciar un nuevo run de `ff_mappo` desde `@final` (paso 250.675.200) con `PPOConfig(input_scale=0.01)` para estudiar convergencia frente a entrenamiento desde cero.
- Evaluacion de politicas en CPU o GPU determinista en entornos de integracion continua: al ejecutarse sin el codigo de entrenamiento y bajo `jit`/`vmap`, el fichero exportado sirve como artefacto de prueba de regresion de un sistema de agentes.
- Analisis de curvas de aprendizaje: consumir `training-records/0-40m/` y `training-records/40m-250m/` junto con `validation_results.json` para reconstruir la evolucion de margen de puntos, bajas y muertes por partida a lo largo de los 250 millones de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. El unico dato de rendimiento publicado es la clasificacion de la Season 0: puesto 6 de 9 en la tabla de la temporada, con el guardado del paso 208.568.320. Las metricas de validacion de cada guardado (margen de puntos, muertes y bajas por partida frente a Recurrent MAPPO, `tdm-alpha`, `tdm-beta` y `tdm-gamma`) estan en `steps.csv` y en `training-records/*/validation_results.json`, pero sus valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no publica el tamano de parametros ni el consumo de memoria; el repositorio completo ocupa 2,3 GB, pero cada guardado individual es una fraccion de ese total.
- GPU recomendadas: no hay una lista oficial; la verificacion de reproducibilidad se realizo sobre una RTX 5090 en modo GPU normal.
- Encaje en GPU de consumo: probable en tarjetas de gama alta (la verificacion de referencia se hizo en una RTX 5090), aunque no se publican requisitos minimos.
- Despliegue: mediante la libreria `marl-battlegrounds` (`marl_bgs.load_method` y `marl_bgs.evaluate`), con ejecucion en CPU o GPU; para entrenamiento, `pip install "marl-battlegrounds[training]>=1.1.0"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Solo se conoce el volumen de evaluacion empleado en la verificacion de lanzamiento (1.080 partidas en una RTX 5090).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Feedforward MAPPO (TDM Season 0) | MARL, feedforward, descentralizado | No disponible | No aplica | Puesto 6 de 9 en Season 0 | Apache 2.0 | Hugging Face, 642 guardados |
| Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`) | MARL recurrente, descentralizado | No disponible | No aplica | Oponente de validacion; resultado en Season 0 no disponible en esta ficha | No disponible en la informacion | Dataset `tdm-season-0-results`, ruta `training-opponents/models/` |
| TDM-Alpha, TDM-Beta, TDM-Gamma | Opciones del entorno MARL-BGs | No disponible | No aplica | Usados como panel de validacion y test | No disponible en la informacion | Entorno MARL-BGs |

Comparativa ampliada: no disponible. La informacion proporcionada solo identifica estos oponentes del propio benchmark.

## Limitaciones y advertencias

- Politica feedforward sin memoria: no puede razonar sobre historiales largos de partida mas alla de la observacion actual, a diferencia de variantes recurrentes como Recurrent MAPPO.
- Sin comunicacion entre companeros de equipo: el rendimiento en tareas que requieran coordinacion explicita puede ser inferior al de politicas con mensajes.
- Reproducibilidad dependiente de version: con una version distinta de JAX o de MARL-BGs el modelo juega igual pero las partidas no son identicas; solo en CPU o GPU determinista y con la misma version se garantiza la reproduccion exacta.
- Estado de entrenamiento no liberado: el run original no puede continuarse; solo es posible iniciar nuevos runs desde un guardado. El metodo y el `input_scale` deben coincidir con los del modelo.
- Sesgos: no se documentan sesgos especificos, pero al tratarse de un agente entrenado en un unico benchmark de simulacion, su comportamiento esta limitado a ese dominio y no es transferible sin reentrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero la politica puede exhibir comportamientos suboptimos o explotar particularidades del entorno de entrenamiento fuera de la distribucion de mapas y oponentes vistos.
- Idiomas: no aplica; el modelo no procesa ni genera texto.
- Licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; el codigo adaptado de Mava y del repositorio oficial de MAPPO conserva sus propias licencias y commits, documentados en `docs/method_sources.md`.
- Caveat de produccion: los ficheros se descargan una vez y se validan contra `steps.csv` antes de su uso; no deben modificarse, ya que el SHA-256 se emplea como control de integridad.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-feedforward-mappo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Leaderboard y reglas de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes del metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos lanzados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Resultados de la Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Documentacion de exportacion de JAX: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
- Articulo referenciado: arXiv:2610.14883 (sin enlace directo en la informacion proporcionada)
