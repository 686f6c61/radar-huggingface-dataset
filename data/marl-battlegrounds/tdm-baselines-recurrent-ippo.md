# MARL-BattleGrounds/tdm-baselines-recurrent-ippo

## Resumen

`tdm-baselines-recurrent-ippo` es un paquete de diez politicas entrenadas con Recurrent IPPO (Independent PPO con politica recurrente) para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno de aprendizaje por refuerzo multiagente escrito en JAX donde dos equipos de cinco agentes heterogeneos (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. Lo publica el grupo MARL-BattleGrounds, vinculado a la Universidad de Edimburgo, como parte de un conjunto de referencia de ocho metodos MARL entrenados diez veces cada uno.

Cada run se entreno durante 250.675.200 pasos de entorno (un paso equivale a un tick de juego) con semillas 20261201 a 20261210, y el repositorio almacena 527 checkpoints en total: el checkpoint elegido por run, el ultimo y aproximadamente uno cada cinco millones de pasos. La ejecucion es descentralizada (cada agente decide por separado) y sin mensajes entre companeros de equipo.

El interes practico del repositorio es doble: sirve como linea base reproducible para comparar algoritmos MARL en un entorno competitivo heterogeneo, y permite evaluar directamente agentes entrenados contra equipos scripted integrados en la libreria (como TDM-Alpha) mediante el paquete `marl-battlegrounds`. No es un modelo de lenguaje: es un conjunto de pesos de redes neuronales para control de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica recurrente (Recurrent IPPO) sobre redes neuronales implementadas en JAX; arquitectura exacta de la red no disponible |
| Parametros totales | No disponible (pesos de 10 politicas, repositorio de 1,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (observaciones por tick de entorno; longitud de secuencia recurrente no disponible) |
| Tipos de cuantizacion | No disponible (pesos en formato nativo de la libreria `marl-battlegrounds`) |
| Idiomas soportados | No aplica (modelo de control de agentes, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo de `marl-battlegrounds` (carpetas `seed-<seed>/step-<step>/` con pesos y descripcion; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El metodo es Recurrent IPPO: PPO independiente por agente con una politica recurrente que mantiene estado interno a lo largo de los ticks de la partida. El codigo del learner esta adaptado de Mava (InstaDeep) e incorpora ValueNorm procedente del codigo oficial de MAPPO (marlbenchmark/on-policy); el repositorio de MARL-BattleGrounds documenta los commits exactos, licencias y cambios realizados. La ejecucion es descentralizada y sin comunicacion entre companeros de equipo, lo que convierte a esta linea base en una referencia de un regimen de coordinacion minimo.

Se entrenaron diez runs con semillas 20261201 a 20261210, cada uno de 250.675.200 pasos de entorno. Tras el entrenamiento, los dos mejores checkpoints de cada run y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46 frente a los seis modelos de la temporada 0; el checkpoint elegido es el de mayor margen de puntos en esa validacion. El repositorio incluye `saves.csv` (una fila por checkpoint con semilla, paso, carpeta, si es el elegido y un digest de los pesos) y `runs.csv` (resultados agregados por run). No se incluyen el optimizador ni el critico.

## Capacidades

- Control descentralizado de equipos de cinco agentes heterogeneos (Mage, Warrior, Hunter, Rogue y Priest) en Team Deathmatch.
- Politica recurrente: integra informacion temporal a lo largo de los ticks sin necesidad de historial explicito.
- Ejecucion sin mensajes entre companeros: cada agente actua solo con su observacion y su estado recurrente.
- Evaluacion directa contra equipos scripted integrados (por ejemplo, TDM-Alpha) y contra los seis modelos de la temporada 0.
- Carga e inferencia mediante la libreria `marl-battlegrounds` con `training.load_system` y `marl_bgs.evaluate`.
- Soporte de GPU NVIDIA mediante el extra `cuda13` de la libreria; ejecucion en CPU no documentada.
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling.

## Casos de uso

- Linea base reproducible para investigacion MARL: cargar cualquiera de los diez checkpoints y comparar un metodo nuevo contra el en el mismo entorno, mapas y numero de partidas, usando `marl_bgs.evaluate` con `num_episodes` configurable.
- Estudio de coordinacion sin comunicacion: estos equipos sirven como referencia de rendimiento cuando no hay mensajes entre companeros, lo que permite medir la ganancia aportada por metodos con comunicacion.
- Analisis de robustez entre semillas: los diez runs permiten cuantificar la varianza del algoritmo (margen de puntos entre 2,54 y 4,95 en validacion) y estudiar sensibilidad a la inicializacion.
- Evaluacion de curricula y checkpoints intermedios: con 527 checkpoints espaciados cada cinco millones de pasos se pueden trazar curvas de aprendizaje y detectar regresiones tardias.
- Desarrollo de agentes scripted o heuristicos: TDM-Alpha y los modelos de la temporada 0 actuan como rivales fijos para validar nuevas heuristicas antes de entrenar.
- Benchmarking de infraestructura de entrenamiento en JAX: el coste de 250 millones de pasos por run en diez semillas sirve para medir throughput de hardware y comparar configuraciones de aceleracion.
- Docencia en aprendizaje por refuerzo multiagente: entorno con roles heterogeneos y recompensas por equipo, con codigo de learner abierto y resultados de referencia publicados.

## Benchmarks y rendimiento

Resultados de los checkpoints elegidos en 480 partidas de validacion (mapas 42 a 46) contra los seis modelos de la temporada 0. Las cifras son por partida, promediadas sobre mapas y rivales; una baja otorga 1 punto, o 2 si el enemigo cae en la Red Zone junto a su borde de aparicion.

| Semilla | Paso elegido | Margen de puntos | Bajas | Muertes |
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

No se han publicado en la informacion disponible resultados de benchmarks frente a los otros siete metodos del estudio; la comparativa completa figura en el paper arXiv:2610.14883 y en la tabla de clasificacion de marlbattlegrounds.com.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,6 GB, pero corresponde a 527 checkpoints de diez politicas; el tamano de un checkpoint individual no se indica.
- GPU recomendadas: no disponible. La libreria ofrece un extra `cuda13` para GPU NVIDIA, sin lista de modelos soportados.
- Ejecucion en GPU de consumo: no confirmada en la documentacion; el entorno es JAX-nativo y las politicas son pequenas en comparacion con modelos de lenguaje, pero no hay cifras publicadas.
- Opciones de despliegue: paquete `marl-battlegrounds[training]` (o `[training,cuda13]` para NVIDIA) con `training.load_system` y `marl_bgs.evaluate`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se documenta el coste de entrenamiento (250.675.200 pasos de entorno por run, diez runs) pero no el rendimiento de inferencia.
- Nota operativa: descargar un equipo cada vez con `allow_patterns`; el repositorio contiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en cinco minutos.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre los otros siete metodos MARL entrenados en el mismo estudio (sus repositorios existen, uno por metodo, pero no se detallan nombres, resultados ni tamanos). Como referencia interna de la misma categoria, los seis modelos de la temporada 0 actuan como rivales en la validacion, pero no se publican sus cifras en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tdm-baselines-recurrent-ippo | No disponible | No aplica | Margen 2,54-4,95 en 480 partidas | Apache-2.0 | Hugging Face, repo 1,6 GB |
| Otros metodos del estudio (7) | No disponible | No disponible | No disponible | No disponible | Repositorios separados, no detallados |
| Modelos temporada 0 (6) | No disponible | No disponible | No disponible (usados como rivales) | No disponible | Listados en docs/released_models.md |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no genera codigo y no admite instrucciones en lenguaje natural. Cualquier uso fuera del entorno MARL-BattleGrounds requiere reentrenamiento.
- Los pesos son especificos del benchmark: las observaciones, acciones y recompensas estan ligadas a MARL-BGs y a las reglas de Team Deathmatch (incluida la Red Zone).
- Ejecucion descentralizada y sin mensajes entre companeros: el rendimiento depende de la coordinacion implicita aprendida y no de comunicacion explicita.
- Varianza entre semillas apreciable: el margen de puntos en validacion oscila entre 2,54 y 4,95, y el checkpoint elegido varia entre 198.033.408 y 250.675.200 pasos.
- Los checkpoints se seleccionan maximizando el margen en los mapas 42 a 46, por lo que pueden estar sobreajustados a esos mapas de validacion.
- El repositorio no incluye optimizador ni critico: no permite reanudar el entrenamiento, solo inferencia y evaluacion.
- La licencia Apache-2.0 permite uso comercial y modificacion, pero el codigo del learner deriva de Mava y del codigo oficial de MAPPO, cuyas condiciones se documentan en method_sources.md y conviene revisar antes de redistribuir.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no son aplicables a un modelo de control; el riesgo relevante es el rendimiento fuera de la distribucion de mapas y rivales de entrenamiento.
- Descarga operativamente fragil: miles de ficheros pequenos y limites de peticiones de Hugging Face obligan a descargar checkpoint a checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-recurrent-ippo
- Paper (arXiv): https://arxiv.org/abs/2610.14883
- Codigo del benchmark MARL-BattleGrounds: https://github.com/arm-2-lab/MARL-BattleGrounds
- Clasificacion y reglas de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes de los metodos (commits, licencias, cambios): https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Modelos de la temporada 0: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Contacto: t.hawili@sms.ed.ac.uk
