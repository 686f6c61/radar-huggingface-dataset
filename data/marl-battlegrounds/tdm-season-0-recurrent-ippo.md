# MARL-BattleGrounds/tdm-season-0-recurrent-ippo

## Resumen

Recurrent IPPO (Team Deathmatch, Season 0) es un modelo de aprendizaje por refuerzo multiagente entrenado con el algoritmo IPPO recurrente (Independent PPO) para el entorno MARL-BattleGrounds (MARL-BGs), un benchmark implementado en JAX en el que dos equipos de cinco agentes —Mage, Warrior, Hunter, Rogue y Priest— combaten en partidas de Team Deathmatch. Lo publica la organizacion MARL-BattleGrounds dentro de una competicion por temporadas de modelos entrenados sobre el mismo entorno, y el repositorio incluye un fichero portable por cada guardado del entrenamiento (642 en total, desde el paso 0 hasta el paso 250.675.200) junto con los registros completos de entrenamiento.

El modelo resuelve el problema de toma de decisiones descentralizada bajo incertidumbre y cooperacion parcialmente observable: cada agente decide de forma independiente sin mensajes entre companeros de equipo, lo que lo convierte en una referencia practica para estudiar politicas recurrentes escalables con parametros compartidos en entornos de equipo. Es relevante porque obtuvo el puesto 1 de 9 en la tabla de la Season 0, y porque todos sus pesos se liberan de forma reproducible y ejecutable sin el codigo de entrenamiento.

Las especificaciones de arquitectura y tamano de red no se detallan en la informacion disponible mas alla de que se emplea una politica recurrente con decisiones descentralizadas y pesos exportados con `jax.export`. El repositorio ocupa aproximadamente 2,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal recurrente (IPPO, Independent PPO) con decisiones descentralizadas; pesos exportados con `jax.export`; sin detalles de capas disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entorno basado en ticks; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (los guardados se distribuyen como ficheros `.zip` portables en JAX) |
| Idiomas soportados | no disponible (modelo de control para entorno de juego, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zip` portable por guardado (`models/step-XXX_XXX_XXX.zip`) con la funcion de decision y los pesos; metadatos en `steps.csv` y `config.json` |

## Arquitectura y entrenamiento

El modelo se entrena con IPPO recurrente, una variante de PPO donde cada agente mantiene su propia politica recurrente y el aprendizaje se realiza sin comunicacion inter-agente (Teammate Messages: None). El codigo del learner esta adaptado de Mava, incorporando ValueNorm del codigo oficial de MAPPO. La ejecucion es descentralizada: el modelo decide para cada agente por separado, sin un controlador central.

El entrenamiento se dividio en dos ejecuciones: la primera cubre del paso 0 al 40.108.032 y la segunda continua desde ese punto hasta el paso 250.675.200, que corresponde al guardado de la Season 0. La semilla de entrenamiento fue 20261001. Se generaron 642 guardados intermedios, y los registros completos (curvas de aprendizaje, logs de actualizacion y partidas de validacion) se distribuyen en `training-records/`. La validacion se realizo frente a un panel fijo de oponentes —Recurrent MAPPO, `tdm-alpha`, `tdm-beta` y `tdm-gamma`— con 128 partidas por comprobacion sobre los mapas de validacion 42, 43, 44 y 46. La reproducibilidad se verifico en 1.080 partidas contra los tres oponentes TDM sobre los mapas de test 47-51, con correspondencia exacta de los juegos al reutilizar los mismos ficheros, entradas y ajustes.

## Capacidades

- Control de politicas de equipo en el entorno MARL-BattleGrounds: partidas 5v5 de Team Deathmatch con cinco clases de agente (Mage, Warrior, Hunter, Rogue y Priest).
- Decision descentralizada por agente sin comunicacion entre companeros de equipo.
- Politica recurrente apta para entornos parcialmente observables.
- Ejecucion bajo `jit` y `vmap` de JAX sin necesidad del codigo de entrenamiento.
- Evaluacion y como oponente o companero de equipo mediante la API de MARL-BGs (`load_method`, `evaluate`, `BattleClient`).
- Reanudacion de entrenamiento desde cualquier guardado como actor inicial (`initial_actor`).
- Compatibilidad hacia adelante con versiones de JAX hasta seis meses mas nuevas que la que genero cada fichero.

## Casos de uso

- Benchmark de aprendizaje por refuerzo multiagente: el modelo sirve como referencia de linea base para comparar algoritmos en el entorno MARL-BGs, dado que ocupa el puesto 1 de 9 en la tabla de la Season 0.
- Entrenamiento de nuevos agentes frente a un oponente fuerte: se usa como oponente fijo en el ladder de guardados para fomentar politicas robustas en el entorno.
- Investigacion de politicas recurrentes descentralizadas: permite estudiar el efecto de la recurrencia y la ausencia de mensajes inter-agente sobre la coordinacion en equipos de cinco agentes.
- Evaluacion reproducible en Investigacion: gracias a que cada guardado incluye los pesos exactos y la funcion de decision exportada, se pueden reproducir resultados en CPU o GPU determinista.
- Reanudacion desde guardados intermedios: cualquier paso puede actuar como inicializador para continuar el entrenamiento con un nuevo critic y optimizador, facilitando estudios de escalado (por ejemplo, a partir de `@100M`).
- Simulacion y generacion de trayectorias para analisis de comportamiento: las partidas frente a los oponentes TDM-Alpha, Beta y Gamma pueden usarse para extraer datos de estrategia, muertes y margen de puntos por mapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es el puesto en la tabla de la Season 0: posicion 1 de 9, con resultados completos en el dataset `MARL-BattleGrounds/tdm-season-0-results` (fichero `season-0-ratings/RESULTS.md`). El proceso de validacion interno registra `validation_point_margin`, `validation_kills` y `validation_deaths` por partida media sobre los mapas 42, 43, 44 y 46, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamanio de red no se detalla; el repositorio completo (642 guardados) ocupa 2,6 GB, pero un unico fichero portable implica una huella muy inferior.
- GPU recomendadas: no disponibles de forma especifica; la verificacion de reproducibilidad se realizo en una RTX 5090 en modo GPU normal.
- Compatibilidad con GPU de consumo: no determinada, ya que no se publican los requisitos de VRAM. La ejecucion en CPU es posible en modo determinista, segun las notas de reproducibilidad.
- Opciones de despliegue: libreria `marl_battlegrounds` (paquete Python con API `load_method` y `evaluate`), con soporte de JAX bajo `jit` y `vmap`. Para entrenar: `pip install "marl-battlegrounds[training]>=1.1.0"`.
- Latencia y throughput: no disponibles. La evaluacion de validacion se realizo con 128 partidas por comprobacion; la verificacion completa implico 1.080 partidas en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de red | Contexto | Rendimiento en Season 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Recurrent IPPO (este modelo) | IPPO recurrente, descentralizado | no disponible | no aplica | Puesto 1 de 9 | Apache-2.0 | Hugging Face, 642 guardados (hasta paso 250.675.200) |
| Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`) | MAPPO recurrente | no disponible | no aplica | No se indica la posicion exacta en la informacion disponible | no disponible | Disponible en `training-opponents/models/` del dataset de resultados |
| `tdm-alpha` / `tdm-beta` / `tdm-gamma` | Oponentes del panel de validacion/entorno | no disponible | no aplica | No se indica la posicion | no disponible | Integrados en MARL-BGs |

