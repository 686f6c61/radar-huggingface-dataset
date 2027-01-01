# MARL-BattleGrounds/tdm-season-1-happo

## Resumen
`MARL-BattleGrounds/tdm-season-1-happo` es un conjunto de políticas de aprendizaje por refuerzo multiagente (MARL) entrenadas con el algoritmo HAPPO (Heterogeneous-Agent Proximal Policy Optimization) para el entorno Team Deathmatch de MARL-BattleGrounds, un banco de pruebas escrito en JAX en el que dos equipos de cinco agentes, repartidos entre las clases Mage, Warrior, Hunter, Rogue y Priest, se enfrentan entre sí. El repositorio contiene diez equipos, uno por semilla de entrenamiento (semillas 20261201 a 20261210), y cada uno se publica en el punto de control con el que disputó la temporada 1.

Cada política se ejecuta de forma descentralizada: el modelo decide las acciones de cada agente por separado y no intercambia mensajes entre compañeros de equipo. El entrenamiento parte del caso base MAPPO recurrente adaptado de Mava, con ValueNorm del código oficial de MAPPO y la actualización secuencial de HAPPO reescrita a partir de su artículo y contrastada con HARL. Los diez equipos suman 526 puntos de control guardados entre el paso 0 y el paso 250.675.200, con una separación aproximada de cinco millones de pasos.

Su interés práctico reside en que ofrece políticas de referencia reproducibles y entrenadas a escala (250 millones de transiciones de entorno por semilla) para experimentar con MARL heterogéneo, comparar algoritmos contra un oponente fijo en el banco de pruebas o como inicialización para nuevos entrenamientos. La licencia Apache 2.0 facilita su reutilización en investigación y en desarrollos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo multiagente con actualización secuencial HAPPO; decisión descentralizada por agente, sin mensajes entre compañeros |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado de observación depende del entorno Team Deathmatch) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Puntos de control propios de la librería `marl-battlegrounds`, en carpetas `seed-<seed>/step-<step>/`; no se indica el formato de serialización |

Otros datos relevantes: pipeline de Hugging Face `reinforcement-learning`, librería `marl-battlegrounds`, tamaño del repositorio 7,8 GB, 26 descargas y 0 me gusta en el momento de la consulta. Fecha de creación: 22 de diciembre de 2026; última actualización: 1 de enero de 2027.

## Arquitectura y entrenamiento
Cada equipo está formado por cinco agentes heterogéneos, uno por clase (Mage, Warrior, Hunter, Rogue y Priest), que actúan de forma descentralizada y sin canal de comunicación interno. El entrenamiento emplea HAPPO, una variante de PPO para agentes heterogéneos con actualización secuencial de las políticas; el código del alumno se construyó partiendo del MAPPO recurrente adaptado de Mava, incorporando ValueNorm del código oficial de MAPPO y reescribiendo la actualización secuencial de HAPPO a partir de su artículo, con validación frente a la implementación de HARL. Los commits exactos, licencias y cambios están documentados en el archivo `method_sources.md` del proyecto MARL-BattleGrounds.

Se ejecutaron diez entrenamientos, uno por semilla (20261201 a 20261210), con la misma configuración ajustada y un total de 250.675.200 pasos de entorno por ejecución, entendiendo cada paso como un avance de un tic del juego. Se almacenaron 526 puntos de control, aproximadamente uno cada cinco millones de pasos. En el caso de las diez semillas, el equipo se entrena contra sí mismo y contra sus propias versiones pasadas; los archivos de lanzamiento del proyecto añaden los oponentes de validación y de entrenamiento: 36 puntos de control de los seis modelos de la temporada 0 y tres equipos guionizados previos. No se libera el estado del optimizador ni del crítico, de modo que los puntos de control sirven para evaluar o para inicializar el actor de un entrenamiento nuevo, no para reanudar la ejecución original. El motor y el entrenamiento se implementan en JAX y, en la instalación con soporte para GPU NVIDIA, con el extra de CUDA 13.

