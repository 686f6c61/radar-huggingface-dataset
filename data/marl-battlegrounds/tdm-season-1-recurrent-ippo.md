# MARL-BattleGrounds/tdm-season-1-recurrent-ippo

## Resumen

`tdm-season-1-recurrent-ippo` es el paquete de politicas entrenadas con Recurrent IPPO (Independent Proximal Policy Optimization con critico recurrente) para el juego Team Deathmatch de MARL-BattleGrounds (MARL-BGs), un entorno de benchmark de aprendizaje por refuerzo multiagente implementado en JAX. El repositorio reune los diez equipos entrenados en la Season 1, uno por semilla de entrenamiento (20261201 a 20261210), y las tablas que documentan los 527 puntos de guardado liberados, desde el paso 0 hasta el paso 250.675.200.

Cada equipo esta formado por cinco agentes con roles distintos (Mago, Guerrero, Cazador, Picaro y Sacerdote) que juegan en modo competitivo dos equipos de cinco. La ejecucion es descentralizada: cada agente decide de forma independiente sin intercambio de mensajes con sus companeros, lo que convierte al modelo en una referencia de linea base interpretable para la investigacion en MARL sobre la informacion compartida y la comunicacion entre agentes.

El lanzamiento completo de la Season 1 esta previsto para el 1 de enero de 2027, con un articulo asociado (arXiv:2610.14883). Aunque la libreria es especifica del dominio (no es un LLM conversacional), el paquete es relevante para investigadores que necesitan una linea base reproducible de Recurrent IPPO sobre un entorno multiagente competitivo, con codigo de aprendizaje adaptable desde Mava y ValueNorm del repositorio oficial de MAPPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal recurrente (Recurrent IPPO; pesos JAX del actor) |
| Parametros totales | no disponible (el repositorio pesa 1,6 GB en total, repartidos en 527 saves) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (memoria recurrente; sin ventana explicita documentada) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato nativo JAX/Flax) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | JAX/Flax nativo (carpetas `seed-<seed>/step-<step>/` con pesos y descripcion) |

## Arquitectura y entrenamiento

El modelo implementa el metodo Recurrent IPPO con ejecucion descentralizada, es decir, una politica independiente por agente. El aprendizaje se adapto del framework Mava (InstructaDeep AI) e incorpora ValueNorm tomada del codigo oficial de MAPPO (github.com/marlbenchmark/on-policy). Los commits exactos, licencias y modificaciones estan documentados en `docs/method_sources.md` del repositorio MARL-BattleGrounds.

Los diez equipos se entrenaron con semillas 20261201 a 20261210, un run por semilla, hasta el paso 250.675.200 (mas de 250 millones de transiciones de entorno). Por cada run se liberaron varios puntos de guardado síncronos aproximadamente cada 5 millones de pasos, alcanzando 527 saves en total. Las politicas se entrenan contra si mismas y contra sus propios saves historicos, sin seleccion automatica del mejor checkpoint; la eleccion se hace a posteriori mediante validacion con 480 partidas por save sobre los mapas 42 a 46 contra los seis modelos de la Season 0 y los tres equipos scriptados anteriores. El criterio de seleccion es el margen de puntos mas alto. Los equipos de la Season 1 logran entre 2,54 y 4,95 puntos de margen por partida (media aproximada de 3,85), con 16,5 a 18,0 bajas y 12,9 a 14,4 muertes.

## Capacidades

- Generacion de acciones de politica para cinco roles del juego (Mago, Guerrero, Cazador, Picaro, Sacerdote) de forma independiente y descentralizada.
- Coordinacion y sinergia de equipo sin comunicacion explicita entre companeros (teammate messages: ninguno).
- Juego multi-turno recurrente: el estado recurrente mantiene historia dentro del episodio.
- Insight y analisis de la estrategia de la linea base de Recurrent IPPO.
- Compatibilidad con el pipeline `marl_battlegrounds.evaluate(system, "tdm-alpha-v2", num_episodes=N)` para evaluacion rapida.
- Uso como oponente de entrenamiento (`training.tuned_config(..., opponents=...)`) y como inicializacion de pesos (`initial_actor`) para nuevos runs.
- Uso en torneos del benchmark MARL-BattleGrounds.
- No soporta tool calling ni capacidades de generacion de texto o multimodalidad: es un modelo de control.

## Casos de uso

