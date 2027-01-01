# MARL-BattleGrounds/tdm-baselines-feedforward-ippo

## Resumen

`tdm-baselines-feedforward-ippo` es un conjunto de políticas de reinforcement learning multiagente (MARL) publicadas por el proyecto MARL-BattleGrounds para el modo Team Deathmatch (TDM) de su benchmark en JAX. Cada política controla un equipo de cinco agentes, uno por clase especialista (Mage, Warrior, Hunter, Rogue y Priest), y fue entrenada con Feedforward IPPO (`ff_ippo`), una variante independiente de PPO con redes feedforward y ejecución descentralizada sin mensajes entre compañeros.

El repositorio reúne diez ejecuciones correspondientes a diez semillas (de 20261201 a 20261210), con 525 checkpoints por ejecución desde el paso 0 hasta 250.675.200 transiciones de entorno. Las políticas se publican como baseline de referencia para la Season 1 del benchmark y para permitir entrenar contra ellas o reanudar nuevos entrenamientos a partir de sus pesos.

Es relevante para investigadores en MARL porque ofrece checkpoints completos y reproducibles sobre un entorno con equipos heterogéneos y clases especializadas, con una implementación derivada de Mava y del código oficial de MAPPO. Los resultados de la Season 1 sitúan a estas políticas entre los puestos 3 y 9 de 9 en la tabla publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes feedforward independientes por agente con PPO (IPPO descentralizado); no es un LLM Transformer |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; el modelo actúa sobre observaciones por tick del entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (políticas de control, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explícitamente; checkpoints por carpeta `seed-<seed>/step-<step>/` con pesos y descripción; digest de pesos en `saves.csv` |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Pipeline | reinforcement-learning |
| Librería | marl-battlegrounds |
| Tamaño del repositorio | 1.3 GB |
| Entorno | MARL-BattleGrounds, modo Team Deathmatch (TDM) |
| Número de semillas | 10 (20261201 a 20261210) |
| Checkpoints publicados | 525 (cada ~5 millones de pasos, de 0 a 250.675.200) |
| Descargas | 23 |
| Likes | 0 |

## Arquitectura y entrenamiento

La política sigue el algoritmo Feedforward IPPO: PPO independiente por agente sobre observaciones y recompensas individuales, sin crítico centralizado compartido y con redes exclusivamente feedforward. La ejecución es descentralizada, es decir, cada agente decide por separado y no se intercambian mensajes entre compañeros de equipo. El código del learner se adapta de Mava e incorpora ValueNorm procedente del código oficial de MAPPO (repositorio on-policy de marlbenchmark). Los commits, licencias y cambios concretos están documentados en `docs/method_sources.md` del repositorio del benchmark.

El entrenamiento cubre 250 millones de pasos de juego por semilla (250.675.200 transiciones; un paso equivale a un tick de entorno). En las ejecuciones del paper se entrenó contra sí mismo y contra sus propios checkpoints anteriores, sin selección de mejor checkpoint mediante validación, salvo que se configure `validation_opponents`. Los scripts de lanzamiento añaden como oponentes de entrenamiento y validación 36 checkpoints de los seis modelos de la Season 0 y los tres equipos scripted previos. Como referencia de validación, los dos mejores checkpoints de cada ejecución y el último jugaron 480 partidas adicionales en los mapas de validación 42 a 46 contra dichos modelos de la Season 0. El estado del optimizador, el crítico y el mixer no se publican, por lo que no es posible reanudar las ejecuciones originales.

## Capacidades

- Control multiagente descentralizado de equipos de cinco agentes en el modo Team Deathmatch del benchmark MARL-BattleGrounds.
- Especialización por clase: el equipo cubre las clases Mage, Warrior, Hunter, Rogue y Priest.
- Toma de decisiones por tick de entorno a partir de observaciones locales por agente.
- Comportamiento de combate por equipos en partidas de cinco contra cinco sin comunicación explícita entre compañeros.
- Compatibilidad como oponente o compañero de entrenamiento y como participante en torneos del benchmark.
- Reevaluación directa con `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`.
- Inicialización de nuevos entrenamientos del learner `ff_ippo` a partir de pesos publicados (`training.tuned_config(..., initial_actor=...)`).
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes de razonamiento multi-paso: no es un modelo generativo de texto.

## Casos de uso

- Investigación en MARL con equipos heterogéneos: usar las diez semillas como baseline reproducible de IPPO feedforward sobre un benchmark JAX rápido con cinco clases especialistas.
- Entrenamiento con currículo de oponentes: cargar checkpoints concretos (por ejemplo `seed-20261206/step-250_675_200`) como oponentes fijos en `validation_opponents` o `training_opponents` para medir la mejora de nuevos métodos frente a una referencia estable.
- Calentamiento de nuevas políticas: reanudar un entrenamiento `ff_ippo` nuevo desde los pesos de un checkpoint publicado con `initial_actor`, descartando crítico, mixer y estado del optimizador.
- Benchmarking de algoritmos de MARL: comparar métodos propios (MAPPO, QMIX, VDN, arquitecturas con memoria o comunicación) contra estas diez ejecuciones en el mismo `tdm-alpha-v2` y el mismo número de episodios.
- Estudios de robustez y generalización: evaluar los checkpoints en los mapas de validación 42 a 46 y con otros oponentes para analizar la varianza entre semillas y la degradación de rendimiento.
- Análisis de comportamiento por clase: inspeccionar las trayectorias de los cinco agentes para caracterizar el uso de habilidades y la coordinación implícita sin mensajes entre compañeros.
- Docencia y formación: servir como ejemplo ejecutable de IPPO en JAX con instalación reproducible (`pip install "marl-battlegrounds[training]>=1.1.0"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible: no aplica a políticas de control. Los datos publicados son de validación y Elo en la Season 1:

| Semilla | Checkpoint Season 1 (paso) | Margen de puntos | Kills | Deaths | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 176.979.968 | 1,71 | 15,3 | 13,6 | 1.028 |
| 20261202 | 187.514.880 | 2,52 | 15,7 | 13,3 | 1.011 |
| 20261203 | 250.675.200 | 2,65 | 16,6 | 13,9 | 1.196 |
| 20261204 | 250.675.200 | 2,90 | 17,1 | 14,0 | 1.197 |
| 20261205 | 240.156.672 | 2,02 | 16,0 | 14,2 | 1.194 |
| 20261206 | 250.675.200 | 3,24 | 17,0 | 14,1 | 1.197 |
| 20261207 | 240.156.672 | 2,69 | 16,7 | 14,3 | 1.171 |
| 20261208 | 250.675.200 | 2,51 | 16,8 | 14,6 | 1.155 |
| 20261209 | 145.391.616 | 2,94 | 15,7 | 13,4 | 954 |
| 20261210 | 250.675.200 | 2,12 | 16,5 | 14,6 | 1.208 |

En la tabla de la Season 1 el conjunto ocupa los puestos 3 a 9 de 9. Los valores de margen de puntos, kills y deaths proceden de validación y son por partida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,3 GB en su totalidad y cada checkpoint se descarga por separado, por lo que el peso de un checkpoint individual es una fracción de ese total.
- GPU recomendadas: el benchmark se ejecuta en JAX y ofrece la variante de instalación `marl-battlegrounds[training,cuda13]>=1.1.0` para GPU NVIDIA; no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible como dato explícito; el autor indica únicamente que para el entrenamiento completo de 250 millones de pasos hay que usar una GPU.
- Opciones de despliegue: no es desplegable con vLLM, llama.cpp, Ollama ni TGI; se carga con la librería `marl-battlegrounds` mediante `training.load_system(f"{folder}/{save}")` a partir de una carpeta local.
- Latencia y throughput estimados: no disponibles. El autor advierte de que la descarga debe hacerse checkpoint a checkpoint porque el repositorio contiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos.
- Instalación mínima: `pip install "marl-battlegrounds[training]>=1.1.0"`; para entrenamiento desde shell con Hydra, `pip install "marl-battlegrounds[training,hydra]>=1.1.0"`.

## Comparativa con modelos similares

| Modelo | Método | Agentes / ejecución | Mensajes entre compañeros | Checkpoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-baselines-feedforward-ippo (este) | Feedforward IPPO | 5 agentes, descentralizado | No | 525 (10 semillas) | Apache-2.0 | Hub de Hugging Face, 23 descargas |
| Modelos Season 0 de MARL-BattleGrounds | No disponible en la información | Equipos TDM | No disponible | 36 checkpoints citados como oponentes | No disponible | Repositorio `docs/released_models.md` del proyecto |
| Equipos scripted previos | Reglas programadas | Equipos TDM | No disponible | 3 equipos | No disponible | Incluidos en el benchmark |
| TDM Season 1 completo (tabla de resultados) | Varios métodos | Equipos TDM | No disponible | No disponible | No disponible | Dataset `MARL-BattleGrounds/tdm-season-1-results` |

Como referencia externa, la implementación del learner se apoya en Mava (InstaDeep) y en el código oficial de MAPPO, ambos de código abierto; no se dispone en la información proporcionada de cifras comparativas de rendimiento frente a otros métodos de la Season 1.

## Limitaciones y advertencias

- Solo se publican pesos de la política: el crítico, el mixer, el estado del optimizador y demás estado de entrenamiento no están incluidos, de modo que las ejecuciones originales no pueden reanudarse; solo cabe iniciar ejecuciones nuevas desde un checkpoint.
- No hay mensajes entre compañeros y la ejecución es descentralizada, lo que limita la coordinación explícita del equipo frente a métodos con comunicación.
- La carga debe hacerse por carpeta y checkpoint individual: el repositorio contiene miles de ficheros pequeños y se puede superar el límite de peticiones de Hugging Face si se intenta descargar todo de golpe.
- La política está especializada en el entorno TDM de MARL-BattleGrounds con las reglas y clases del benchmark (`tdm-alpha-v2`); no se garantiza su transferencia a otros entornos ni a variantes de reglas no documentadas.
- Sesgos conocidos: no disponibles como dato explícito; la varianza entre semillas es observable en los resultados (Elo de 954 a 1.208; margen de puntos de 1,71 a 3,24), por lo que conviene evaluar varias semillas antes de extraer conclusiones.
- Riesgo de sobreajuste a los oponentes de entrenamiento: las ejecuciones se entrenaron contra sí mismas y contra checkpoints propios y de la Season 0; el rendimiento frente a políticas nuevas o humanas no está medido en la información disponible.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero las dependencias (Mava, código de MAPPO, librería `marl-battlegrounds`) tienen sus propias licencias que deben revisarse en `docs/method_sources.md`.
- Advertencia de madurez: el repositorio tiene 23 descargas y 0 likes en el momento de la consulta, y las políticas ocupan los puestos 3 a 9 de 9 en la Season 1; son baselines de referencia, no políticas de mejor rendimiento.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento simbólico, tool calling ni capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-feedforward-ippo
- Repositorio del benchmark MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Documentación de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos (commits, licencias y cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos del paper (tdm_baselines): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Dataset de resultados de la Season 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Web del benchmark y reglas de la clasificación: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Paper referenciado (arXiv:2610.14883): https://arxiv.org/abs/2610.14883