## Limitaciones y advertencias

- No se detalla la arquitectura interna ni el numero de parametros del modelo, por lo que no es posible estimar coste computacional a priori sin inspeccionar los ficheros.
- El entorno es especifico de MARL-BattleGrounds (Team Deathmatch 5v5); el modelo no es transferible directamente fuera de este dominio.
- Los mensajes entre companeros de equipo estan desactivados: la coordinacion se limita a politica individual sin comunicacion explicita.
- El entrenamiento completo no es reanudable desde los ficheros originales porque no se publica el estado del entrenamiento (critic, optimizador); solo es posible iniciar nuevas ejecuciones desde los pesos del actor.
- La reproducibilidad exacta depende de la version de JAX: distintas versiones juegan el mismo modelo pero no necesariamente las mismas partidas; los ficheros son compatibles hacia adelante hasta seis meses.
- Existe una limitacion conocida de version: la comprobacion de reproduccion sobre la save de Season 0 se realizo sobre los mapas de test 47-51 y los oponentes TDM en una unica configuracion de hardware (RTX 5090).
- La licencia Apache-2.0 permite uso comercial y modificaciones, pero no se incluye garantia ni soporte del autor.
- En la informacion disponible no se describen sesgos conocidos ni evaluaciones multilingues; el modelo es de control no textual y no aplican capacidades de lenguaje natural.
- El modelo ha sido entrenado para un benchmark concreto; su rendimiento fuera de los mapas y oponentes evaluados no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-recurrent-ippo
- Repositorio GitHub (MARL-BattleGrounds): https://github.com/Ulixes-8/MARL-BattleGrounds
- Documentacion de MARL-BGs (leaderboard y reglas de ejecucion): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes de metodo (commits, licencias y cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Dataset de resultados de la Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Repositorio Mava (learner adaptado): https://github.com/instadeepai/Mava
- Repositorio MAPPO oficial (ValueNorm): https://github.com/marlbenchmark/on-policy
- Documentacion de `jax.export` y garantias de compatibilidad: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
- Paper asociado (arXiv): 2610.14883