## Capacidades
- Control multiagente descentralizado: genera las acciones de cada uno de los cinco agentes del equipo a partir de su observación, sin coordinación explícita por mensajes.
- Especialización por clase: los agentes cubren los cinco roles del entorno (Mage, Warrior, Hunter, Rogue y Priest), lo que permite estudiar comportamientos específicos por clase.
- Evaluación de políticas: se puede medir el rendimiento frente a oponentes del entorno `tdm-alpha-v2` y frente a otros puntos de control liberados.
- Inicialización de entrenamientos propios: cualquier punto de control puede usarse como actor inicial en `training.tuned_config` o como oponente o compañero en torneos y configuraciones de entrenamiento.
- Agente controlado por semilla: se liberan diez variantes independientes que permiten analizar la varianza entre semillas.
- Capacidades de lenguaje, visión, audio, razonamiento simbólico o llamada a herramientas: no disponibles. No se trata de un modelo generativo de texto, sino de políticas de control.

## Casos de uso
- Referencia para investigación en MARL heterogéneo: sirve como línea base de HAPPO frente a otros algoritmos del mismo banco de pruebas, ya que los diez equipos comparten configuración y se ha fijado el algoritmo y las semillas.
- Evaluación comparativa reproducible: cargar un punto de control concreto (`seed-20261205/step-229_621_760`, por ejemplo) y ejecutar `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)` permite reproducir métricas en un entorno común antes de desarrollar variantes propias.
- Entrenamiento incremental o desde cero con un actor preentrenado: usar un punto de control como `initial_actor` en `training.tuned_config` reduce el tiempo hasta obtener buenas políticas si el escenario es similar al de la temporada 1, aunque el resto del alumno se inicializa de nuevo.
- Generación de oponentes para entrenamiento automático: los diez equipos pueden incorporarse como `validation_opponents` u oponentes de entrenamiento para buscar políticas robustas frente a estilos distintos, aprovechando la diversidad entre semillas (Elo entre 1.059 y 1.443).
- Estudio de coordinación sin comunicación: el ajuste "Teammate Messages: None" lo convierte en un caso de estudio limpio de coordinación implícita y emergente entre roles heterogéneos.
- Competición y torneos locales: el repositorio documenta que la carpeta del punto de control puede usarse directamente como participante en torneos, lo que permite organizar ligas internas entre algoritmos.
- Análisis de equilibrio por clase: las observaciones detalladas por juego (puntuación, eliminaciones y muertes medias) de las semillas permiten investigar el impacto de cada clase y de las combinaciones de equipo en un entorno fijo.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a métricas del banco de pruebas propio (margen de puntos, eliminaciones y muertes por partida, más Elo de la temporada 1), no a benchmarks estándar de modelos de lenguaje. Se reproducen a continuación:

| Semilla | Punto de control de la temporada 1 | Margen de puntos | Eliminaciones | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 229.621.760 | 6,27 | 18,4 | 12,3 | 1.346 |
| 20261202 | 250.675.200 | 4,56 | 17,7 | 13,4 | 1.311 |
| 20261203 | 229.621.760 | 5,17 | 17,7 | 12,7 | 1.314 |
| 20261204 | 250.675.200 | 5,35 | 17,6 | 12,9 | 1.314 |
| 20261205 | 229.621.760 | 6,44 | 18,4 | 12,4 | 1.443 |
| 20261206 | 250.675.200 | 5,73 | 17,8 | 12,1 | 1.302 |
| 20261207 | 240.156.672 | 5,56 | 18,0 | 12,3 | 1.344 |
| 20261208 | 208.568.320 | 5,67 | 18,0 | 12,3 | 1.305 |
| 20261209 | 176.979.968 | 3,96 | 16,3 | 12,7 | 1.059 |
| 20261210 | 250.675.200 | 5,52 | 17,9 | 12,6 | 1.322 |

