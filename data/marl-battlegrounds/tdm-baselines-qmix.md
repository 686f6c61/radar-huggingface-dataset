# MARL-BattleGrounds/tdm-baselines-qmix

## Resumen

`tdm-baselines-qmix` es un repositorio de modelos de aprendizaje por refuerzo multiagente (MARL) publicados por el proyecto MARL-BattleGrounds. Contiene los diez equipos QMIX (uno por semilla de entrenamiento) que compitieron en la temporada 1 de Team Deathmatch dentro del benchmark MARL-BGs, un entorno acelerado en JAX donde dos equipos de cinco agentes, cada uno perteneciente a una de cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan entre sí.

El metodo subyacente es QMIX, un algoritmo de aprendizaje por refuerzo cooperativo con ejecucion descentralizada: cada agente decide su accion de forma independiente en el momento de la inferencia, sin mensajes entre companeros de equipo. Los diez modelos se entrenaron durante 250 millones de pasos de entorno cada uno, con tres semillas que convergieron en checkpoints ligeramente anteriores.

La relevancia actual del repositorio es doble: por un lado, sirve como linea base reproducible para investigacion en MARL sobre el benchmark MARL-BGs (asociado al preprint arXiv:2610.14883); por otro, sus checkpoints pueden usarse como oponentes, companeros de equipo o puntos de partida para nuevos entrenamientos en torneos y experimentos. En la tabla de la temporada 1, estos equipos ocupan las posiciones 3 a 9 de 9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QMIX (value decomposition multiagente sobre redes neuronales por agente; implementado en JAX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno de simulacion por ticks; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control para entorno de simulacion, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas por save (`seed-<seed>/step-<step>/`) con pesos y descripcion; formato de fichero concreto no disponible |
| Tamano del repositorio | 3,6 GB (524 saves, uno cada ~5 millones de pasos) |
| Ejecucion | Descentralizada (cada agente decide por separado) |
| Mensajes entre companeros | Ninguno |
| Semillas de entrenamiento | 10 (20261201 a 20261210) |
| Pasos de entrenamiento | Hasta 250.675.200 por semilla |
| Libreria | marl-battlegrounds >= 1.1.0 |

## Arquitectura y entrenamiento

QMIX es un metodo de aprendizaje por refuerzo cooperativo que aprende funciones de valor individuales por agente y las combina mediante una red mezcladora (mixer) monotona para aproximar la funcion de valor conjunta del equipo. En este repositorio, la implementacion del learner deriva de Mava (cada commit y cambio concreto esta documentado en `docs/method_sources.md`), y el codigo de entorno y evaluacion es JAX. La ejecucion es descentralizada: en inferencia cada agente decide su accion sin comunicacion con sus companeros.

El entrenamiento se realizo con 10 semillas independientes (20261201 a 20261210), cada una durante 250 millones de pasos de entorno, donde un paso equivale a un tick de juego. Los equipos se entrenaron contra si mismos y contra sus propios saves anteriores; los scripts de lanzamiento anaden 36 saves de los seis modelos de la temporada 0 y tres equipos scripted anteriores como oponentes de entrenamiento y validacion, identicos para las 10 semillas. No se selecciono un mejor save durante el entrenamiento: tras finalizar, los dos mejores saves y el ultimo de cada ejecucion jugaron 480 partidas adicionales en mapas de validacion 42 a 46 contra los seis modelos de temporada 0, y se eligio como save de temporada 1 el de mayor margen de puntos. El estado del optimizador no se publica, por lo que no es posible reanudar las ejecuciones originales; si es posible iniciar nuevos entrenamientos desde cualquier save.

## Capacidades

- Control multiagente cooperativo en Team Deathmatch: cinco agentes por equipo, uno por clase (Mage, Warrior, Hunter, Rogue y Priest).
- Ejecucion descentralizada: cada agente selecciona su accion de forma independiente en inferencia.
- Sin comunicacion entre companeros: no se intercambian mensajes durante la partida.
- Uso como oponente de entrenamiento o companero de equipo en el entorno MARL-BGs.
- Uso como inicializacion de pesos (`initial_actor`) para nuevos entrenamientos QMIX.
- Evaluacion reproducible mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`.
- No dispone de capacidades linguisticas, de vision, de generacion de texto ni de tool calling: es un modelo de politica para un entorno de simulacion.

## Casos de uso

- Linea base de investigacion en MARL: comparar nuevos algoritmos de descomposicion de valor o de comunicacion contra los diez equipos QMIX en el entorno `tdm-alpha-v2` con evaluaciones de 20 o mas episodios, aprovechando que los saves son reproducibles y estan indexados en `saves.csv` con digests de pesos.
- Oponente de entrenamiento en nuevos experimentos: cargar cualquier save como `training_opponents` para que un equipo en formacion se enfrente a politicas QMIX ya entrenadas, tal como hicieron los scripts del paper con los modelos de temporada 0.
- Companero de equipo en torneos: usar un save como `partner` en torneos de MARL-BGs, ya que la ruta de la carpeta del save funciona directamente como oponente o companero.
- Punto de partida para ajuste fino: configurar `training.tuned_config("qmix", seed=N, initial_actor=f"{folder}/{save}")` para iniciar una nueva ejecucion desde los pesos de un save concreto, reiniciando critico, mixer y estado del optimizador.
- Analisis de robustez y generalizacion: evaluar los diez saves en mapas de validacion (42 a 46) y medir la dispersion de margen de puntos entre semillas (de 0,91 a 4,59 puntos por partida) para estudiar la varianza del algoritmo.
- Estudio de composicion de equipos: sustituir agentes controlados por QMIX por politicas scripted o por otros metodos dentro del mismo equipo y medir el impacto en kills, muertes y margen de puntos por partida.
- Reproduccion de resultados del paper: regenerar la tabla de temporada 1 a partir de `runs.csv` y `saves.csv`, verificando los Elo publicados (de 1.045 a 1.304) y las metricas de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.), ya que se trata de un modelo de control. Si se proporcionan resultados de evaluacion del entorno, resumidos por semilla en la temporada 1:

| Semilla | Save de temporada 1 (pasos) | Margen de puntos | Kills | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,75 | 17,0 | 14,9 | 1.299 |
| 20261202 | 250.675.200 | 1,79 | 16,6 | 15,8 | 1.105 |
| 20261203 | 113.811.456 | 2,46 | 15,3 | 13,7 | 1.082 |
| 20261204 | 219.095.040 | 0,91 | 16,5 | 16,3 | 1.169 |
| 20261205 | 250.675.200 | 1,94 | 14,6 | 14,5 | 1.117 |
| 20261206 | 250.675.200 | 2,05 | 16,5 | 15,2 | 1.174 |
| 20261207 | 250.675.200 | 4,59 | 17,8 | 14,2 | 1.304 |
| 20261208 | 219.095.040 | 1,71 | 16,7 | 16,1 | 1.188 |
| 20261209 | 208.576.512 | 1,61 | 15,3 | 15,0 | 1.045 |
| 20261210 | 250.675.200 | 2,85 | 16,9 | 15,1 | 1.187 |

Las metricas de margen de puntos, kills y muertes son por partida y provienen de la validacion en `runs.csv`; el Elo proviene de la temporada 1. Globalmente, el metodo QMIX ocupa las posiciones 3 a 9 de 9 en la tabla de la temporada 1.

## Requisitos de hardware

- Inferencia: el repositorio pesa 3,6 GB repartido en 524 saves; el tamano de un save individual no se detalla, pero el ejemplo de uso descarga un unico save con `snapshot_download` y patrones `config.json` y `<save>/*`. La VRAM necesaria por save no esta indicada en la informacion disponible.
- Entrenamiento completo: 250 millones de pasos de entorno por ejecucion; la model card indica explicitamente que se use una GPU.
- GPU recomendadas: no disponible. La documentacion solo menciona la instalacion `marl-battlegrounds[training,cuda13]` para GPU NVIDIA, sin listar modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no disponible si cabe en GPU de consumo; el caracter acelerado en JAX del benchmark sugiere que el entrenamiento es viable en GPU, pero no se aportan cifras.
- Despliegue: no aplica servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama; la carga se realiza con `training.load_system(ruta_del_save)` dentro de la libreria `marl-battlegrounds >= 1.1.0` (extra `training`, opcionalmente `cuda13`).
- Latencia y throughput: no disponibles.
- Advertencia operativa: descargar un save cada vez, porque el repositorio tiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en ventanas de cinco minutos.

## Comparativa con modelos similares

La informacion disponible no incluye resultados de otros metodos del benchmark (por ejemplo, los seis modelos de la temporada 0 se mencionan como oponentes, pero sin metricas), por lo que la comparativa con alternativas equivalentes no esta disponible. Como referencia interna del propio metodo:

| Modelo | Metodo | Semillas | Pasos maximos | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-baselines-qmix (este) | QMIX | 10 | 250.675.200 | Descentralizada, sin mensajes | Apache 2.0 | Hugging Face (24 descargas) |
| Modelos de temporada 0 (seis) | no disponible | no disponible | no disponible | no disponible | no disponible | Enlazados en `docs/released_models.md` |
| Equipos scripted (tres) | Scripted | no aplica | no aplica | no disponible | no disponible | Incluidos en el entorno MARL-BGs |

## Limitaciones y advertencias

- Rendimiento moderado en la liga: los equipos QMIX ocupan las posiciones 3 a 9 de 9, con Elo entre 1.045 y 1.304 y margen de puntos por partida entre 0,91 y 4,59.
- Alta varianza entre semillas: el margen de puntos varia en un factor de cinco entre la mejor (4,59) y la peor (0,91) semilla, lo que desaconseja usar una unica semilla como representativa del metodo.
- Sin comunicacion entre agentes: los companeros no intercambian mensajes, lo que limita la coordinacion en tacticas que requieran informacion compartida.
- Ejecucion descentralizada: las acciones se deciden por agente sin coordinacion central en inferencia, con la posible perdida de rendimiento frente a politicas centralizadas.
- No se publica estado de entrenamiento (optimizador, critico, mixer): no es posible continuar las ejecuciones originales, solo iniciar nuevas desde los pesos.
- Tamano del repositorio y numero de ficheros: 3,6 GB en miles de ficheros pequenos; las descargas masivas pueden chocar con los limites de peticiones de Hugging Face.
- Sin capacidades fuera del entorno: no es un modelo de lenguaje ni multimodal; no debe emplearse para tareas de texto, codigo, vision o tool calling.
- Sesgos y alucinacion: no aplican en el sentido habitual, pero las politicas estan sesgadas hacia las dinamicas, mapas y clases del entorno Team Deathmatch de MARL-BGs; su comportamiento fuera de `tdm-alpha-v2` y de los mapas de validacion 42 a 46 no esta caracterizado.
- Licencia Apache 2.0: permite uso comercial, pero el codigo del learner deriva de Mava y el entorno de MARL-BGs; conviene revisar `docs/method_sources.md` para los commits, licencias y cambios exactos antes de redistribuir.
- Los modelos se entrenaron contra un conjunto fijo de oponentes (36 saves de temporada 0 y tres equipos scripted); el rendimiento frente a politicas no vistas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-qmix
- Resultados de la temporada 1 (dataset): https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de metodos (commits y licencias): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos del paper (baselines TDM): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Web del benchmark y reglas de la clasificacion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (base del learner): https://github.com/instadeepai/Mava
- Preprint asociado: arXiv:2610.14883 (sin URL directa proporcionada)
