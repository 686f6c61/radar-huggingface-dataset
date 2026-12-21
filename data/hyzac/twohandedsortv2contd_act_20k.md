# hyzac/twohandedsortv2contd_act_20k

## Resumen

`twohandedsortv2contd_act_20k` es un checkpoint de politica ACT (Action Chunking Transformer) para robotica de manipulacion bimanual, publicado por el usuario `hyzac` en Hugging Face. El modelo esta entrenado sobre el dataset `twohandedsortv2` para la tarea `sort_to_random` de clasificacion de piezas de LEGO con dos manos en un entorno simulado (`specialist-sim`), y corresponde al paso final de 20.000 actualizaciones de una continuacion del linaje v2.

Tecnicamente es un modelo pequeno (51.689.104 parametros, repo de 0,2 GB) con arquitectura transformer de tipo ACT, disenada para predecir chunks de 50 acciones a partir de observaciones visuales y de estado del robot. No es un modelo de lenguaje: no procesa ni genera texto, y su relevancia radica en ser un ejemplo de politica especializada de simulacion para manipulacion bimanual, con evaluacion publicada de tasa de exito.

El autor indica que los pesos son identicos a los ya alojados en `kavin734/twohandedsortv2_act`, por lo que este repositorio es una re-subida bajo otra cuenta. La evaluacion publicada muestra un rendimiento bajo: 7 exitos sobre 40 episodios combinados (17,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de 50 acciones por inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitacion que predice secuencias de acciones (chunks) en lugar de acciones individuales. En este checkpoint el chunk nativo es de 50 acciones, sin ensemble, segun el protocolo de evaluacion del autor. La politica recibe observaciones del entorno simulado (incluyendo estado de ambos grippers flotantes) y produce comandos de control para las dos manos.

El entrenamiento se realizo sobre el dataset `kavin734/twohandedsortv2`, con 20.000 pasos en esta fase de continuacion del linaje v2. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a una politica de robotica de imitacion). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones de manipulacion bimanual en simulacion para la tarea `sort_to_random` (clasificacion de piezas de LEGO con dos manos).
- Prediccion de chunks de 50 acciones por inferencia, lo que reduce el numero de llamadas al modelo por episodio.
- Control de dos grippers flotantes de forma coordinada.
- Integracion nativa con LeRobot mediante `PreTrainedPolicy.from_pretrained`.
- Evaluacion mediante el script `specialist_sim.scripts.eval`.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion de politicas de imitacion en simulacion: cargar el checkpoint con `PreTrainedPolicy.from_pretrained("hyzac/twohandedsortv2contd_act_20k")` y ejecutar el protocolo `sort_to_random` para reproducir la tasa de exito publicada (7/40) y compararla con otros checkpoints del mismo linaje.
- Linea base para investigacion en manipulacion bimanual: usar este modelo como referencia de partida en experimentos de coordinacion de dos brazos, dado que es un checkpoint pequeno (0,2 GB) y de carga rapida.
- Benchmark de metodos de chunking de acciones: al fijar un chunk nativo de 50 acciones sin ensemble, sirve para medir el efecto de tecnicas de agregacion de acciones (ensembles, temporal aggregation) frente a la linea base.
- Pruebas de infraestructura de simulacion: validar pipelines de `specialist-sim` y LeRobot con un modelo conocido y ligero antes de escalar a politicas mas grandes.
- Estudio de degradacion por continuacion de entrenamiento: comparar este checkpoint de 20k pasos con el modelo original `kavin734/twohandedsortv2_act` (pesos identicos) para verificar consistencia de evaluacion y reproducibilidad.
- Prototipado de tareas de clasificacion fisica en entornos simulados: emplear el modelo como componente de un pipeline de planificacion donde se necesite una politica de bajo coste computacional para tareas de sorting.

## Benchmarks y rendimiento

Evaluacion publicada en `overall.md` (2026-12-21), protocolo: tarea `sort_to_random`, grippers flotantes, ambas manos, limite de 45 s, 30 fps, chunks nativos de 50 acciones, sin ensemble.

| Conjunto de semillas | Exitos | Tasa |
|---|---|---|
| Semillas 0-19 | 5/20 | 25 % |
| Semillas aleatorias (20 semillas listadas) | 2/20 | 10 % |
| Combinado | 7/40 | 17,5 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors (repo de 0,2 GB), la huella en memoria es del orden de cientos de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: LeRobot (`PreTrainedPolicy.from_pretrained`) y el entorno `specialist_sim` (`PYTHONPATH=src .venv-lerobot/bin/python -m specialist_sim.scripts.eval ...`). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica de robotica).
- Latencia y throughput estimados: no disponibles; la evaluacion se ejecuta a 30 fps con limite de 45 s por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv2contd_act_20k` | 51.689.104 | chunk de 50 acciones | 7/40 (17,5 %) en `sort_to_random` | Apache 2.0 | Hugging Face |
| `kavin734/twohandedsortv2_act` | no disponible (pesos identicos segun el autor) | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints ACT del linaje `twohandedsortv2` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Tasa de exito baja: 7/40 episodios combinados (17,5 %), con 2/20 en el conjunto de semillas aleatorias, lo que limita su uso en produccion sin un ajuste o ensemble adicional.
- Especializacion extrema: solo cubre la tarea `sort_to_random` en el entorno `specialist-sim`; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision general ni multilingues; los campos de idiomas y contexto no aplican.
- Duplicado: el autor declara que los pesos son identicos a `kavin734/twohandedsortv2_act`; conviene verificar el hash antes de usar este repositorio como fuente canonica.
- Sin datos de cuantizacion ni de despliegue fuera de LeRobot/specialist_sim.
- Riesgo de sobreajuste al protocolo de evaluacion (grippers flotantes, 45 s, 30 fps, chunk de 50 sin ensemble); los resultados pueden variar con otras condiciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo solo es util en el dominio de simulacion descrito.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv2contd_act_20k
- Dataset: `kavin734/twohandedsortv2` (referenciado en la model card)
- Repositorio de pesos originales citado: `kavin734/twohandedsortv2_act`
- Documento de evaluacion citado: `overall.md` (2026-12-21)
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
