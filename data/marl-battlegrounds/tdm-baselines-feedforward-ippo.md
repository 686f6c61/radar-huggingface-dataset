# MARL-BattleGrounds/tdm-baselines-feedforward-ippo

## Resumen

`tdm-baselines-feedforward-ippo` es un conjunto de diez equipos de agentes entrenados con el algoritmo Feedforward IPPO (Independent PPO con redes feedforward) para el modo Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un entorno multiagente implementado en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) combaten simultáneamente. Lo desarrolla el proyecto MARL-BattleGrounds, asociado al artículo arXiv:2610.14883, y publica tanto las semillas de entrenamiento como los saves intermedios de cada ejecución.

El repositorio (1,3 GB) contiene 525 saves correspondientes a diez ejecuciones de entrenamiento con semillas 20261201 a 20261210, cubriendo desde el paso 0 hasta 250.675.200 transiciones de entorno, con un guardado aproximadamente cada 5 millones de pasos. La ejecución es descentralizada: cada agente decide de forma independiente y no existe intercambio de mensajes entre compañeros de equipo. Cada ejecución cuenta con un save designado para la Season 1, seleccionado por margen de puntos en validación.

El interés del modelo está en servir de línea base reproducible y de referencia para investigación en aprendizaje por refuerzo multiagente (MARL) en entornos de combate por equipos con roles heterogéneos. Al estar disponible bajo licencia Apache 2.0, permite tanto cargar equipos ya entrenados para evaluar el entorno como utilizarlos como oponente de entrenamiento o como inicialización de nuevas ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica feedforward (perceptrón multicapa) en un sistema MARL descentralizado de cinco agentes por equipo; algoritmo Feedforward IPPO (Independent PPO) |
| Parametros totales | No disponible (el repositorio no detalla el número de parámetros de las redes) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de refuerzo con observaciones por paso de entorno, no de lenguaje) |
| Tipos de cuantizacion | No disponible (saves en formato nativo de JAX/Mava) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; motor de control de agentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | Saves nativos de la librería `marl-battlegrounds` (un directorio por save con pesos y descripción); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

Los agentes emplean el algoritmo Feedforward IPPO, una variante de PPO independiente en la que cada agente aprende una política separada a partir de sus propias recompensas, sin un crítico centralizado ni un mixer de valores. El código del learner está adaptado de Mava (InstaDeep) e incorpora ValueNorm del código oficial de MAPPO (marlbenchmark/on-policy). La política es de tipo feedforward, sin memoria recurrente ni atención sobre el historial, y la ejecución es descentralizada, de modo que cada agente toma su decisión de manera independiente sin recibir mensajes de sus compañeros.

El entrenamiento se realizó durante 250 millones de transiciones de entorno por ejecución (denominadas "steps", donde un step equivale a un tick de juego), con diez semillas (20261201 a 20261210). El equipo se entrena contra sí mismo y contra sus propios saves anteriores. En las diez ejecuciones publicadas, los oponentes de entrenamiento y validación incluyen 36 saves de seis modelos de la Season 0, cargados por nombre, además de tres equipos guionizados previos. Después del entrenamiento, los dos mejores saves y el último de cada ejecución se evaluaron en 480 partidas adicionales sobre los mapas de validación 42 a 46 frente a los seis modelos de Season 0; el save con mayor margen de puntos por partida se eligió como save de Season 1 de esa ejecución.

## Capacidades

- Control multiagente de equipos de cinco unidades con roles distintos (Mage, Warrior, Hunter, Rogue y Priest) en el modo Team Deathmatch de MARL-BattleGrounds.
- Política independiente por agente y descentralizada, sin comunicación entre compañeros.
- Razonamiento reactivo a partir de la observación actual del entorno; la arquitectura es feedforward, sin memoria explícita.
- Reutilización del save como oponente para entrenar a otros equipos (evaluación y enfrentamiento directo).
- Reutilización de los pesos del actor como inicialización de nuevas ejecuciones de entrenamiento (`initial_actor`).
- Evaluación mediante la API `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=N)`.
- Compatibilidad con el flujo de entrenamiento de MARL-BattleGrounds (`training.tuned_config`, `training.train`, CLI con Hydra).
- Sin soporte de tool calling, agentes de lenguaje ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en MARL: utilizar los diez equipos como línea base reproducible de la familia IPPO en Team Deathmatch para comparar contra métodos con memoria recurrente, críticos centralizados o comunicación entre agentes.
- Inicialización de nuevas ejecuciones: cargar los pesos de un save concreto (`initial_actor`) y entrenar un método distinto o con hiperparámetros distintos sobre los mismos pesos de partida, reduciendo el tiempo hasta obtener políticas competentes.
- Oponente de entrenamiento en torneos: usar la ruta de un save como oponente o compañero de entrenamiento en ejecuciones propias, dado que la librería acepta rutas de carpeta como oponente o socio.
- Análisis de convergencia y escalabilidad: explorar los 525 saves intermedios para medir cómo evoluciona el margen de puntos, asesinatos y muertes por partida a lo largo de las ejecuciones y comparar entre semillas.
- Generación de datos para aprendizaje multiagente: recolectar trayectorias de equipos competitivos en `tdm-alpha-v2` como datos de carne de cañón para métodos de imitación, offline RL o destilación de políticas.
- Estudios de robustez entre semillas: comparar el rendimiento de los diez saves de Season 1 (márgenes entre 1,71 y 3,24 puntos por partida) para analizar la varianza típica de IPPO con red feedforward en este entorno.
- Evaluación de métodos propios en el benchmark: emplear los equipos de Season 1 como adversarios de referencia fija para medir de forma estandarizada el rendimiento de nuevos métodos evaluados en los mismos mapas de validación.

