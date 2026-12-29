# MARL-BattleGrounds/tdm-season-0-pqn-vdn

## Resumen

PQN-VDN (Team Deathmatch, Season 0) es un modelo de aprendizaje por refuerzo multiagente (MARL) entrenado para el escenario Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un entorno en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) combaten entre si. Lo desarrolla el proyecto MARL-BattleGrounds y se publica bajo licencia Apache 2.0.

El modelo combina Parallelised Q-Network (PQN) con Value-Decomposition Networks (VDN), una arquitectura de descomposicion de valores por agente que permite entrenar de forma centralizada y ejecutar de forma descentralizada: cada agente decide su accion con su propia funcion de politica, sin mensajes entre companeros de equipo. La informacion disponible no detalla el numero de parametros, la longitud de contexto (no aplica en el sentido de un LLM) ni los idiomas, ya que el modelo opera sobre observaciones del entorno de juego, no sobre texto.

Su relevancia ahora radica en dos factores: es uno de los modelos publicados para la temporada Season 0 del benchmark (puesto 2 de 9 en la tabla de la temporada) y el repositorio libera 105 checkpoints portables exportados con `jax.export`, junto con los registros completos de entrenamiento (hasta el paso 250.675.200 transiciones), lo que permite reproducir, evaluar y reiniciar entrenamiento desde cualquier checkpoint de forma aislada del codigo de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red Q profunda (PQN) con descomposicion de valores VDN y componente recurrente; ejecucion descentralizada por agente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de RL sobre observaciones del entorno, no un LLM) |
| Tipos de cuantizacion | no disponible (pesos exportados en formato JAX nativo; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos portables `.zip` con funcion de decision exportada via `jax.export` (compatibles con `jit` y `vmap`), con `model.json` por archivo |
| Tamano del repositorio | ~2,0 GB (2,1 GB segun la guia) |
| Pipeline | reinforcement-learning |
| Libreria | marl-battlegrounds |
| Entorno | Team Deathmatch (5 agentes por equipo: Mage, Warrior, Hunter, Rogue, Priest) |
| Checkpoints | 105 guardados, de 0 a 250.675.200 pasos |
| Checkpoint Season 0 | `models/step-240_156_672.zip` (paso 240.156.672) |
| Semilla de entrenamiento | 12259871 |

## Arquitectura y entrenamiento

El metodo `pqn_vdn` combina PQN con VDN. VDN descompone la funcion de valor conjunta del equipo en una suma de valores individuales por agente, lo que permite entrenamiento centralizado (un critico por equipo) y ejecucion descentralizada (cada agente elige su accion con su propia red). El codigo del learner se adapta de JaxMARL; la documentacion del proyecto (`method_sources.md`) enumera los commits, licencias y cambios exactos. No se documenta en la informacion disponible el detalle de capas, dimensiones de capa ni el total de tokens o transiciones de entrenamiento por encima de la cifra global de pasos.

El entrenamiento se ejecuto en dos tramos consecutivos: de 0 a 40.108.032 pasos y de 40.108.032 a 250.675.200 pasos, con registros publicados para ambos en `training-records/`. Cada paso corresponde a una transicion del entorno (un tick de partida). Durante el entrenamiento, algunos checkpoints se validaron contra un panel fijo de oponentes: Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`), `tdm-alpha`, `tdm-beta` y `tdm-gamma`, con 128 partidas por checkpoint en los mapas de validacion 42, 43, 44 y 46, registrando `validation_point_margin`, `validation_kills` y `validation_deaths`. El estado de entrenamiento completo (critico, mixer y optimizador) no se libera, por lo que no se puede continuar la ejecucion original, solo iniciar nuevas ejecuciones desde los pesos publicados.

## Capacidades

- Toma de decisiones por agente de forma descentralizada: cada agente ejecuta su propia funcion de decision exportada, sin comunicacion entre companeros.
- Juego en equipo de 5 v 5 en el escenario Team Deathmatch con cinco roles distintos (Mage, Warrior, Hunter, Rogue y Priest).
- Evaluacion y competicion dentro de MARL-BGs como oponente, companero de equipo o sujeto de evaluacion via `marl_bgs.evaluate`.
- Compatibilidad con `jit` y `vmap` de JAX sin necesidad del codigo de entrenamiento.
- Uso como inicializacion de nuevos entrenamientos (`initial_actor`), reutilizando los pesos y reiniciando critico, mixer y optimizador.
- Reproducibilidad determinista en CPU o en GPU en modo determinista, dado el mismo archivo, entradas y ajustes dentro de una misma version de MARL-BGs.
- No soporta procesamiento de lenguaje, vision, audio ni tool calling: no es un modelo generativo de texto.

## Casos de uso

- Evaluacion como oponente de referencia: cargar el modelo con `marl_bgs.load_method` y enfrentarlo contra nuevas politicas o checkpoints para medir margen de puntos, muertes y eliminaciones por partida en el escenario `tdm-alpha-v2` o mapas de test.
- Inicializacion de nuevos entrenamientos: usar el checkpoint `@final` o `@100M` como `initial_actor` en un `TrainConfig` con metodo `pqn_vdn` para arrancar ejecuciones desde pesos ya entrenados, reduciendo el coste inicial de aprendizaje.
- Estudio de tecnicas de descomposicion de valor: el par PQN + VDN con ejecucion descentralizada sirve como linea base para comparar frente a metodos con mezcla de valores mas complejos o con comunicacion entre agentes.
- Reproducibilidad de resultados de la temporada: el repositorio conserva los originales de la Season 0 (`season-0-originals/`) y el archivo del checkpoint emparejado en 1.080 partidas contra TDM-Alpha, Beta y Gamma en los mapas 47-51, lo que permite auditar resultados de la tabla de temporada.
- Benchmarking de infraestructura JAX: medir throughput y latencia de inferencia de programas exportados con `jax.export` en CPU y GPU (por ejemplo, RTX 5090) bajo `jit` y `vmap`, util para validar entornos de ejecucion JAX.
- Curriculum o ladder de entrenamiento: entrenar contra una escalera de checkpoints del propio modelo (saves seleccionados por numero de paso) para estudiar autojuego y progresion competitiva.
- Analisis de las curvas de aprendizaje: los registros `training-records/0-40m/` y `40m-250m/` permiten estudiar curvas, registros de actualizacion y partidas de validacion para investigar estabilidad y escalabilidad del metodo en marcos MARL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, ya que no es un modelo de lenguaje. El unico dato de rendimiento competitivo aportado es su clasificacion en la temporada:

| Metrica | Valor |
|---|---|
| Puesto en Season 0 | 2 de 9 en la tabla de Season 0 |
| Validacion en entrenamiento | 128 partidas contra Recurrent MAPPO, tdm-alpha, tdm-beta y tdm-gamma en mapas 42, 43, 44 y 46; metricas publicadas por checkpoint en `steps.csv` (`validation_point_margin`, `validation_kills`, `validation_deaths`) |
| Comprobacion de release | 1.080 partidas del checkpoint Season 0 contra TDM-Alpha, TDM-Beta y TDM-Gamma en mapas de test 47-51 (una RTX 5090, modo GPU normal, mismas semillas) |

Los valores numericos concretos de las metricas de validacion estan en `steps.csv` y en `training-records/*/validation_results.json`, pero no se reproducen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa ~2,0-2,1 GB con 105 checkpoints, por lo que cada checkpoint individual es pequeno y cabe en GPUs de consumo.
- GPU recomendadas: la comprobacion de release se ejecuto en una RTX 5090. Para entrenamiento no se indican requisitos; la inferencia tambien funciona en CPU.
- Cabe en GPU de consumo: si, dado el tamano por checkpoint (2 GB en total para 105 archivos).
- Opciones de despliegue: paquete `marl-battlegrounds` (inferencia con `marl_bgs.load_method` y `marl_bgs.evaluate`) y `marl-battlegrounds[training]>=1.1.0` para entrenamiento; los archivos se ejecutan con JAX (`jit`, `vmap`, `jax.export`) sin el codigo de entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que, en una misma version de MARL-BGs y en CPU o GPU en modo determinista, el mismo archivo, entradas y ajustes reproducen las mismas partidas; con una version de JAX distinta, el modelo juega igual pero las partidas no son identicas.
- Compatibilidad: los archivos funcionan en JAX hasta 6 meses mas nuevo que la version que los genero; cada archivo declara su version de JAX en `model.json`.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Rol en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PQN-VDN (este) | PQN + VDN | Descentralizada, sin mensajes | Puesto 2 de 9 en Season 0 | Apache 2.0 | 105 checkpoints en HF |
| Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`) | MAPPO recurrente | No disponible en la ficha | Oponente del panel de validacion; lanzado en el dataset de resultados (`training-opponents/models/`) | No disponible | Dataset de resultados de HF |
| TDM-Alpha, TDM-Beta, TDM-Gamma | No disponible | No disponible | Mapas/oponentes fijos de evaluacion y test | No disponible | En el dataset de resultados |

La informacion disponible no detalla parametros, contexto ni rendimiento de los modelos comparados; solo se confirma su uso como panel de validacion y test.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no admite prompts de texto, tool calling, agentes conversacionales ni generacion de codigo. Cualquier uso fuera de MARL-BGs no esta soportado.
- Ejecucion descentralizada sin mensajes entre companeros: la coordinacion depende unicamente de la descomposicion de valores aprendida, lo que puede limitar estrategias que requieran comunicacion explicita.
- No se puede continuar el entrenamiento original: el estado del learner (critico, mixer, optimizador) no esta liberado; solo se pueden iniciar nuevas ejecuciones desde los pesos.
- El metodo y la escala de entrada deben coincidir con los del modelo (`PQNConfig(input_scale=1.0)`) si se usa como `initial_actor`.
- Reproduccion determinista sujeta a la version: dentro de una misma version de MARL-BGs, en CPU o GPU determinista, las partidas se reproducen; con otra version de JAX, el modelo juega igual pero las partidas no son identicas.
- Compatibilidad temporal de JAX limitada a 6 meses por encima de la version de exportacion; cada archivo declara su version en `model.json`.
- Los resultados de la Season 0 se jugaron con las carpetas de checkpoint originales, no con los archivos portables; el repositorio conserva los originales en `season-0-originals/`.
- Descargas y likes muy bajos en HF (57 descargas, 0 likes) en el momento de redactar, lo que indica una adopcion todavia limitada.
- No se documentan sesgos sociales ni riesgo de alucinacion en el sentido linguistico; el desempeno queda supeditado a la distribucion de mapas y oponentes del benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-pqn-vdn
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Web del benchmark: https://marl-battlegrounds.com/
- Reglas de la tabla de clasificacion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Codigo del learner JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Fuentes del metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Resultados de Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Documentacion de `jax.export`: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
- Referencia arXiv: 2610.14883
