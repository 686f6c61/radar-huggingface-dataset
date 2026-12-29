# MARL-BattleGrounds/tdm-baselines-happo

## Resumen

HAPPO (Team Deathmatch, Season 1) es un conjunto de políticas de aprendizaje por refuerzo multiagente (MARL) publicadas por MARL-BattleGrounds, un benchmark en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. El repositorio agrupa diez ejecuciones de entrenamiento del método HAPPO (Heterogeneous-Agent Proximal Policy Optimization) junto con los 526 puntos de control guardados a lo largo de 250.675.200 pasos de entorno por ejecución.

El modelo no resuelve una tarea de generación de lenguaje, sino el control descentralizado de un equipo: cada agente decide su acción de forma independiente, sin mensajes entre compañeros, y la política se aplica a cada unidad del equipo. Es relevante ahora porque proporciona líneas base reproducibles y comparables para la investigación en MARL cooperativo con agentes heterogéneos, con pesos liberados, código de entrenamiento (adaptado de Mava y HARL) y una metodología de evaluación documentada.

Cada ejecución se entrenó con una semilla distinta (20261201 a 20261210) y el repositorio ocupa 7,8 GB en miles de ficheros pequeños, por lo que la descarga debe hacerse de un solo guardado cada vez. El punto de guardado seleccionado como Season 1 para cada ejecución se elige por el mejor margen de puntos en validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal recurrente por agente (MAPPO recurrente adaptado de Mava, con ValueNorm) y actualización secuencial HAPPO |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agentes recurrentes; horizonte de memoria no especificado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Guardados propios de la librería `marl-battlegrounds` (carpetas `seed-<seed>/step-<step>/` con pesos y descripción) |

## Arquitectura y entrenamiento

El learner parte del baseline MAPPO recurrente de Mava, incorpora ValueNorm del código oficial de MAPPO y añade la actualización secuencial característica de HAPPO, escrita a partir del paper y cotejada con la implementación de los autores en HARL. El repositorio documenta los commits, licencias y cambios exactos en `docs/method_sources.md`. La ejecución es descentralizada: la política decide para cada agente por separado y no existe canal de mensajes entre compañeros del equipo, lo que la sitúa en una configuración exigente de coordinación implícita.

El entrenamiento se realizó en JAX durante 250 millones de pasos de entorno (un paso equivale a un tick de partida) por ejecución, con diez semillas (20261201 a 20261210) y guardados aproximadamente cada 5 millones de pasos, hasta un total de 526. Cada ejecución entrena contra sí misma y contra sus propios guardados anteriores; los ficheros de lanzamiento de `scripts/paper_experiments/tdm_baselines` añaden los adversarios de validación (36 guardados de los seis modelos de Season 0 y tres equipos programados previos). Tras el entrenamiento, los dos mejores guardados y el último de cada ejecución jugaron 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de Season 0, y se eligió como guardado de Season 1 el de mayor margen de puntos.

## Capacidades

- Control cooperativo multiagente de un equipo de cinco roles heterogéneos (Mage, Warrior, Hunter, Rogue, Priest) en Team Deathmatch.
- Toma de decisiones descentralizada: cada agente actúa sin observar mensajes explícitos de sus compañeros.
- Política recurrente, con memoria interna a lo largo de la partida.
- Carga de un guardado concreto como sistema evaluable (`training.load_system`) y evaluación con `marl_bgs.evaluate` sobre el entorno `tdm-alpha-v2`.
- Uso como oponente o compañero de entrenamiento en torneos y ejecuciones nuevas.
- Reentrenamiento desde cualquier guardado (`initial_actor`), reiniciando crítico, mezclador y estado del optimizador.
- No ofrece generación de texto, visión, audio, tool calling ni soporte multilingüe.

## Casos de uso

- Investigación en MARL cooperativo heterogéneo: usar los diez guardados de Season 1 como líneas base frente a nuevos algoritmos en el entorno `tdm-alpha-v2`, midiendo margen de puntos, bajas y muertes por partida en las mismas condiciones de validación.
- Evaluación reproducibilidad de experimentos: comparar un método propio contra los 526 guardados intermedios para trazar curvas de aprendizaje con los mismos adversarios y mapas.
- Entrenamiento de nuevos equipos por autoaprendizaje: utilizar un guardado concreto como oponente o compañero en un torneo, aprovechando que la ruta del directorio funciona directamente como adversario.
- Ajuste fino con inicialización desde política existente: arrancar una ejecución nueva con `initial_actor` desde el guardado de mejor margen (por ejemplo, semilla 20261205, paso 229.621.760, margen de 6,44 puntos) para explorar variantes del learner.
- Análisis de coordinación sin comunicación: estudiar qué logra un equipo descentralizado sin mensajes entre compañeros en un escenario simétrico de dos equipos de cinco unidades.
- Docencia y formatos de competición de agentes: montar torneos con los equipos del repositorio y los modelos de Season 0 como referencia congelada.

