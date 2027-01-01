# MARL-BattleGrounds/tdm-season-0-recurrent-ippo

## Resumen

Recurrent IPPO (Team Deathmatch, Season 0) es el modelo ganador de la temporada 0 del benchmark MARL-BattleGrounds (MARL-BGs), un entorno de aprendizaje por refuerzo multiagente escrito en JAX en el que dos equipos de cinco agentes, repartidos entre cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), combaten en partidas de team deathmatch. El modelo lo publica la organizacion MARL-BattleGrounds y se distribuye como una coleccion de 642 ficheros portables, uno por cada guardado del entrenamiento, desde el paso 0 hasta el paso 250.675.200.

La politica es un agente recurrente entrenado con IPPO (Independent PPO) en ejecucion descentralizada: decide de forma independiente para cada agente y sin intercambio de mensajes entre companeros de equipo. El aprendizaje se apoya en codigo adaptado de Mava con ValueNorm tomado de la implementacion oficial de MAPPO. El repositorio ocupa 2,6 GB e incluye, ademas de los pesos, los registros completos de entrenamiento y las metricas de validacion.

Su relevancia ahora es doble: por un lado, fija una linea base reproducible y verificable para investigacion en MARL (los ficheros se exportan con `jax.export` y se pueden ejecutar con `jit` y `vmap` sin el codigo de entrenamiento); por otro, permite arrancar nuevos entrenamientos desde cualquier guardado intermedio, lo que facilita estudiar curvas de aprendizaje, curricula y rivales de dificultad controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal recurrente (agente por unidad) entrenada con IPPO; programa de decision exportado con `jax.export` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (observacion por tick; el estado recurrente sustituye a una ventana de contexto) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en el formato portable del export de JAX) |
| Idiomas soportados | No aplica (entorno de simulacion, no modelo de lenguaje); la informacion disponible no lista idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.zip` portables por guardado (`models/step-XXX_XXX_XXX.zip`), exportados con `jax.export`; incluyen la funcion de decision y los pesos |

Otros datos del repositorio: semilla de entrenamiento 20261001, 642 guardados, guardado de la temporada 0 en el paso 250.675.200 (`models/step-250_675_200.zip`), tamano del repositorio 2,6 GB, 217 descargas y biblioteca `marl-battlegrounds`.

## Arquitectura y entrenamiento

El modelo es una politica recurrente por agente entrenada con IPPO, una variante de PPO en la que cada agente aprende con su propia funcion de valor sin parametros compartidos entre equipos. La ejecucion es descentralizada: cada agente recibe su observacion y decide por separado, sin mensajes entre companeros. El codigo del learner deriva de Mava y anade ValueNorm siguiendo la implementacion oficial de MAPPO; el documento de fuentes del metodo recoge los commits, licencias y cambios exactos.

El entrenamiento consta de dos ejecuciones encadenadas: la primera cubre los pasos 0 a 40.108.032 y la segunda continua hasta el paso 250.675.200. Un paso equivale a una transicion del entorno, es decir, un tick de partida. La configuracion visible en el ejemplo de reanudacion fija `method="ippo"` y `PPOConfig(input_scale=0.01)`. El estado de entrenamiento (critico, mezclador y estado del optimizador) no se publica, de modo que no se puede continuar la ejecucion original, pero si iniciar una nueva desde cualquier guardado. Cada fichero contiene un unico programa de decision identico en todos los guardados, verificado guardado a guardado.

## Capacidades

- Control de agentes en un entorno multiagente de team deathmatch 5 contra 5 con cinco clases especialistas.
- Decisiones descentralizadas por agente, compatibles con `jit` y `vmap` de JAX.
- Politica recurrente: el estado interno del agente permite integrar informacion a lo largo de ticks sin ventana de contexto explicita.
- Ejecucion como oponente, companero, objeto de evaluacion o cliente de batalla dentro de MARL-BGs.
- Reanudacion de entrenamiento desde cualquier guardado mediante `initial_actor` en la API de entrenamiento.
- Sin capacidades de lenguaje, vision, audio ni tool calling: no es un modelo generativo de texto.
- Sin comunicacion entre companeros de equipo (modo "Teammate Messages: None").

## Casos de uso

- Linea base en investigacion MARL: sirve como referencia publica y reproducible frente a la que comparar nuevos algoritmos en el mismo entorno y mapas de evaluacion (validacion en los mapas 42, 43, 44 y 46; test en los mapas 47 a 51).
- Entrenamiento de curricula y auto-juego: la API permite entrenar contra una escalera de guardados (`@final`, `@100M`, `@99_942_400`) para ajustar la dificultad del rival de forma progresiva.
- Estudio de curvas de aprendizaje: los 642 guardados y los registros de las dos ejecuciones permiten analizar la evolucion del margen de puntos, muertes y bajas a lo largo de 250 millones de transiciones.
- Evaluacion comparativa de metodos: `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)` ofrece un protocolo estandar para medir politicas nuevas con el mismo conjunto de oponentes fijos (Recurrent MAPPO, tdm-alpha, tdm-beta y tdm-gamma).
- Oponente sintetico en el cliente de batalla: el nombre del modelo se puede pasar como rival en BattleClient, lo que permite generar partidas contra una politica competitiva de temporada 0.
- Formacion e investigacion docente: el paquete `marl-battlegrounds[training]` y los registros publicados permiten montar practicas de MARL con un entorno JAX rapido y un caso real de dos ejecuciones encadenadas.
- Verificacion de reproducibilidad en entornos de produccion: los ficheros reexportados rejuegan las mismas partidas en modo determinista, util para integrar el agente en pipelinas de evaluacion continua con resultados estables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de competicion disponible es cualitativa: puesto 1 de 9 en la tabla de la temporada 0 (`season-0-ratings/RESULTS.md`). Los ficheros `steps.csv` y `training-records/*/validation_results.json` contienen columnas y campos de validacion (`validation_point_margin`, `validation_kills`, `validation_deaths`) evaluados en 128 partidas por punto de control sobre los mapas 42, 43, 44 y 46, pero sus valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en JAX con `jax.export`: no requiere el codigo de entrenamiento; los requisitos de VRAM concretos no estan disponibles en la informacion.
- Prueba de liberacion: 1.080 partidas contra TDM-Alpha, TDM-Beta y TDM-Gamma en los mapas 47 a 51 ejecutadas en una unica RTX 5090 en modo GPU normal.
- Reproduccion determinista: la misma version de MARL-BGs, en CPU o en GPU en modo determinista, rejuega las mismas partidas con los mismos ficheros, entradas y ajustes.
- Compatibilidad: los ficheros funcionan en versiones de JAX hasta 6 meses posteriores a la que los genero; con otra version de JAX el modelo se comporta igual pero las partidas no son identicas.
- Despliegue: paquete `marl-battlegrounds` (inferencia y evaluacion) y `marl-battlegrounds[training]>=1.1.0` (entrenamiento).
- Latencia y throughput estimados: no disponibles.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Guardados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurrent IPPO (Season 0) | IPPO recurrente | Descentralizada, sin mensajes | 642, hasta 250.675.200 pasos | Apache 2.0 | Hugging Face, repositorio de 2,6 GB |
| Recurrent MAPPO combat-support (pooled) | MAPPO recurrente | No disponible | No disponible | No disponible | Dataset de resultados, bajo `training-opponents/models/` |
| TDM-Alpha, TDM-Beta, TDM-Gamma | No disponible | No disponible | No disponible | No disponible | Oponentes del conjunto de validacion, referenciados en el dataset de resultados |

No se dispone de datos de parametros, contexto ni rendimiento numerico de los modelos comparables, por lo que la comparacion se limita a metodo, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto natural ni responde a instrucciones; cualquier uso fuera del entorno MARL-BGs carece de sentido.
- Sesgos o limitaciones de generalizacion: el rendimiento esta ligado al entorno `tdm-alpha-v2` y a los mapas de validacion y test citados; no hay datos sobre transferencia a otros entornos o versiones mayores del juego.
- Riesgo de alucinacion: no aplica, al no generar contenido libre. El riesgo equivalente es de sobreajuste a los oponentes y mapas de entrenamiento.
- No se publica el estado de entrenamiento completo, por lo que no se puede continuar la ejecucion original; solo iniciar una nueva desde un guardado.
- La reproducibilidad exacta de partidas depende de la version de MARL-BGs y de ejecutar en CPU o GPU en modo determinista; con otra version de JAX el modelo se comporta igual pero las partidas no.
- Los guardados solo son compatibles con un metodo y una escala de entrada concretos (`method="ippo"`, `input_scale=0.01`).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero las licencias y commits de Mava y MAPPO recogidos en el documento de fuentes del metodo deben respetarse.
- Un nombre de guardado inexistente produce un error que lista los guardados mas cercanos; las integraciones deben manejar ese caso.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-recurrent-ippo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Documento de fuentes del metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Reglas de la clasificacion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Resultados de la temporada 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Documentacion de `jax.export`: https://docs.jax.dev/en/latest/export/export.html#compatibility-
- Referencia arXiv: arxiv:2610.14883
