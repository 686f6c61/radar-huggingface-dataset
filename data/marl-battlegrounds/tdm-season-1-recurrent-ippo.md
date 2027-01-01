# MARL-BattleGrounds/tdm-season-1-recurrent-ippo

## Resumen
`MARL-BattleGrounds/tdm-season-1-recurrent-ippo` es un conjunto de agentes de aprendizaje por refuerzo multiagente (MARL) entrenados con Recurrent IPPO para el modo Team Deathmatch de MARL-BattleGrounds (MARL-BGs), un banco de pruebas en JAX en el que dos equipos de cinco agentes, repartidos entre cinco clases especializadas (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan. Lo publica la organizacion MARL-BattleGrounds y el repositorio contiene los 10 equipos, uno por semilla, que disputaron la temporada 1.

El modelo resuelve el problema de control descentralizado por agente en un entorno multijugador por equipos: cada agente decide de forma independiente y sin mensajes entre companeros, lo que lo hace adecuado como linea base reproducible y como oponente o companero de entrenamiento para experimentos MARL. La relevancia actual radica en que se acompanan los codigos de entrenamiento, las tablas de resultados y 527 puntos de control, permitiendo reproducir y continuar experimentos en un entorno de alto rendimiento escrito en JAX.

No es un modelo de lenguaje: no procesa ni genera texto. Su "contexto" es la observacion local del entorno y su salida son acciones de juego; los datos de arquitectura de red, numero de parametros o ventana de contexto no se detallan en la informacion disponible. El repositorio ocupa aproximadamente 1,6 GB repartidos en miles de ficheros pequenos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica recurrente (Recurrent IPPO) por agente; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (observacion local del entorno, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de punto de control de la libreria `marl-battlegrounds` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
El metodo es Recurrent IPPO: aprendizaje por refuerzo multiagente con politica independiente por agente (Independent PPO) y memoria recurrente. La ejecucion es descentralizada, de modo que cada agente decide por separado y no existe intercambio de mensajes entre companeros de equipo. El codigo del learner deriva de Mava (InstaDeep) e incorpora ValueNorm procedente del codigo oficial de MAPPO; el repositorio de origen documenta los commits, licencias y cambios exactos.

El entrenamiento se realizo con 10 semillas (20261201 a 20261210), una ejecucion por semilla, de 250 millones de transiciones de entorno (pasos) cada una, con guardados aproximadamente cada 5 millones de pasos hasta la iteracion 250.675.200. Se liberan 527 puntos de control en total. En las ejecuciones de referencia, el equipo se entrena contra si mismo y contra sus propios guardados anteriores, y los oponentes de validacion y entrenamiento se anaden mediante los ficheros de lanzamiento: 36 guardados de los seis modelos de la temporada 0 y tres equipos scripted previos. El estado de entrenamiento (critico, mixer, optimizador) no se publica, por lo que no es posible reanudar las ejecuciones originales, aunque si iniciar nuevas a partir de cualquier guardado.

## Capacidades
- Control descentralizado de agentes: cada uno de los cinco agentes del equipo selecciona acciones a partir de su observacion local, sin coordinacion por mensajes.
- Juego en equipo en el modo Team Deathmatch: coordinacion implicita entre clases especializadas (Mage, Warrior, Hunter, Rogue y Priest).
- Memoria recurrente: la politica mantiene estado interno a lo largo del episodio para integrar observaciones pasadas.
- Uso como oponente o companero de entrenamiento en MARL-BattleGrounds y en torneos.
- Inicializacion de nuevos entrenamientos: se puede cargar un guardado como `initial_actor` y entrenar un nuevo equipo con pesos iniciales derivados.
- Evaluacion integrada mediante `marl_bgs.evaluate` sobre entornos como `tdm-alpha-v2`.
- No soporta tool calling, function calling, generacion de texto, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso
- Linea base reproducible para investigacion MARL: el equipo se carga con `training.load_system` y se evalua sobre el entorno `tdm-alpha-v2` con un numero fijo de episodios, lo que permite comparar metodos de forma controlada contra un IPPO recurrente conocido.
- Generacion de oponentes para entrenamiento adversarial: el directorio de un guardado se pasa como oponente de entrenamiento o como parte de los torneos, de modo que un equipo nuevo se enfrente a politicas ya entrenadas.
- Aprendizaje por imitacion o ajuste fino mediante inicializacion: `training.tuned_config("ippo", seed=1, initial_actor=f"{folder}/{save}")` arranca con los pesos de la politica del guardado elegido, reiniciando el critico, el mixer y el optimizador.
- Estudio de la coordinacion sin comunicacion: al estar definido como descentralizado y sin mensajes, sirve para medir hasta que punto emerge coordinacion implicita entre cinco clases distintas.
- Analisis de curvas de aprendizaje y estabilidad: los 527 guardados, espaciados cada ~5 millones de pasos, permiten estudiar la evolucion de la recompensa y del rendimiento frente a oponentes fijos.
- Benchmark de rendimiento de infraestructura JAX: al ser un entorno rapido en JAX, permite medir throughput de entrenamiento y de evaluacion en GPU NVIDIA o en CPU.
- Reproduccion de experimentos del articulo arXiv:2610.14883: los ficheros de lanzamiento de las 10 semillas fijan los oponentes de validacion y entrenamiento para replicar la configuracion del paper.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (no existen MMLU, HumanEval ni GSM8K para este modelo). Los unicos datos de rendimiento son las metricas de validacion y Elo de la temporada 1 por semilla:

| Semilla | Guardado temporada 1 | Margen de puntos | Bajas | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,96 | 17,2 | 14,0 | 1.148 |
| 20261202 | 240.156.672 | 4,11 | 16,8 | 13,8 | 1.006 |
| 20261203 | 208.568.320 | 4,10 | 17,0 | 13,3 | 1.193 |
| 20261204 | 250.675.200 | 4,95 | 18,0 | 13,4 | 1.348 |
| 20261205 | 208.568.320 | 3,64 | 16,7 | 13,5 | 1.097 |
| 20261206 | 250.675.200 | 2,54 | 16,9 | 14,4 | 1.152 |
| 20261207 | 240.156.672 | 3,90 | 17,4 | 13,4 | 1.272 |
| 20261208 | 198.033.408 | 3,47 | 16,5 | 12,9 | 1.055 |
| 20261209 | 219.103.232 | 3,92 | 17,1 | 14,0 | 1.127 |
| 20261210 | 219.103.232 | 3,89 | 17,3 | 13,5 | 1.232 |

Margen de puntos, bajas y muertes son valores por partida procedentes de la validacion dentro de cada ejecucion; el Elo proviene de la temporada 1. Tras el entrenamiento, los dos mejores guardados de cada ejecucion y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46 contra los seis modelos de la temporada 0. En la tabla de la temporada 1 el metodo ocupa las posiciones 3 a 9 de 9.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,6 GB en total, pero corresponde a 527 guardados, no a un unico modelo cargado.
- GPU recomendadas: NVIDIA con soporte CUDA mediante la extra `marl-battlegrounds[training,cuda13]>=1.1.0`; el entrenamiento completo de 250 millones de pasos requiere GPU. No se especifican modelos concretos (A100, H100, RTX 4090).
- Ejecucion en CPU: el entorno esta escrito en JAX y se puede instalar la extra `marl-battlegrounds[training]>=1.1.0` sin CUDA, aunque el rendimiento no se detalla.
- Capacidad en GPU de consumo: no disponible. En el caso de la pela de inferencia de una politica de 5 agentes, el peso por guardado es pequeno frente a los 1,6 GB totales, pero no se publican cifras por guardado.
- Opciones de despliegue: carga como carpeta mediante `training.load_system` y evaluacion con `marl_bgs.evaluate`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. No se publican cifras de pasos por segundo ni de tiempo por episodio.
- Nota de descarga: conviene descargar un guardado cada vez con `allow_patterns`, porque el repositorio contiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones por minuto.

## Comparativa con modelos similares
En la temporada 1, Recurrent IPPO compitio contra otros metodos del banco de pruebas MARL-BattleGrounds y quedo en las posiciones 3 a 9 de 9. La informacion disponible no incluye el detalle de los otros metodos ni sus hiperparametros, por lo que la comparativa se limita a lo publicado:

| Modelo | Metodo | Ejecucion | Mensajes entre companeros | Posicion temporada 1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-season-1-recurrent-ippo | Recurrent IPPO | Descentralizada | No | 3 a 9 de 9 | Apache 2.0 | Hugging Face, repo de 1,6 GB con 527 guardados |
| Modelos de la temporada 0 (seis) | No disponible | No disponible | No disponible | No disponible | No disponible | Referenciados en la guia de modelos liberados |
| Equipos scripted previos (tres) | Scripted | No disponible | No disponible | No disponible | No disponible | Incluidos en el entorno |
| Otros metodos de la temporada 1 | No disponible | No disponible | No disponible | 1 a 9 de 9 | No disponible | Tabla de resultados de la temporada 1 |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no admite prompts de texto, generacion ni razonamiento simbolico general; cualquier uso de esas funciones no aplica.
- Sesgos conocidos: no se documentan sesgos explicitos, pero el comportamiento esta acotado al dominio del simulador Team Deathmatch y a las cinco clases del juego; fuera de ese entorno no es transferible sin reentrenar.
- Riesgo de alucinacion: no aplica en el sentido de texto; sin embargo, las politicas pueden presentar comportamientos aberrantes o poco robustos frente a oponentes no vistos durante el entrenamiento.
- Sin comunicacion entre companeros: al ser totalmente descentralizado y sin mensajes, la coordinacion es implicita y puede ser fragil frente a cambios de composicion de equipo o de mapas.
- Estado de entrenamiento no liberado: no se puede reanudar una ejecucion original; solo iniciar una nueva a partir de los pesos de un guardado.
- Los 10 equipos no son un unico modelo: hay que elegir una semilla y un paso concretos; el rendimiento varia de forma notable entre semillas (por ejemplo, margen de puntos entre 2,54 y 4,95).
- Guardados parciales: existen 527 guardados, pero solo 10 estan marcados como guardado de temporada 1 en `saves.csv`; usar otros requiere comprobar el fichero de indice.
- Despliegue en produccion: requiere el entorno `marl-battlegrounds` como dependencia, lo que impide servirlo como API de inferencia generica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar que las dependencias del codigo learner (Mava, MAPPO) mantengan condiciones compatibles segun la documentacion de fuentes del proyecto.
- Descargas restringidas: el gran numero de ficheros pequenos puede provocar errores de limite de peticiones en Hugging Face si se descarga el repositorio completo de una vez.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-recurrent-ippo
- Dataset de resultados de la temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Repositorio del entorno: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Ficheros de lanzamiento de los experimentos: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Articulo: arXiv:2610.14883
