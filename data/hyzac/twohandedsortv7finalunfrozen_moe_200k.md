# hyzac/twohandedsortv7finalunfrozen_moe_200k

## Resumen

`twohandedsortv7finalunfrozen_moe_200k` es un checkpoint de politica robotica basada en un Transformer con mezcla de expertos (Top1-MoE-ACT) entrenado para la tarea de clasificacion de piezas de LEGO con dos manos en simulacion (`twohandedsortv7`, tarea `sort_to_random`). Lo publica el usuario `hyzac` en Hugging Face bajo licencia Apache 2.0, con un tamano de repositorio de 1.0 GB y pipeline `robotics`.

El modelo corresponde al paso final de 200k de una fase de ajuste fino ("Phase 2") que parte de `v7_final@100k`, descongelando los dos ultimos bloques (`unfreeze-last-blocks 2`) y con `router-state-dropout 0`. Se trata de un especialista de simulacion, no de un modelo de lenguaje general: no declara idiomas soportados ni capacidades de generacion de texto.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para experimentos de politicas MoE en manipulacion bimanual, con un protocolo de evaluacion explicito (grippers flotantes, 45 s, 30 fps, ensemble temporal 0.01 y `switch-after 5`) y resultados publicados de 28/40 exitos combinados entre dos conjuntos de semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (Transformer con mezcla de expertos Top-1 y accion continua) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE Top-1; numero de expertos no indicado) |
| Longitud de contexto | no disponible (politica de control por paso, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas declaradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch) + `config.json` en la raiz del repositorio |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura Top1-MoE-ACT: un backbone tipo ACT (Action Chunking Transformer) en el que se sustituyen capas densas por bloques de mezcla de expertos con enrutamiento Top-1. En cada paso solo se activa un experto por token, lo que reduce el coste de inferencia frente a un MoE denso equivalente. La salida es una secuencia de acciones (chunks) para los dos brazos, con grippers flotantes en el entorno de simulacion.

El entrenamiento se organiza en dos fases segun la model card: la primera llega hasta `v7_final@100k`, y la segunda ("Phase 2") parte de ese checkpoint, descongela los dos ultimos bloques y desactiva el `router-state-dropout` (valor 0), entrenando hasta el paso 200k sobre el dataset `twohandedsortv7`. No se documentan en la informacion disponible el numero de tokens, el volumen de episodios, la composicion del dataset ni si se emplearon tecnicas de RL o preferencias; en robotica de imitacion lo habitual es aprendizaje por imitacion supervisado, pero no se confirma explicitamente.

## Capacidades

- Control robotico bimanual en simulacion para la tarea `sort_to_random` (clasificacion de piezas de LEGO con dos manos).
- Generacion de acciones continuas por chunking (ACT) a 30 fps con grippers flotantes.
- Enrutamiento Top-1 por mezcla de expertos, con un unico experto activo por inferencia.
- Evaluacion con ensemble temporal (coeficiente 0.01) y cambio de politica tras 5 pasos con `flush` al cambiar.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general ni tool calling.
- No dispone de soporte multilingue ni de modo de razonamiento extendido.

## Casos de uso

- Evaluacion reproducible de politicas MoE en manipulacion bimanual: el checkpoint permite replicar el protocolo publicado (`sort_to_random`, 45 s, 30 fps, ensemble 0.01, `switch-after 5`) y comparar variantes de enrutamiento o de congelacion de bloques.
- Estudio de ajuste fino parcial: al documentarse la fase 2 con `unfreeze-last-blocks 2` y `router-state-dropout 0`, sirve como punto de partida para medir el efecto de descongelar mas o menos bloques en el exito de la tarea.
- Linea base para experimentos de especializacion en simulacion: util como referencia "specialist-sim" frente a politicas generalistas en tareas de clasificacion con dos manos.
- Analisis de robustez por semillas: los resultados separados para semillas 0-19 (13/20) y para el conjunto `random20` (15/20) permiten estudiar varianza y sensibilidad a condiciones iniciales.
- Integracion en pipelines de evaluacion propios: el script `top1_moe_act.eval` permite lanzar evaluaciones por linea de comandos sobre la carpeta descargada con `snapshot_download`.
- Docencia e investigacion en robotica: ejemplo compacto (1.0 GB) de politica ACT con MoE para ilustrar enrutamiento Top-1, chunking de acciones y ensembles temporales en entornos simulados.
- Comparacion de estrategias de ensemble temporal: el coeficiente 0.01 y el `switch-after 5` documentados facilitan reproducir y variar estos hiperparametros en estudios de estabilidad.

## Benchmarks y rendimiento

| Protocolo | Semillas | Exitos | Porcentaje |
|---|---|---|---|
| `sort_to_random`, grippers flotantes, ambas manos, 45 s, 30 fps, ensemble 0.01, switch-after 5 | 0-19 | 13/20 | 65% |
| Mismo protocolo | `random20` (5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070, 94870) | 15/20 | 75% |
| Combinado | 40 episodios | 28/40 | 70% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1.0 GB, por lo que el checkpoint en precision original cabe holgadamente en GPUs consumer, aunque el pico real depende del tamano del lote y de la longitud del chunk de acciones.
- GPU recomendadas: no disponibles en la documentacion; por tamano del repo, una GPU consumer con 8 GB o mas deberia ser suficiente para inferencia en simulacion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1.0 GB del repositorio, aunque no se especifica el modelo concreto.
- Opciones de despliegue: evaluacion local con `huggingface_hub.snapshot_download` y el modulo `top1_moe_act.eval` (entorno `.venv-lerobot`), con argumentos `--task sort_to_random --temporal-ensemble-coeff 0.01 --switch-after 5`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput: no disponibles; la evaluacion se ejecuta a 30 fps en simulacion con limite de 45 s por episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hyzac/twohandedsortv7finalunfrozen_moe_200k` | Top1-MoE-ACT, robotica bimanual | no disponible | no disponible | 28/40 (70%) en `sort_to_random` | Apache 2.0 | Hugging Face |
| `v7_final@100k` (checkpoint previo de la misma linea) | ACT/MoE, robotica bimanual | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | referenciado en la model card |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especialista de simulacion: el checkpoint esta entrenado para `twohandedsortv7` y la tarea `sort_to_random`; no se documenta transferencia a robot real ni a otras tareas.
- Sin capacidades linguisticas: no es un modelo de lenguaje, no procesa texto ni responde instrucciones en lenguaje natural.
- Resultados limitados a 40 episodios: 28/40 exitos es una muestra pequena, con intervalos de confianza amplios; las semillas 0-19 (65%) y `random20` (75%) muestran variabilidad apreciable.
- Dependencia de protocolo: los resultados estan ligados a grippers flotantes, 45 s, 30 fps, ensemble 0.01 y `switch-after 5`; cambiar estos ajustes invalida la comparacion directa.
- Riesgo de sobreajuste al entorno simulado y a la distribucion de piezas del dataset `twohandedsortv7`; no se documenta generalizacion a objetos o configuraciones nuevas.
- Sin informacion sobre sesgos, seguridad fisica ni comportamiento ante fallos de agarre; en un despliegue real seria necesario anadir capas de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de redistribucion del codigo y pesos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv7finalunfrozen_moe_200k
- Model card (README del repositorio): https://huggingface.co/hyzac/twohandedsortv7finalunfrozen_moe_200k/blob/main/README.md
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
