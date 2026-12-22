# MARL-BattleGrounds/tdm-baselines-tarmac

## Resumen

TarMAC (Team Deathmatch, diez ejecuciones de entrenamiento) es un conjunto de diez equipos entrenados con el algoritmo TarMAC para MARL-BattleGrounds (MARL-BGs), un banco de pruebas nativo en JAX para aprendizaje por refuerzo multiagente competitivo y heterogeneo. En el entorno, dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch, y el modelo decide de forma descentralizada la accion de cada agente.

El repositorio lo publica el grupo MARL-BattleGrounds y contiene los pesos de diez ejecuciones independientes (semillas 20261201 a 20261210), cada una entrenada durante 250.675.200 pasos de juego con un aprendiz MAPPO recurrente adaptado de Mava y el modulo de mensajes de TarMAC implementado a partir de su articulo original. La comunicacion entre companeros de equipo se realiza con un retardo de un tick: cada agente escucha los mensajes enviados por sus companeros en el tick anterior, nunca en el actual.

Es relevante porque proporciona lineas base reproducibles y verificables (con digests de pesos y resultados de validacion publicados) para investigacion en MARL cooperativo-competitivo con comunicacion aprendida, en un entorno con agentes heterogeneos y roles diferenciados. El repositorio ocupa 1,3 GB e incluye 423 puntos de guardado por ejecucion, aunque no los optimizadores ni el critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal recurrente con modulo de mensajes TarMAC (aprendiz MAPPO recurrente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el historial se gestiona mediante estado recurrente y mensajes con retardo de un tick) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos serializados por la libreria `marl-battlegrounds`, en carpetas `seed-<seed>/step-<step>/`) |

## Arquitectura y entrenamiento

Cada equipo se entrena con un aprendiz MAPPO (Multi-Agent PPO) recurrente, adaptado del framework Mava e incorporando ValueNorm del codigo oficial de MAPPO. El modulo de mensajes sigue el diseno de TarMAC: los agentes generan mensajes continuos que se comparten entre companeros de equipo con un retardo de un tick, de modo que la politica de cada agente condiciona su accion a las observaciones locales y a los mensajes recibidos del tick anterior. La ejecucion es descentralizada: cada agente decide su accion de forma independiente en tiempo de inferencia.

Se entrenaron diez ejecuciones independientes con semillas 20261201 a 20261210, cada una durante 250.675.200 pasos de entorno (un paso equivale a una transicion de entorno, es decir, un tick de juego). Tras el entrenamiento, los dos mejores puntos de guardado de cada ejecucion y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46; el guardado elegido es el de mayor margen de puntos en esa validacion. El repositorio conserva 423 puntos de guardado en total, con el guardado elegido, el ultimo y uno aproximadamente cada 5 millones de pasos (las semillas 20261201 y 20261202 solo tienen el elegido).

## Capacidades

- Control descentralizado de equipos de cinco agentes heterogeneos con roles diferenciados (Mage, Warrior, Hunter, Rogue y Priest) en Team Deathmatch.
- Comunicacion aprendida entre companeros de equipo mediante mensajes TarMAC con retardo de un tick.
- Politicas recurrentes que integran historial de observaciones y mensajes a traves del estado recurrente.
- Toma de decisiones multiagente en entornos competitivos con recompensas por equipo (un punto por baja, dos si el enemigo cae en la Red Zone junto a su borde de aparicion).
- Evaluacion integrada contra equipos guionizados del propio banco de pruebas (por ejemplo, TDM-Alpha) mediante `marl_bgs.evaluate`.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Linea base de referencia en investigacion MARL: sirve para comparar nuevos algoritmos de comunicacion o de politica multiagente contra un TarMAC bien documentado, con diez semillas y resultados de validacion publicados para medir varianza entre ejecuciones.
- Estudio de comunicacion aprendida: permite analizar el efecto del retardo de un tick en los mensajes TarMAC y comparar variantes (sin mensajes, con retardo cero, con canales limitados) en un entorno controlado y reproducible.
- Evaluacion de robustez y generalizacion: los diez equipos entrenados permiten medir como varia el rendimiento entre semillas y frente a distintos oponentes (seis modelos de Season 0) y mapas de validacion (42 a 46).
- Desarrollo de agentes cooperativos heterogeneos: el entorno de cinco roles con recompensa compartida es adecuado para probar asignacion de roles, coordinacion y formacion de equipos en entornos competitivos.
- Integracion en pipelines de investigacion en JAX: al ser un banco de pruebas nativo en JAX, los equipos se cargan y evaluan desde Python con `training.load_system` y `marl_bgs.evaluate`, lo que facilita experimentos automatizados y comparaciones en lote.
- Docencia y reproduccion de resultados: los digests de pesos en `saves.csv` y la tabla de resultados por semilla permiten verificar reproducibilidad y ensenar conceptos de MAPPO, ValueNorm y comunicacion multiagente con datos concretos.
- Seleccion de puntos de guardado: los 423 guardados permiten estudiar curvas de aprendizaje y el fenomeno de degradacion o meseta en entrenamientos largos (250 millones de pasos).

