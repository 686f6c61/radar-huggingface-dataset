# Ishaan-codes11/smolvla_wristpol_only

## Resumen

`smolvla_wristpol_only` es un modelo de vision-lenguaje-accion (VLA) compacto, especializado en una unica tarea de manipulacion robotica: recoger una taza de cristal y colocarla en una zona roja. Lo publica el usuario Ishaan-codes11 en Hugging Face y se ha obtenido mediante ajuste fino del modelo base `lerobot/smolvla_base`, que implementa la arquitectura SmolVLA descrita en el articulo arXiv 2506.01844. El modelo consume observaciones del estado del robot (vector de 6 dimensiones) y dos flujos de imagen de 480x640 procedentes de dos camaras (wrist y polarization), y produce un vector de accion de 6 dimensiones a 30 FPS.

La relevancia de este modelo es doble. Por un lado, demuestra el flujo completo de LeRobot para entrenar y desplegar politicas de imitacion en hardware de consumo (el repositorio ocupa 1,2 GB y el modelo tiene unos 450 millones de parametros). Por otro, sirve como ejemplo reproducible de ajuste fino sobre un modelo base VLA de codigo abierto con licencia Apache 2.0, algo poco habitual en el ecosistema de robotica. No obstante, se trata de un modelo de nicho, entrenado con un dataset pequeno (50 episodios, 14235 fotogramas) y una unica tarea, por lo que su valor es principalmente experimental y no de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA (transformer multimodal con modulo de accion) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control por fotograma, no modelo de lenguaje de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no es de generacion de lenguaje abierta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de vision-lenguaje-accion disenada para ser compacta y eficiente, con el objetivo de ejecutarse en hardware de consumo. El modelo combina un codificador visual que procesa las imagenes de las camaras con un modulo de lenguaje que interpreta la instruccion textual de la tarea ("Pick up the glass cup and place it in the red area.") y una cabeza de accion que genera el vector de control de 6 dimensiones. En esta instancia concreta, el modelo ha sido ajustado desde `lerobot/smolvla_base` sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_wristpol_only_20261213`, que contiene 50 episodios y 14235 fotogramas a 30 FPS.

La configuracion de entrenamiento registrada en la model card indica 30000 pasos, batch size 8, optimizador AdamW, tasa de aprendizaje 0,0001, semilla 1000 y LeRobot 0.6.2. No se documenta el numero total de tokens ni la composicion del dataset mas alla de los episodios y fotogramas citados, ni si hubo tecnicas de RLHF o DPO (en un modelo de imitacion robotica estas tecnicas no son habituales). Tampoco se detallan innovaciones tecnicas adicionales especificas de este ajuste fino.

## Capacidades

- Control robotico por imitacion: genera acciones de 6 grados de libertad a partir de observaciones de estado y dos camaras.
- Percepcion visual multimodal: procesa simultaneamente imagenes de una camara de muneca (wrist) y una camara de polarizacion, ambas de 480x640 a 30 FPS.
- Interpretacion de instrucciones en lenguaje natural: la tarea se especifica mediante texto ("Pick up the glass cup and place it in the red area.").
- Ejecucion de una tarea concreta de pick-and-place sobre el robot `so_follower`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes multi-paso ni capacidades multilingues, ya que el modelo es una politica de control y no un modelo de lenguaje conversacional.

## Casos de uso

- Recogida y colocacion de tazas de cristal en un entorno controlado: el modelo ejecuta la tarea especifica para la que fue entrenado sobre el robot `so_follower`, con dos camaras configuradas segun los nombres de observacion `wrist` y `polarization`.
- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible para estudiar el efecto de usar una camara de polarizacion junto con la camara de muneca en tareas de manipulacion de objetos transparentes.
- Prototipado de politicas VLA en hardware de consumo: con 450 millones de parametros y 1,2 GB de repositorio, puede ejecutarse en estaciones de trabajo con GPU consumer, lo que facilita experimentos academicos sin acceso a clusters.
- Validacion de pipelines de LeRobot: el modelo y su comando `lerobot-rollout` permiten verificar la instalacion, la calibracion del robot y la configuracion de camaras antes de entrenar politicas propias.
- Generacion de datos sinteticos o aumentados: puede usarse como politica base para comparar trayectorias y analizar fallos en condiciones de iluminacion o posicion distintas.
- Docencia y formacion en robotica: el modelo ilustra de forma completa el ciclo de vida de una politica VLA (dataset, ajuste fino, despliegue y evaluacion) con una tarea sencilla y bien delimitada.
- Benchmark interno de manipulacion de objetos transparentes: la inclusion de la camara de polarizacion lo hace adecuado para estudiar la mejora de percepcion en objetos de cristal frente a politicas solo con camara RGB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors, la inferencia en precision completa requeriria del orden de 1 a 2 GB de VRAM, aunque no se confirma en la documentacion.
- GPU recomendadas: no se especifican; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU consumer: probablemente si, dado el tamano del modelo y la orientacion de SmolVLA a hardware de consumo, aunque no hay datos confirmados para esta instancia.
- Opciones de despliegue: LeRobot mediante el comando `lerobot-rollout` con `--policy.path=Ishaan-codes11/smolvla_wristpol_only`; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la politica opera a 30 FPS segun la frecuencia del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ishaan-codes11/smolvla_wristpol_only` | 450 M | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face (33 descargas) |
| `lerobot/smolvla_base` | no disponible | no disponible | descrito como competitivo en el articulo SmolVLA | Apache 2.0 (segun repositorio base) | Hugging Face |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

La comparativa se limita al modelo base y a otras politicas del ecosistema LeRobot, ya que no se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea y un unico tipo de robot (`so_follower`); no generaliza a otras tareas ni a otros robots sin nuevo ajuste fino.
- Dataset muy pequeno (50 episodios, 14235 fotogramas), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminacion, posicion de objetos o distractores.
- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa de tasa de exito en el mundo real.
- Depende de la configuracion exacta de camaras (`wrist` y `polarization`) y de la instruccion textual de la tarea; los nombres de las observaciones deben coincidir con los usados en el entrenamiento.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento general, codigo ni capacidades multilingues.
- Riesgo de alucinacion en el sentido de generar acciones incorrectas ante entradas fuera de distribucion; no hay mecanismo de seguridad documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y el articulo SmolVLA deben citarse segun la model card.
- El modelo se publico el 21 de diciembre de 2026 y tiene 33 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/smolvla_wristpol_only
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_wristpol_only_20261213
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_wristpol_only_20261213
