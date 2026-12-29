# MARL-BattleGrounds/tdm-baselines-recurrent-mappo

## Resumen

Recurrent MAPPO (Team Deathmatch, Season 1) es un conjunto de diez agentes entrenados con aprendizaje por refuerzo multiagente (MARL) para el modo Team Deathmatch del banco de pruebas MARL-BattleGrounds, un entorno escrito en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan entre sí. Lo desarrolla la organización MARL-BattleGrounds y se publica bajo licencia Apache 2.0. El repositorio contiene los pesos de diez ejecuciones de entrenamiento independientes, con 527 checkpoints en total, desde el paso 0 hasta el paso 250.675.200.

El modelo resuelve un problema de control descentralizado: cada agente decide su acción por separado, sin mensajes entre compañeros de equipo, lo que permite evaluar hasta qué punto la coordinación emergente surge sin comunicación explícita. Es relevante ahora porque ofrece una línea base reproducible y abierta para comparar métodos de MARL en un entorno competitivo con roles heterogéneos, y porque incluye las configuraciones exactas, los datos de validación y los scripts de lanzamiento para reproducir las diez ejecuciones. La ejecución seleccionada de cada semilla es la que obtuvo el mayor margen de puntos en validación.

No se trata de un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido de los LLM. Su "contexto" es el estado parcialmente observable del juego y una memoria recurrente implícita, y su salida es la acción de cada agente en el entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con MAPPO (Multi-Agent PPO) y ValueNorm; inferencia descentralizada por agente |
| Parametros totales | no disponible (el repositorio no declara el recuento; el tamaño del repo es de 1,6 GB distribuido en 527 checkpoints) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (sin ventana de texto; memoria recurrente sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible (pesos JAX en precisión nativa; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas JAX por checkpoint (`seed-<semilla>/step-<paso>/`) con descripción y pesos; `config.json`, `saves.csv` y `runs.csv` |

## Arquitectura y entrenamiento

El método es Recurrent MAPPO (`mappo`), una variante de PPO para múltiples agentes con política recurrente y normalización de valores (ValueNorm). El código del aprendiz se adapta de Mava, con ValueNorm tomado del código oficial de MAPPO; el repositorio de MARL-BattleGrounds documenta los commits exactos, licencias y cambios aplicados. La ejecución es descentralizada: el modelo decide para cada agente por separado y no hay mensajes entre compañeros de equipo, por lo que la cooperación debe emerger solo a partir del entrenamiento.

Se entrenaron diez ejecuciones independientes con semillas 20261201 a 20261210, una por semilla, hasta unos 250 millones de pasos de entorno (un paso equivale a una transición: un tic de avance del juego). Se publican 527 checkpoints, aproximadamente uno cada 5 millones de pasos. El entrenamiento es auto-juego contra el propio equipo y contra guardados anteriores; la validación compara los dos mejores checkpoints y el último de cada ejecución en 480 partidas adicionales sobre los mapas 42 a 46 frente a los seis modelos de Season 0. El checkpoint de Season 1 de cada ejecución es el de mayor margen de puntos en validación. No se documenta el estado del optimizador ni del crítico en los archivos publicados, por lo que no es posible reanudar una ejecución original; sí se puede iniciar una nueva a partir de cualquier checkpoint.

## Capacidades

- Control de políticas en un entorno de combate por equipos de cinco agentes con cinco roles heterogéneos (Mage, Warrior, Hunter, Rogue y Priest).
- Toma de decisiones descentralizada por agente, sin canal de comunicación entre compañeros.
- Política recurrente capaz de integrar historial de observaciones a través del tiempo.
- Uso como oponente o compañero de entrenamiento en nuevas ejecuciones y torneos, cargando la carpeta del checkpoint.
- Inicialización de nuevos entrenamientos desde los pesos publicados mediante `training.tuned_config("mappo", seed=1, initial_actor=...)`.
- Evaluación integrada en el entorno mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- No dispone de generación de texto, razonamiento simbólico, código, visión, audio ni tool calling.

## Casos de uso

- Línea base reproducible en investigación de MARL: cargar los diez checkpoints de Season 1 y evaluarlos en los mapas 42 a 46 para obtener una referencia estable frente a la que medir nuevos algoritmos.
- Estudio de coordinación sin comunicación: usar la configuración descentralizada y sin mensajes para analizar hasta qué punto emergen roles y tácticas cooperativas en un equipo de cinco agentes.
- Oponente de entrenamiento en self-play: emplear el directorio de un checkpoint como oponente o compañero del entorno para entrenar políticas más fuertes frente a una referencia fija.
- Inicialización de nuevos experimentos: arrancar una ejecución nueva con `initial_actor` apuntando a un checkpoint concreto y comparar curvas de aprendizaje partiendo de pesos ya entrenados.
- Torneos y evaluación comparativa: integrar los checkpoints en torneos del banco de pruebas para medir márgenes de puntos, bajas y muertes por partida entre métodos distintos.
- Análisis de estabilidad del entrenamiento: con 527 checkpoints espaciados cada 5 millones de pasos y diez semillas, estudiar la varianza entre semillas y la evolución del margen de puntos a lo largo del entrenamiento.
- Validación metodológica de implementaciones de MAPPO: comparar una implementación propia frente a las diez ejecuciones publicadas, con configuraciones y scripts de lanzamiento disponibles para replicar el protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con el formato habitual (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento declarados son los de validación de las diez ejecuciones, medidos como media por partida sobre los mapas 42 a 46 frente a los seis modelos de Season 0:

| Semilla | Checkpoint de Season 1 (paso) | Margen de puntos | Bajas | Muertes |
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

Los resultados de Season 1 completos se anuncia con fecha de publicación el 1 de enero de 2027. El rango de margen de puntos entre semillas va de 2,71 a 5,39, lo que indica una dispersión notable entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación publicada. El tamaño total del repositorio (1,6 GB) corresponde a 527 checkpoints, no a un único modelo, por lo que no permite derivar una cifra fiable por checkpoint.
- GPU recomendadas: no se especifican. La documentación indica que el entrenamiento completo (250 millones de pasos de juego) requiere GPU, y que la instalación con soporte CUDA se hace con el extra `cuda13` para GPU NVIDIA.
- Ejecución en GPU de consumo: no disponible. No se documenta qué modelos de tarjeta son suficientes para entrenar o evaluar.
- Opciones de despliegue: el paquete `marl-battlegrounds` con extra `[training]` (o `[training,cuda13]` para NVIDIA GPU), y `[training,hydra]` para la ejecución desde consola con `python -m marl_battlegrounds.experiments.train method=mappo seed=1 output_dir=runs/mappo`. La evaluación se invoca desde Python con `marl_bgs.evaluate`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de descarga: la documentación recomienda descargar un solo checkpoint a la vez, porque el repositorio contiene miles de archivos pequeños y Hugging Face limita el número de peticiones en una ventana de cinco minutos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para alternativas de la misma categoría (líneas base de MARL en entornos competitivos con equipos heterogéneos). La documentación menciona como comparaciòn los seis modelos de Season 0 del propio banco de pruebas, que se usan como oponentes de validación y se cargan por nombre, y las tres plantillas basadas en scripts, pero no se aportan cifras de esos modelos en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Recurrent MAPPO (Season 1) | no disponible | no disponible | Margen de puntos 2,71-5,39 en validación | Apache 2.0 | Hugging Face, 527 checkpoints |
| Seis modelos de Season 0 | no disponible | no disponible | Usados como oponentes; cifras no disponibles | no disponible | Repositorio MARL-BattleGrounds, carga por nombre |
| Tres plantillas de scripts | no disponible | no disponible | Cifras no disponibles | no disponible | Repositorio MARL-BattleGrounds |

## Limitaciones y advertencias

- El modelo está especializado en un único entorno: el modo Team Deathmatch de MARL-BattleGrounds. No es transferible a tareas de generación de texto, visión u otras tareas fuera de este banco de pruebas.
- No se publica el estado del entrenamiento (optimizador, crítico): no se puede reanudar una ejecución original, solo iniciar una nueva desde un checkpoint.
- La ejecución es descentralizada y sin mensajes entre agentes, lo que limita la coordinación explícita y puede dejar rendimiento sobre la mesa frente a métodos comunicativos.
- La dispersión entre semillas es alta: el margen de puntos de validación oscila entre 2,71 y 5,39, y las muertes por partida entre 11,8 y 15,1. Conviene no basar conclusiones en una sola semilla.
- La evaluación de validación se realiza sobre los mapas 42 a 46 frente a los modelos de Season 0; el rendimiento en otros mapas u oponentes no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica al no ser un modelo de lenguaje.
- Los resultados de Season 1 no se publican hasta el 1 de enero de 2027, por lo que las cifras disponibles son de validación, no de competición oficial.
- La carga debe hacerse desde la carpeta del checkpoint, no por nombre, y descargando un único checkpoint a la vez para evitar límites de peticiones de Hugging Face.
- La licencia Apache 2.0 permite uso comercial, pero el código adaptado de Mava y de MAPPO puede tener condiciones adicionales propias documentadas en el archivo de fuentes del método.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-recurrent-mappo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes del método: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos del artículo: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Reglas de la clasificación y definiciones de ejecución: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Código del aprendiz Mava: https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Artículo de referencia: arXiv 2610.14883 (etiqueta `arxiv:2610.14883` en la model card)