## Benchmarks y rendimiento

Los resultados publicados en el repositorio corresponden al rendimiento en validación (margen de puntos, asesinatos y muertes por partida, promediados sobre mapas y oponentes con igual peso), no a benchmarks estándar de lenguaje como MMLU o HumanEval.

| Semilla | Save de Season 1 (step) | Margen de puntos | Asesinatos | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 176.979.968 | 1,71 | 15,3 | 13,6 |
| 20261202 | 187.514.880 | 2,52 | 15,7 | 13,3 |
| 20261203 | 250.675.200 | 2,65 | 16,6 | 13,9 |
| 20261204 | 250.675.200 | 2,90 | 17,1 | 14,0 |
| 20261205 | 240.156.672 | 2,02 | 16,0 | 14,2 |
| 20261206 | 250.675.200 | 3,24 | 17,0 | 14,1 |
| 20261207 | 240.156.672 | 2,69 | 16,7 | 14,3 |
| 20261208 | 250.675.200 | 2,51 | 16,8 | 14,6 |
| 20261209 | 145.391.616 | 2,94 | 15,7 | 13,4 |
| 20261210 | 250.675.200 | 2,12 | 16,5 | 14,6 |

Cada uno de estos saves se validó en 480 partidas sobre los mapas 42 a 46 frente a los seis modelos de Season 0.

## Requisitos de hardware

- GPU recomendada: NVIDIA con soporte CUDA 13 (instalación `marl-battlegrounds[training,cuda13]>=1.1.0`). El entrenamiento completo de 250 millones de transiciones está pensado para GPU.
- Inferencia y evaluación: las políticas son redes feedforward pequeñas; no se desglosa la VRAM exacta necesaria, no disponible en la información proporcionada.
- Despliegue: no se emplea vLLM, llama.cpp ni Ollama; el despliegue se realiza mediante la librería `marl-battlegrounds` (dependencia `pip install "marl-battlegrounds[training]>=1.1.0"`).
- Latencia y throughput: no disponibles. La throughput de entrenamiento está acotada por la ejecución en JAX del entorno y del learner.
- Almacenamiento: el repositorio ocupa 1,3 GB; los procesos de descarga y evaluación cargan un save cada vez desde su carpeta local.
- Descarga: Hugging Face limita el número de ficheros solicitados por ventana temporal; se recomienda descargar un único save (`allow_patterns` sobre `config.json` y la carpeta del save) en lugar del repositorio completo.

## Comparativa con modelos similares

| Modelo | Categoría | Algoritmo | Memoria | Comunicación entre agentes | Licencia |
|---|---|---|---|---|---|
| tdm-baselines-feedforward-ippo (MarL-BGs) | Baseline MARL Team Deathmatch | Feedforward IPPO | No (feedforward) | No | Apache 2.0 |
| Modelos de Season 0 (seis modelos del benchmark) | Baseline MARL previos | No disponible en detalle | No disponible | No disponible | No disponible (integrantes del benchmark) |
| Equipos guionizados previos (tres) | Baselines scripteado | Reglas / script | No aplica | No aplica | No disponible |

No se dispone en la información proporcionada de cifras comparativas cara a cara entre estos baselines; los equipos de Season 1 se evaluaron precisamente frente a los seis modelos de Season 0 y los tres equipos guionizados, pero los resultados de esa comparación no se incluyen en el material disponible.

## Limitaciones y advertencias

- Al ser políticas feedforward sin memoria, no conservan estado del episodio; su capacidad de planificación de varios pasos queda limitada a la información de la observación actual.
- Ejecución descentralizada sin mensajes entre compañeros: no hay coordinación explícita más allá de la emergida por entrenamiento compartido.
- No se libera el estado completo del entrenamiento (optimizador, crítico, mixer): no se puede reanudar una ejecución original; solo es posible iniciar una nueva a partir de los pesos del actor.
- Los equipos se cargan desde una ruta de carpeta, no por nombre; cargarlos como `AutoModel`-style no está soportado.
- Descargas: el repositorio contiene miles de archivos pequeños; Hugging Face limita el número de solicitudes en cinco minutos y la descarga debe hacerse save a save.
- Varianza entre semillas apreciable: los márgenes de puntos de los saves de Season 1 oscilan entre 1,71 y 3,24 por partida, y no todas las semillas llegan al paso máximo de 250 millones (p. ej., 145 millones en la semilla 20261209).
- La evaluación de la Season 1 estaba prevista para el 1 de enero de 2027; a la fecha de esta ficha el ranking oficial no está publicado en la información disponible.
- No se aplican restricciones de licencia comercial más allá de las obligaciones de la Apache 2.0 (atribución, inclusión del aviso de licencia y del texto de la licencia en redistribuciones).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-feedforward-ippo
- Repositorio GitHub MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Documentación de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de los experimentos de los diez runs: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Código base: https://github.com/instadeepai/Mava (Mava) y https://github.com/marlbenchmark/on-policy (MAPPO, ValueNorm)
- Artículo: arXiv:2610.14883