- Investigacion de aprendizaje por refuerzo multiagente: cargar el sistema con `training.load_system` y replicar los experimentos de la Season 1 frente a los modelos de la Season 0, midiendo el efecto de la ejecucion descentralizada sin comunicacion.
- Linea base de comparacion: usar los diez equipos como referencias estadisticas (diez semillas) para evaluar nuevas tecnicas (comunicacion, CTDE, value mixing) en el mismo entorno TDM.
- Fine-tuning desde una politica entrenada: iniciar un run nuevo con `initial_actor=f"{folder}/{save}"` para ahorrar millones de pasos de preentrenamiento; util para explorar variantes que parten de un equipo competitivo.
- Generacion de oponentes para torneos internos: cargar un save como adversario en `validation_opponents` o en el sistema de torneo de MARL-BGs para curriculum de dificultad.
- Ensenanza de MARL en entornos JAX: ejemplo ejecutable y minimalista de IPPO recurrente, con codigo de aprendizaje adaptado de Mava y ValueNorm, para impartir seminarios o tutorias.
- Analisis de colaboracion emergente: investigar como un equipo de cinco agentes sin canal de comunicacion desarrolla estrategias de role-playing y sincronizacion por interaccion repetida.
- Reproducibilidad de una publicacion: los 527 checkpoints y los CSV de validacion permiten recomputar resultados del articulo con exactamente los mismos pesos y semillas.
- Integracion en un benchmark competitivo abierto: registrar un save como participante reproducible del leaderboard de MARL-BattleGrounds.

## Benchmarks y rendimiento

Resultados de validacion declarados por el autor en `runs.csv` (480 partidas, mapas 42 a 46, contra los modelos de la Season 0; punto margen, bajas y muertes por partida):

| Semilla | Save Season 1 | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,96 | 17,2 | 14,0 |
| 20261202 | 240.156.672 | 4,11 | 16,8 | 13,8 |
| 20261203 | 208.568.320 | 4,10 | 17,0 | 13,3 |
| 20261204 | 250.675.200 | 4,95 | 18,0 | 13,4 |
| 20261205 | 208.568.320 | 3,64 | 16,7 | 13,5 |
| 20261206 | 250.675.200 | 2,54 | 16,9 | 14,4 |
| 20261207 | 240.156.672 | 3,90 | 17,4 | 13,4 |
| 20261208 | 198.033.408 | 3,47 | 16,5 | 12,9 |
| 20261209 | 219.103.232 | 3,92 | 17,1 | 14,0 |
| 20261210 | 219.103.232 | 3,89 | 17,3 | 13,5 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, sin sentido en este dominio) en la informacion disponible.

## Requisitos de hardware

- Inferencia: no se documenta VRAM. Cada save es un actor de politica pequenio; el paquete de pesos pesa menos que el repositorio completo (1,6 GB incluyendo los 527 checkpoints). Se espera que cualquier GPU consumer reciente pueda ejecutarlo.
- GPU recomendadas para inferencia: cualquiera compatible con JAX/CUDA 13; los entrenamientos se realizaron con GPU NVIDIA.
- GPU recomendadas para entrenamiento: GPU NVIDIA; el entrenamiento completo es de 250 millones de pasos, por lo que se recomienda GPU dedicada (A100/H100 o similar), aunque no se especifica el modelo exacto.
- Despliegue: `pip install "marl-battlegrounds[training]>=1.1.0"` o `"marl-battlegrounds[training,cuda13]>=1.1.0"`. No hay integracion con llama.cpp, vLLM u Ollama; el modelo vive dentro de la libreria MARL-BGs.
- Latencia y throughput: no disponibles. Dependen del entorno de evaluacion (JAX en CPU o GPU) y del numero de episodios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TDM | Licencia |
|---|---|---|---|---|
| `tdm-season-1-recurrent-ippo` | no disponible | recurrente | margen 2,54-4,95 por partida | Apache-2.0 |
| Modelos Season 0 de MARL-BGs | no disponible | no disponible | no disponible | Apache-2.0 (presumible) |
| Equipos scriptados anteriores | — (heuristica) | — | no disponible | Apache-2.0 (presumible) |

No se dispone de resultados publicos de modelos de otros repositorios entrenados sobre el mismo entorno MARL-BGs, por lo que no es posible una comparativa externa fiable en esta fecha. El propio repositorio referencia los seis modelos de la Season 0 y tres equipos scriptados como oponentes habituales en la evaluacion.

## Limitaciones y advertencias

- Es un modelo de control especifico del entorno Team Deathmatch de MARL-BGs; no responde a texto ni admite uso fuera del benchmark.
- No se publica el estado de entrenamiento (critico, mixer, optimizador); no es posible continuar los runs originales, solo iniciar nuevos a partir de los pesos.
- La ejecucion es descentralizada y sin comunicacion entre companeros: no puede modelar estrategias que requieran coordinacion explicita.
- El repositorio contiene 527 carpetas de pesos y supera ampliamente los limites practicos de descarga en bloque en Hugging Face; hay que descargar un save a la vez con `allow_patterns`.
- Los resultados de la Season 1 son de validacion interna contra oponentes del propio banco y no contra equipos externos.
- Variedad entre semillas alta: el margen oscila entre 2,54 y 4,95 puntos, por lo que los resultados puntuales no deben presentarse como representativos del metodo sin considerar la dispersion.
- La model card no detalla sesgos, alucinaciones ni limitaciones linguisticas porque no aplican al tipo de modelo; no hay riesgos de contenido textual.

## Enlaces

- Página en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-recurrent-ippo
- Repositorio del entorno MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes del metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Lanzadores de los experimentos de la paper: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Leaderboard y reglas de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (base del codigo de aprendizaje): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO (ValueNorm): https://github.com/marlbenchmark/on-policy
- Paper asociado: arXiv:2610.14883