Resultado global: puesto 2 de 9 en la tabla de la temporada 1. Tras el entrenamiento, los dos mejores puntos de control de cada ejecución y el último disputaron 480 partidas adicionales de validación, cuyos resultados figuran en `runs.csv`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 7,8 GB repartidos en 526 puntos de control (que incluyen pesos del actor, no el optimizador), por lo que cada punto de control individual es sustancialmente menor que el total del repositorio.
- GPU recomendadas: no se especifican. El proyecto se implementa en JAX y ofrece un extra de instalación para GPU NVIDIA con CUDA 13 (`marl-battlegrounds[training,cuda13]>=1.1.0`).
- GPU de consumo: no se confirma su viabilidad en tarjetas como RTX 4090; no hay datos al respecto.
- Despliegue: el uso previsto es mediante la librería `marl-battlegrounds` (carga de sistemas, evaluación, entrenamiento con Hydra). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y rendimiento: no disponibles. El entrenamiento completo de una semilla son 250 millones de pasos de juego y el material recomienda expresamente usar una GPU.
- Nota operativa: la descarga debe hacerse punto de control a punto de control mediante el parámetro `allow_patterns` de `snapshot_download`, porque el repositorio tiene miles de archivos pequeños y existen límites de peticiones en Hugging Face.

## Comparativa con modelos similares

| Modelo | Algoritmo | Semillas publicadas | Pasos por ejecución | Resultado temporada 1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MARL-BattleGrounds/tdm-season-1-happo | HAPPO (descentralizado, sin mensajes) | 10 | 250.675.200 | Puesto 2 de 9 | Apache 2.0 | Público en Hugging Face |
| Modelos de la temporada 0 de MARL-BattleGrounds | no disponible | no disponible | no disponible | no aplica (temporada 0) | no disponible | Enlaces en la guía de modelos liberados del proyecto |
| Equipos guionizados previos | Reglas programadas | no disponible | no disponible | no disponible | no disponible | Incluidos en el proyecto MARL-BattleGrounds |
| Otros participantes de la temporada 1 | no disponible | no disponible | no disponible | Ocupan los puestos 1, 3 a 9 | no disponible | Tabla de resultados de la temporada 1 en Hugging Face |

La comparativa se limita al ecosistema MARL-BattleGrounds; no se facilita información sobre otros modelos comparables con los que confrontar parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Alcance restringido: son políticas para el entorno Team Deathmatch de MARL-BattleGrounds con la variante `tdm-alpha-v2`; no son modelos generales de lenguaje u otras tareas.
- No reanudación del entrenamiento: los puntos de control no incluyen el estado del optimizador, del crítico ni del mixer, por lo que no pueden continuarse las ejecuciones originales.
- Riesgo de alucinación: no procede en términos habituales, pero se advierte de que las políticas se han entrenado contra oponentes fijos del proyecto; su rendimiento fuera de la distribución de oponentes utilizado puede degradarse, como muestra la dispersión de Elo entre semillas.
- Sin comunicación entre compañeros: el ajuste "Teammate Messages: None" puede ser una limitación en escenarios que requieran coordinación explícita.
- Varianza entre semillas alta: el Elo oscila entre 1.059 y 1.443 y el margen de puntos entre 3,96 y 6,44, de modo que la selección de semilla influye notablemente en los resultados.
- Selección de punto de control: la guía del proyecto indica que el entrenamiento lanzado tal cual no elige el mejor punto de control; hay que definir `validation_opponents` o recurrir a los archivos de lanzamiento del artículo para seleccionar la mejor versión.
- Licencia Apache 2.0: permite uso comercial y derivados, siempre que se cumplan las condiciones de atribución y aviso; el código base de Mava y HARL tiene sus propias licencias, documentadas en `method_sources.md`, que conviene revisar antes de redistribuir.
- Tamaño y acceso: 7,8 GB en miles de archivos pequeños; la descarga masiva puede fallar por límites de la API de Hugging Face.
- Idiomas, sesgos sociales o de contenido: no disponibles, dado que no son modelos de lenguaje.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-happo
- Código fuente del proyecto MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guía de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Lista de fuentes de los métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Archivos de lanzamiento de los experimentos del artículo: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Conjunto de datos con los resultados de la temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Reglas de la clasificación (ejecución y mensajes entre compañeros): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Artículo de HAPPO: https://arxiv.org/abs/2109.11251
- Artículo asociado en las etiquetas del repositorio: https://arxiv.org/abs/2610.14883
- Implementación de referencia HARL: https://github.com/PKU-MARL/HARL
- Mava: https://github.com/instadeepai/Mava
- Código oficial de MAPPO (ValueNorm): https://github.com/marlbenchmark/on-policy