## Benchmarks y rendimiento

Resultados de los guardados elegidos en 480 partidas de validacion (mapas 42 a 46, contra los seis modelos de Season 0), por partida y promediados sobre mapas y oponentes:

| Semilla | Paso elegido | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 5,89 | 17,3 | 11,6 |
| 20261202 | 145.391.616 | 8,19 | 18,5 | 11,1 |
| 20261203 | 250.675.200 | 8,15 | 18,1 | 10,8 |
| 20261204 | 250.675.200 | 5,42 | 17,2 | 11,8 |
| 20261205 | 240.156.672 | 7,29 | 18,0 | 11,2 |
| 20261206 | 155.926.528 | 4,33 | 17,2 | 12,6 |
| 20261207 | 250.675.200 | 7,43 | 18,3 | 12,0 |
| 20261208 | 229.621.760 | 6,55 | 17,7 | 11,6 |
| 20261209 | 155.926.528 | 7,78 | 18,1 | 11,6 |
| 20261210 | 240.156.672 | 9,07 | 18,1 | 10,3 |

El margen de puntos oscila entre 4,33 y 9,07 segun la semilla, lo que muestra una varianza considerable entre ejecuciones del mismo algoritmo. No se han publicado en la informacion disponible resultados de benchmarks estandar de IA (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio completo ocupa 1,3 GB, pero cada guardado individual es una fraccion de ese tamano y no se detalla el numero de parametros.
- GPU recomendadas: no disponible. El autor menciona instalacion con soporte CUDA (`marl-battlegrounds[training,cuda13]`) para GPU NVIDIA, sin especificar modelos concretos.
- Encaje en GPU de consumo: no disponible; al tratarse de politicas pequenas para un entorno de simulacion, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: la libreria `marl-battlegrounds` en su rama de desarrollo `v1.1.0-dev` (no la version 1.0.4), con extra `[training]` o `[training,cuda13]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros metodos en la informacion proporcionada. La model card indica que se entrenaron ocho metodos diez veces cada uno dentro de MARL-BattleGrounds, pero solo se detallan los resultados de TarMAC. Como referencia interna, las diez semillas de TarMAC varian entre 4,33 y 9,07 de margen de puntos, y el articulo del banco de pruebas (arXiv:2610.14883) y la documentacion de modelos publicados de Season 0 son las fuentes indicadas para comparar con otros metodos.

## Limitaciones y advertencias

- Varianza entre semillas: el margen de puntos varía de 4,33 a 9,07 entre ejecuciones del mismo algoritmo, por lo que una sola semilla no es representativa.
- Dependencia de version: los equipos requieren la rama de desarrollo `v1.1.0-dev` de `marl-battlegrounds`; con la version 1.0.4 no funcionan y hay que desinstalar antes de instalar.
- Descarga fragmentada: el repositorio contiene miles de archivos pequenos y Hugging Face limita el numero de peticiones en cinco minutos; se recomienda descargar un equipo cada vez con `allow_patterns`.
- Contenido incompleto: no se incluyen optimizador ni critico, solo los pesos de la politica y una descripcion; no es posible reanudar el entrenamiento desde estos guardados.
- Evaluacion limitada: los resultados publicados corresponden a 480 partidas en los mapas 42 a 46 contra seis modelos de Season 0; el rendimiento frente a oponentes no vistos no esta caracterizado.
- Ambito restringido: es un modelo especifico de un entorno de simulacion concreto (Team Deathmatch de MARL-BattleGrounds); no es transferible a tareas de lenguaje, vision ni a otros entornos sin reentrenamiento.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el uso responsable recae en quien lo despliega; no se documentan sesgos ni riesgos de alucinacion porque no es un modelo generativo de lenguaje.
- Sin datos de hardware: no se publican requisitos de VRAM ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-tarmac
- Codigo de MARL-BattleGrounds: https://github.com/arm-2-lab/MARL-BattleGrounds
- Rama de desarrollo requerida: https://github.com/arm-2-lab/MARL-BattleGrounds/tree/v1.1.0-dev
- Articulo del banco de pruebas: https://arxiv.org/abs/2610.14883
- Articulo de TarMAC: https://arxiv.org/abs/1810.11187
- Documentacion de modelos publicados de Season 0: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Reglas y clasificacion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (framework base del aprendiz): https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
