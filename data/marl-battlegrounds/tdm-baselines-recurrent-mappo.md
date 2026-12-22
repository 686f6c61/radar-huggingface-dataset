# MARL-BattleGrounds/tdm-baselines-recurrent-mappo

## Resumen

`tdm-baselines-recurrent-mappo` es un conjunto de diez politicas entrenadas con Recurrent MAPPO (Multi-Agent PPO con memoria recurrente) para MARL-BattleGrounds, un benchmark nativo de JAX para aprendizaje por refuerzo multiagente competitivo y heterogeneo. Lo publica el grupo MARL-BattleGrounds (autores del paper arXiv:2610.14883), y no es un modelo de lenguaje: es una baseline de control multiagente para el modo Team Deathmatch, donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan.

Cada run se entreno durante 250.675.200 pasos de entorno (transiciones de un tick de juego) con semillas 20261201 a 20261210, y el repositorio incluye 527 checkpoints: el save elegido por run, el ultimo save y uno aproximadamente cada 5 millones de pasos. La ejecucion es descentralizada (cada agente decide por separado) y sin mensajes entre companeros de equipo. El repositorio ocupa 1,6 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia es doble: sirve como referencia reproducible (diez semillas, criterio de seleccion de checkpoint explicito y evaluacion sobre mapas de validacion 42 a 46) y como punto de partida para investigacion en MARL, ya que el codigo de aprendizaje deriva de Mava con ValueNorm del repositorio oficial de MAPPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal recurrente por agente (Recurrent MAPPO), ejecucion descentralizada sin mensajes entre companeros |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (memoria recurrente; no se especifica horizonte) |
| Tipos de cuantizacion | no disponible (pesos de redes neuronales en el formato nativo de la libreria) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | formato nativo de `marl-battlegrounds` (carpetas `seed-<seed>/step-<step>/` con pesos y descripcion) |

## Arquitectura y entrenamiento

La politica sigue el algoritmo MAPPO en su variante recurrente: cada agente dispone de una red con componente recurrente que le permite integrar informacion temporal a lo largo de la partida, y actua de forma descentralizada sin intercambio de mensajes con sus companeros. El entrenamiento es centralizado en el sentido clasico de MAPPO (critico compartido durante el aprendizaje, ejecucion distribuida en inferencia), con ValueNorm tomado del codigo oficial de MAPPO y el bucle de aprendizaje adaptado de Mava. El repositorio no incluye el optimizador ni el critico, solo los pesos de las politicas.

Se entrenaron diez runs independientes, con semillas 20261201 a 20261210, de 250.675.200 pasos de entorno cada una. Tras el entrenamiento, los dos mejores saves de cada run y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46 frente a los seis modelos de la temporada 0; el save elegido es el de mayor margen de puntos en esa validacion. El repositorio contiene 527 saves en total.

## Capacidades

- Control multiagente para equipos de cinco agentes heterogeneos con roles distintos (Mage, Warrior, Hunter, Rogue, Priest).
- Toma de decisiones descentralizada: cada agente infiere su accion a partir de su propia observacion.
- Memoria recurrente para integrar historial de la partida, sin mecanismo explicito de comunicacion entre companeros.
- Evaluacion integrada contra equipos scriptados (por ejemplo, TDM-Alpha) mediante `marl_bgs.evaluate`.
- Compatible con el pipeline `reinforcement-learning` de Hugging Face y con la libreria `marl-battlegrounds`.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni razonamiento simbolico: no es un modelo de lenguaje.

## Casos de uso

- Baseline reproducible para investigacion en MARL: comparar nuevos algoritmos contra diez semillas de Recurrent MAPPO con un protocolo de seleccion de checkpoint documentado (dos mejores saves mas el ultimo, evaluados en 480 partidas sobre los mapas 42 a 46).
- Entrenamiento de equipos oponentes: usar los saves como rivales fijos en experimentos de auto-juego o de curricula, aprovechando que la ejecucion es descentralizada y sin mensajes.
- Estudio de politicas descentralizadas sin comunicacion: analizar hasta que punto la memoria recurrente compensa la ausencia de mensajes entre companeros en un juego de cinco contra cinco.
- Evaluacion de generalizacion a mapas no vistos: los mapas 42 a 46 actuan como conjunto de validacion, util para medir sobreajuste al mapa de entrenamiento.
- Reproduccion de resultados del paper arXiv:2610.14883: los `runs.csv` y `saves.csv` permiten reconstruir exactamente las cifras publicadas por semilla.
- Integracion en pipelines de evaluacion automatizada: el ejemplo de la model card carga un save con `snapshot_download` y ejecuta 20 episodios contra TDM-Alpha, imprimiendo victorias y margen medio de puntos.
- Analisis de robustez por semilla: la dispersion de margen de puntos entre semillas (de 2,71 a 5,39) permite estudiar varianza del algoritmo bajo un mismo presupuesto de pasos.

