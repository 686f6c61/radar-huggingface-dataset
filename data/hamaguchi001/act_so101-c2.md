# hamaguchi001/act_so101-c2

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robtico que predice fragmentos de acciones (*action chunks*) en lugar de pasos individuales. Este repositorio concreto, `hamaguchi001/act_so101-c2`, es una politica entrenada con LeRobot sobre un robot tipo `so_follower` (SO-101) para la tarea "Pick the cube and place it in the box". No es un modelo de lenguaje: es una politica visomotora que consume estado articular y dos imagenes de camara y produce comandos de accion de 6 dimensiones.

El modelo tiene 51.668.614 parametros y un tamano de repositorio de 0,2 GB, lo que lo situa en el rango de politicas ligeras aptas para inferencia en tiempo real sobre hardware de consumo. Se entreno durante 50.000 pasos con un batch de 8, optimizador AdamW y learning rate de 1e-5, usando un dataset de 50 episodios y 45.000 frames a 30 FPS grabados por teleoperacion.

Su relevancia es practica: ejemplifica el flujo completo de LeRobot para entrenar y desplegar politicas de imitacion en robots de bajo coste, y sirve como referencia reproducible para quien quiera replicar el pipeline con el simulador o el hardware SO-101. La model card no incluye resultados de evaluacion en robot real, por lo que su rendimiento efectivo no esta cuantificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observacion definida por la configuracion de ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (politica robotica; la tarea se especifica en texto en ingles) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

ACT combina un *backbone* visual (codificador de imagenes) con un transformer que procesa la secuencia de observaciones y genera un *chunk* de acciones futuras. La prediccion por fragmentos reduce el error de acumulacion y mejora la estabilidad frente a politicas paso a paso. En este caso, la politica recibe `observation.state` de forma `(6,)` y dos imagenes RGB de 480x640 (`front` y `top`), y emite un vector de accion de forma `(6,)`.

El entrenamiento se realizo con LeRobot 0.7.0 sobre el dataset `hamaguchi001/so101-c2_20261211_094303`: 50 episodios, 45.000 frames a 30 FPS, tarea unica "Pick the cube and place it in the box". Configuracion: 50.000 pasos, batch 8, AdamW, lr 1e-5, semilla 1000. No se documenta el numero total de tokens ni la composicion del dataset mas alla de lo indicado, ni si hubo etapas de RLHF/DPO (no aplica en aprendizaje por imitacion). Tampoco se detalla la innovacion tecnica adicional mas alla del propio *action chunking* descrito en el paper.

## Capacidades

- Control visomotor para manipulacion robotica: predice acciones de 6 dimensiones a partir de estado articular e imagenes.
- Aprendizaje por imitacion a partir de datos de teleoperacion (no requiere reward shaping).
- Prediccion por *action chunks*, lo que aporta estabilidad en tareas de pick-and-place.
- Entrada multimodal: estado propioceptivo + dos vistas de camara (frontal y superior).
- Tarea especifica: recoger un cubo y colocarlo en una caja.
- Integracion con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Pick-and-place en laboratorio: replicar la tarea "Pick the cube and place it in the box" con un SO-101 y dos camaras, usando `lerobot-rollout` con la politica preentrenada como linea base.
- Base para fine-tuning: partir de esta politica y reentrenar con un dataset propio para una tarea de manipulacion similar, aprovechando la configuracion de entrenamiento documentada (50k pasos, batch 8, lr 1e-5).
- Benchmark interno de pipelines de imitacion: comparar la tasa de exito de ACT frente a otras politicas de LeRobot (p. ej. Diffusion Policy) sobre el mismo dataset de 50 episodios.
- Docencia y formacion: ejemplo reproducible de extremo a extremo (grabacion, entrenamiento, despliegue) para cursos de robotica con aprendizaje por imitacion.
- Prototipado rapido en robot de bajo coste: el tamano del modelo (51,7 M de parametros, 0,2 GB) permite inferencia en tiempo real en una GPU de consumo o incluso CPU, adecuado para iteraciones rapidas.
- Investigacion en generalizacion: evaluar la robustez de la politica ante cambios de posicion del cubo, iluminacion o distracciones, aunque la model card no reporta resultados en esas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros en precision completa el modelo ocupa aproximadamente 0,2 GB, por lo que cabria en GPUs de gama baja.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer (RTX 3060 o superior) seria suficiente; tambien es viable en CPU.
- Cabe en GPU de consumo: si, por tamano del modelo (0,2 GB de repositorio).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que es el unico metodo documentado en la model card.
- Latencia y throughput: no disponibles. La captura de camaras se realiza a 30 FPS, lo que marca el ritmo de control esperado, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hamaguchi001/act_so101-c2` | ACT (politica robotica) | 51,7 M | no aplica | no disponible | Hugging Face |
| Diffusion Policy (LeRobot) | Politica por difusion | no disponible | no aplica | no disponible | Hugging Face / LeRobot |
| ACT generico (LeRobot) | ACT | variable | no aplica | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas politicas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion en robot real: se desconoce la tasa de exito de la tarea.
- Entrenada para una unica tarea ("Pick the cube and place it in the box") y un unico tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Requiere que los nombres de camara (`front`, `top`) y sus indices coincidan con los del entrenamiento; un cambio de configuracion invalida la politica.
- Depende de la calibracion del robot y de las condiciones de iluminacion y posicion de los objetos; no se documenta robustez ante variaciones.
- Licencia no especificada: no se puede confirmar el uso comercial. La model card marca la licencia como "More Information Needed".
- Riesgo de sobreajuste al dataset pequeno (50 episodios, 45.000 frames).
- No es un modelo de lenguaje: no admite prompts textuales libres, tool calling ni razonamiento; la "tarea" es una etiqueta de condicionamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamaguchi001/act_so101-c2
- Dataset de entrenamiento: https://huggingface.co/datasets/hamaguchi001/so101-c2_20261211_094303
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hamaguchi001/so101-c2_20261211_094303
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guia ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
