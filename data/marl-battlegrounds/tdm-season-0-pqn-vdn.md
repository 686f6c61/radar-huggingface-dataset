# MARL-BattleGrounds/tdm-season-0-pqn-vdn

## Resumen

PQN-VDN (Team Deathmatch, Season 0) es un modelo de aprendizaje por refuerzo multiagente (MARL) entrenado para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno escrito en JAX donde dos equipos de cinco agentes, cada uno perteneciente a una de cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), combaten en partidas de Team Deathmatch. El modelo lo publica la organizacion MARL-BattleGrounds dentro de su serie de modelos de temporada.

Se trata de un agente descentralizado que decide de forma independiente para cada uno de los cinco agentes del equipo, sin intercambio de mensajes entre companeros, combinando el algoritmo PQN (Parallel Q-Network) con un mixer VDN (Value-Decomposition Network) para el aprendizaje conjunto de valores. El repositorio no contiene un transformer generativo de texto, sino ficheros de decision exportados con `jax.export` (JAX, arquitectura de red neuronal de refuerzo) mas los registros completos de entrenamiento.

Su relevancia radica en ser un modelo de referencia reproducible y portable para investigacion en MARL: 105 checkpoints entre el paso 0 y el paso 250.675.200, una licencia permisiva Apache 2.0 y la posicion 2 de 9 obtenida en la tabla de la Temporada 0. Cada checkpoint ejecuta bajo `jit` y `vmap` sin necesitar el codigo de entrenamiento, lo que facilita su uso como oponente, companero o punto de partida de nuevos entrenamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de refuerzo descentralizada (PQN con mixer VDN, exportada con `jax.export`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entorno de juego por ticks, no es un modelo de contexto) |
| Tipos de cuantizacion | No disponible (los ficheros son checkpoints JAX sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Fichero portable `.zip` por save, con funcion de decision y pesos en formato exportado de JAX (`jax.export`) |

## Arquitectura y entrenamiento

El metodo combina PQN con un mixer VDN: cinco politicas descentralizadas, una por agente y clase dentro del equipo, cuyos valores se combinan mediante la descomposicion aditiva de valores de VDN para coordinar el aprendizaje. El ejecutor es descentralizado (cada agente decide por separado) y no hay mensajes entre companeros. El codigo del aprendiz esta adaptado de JaxMARL, con los commits, licencias y cambios documentados en el repositorio del benchmark.

El entrenamiento alcanza los 250.675.200 pasos o transiciones de entorno (un paso equivale a que la partida avance un tick), repartidos en dos ejecuciones: la primera de 0 a 40.108.032 pasos y la segunda de 40.108.032 a 250.675.200 pasos. Se fija la semilla 12259871 y se publican 105 saves entre el paso 0 y el final. El save empleado en la Temporada 0 corresponde al paso 240.156.672. La validacion se realizo contra un panel fijo de cuatro oponentes (`Recurrent MAPPO`, `tdm-alpha`, `tdm-beta` y `tdm-gamma`) en los mapas 42, 43, 44 y 46, con 128 partidas por comprobacion y metricas de margen de puntos, bajas y muertes por partida. La verificacion de lanzamiento reproducion exacta los pesos de la Temporada 0 en 1.080 partidas sobre los mapas de test 47-51 contra TDM-Alpha, TDM-Beta y TDM-Gamma (una RTX 5090, modo GPU normal y las mismas semillas). La reproducibilidad exige la misma version de MARL-BGs y, en CPU o GPU en modo determinista, la misma version de JAX.

## Capacidades

- Control de politicas de equipo en partidas de Team Deathmatch 5 contra 5 con cinco clases especialistas.
- Decision descentralizada por agente: una funcion de decision independiente para cada uno de los cinco agentes.
- Aprendizaje de sinergia de equipo sin mensajes interagente (combinacion de politicas mediante VDN).
- Ejecucion como oponente, companero, evaluacion o cliente de batalla en MARL-BGs.
- Exportacion portable que se ejecuta bajo `jit` y `vmap` sin codigo de entrenamiento.
- Punto de partida de nuevos entrenamientos (pesos del actor reutilizables; critico, mixer y optimizador se reinician).
- No dispone de generacion de texto, vision, audio ni tool calling: es un agente de politica de refuerzo.

## Casos de uso

- Evaluacion de nuevos metodos MARL: cargar el modelo como oponente fijo (`marl_bgs.load_method`) y medir los resultados de un agente candidato sobre `tdm-alpha-v2` con 20 episodios o mas, aprovechando la consistencia de la verificacion de 1.080 partidas.
- Entrenamiento de politicas de equipo como inicializacion: usar `@final` o cualquier save como `initial_actor` en una `TrainConfig` de `pqn_vdn`, reutilizando los pesos del actor y manteniendo el resto del aprendiz desde cero para investigar convergencia mas rapida.
- Estudio de descomposicion de valores: inspeccionar la combinacion PQN-VDN y comparar sus curvas de aprendizaje con las de otros metodos del benchmark, usando los registros de `training-records/`.
- Banching de robustez frente a mapas: evaluar el save de la Temporada 0 en los mapas de test 47-51, que no se usaron en la validacion, para comprobar generalizacion fuera de entrenamiento.
- Simulacion de demos y torneos internos: integrar el checkpoint en `BattleClient` para generar partidas reproducibles entre agentes bajo condiciones controladas (misma semilla, modo determinista).
- Reproducibilidad de resultados cientificos: reejecutar la Temporada 0 fijando version de MARL-BGs, version de JAX y semillas, gracias a los ficheros `steps.csv`, `config.json` y las sumas SHA-256 de cada save.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es un modelo de lenguaje y no dispone de esos benchmarks. Los resultados disponibles son del torneo del benchmark:

| Metrica | Valor |
|---|---|
| Posicion en la tabla de la Temporada 0 | 2 de 9 |
| Save usado en la Temporada 0 | Paso 240.156.672 (`models/step-240_156_672.zip`) |
| Saves publicados | 105 (0 a 250.675.200) |
| Pasos de entrenamiento totales | 250.675.200 |
| Semilla de entrenamiento | 12259871 |
| Validacion | Margen de puntos, bajas y muertes por partida contra 4 oponentes en mapas 42, 43, 44 y 46, 128 partidas por comprobacion |
| Verificacion de lanzamiento | Coincidencia exacta en 1.080 partidas sobre los mapas 47-51 contra TDM-Alpha, TDM-Beta y TDM-Gamma |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa unos 2,0-2,1 GB y contiene 105 checkpoints, por lo que el espacio por save individual es reducido.
- GPU recomendadas: RTX 5090 empleada en la verificacion de lanzamiento en modo GPU normal; el modelo se ejecuta tambien en CPU.
- Cabe en GPU de consumo: si, segun la verificacion realizada con una RTX 5090 y la ejecucion en CPU documentada; no se detallan requisitos minimos.
- Opciones de despliegue: ejecucion via la libreria `marl_battlegrounds` (libreria especifica) sobre JAX; no constan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: los ficheros funcionan con versiones de JAX hasta 6 meses mas nuevas que la que los genero; cada `model.json` indica su version de JAX.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Temporada 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PQN-VDN (este modelo) | MARL descentralizado | PQN + mixer VDN sin mensajes | Posicion 2 de 9 | Apache 2.0 | Hugging Face, 105 saves |
| Recurrent MAPPO combat support pooled | MARL con memoria | MAPPO recurrente; usado como oponente de validacion | No disponible | No disponible | Resultados en el dataset `tdm-season-0-results` |
| Resto de modelos de la Temporada 0 | MARL | Hasta 8 metodos adicionales en la tabla | No disponible individualmente | No disponible en esta ficha | Tabla de resultados de la Temporada 0 |

Los datos comparativos de parametros, contexto y rendimiento para los modelos rivales no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico al entorno MARL-BGs y al modo Team Deathmatch: no es un modelo de proposito general ni soporta tareas fuera del juego.
- La reproducibilidad exacta exige la misma version de MARL-BGs y, en modo determinista, la misma version de JAX; otras versiones ejecutan el mismo modelo pero juegan partidas diferentes.
- No se publican parametros totales, tamanos de red ni consumos de memoria detallados por save.
- El estado de entrenamiento no se libera: no se puede continuar la ejecucion original, solo iniciar una nueva desde un save.
- No hay mensajes entre companeros; la coordinacion depende solo de la descomposicion de valores, lo que puede limitar la cooperacion en situaciones que requieran comunicacion explicita.
- La validacion se limita a cuatro oponentes y cuatro mapas; el rendimiento en mapas fuera de esa distribucion (47-51) solo se ha comprobado para el save de la Temporada 0.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de las dependencias (JaxMARL y MARL-BGs) documentadas en `method_sources.md`.
- Datos de rendimiento (latencia, throughput) no publicados; no se recomienda su uso en produccion sensible sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-pqn-vdn
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Tabla de resultados de la Temporada 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Reglas de ejecucion y mensajes: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Documentacion de exportacion de JAX: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