## Benchmarks y rendimiento

Resultados de los saves elegidos en 480 partidas de validacion (mapas 42 a 46, frente a los seis modelos de la temporada 0). Las cifras son por partida, promediadas sobre mapas y oponentes. Un kill vale 1 punto, o 2 si el enemigo cae en la Red Zone junto a su borde de aparicion, por lo que el margen no equivale a kills menos muertes.

| Semilla | Paso elegido | Margen de puntos | Kills | Muertes |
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

No se han publicado en la informacion disponible resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.), porque el artefacto no es un modelo de lenguaje. Tampoco se proporcionan cifras comparativas frente a los otros siete metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,6 GB, pero la model card recomienda descargar un solo equipo cada vez porque el repositorio contiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en cinco minutos.
- GPU recomendadas: no se especifican. La instalacion documentada incluye un extra `cuda13` para GPU NVIDIA, lo que indica soporte de aceleracion CUDA mediante JAX.
- GPU de consumo: no disponible; al ser politicas pequenas de control, es plausible que quepan en GPU de consumo, pero no hay datos publicados en la informacion disponible.
- Opciones de despliegue: instalacion con `pip install "marl-battlegrounds[training]"` (o `marl-battlegrounds[training,cuda13]` para NVIDIA), carga de un save con `training.load_system` y evaluacion con `marl_bgs.evaluate`. No se documentan servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de cifras detalladas de los otros metodos en la informacion proporcionada. La model card indica que se entrenaron ocho metodos diez veces cada uno y que cada metodo tiene su propio repositorio dentro de la organizacion MARL-BattleGrounds, ademas de seis modelos de la temporada 0 usados como oponentes.

| Modelo | Metodo | Ejecucion | Mensajes entre companeros | Runs | Licencia |
|---|---|---|---|---|---|
| tdm-baselines-recurrent-mappo | Recurrent MAPPO | Descentralizada | No | 10 | Apache-2.0 |
| Otros metodos de MARL-BattleGrounds | no disponible | no disponible | no disponible | 10 por metodo (segun la model card) | no disponible |
| Modelos de la temporada 0 (6) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso fuera del entorno MARL-BattleGrounds carece de sentido.
- Ejecucion descentralizada y sin mensajes entre companeros: la coordinacion depende solo de la observacion local y de la memoria recurrente, lo que limita la coordinacion explicita del equipo.
- Varianza entre semillas notable: el margen de puntos de los saves elegidos va de 2,71 a 5,39, una dispersion de casi el doble entre el mejor y el peor run.
- Los pesos incluidos son solo de las politicas: el optimizador y el critico no se distribuyen, por lo que no se puede reanudar el entrenamiento desde estos saves.
- El checkpoint elegido se selecciona maximizando el margen en los mapas de validacion 42 a 46, por lo que las cifras reportadas estan optimizadas sobre ese conjunto y pueden sobreestimar el rendimiento en mapas nuevos.
- El repositorio contiene miles de ficheros pequenos y 527 saves; descargar todo el repositorio de golpe puede chocar con los limites de peticiones de Hugging Face. La model card recomienda descargar un equipo cada vez con `allow_patterns`.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el artefacto no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-recurrent-mappo
- Paper (arXiv): https://arxiv.org/abs/2610.14883
- Repositorio MARL-BattleGrounds: https://github.com/arm-2-lab/MARL-BattleGrounds
- Fuentes de metodos: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Modelos publicados (temporada 0): https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (base del codigo de aprendizaje): https://github.com/instadeepai/Mava
- MAPPO oficial (ValueNorm): https://github.com/marlbenchmark/on-policy
- Contacto: t.hawili@sms.ed.ac.uk
