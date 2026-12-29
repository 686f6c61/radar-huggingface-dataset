# MARL-BattleGrounds/tdm-season-0-recurrent-mappo

## Resumen

Recurrent MAPPO (Team Deathmatch, Season 0) es un agente de aprendizaje por refuerzo multiagente desarrollado por MARL-BattleGrounds para el entorno Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un simulador en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) combaten. El modelo implementa el algoritmo Recurrent MAPPO en ejecución descentralizada: cada agente decide de forma independiente sin mensajes entre companeros de equipo.

El repositorio publica una instantanea portable por cada guardado de entrenamiento (642 en total, desde el paso 0 hasta el paso 250.675.200) junto con los registros de entrenamiento. El guardado que disputo la temporada Season 0 es el paso 219.103.232, que quedo en tercera posicion de nueve participantes en la tabla oficial de temporada.

Su relevancia radica en que es un punto de referencia reproducible y abierto (licencia Apache 2.0) para investigacion en MARL cooperativo y competitivo: exporta la funcion de decision de cada agente con `jax.export`, de modo que el modelo se ejecuta de forma portable bajo `jit` y `vmap` sin necesidad del codigo de entrenamiento. El tamano del repositorio es de 2,6 GB y no es un modelo de lenguaje: no tiene parametros, contexto ni idiomas en el sentido habitual de las fichas de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica con memoria recurrente, entrenada con Recurrent MAPPO (MARL-BGs) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sin ventana de contexto textual; estado recurrente por agente) |
| Tipos de cuantizacion | no disponible (pesos exportados en precision completa del checkpoint) |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zip` por guardado con la funcion de decision exportada con `jax.export` y sus pesos; `steps.csv` con metadatos y hashes |

## Arquitectura y entrenamiento

El agente emplea Recurrent MAPPO (`mappo`) en ejecucion descentralizada: cada uno de los cinco roles decide su accion de forma independiente, sin intercambio de mensajes con los companeros de equipo. El codigo del learner esta adaptado de Mava (InstaDeep) e incorpora ValueNorm del codigo oficial de MAPPO (`marlbenchmark/on-policy`), con las fuentes exactas, commits, licencias y cambios documentados en `docs/method_sources.md` del repositorio de MARL-BattleGrounds.

El entrenamiento se realizo con semilla 20261002 y se divide en dos ejecuciones sucesivas: la primera cubre hasta el paso 40.108.032 y la segunda continua desde ese punto hasta el paso 250.675.200, donde se alcanza el guardado final (`@final`). Un paso corresponde a una transicion de entorno, es decir, un tick de partida. El repositorio incluye 642 guardados, registros de curvas de aprendizaje, logs de actualizacion y partidas de validacion en `training-records/0-40m/` y `training-records/40m-250m/`. No se publica el estado de entrenamiento completo (critico, mezclador u optimizador), por lo que no es posible continuar la ejecucion original; solo reiniciar desde un guardado.

## Capacidades

- Politica de control para los cinco roles del modo Team Deathmatch: Mage, Warrior, Hunter, Rogue y Priest.
- Ejecucion descentralizada: cada agente decide por separado, apto para entornos con observacion parcial y sin sincronizacion de plano.
- Memoria recurrente, que le permite incorporar el historial de ticks y no solo la observacion actual.
- Soporte de `jit` y `vmap` de JAX sin el codigo de entrenamiento, gracias a la exportacion con `jax.export`.
- Uso como oponente, companero de equipo o politiqua de evaluacion dentro del ecosistema MARL-BGs.
- Punto de partida para reentrenar (`initial_actor`) o para entrenar contra una escalera de guardados.
- No dispone de capacidad de generacion de texto, razonamiento simbolico, vision ni audio.

## Casos de uso

- Evaluacion comparativa de algoritmos MARL: cargar `MARL-BattleGrounds/tdm-season-0-recurrent-mappo` con `marl_bgs.load_method` y medir el rendimiento frente a TDM-Alpha, TDM-Beta y TDM-Gamma con `marl_bgs.evaluate` sobre el mapa `tdm-alpha-v2` o los mapas de test 47-51.
- Referencia de rendimiento (baseline) en investigacion: usar el guardado del paso 219.103.232 (tercero de nueve en Season 0) como linea base medible en el diseno de nuevos algoritmos o arquitecturas recurrentes.
- Entrenamiento por destilacion o calentamiento inicial: partir de `@final` como `initial_actor` para nuevas ejecuciones PPO, manteniendo el metodo `mappo` y el `input_scale` de 0,01.
- Curriculum por escalera de guardados: aprovechar los 642 guardados para construir una secuencia de dificultad creciente (por ejemplo, seleccionando guardados con `@100M` o `@99_942_400`) y entrenar agentes contra oponentes progresivamente mas fuertes.
- Analisis de robustez y generalizacion: comparar el rendimiento en mapas de validacion (42, 43, 44, 46) frente a los mapas de test 47-51 para detectar sobreajuste a mapas concretos.
- Reproducibilidad de resultados experimentales: reproducir partidas con la misma version de JAX y modo determinista en CPU o GPU, validando la coincidencia en las 1.080 partidas documentadas frente a los oponentes de temporada en un RTX 5090.
- Generacion de datos de juego para estudios de comportamiento multiagente: registrar trayectorias de los cinco roles y analizar sinergias entre clases (Mage, Warrior, Hunter, Rogue y Priest).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de control multiagente y no de un modelo de lenguaje. Los datos disponibles son resultados internos del entorno:

| Metrica | Valor |
|---|---|
| Posicion en la tabla de Season 0 | 3 de 9 |
| Validacion frente a oponentes del panel | 128 partidas por punto de control en los mapas 42, 43, 44 y 46 |
| Metricas de validacion publicadas | `validation_point_margin` (puntos propios menos del oponente por partida), `validation_kills` y `validation_deaths` (medias por partida, ponderacion equiparable por mapa y oponente) |
| Verificacion de lanzamiento | 1.080 partidas frente a TDM-Alpha, TDM-Beta y TDM-Gamma en mapas 47-51 con coincidencia frente al guardado original (RTX 5090, modo GPU normal, mismas semillas) |
| Guardados publicados | 642, del paso 0 al 250.675.200 |
| Guardado de Season 0 | paso 219.103.232 (`models/step-219_103_232.zip`) |

## Requisitos de hardware

- Inferencia en CPU: viable. La verificacion de reproducibilidad documentada se realizo en CPU y en GPU en modo deterministico.
- Memoria: no se dispone de cifra de VRAM publicada; el repositorio completo ocupa 2,6 GB y cada guardado se descarga bajo demanda, por lo que la huella de inferencia depende del guardado seleccionado.
- GPU recomendadas: el autor documenta la verificacion con una RTX 5090 en modo GPU normal. Por compatibilidad de JAX, no se detalla soporte especifico de A100 u H100.
- GPU de consumo: nunca probado en la documentacion disponible; el entorno se ejecuta con JAX, por lo que cabria en GPUs de consumo compatibles con CUDA y JAX (no confirmado por el autor).
- Opciones de despliegue: `marl_bgs` (libreria `marl-battlegrounds`, necesaria para cargar y evaluar), JAX con soporte de `jax.export`, `jjit` y `vmap`. Las guias de `Released Models` cubren el flujo completo de descarga, uso, entrenamiento, trabajo offline y gestion de guardados.
- Compatibilidad de versiones: los ficheros funcionan con JAX hasta 6 meses mas nuevo que el utilizado para exportarlos, segun la garantia de compatibilidad de `jax.export`; una version distinta de JAX juega el mismo modelo pero no las mismas partidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Mensajes | Posicion Season 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Recurrent MAPPO (este modelo) | `mappo` | Descentralizada | Ninguno | 3 de 9 | Apache 2.0 | Guardados infuncionables en este repo (642) |
| Resto de participantes de Season 0 | no disponible en la informacion proporcionada | no disponible | no disponible | 1-2 y 4-9 | no disponible | Tabla de resultados publicada en `MARL-BattleGrounds/tdm-season-0-results` |
| `recurrent-mappo-combat-support-pooled-step-250675200` | MAPPO con pooling | no disponible en la ficha | no disponible | Oponente del panel de validacion | no disponible | Resultados en `training-opponents/models/` |

Las alternativas de la misma categoria (otros metodos de aprendizaje por refuerzo multiagente) no estan detalladas en la informacion disponible: la ficha solo documenta este modelo, la tabla de Season 0 y el oponente del panel de validacion.

## Limitaciones y advertencias

- Modelo de control para un entorno especifico (Team Deathmatch de MARL-BGs) y cinco roles determinados; no generaliza a otras tareas ni a entornos con otras acciones.
- Sin soporte de mensajes entre companeros (`Teammate Messages: None`), lo que limita la coordinacion dependiente de comunicacion explicita.
- Estado de entrenamiento no publicado: no es posible continuar la ejecucion original, solo iniciar nuevas ejecuciones desde un guardado.
- Reproducibilidad condicionada a la version de JAX: las partidas exactas solo se reproducen con la misma version y en modo determinista; con versiones distintas el modelo es el mismo pero las partidas no.
- Las partidas de la temporada Season 0 se jugaron con los guardados originales (`season-0-originals/`), no con este repositorio.
- El rendimiento depende de los mapas: los resultados de validacion se midieron en mapas 42, 43, 44 y 46 y la verificacion de lanzamiento en 47-51; no hay cobertura documentada fuera de esos conjuntos.
- Al ser un modelo de RL y no de lenguaje, no aplican sesgos linguisticos, pero si sesgos de politica derivados de los oponentes y del currículo de entrenamiento (no se documentan mitigaciones).
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribucion y aviso de cambio; no se han documentado restricciones adicionales.
- No se documenta el estado del modelo con respecto a oponentes no vistos ni riesgo de sobreajuste a los mapas de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-recurrent-mappo
- Repositorio de codigo MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de metodos (commits, licencias, cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Reglas del leaderboard (ejecucion y mensajes entre companeros): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Resultados de Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- MAPPO oficial (marlbenchmark/on-policy): https://github.com/marlbenchmark/on-policy
- Documentacion de compatibilidad de JAX export: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
- Paper de referencia: arXiv:2610.14883