## Benchmarks y rendimiento

Resultados de validación por ejecución (margen de puntos, bajas y muertes por partida; 480 partidas contra los seis modelos de Season 0 en validación):

| Semilla | Guardado de Season 1 (paso) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 229.621.760 | 6,27 | 18,4 | 12,3 |
| 20261202 | 250.675.200 | 4,56 | 17,7 | 13,4 |
| 20261203 | 229.621.760 | 5,17 | 17,7 | 12,7 |
| 20261204 | 250.675.200 | 5,35 | 17,6 | 12,9 |
| 20261205 | 229.621.760 | 6,44 | 18,4 | 12,4 |
| 20261206 | 250.675.200 | 5,73 | 17,8 | 12,1 |
| 20261207 | 240.156.672 | 5,56 | 18,0 | 12,3 |
| 20261208 | 208.568.320 | 5,67 | 18,0 | 12,3 |
| 20261209 | 176.979.968 | 3,96 | 16,3 | 12,7 |
| 20261210 | 250.675.200 | 5,52 | 17,9 | 12,6 |

El número de partidas de validación por ejecución no está explícito en la información disponible: el texto indica 480 partidas adicionales para los tres guardados candidatos de cada ejecución (dos mejores y último), lo que corresponde a 1.440 partidas por ejecución. No se han publicado en la información disponible resultados comparativos con otros métodos, ni métricas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 7,8 GB y contiene 526 guardados, por lo que el tamaño de un guardado individual no está desglosado en la información disponible.
- GPU recomendadas: no disponibles; el entrenamiento completo de 250 millones de pasos requiere GPU según la model card.
- GPU de consumo: no disponible; el paquete ofrece una variante de instalación para GPU NVIDIA (`marl-battlegrounds[training,cuda13]`).
- Opciones de despliegue: librería `marl-battlegrounds` (v1.1.0 o superior) con extra de entrenamiento en JAX; además de entrenamiento y evaluación, se puede lanzar por shell con `python -m marl_battlegrounds.experiments.train method=happo seed=1`, previa instalación del extra `hydra`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de descarga: Hugging Face limita el número de ficheros solicitados en cinco minutos; se recomienda descargar un guardado cada vez con `allow_patterns`.

## Comparativa con modelos similares

La información proporcionada identifica seis modelos de Season 0 y tres equipos programados anteriores en el mismo benchmark, pero no detalla sus especificaciones ni sus métricas, y todos usan el mismo protocolo de ejecución descentralizada. No hay otros métodos MARL en el repositorio para comparar en la misma categoría.

| Modelo | Método | Ejecución | Guardados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tdm-baselines-happo` | HAPPO | Descentralizada, sin mensajes | 526 (10 ejecuciones, hasta 250.675.200 pasos) | Apache 2.0 | Público en Hugging Face |
| Modelos de Season 0 (seis) | no disponible | no disponible | 36 guardados citados como adversarios | no disponible | Cargados por nombre según la documentación |
| Equipos programados anteriores (tres) | programados (no aprendidos) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de entrenamiento no liberado: no se incluyen crítico, mezclador, optimizador ni estado del optimizador, de modo que no se puede reanudar la ejecución original; solo iniciar una nueva desde los pesos.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling, visión ni capacidades multilingües; cualquier aplicación de NLP queda fuera de su alcance.
- Riesgo de sobreajuste a los adversarios de validación: las métricas de la tabla se obtuvieron contra los seis modelos de Season 0 en los mapas 42 a 46 y no garantizan generalización frente a políticas nuevas.
- Variabilidad alta entre semillas: el margen de puntos de validación oscila entre 3,96 y 6,44, y el guardado seleccionado corresponde en varios casos al último paso, lo que puede indicar que el rendimiento seguía mejorando al truncar el entrenamiento.
- Reproducibilidad dependiente de la versión: el guardado debe cargarse por ruta de directorio y no por nombre, con `marl-battlegrounds[training]>=1.1.0`.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de cambios, pero los modelos de Season 0 y HARL citados como referencia tienen sus propias licencias que conviene revisar en `docs/method_sources.md`.
- Resultados de Season 1 no publicados hasta el 1 de enero de 2027 según la model card; las cifras de validación recogidas aquí son las disponibles a fecha de esta ficha.
- Tamaño del repositorio: 7,8 GB en miles de ficheros pequeños, con riesgo de fallos de descarga por límite de peticiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-happo
- Código del benchmark: https://github.com/Ulixes-8/MARL-BattleGrounds
- Tabla de clasificación y reglas de ejecución: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Paper de HAPPO (arXiv 2109.11251): https://arxiv.org/abs/2109.11251
- Paper citado en las etiquetas (arXiv 2610.14883): https://arxiv.org/abs/2610.14883
- Fuentes de los métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos de los baselines TDM: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava: https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- HARL: https://github.com/PKU-MARL/HARL
