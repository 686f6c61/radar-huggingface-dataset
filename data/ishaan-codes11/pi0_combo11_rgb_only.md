# Ishaan-codes11/pi0_combo11_rgb_only

## Resumen

pi0_combo11_rgb_only es un ajuste fino (fine-tuning) del modelo fundacional de robotica π₀ (Pi0) de Physical Intelligence, adaptado a LeRobot por el usuario Ishaan-codes11. Se trata de una politica Vision-Language-Action (VLA) especializada en una unica tarea de manipulacion: recoger un vaso de cristal y colocarlo en una zona roja. El modelo parte de lerobot/pi0_base y se ha entrenado sobre un dataset propio de 50 episodios y 14.235 fotogramas grabados a 30 FPS con un robot so_follower y dos camaras (frontal y de muneca).

La relevancia de esta ficha es acotada: no es un modelo de proposito general, sino una politica de imitacion entrenada para una tarea concreta y un hardware concreto. Su interes tecnico reside en mostrar el flujo completo de LeRobot para ajustar π₀, un VLA que combina un backbone vision-lenguaje con un cabezal de acciones, y en servir como referencia de como se publica y despliega un checkpoint de robotica en el Hub.

El modelo tiene 4.028.019.472 parametros (segun los pesos en safetensors), un repositorio de 8,9 GB y licencia Apache 2.0. No se han publicado resultados de evaluacion en la informacion disponible, y el propio autor no ha documentado tasas de exito en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀, adaptacion LeRobot de OpenPI |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones son en ingles en la tarea entrenada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/pi0_base |
| Tipo de robot | so_follower |
| Camaras | front, wrist (480x640, 3 canales) |
| Entrada de estado | observation.state, forma (6,) |
| Salida de accion | action, forma (6,) |
| Dataset de entrenamiento | Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210 |
| Episodios / fotogramas | 50 / 14.235 a 30 FPS |
| Pasos de entrenamiento | 30.000 |
| Batch size | 1 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

π₀ es un modelo fundacional de robotica de tipo Vision-Language-Action: procesa observaciones visuales (dos camaras RGB de 480x640) y el estado del robot (vector de 6 dimensiones), interpreta una instruccion en lenguaje natural y genera un vector de accion de 6 dimensiones. La implementacion utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. No se detalla en la informacion disponible la composicion exacta del backbone vision-lenguaje ni si emplea mecanismos de difusion o flujo para la generacion de acciones.

El ajuste fino se realizo sobre el checkpoint lerobot/pi0_base con 30.000 pasos, batch size 1, optimizador AdamW y learning rate 2,5e-05, sobre un dataset de 50 episodios de la tarea "Pick up the glass cup and place it in the red area". No se especifica en la model card si hubo RLHF, DPO ni ninguna fase de alineacion posterior; se trata de aprendizaje por imitacion supervisado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Control de robot manipulador so_follower mediante prediccion de acciones de 6 dimensiones a partir de observaciones visuales y de estado.
- Percepcion visual con dos camaras simultaneas (frontal y de muneca) a 480x640 y 30 FPS.
- Interpretacion de instrucciones en lenguaje natural para condicionar la politica (la tarea entrenada es "Pick up the glass cup and place it in the red area").
- Ejecucion de una tarea especifica de pick-and-place: recoger un vaso de cristal y depositarlo en una zona roja.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento mediante CLI (lerobot-rollout, lerobot-train).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la unica instruccion documentada esta en ingles.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recogida y colocacion de un vaso de cristal en una zona designada, adecuado para prototipos de manipulacion con el robot so_follower y camaras calibradas.
- Banco de pruebas para ajuste fino de π₀: sirve como ejemplo reproducible de como adaptar lerobot/pi0_base a un dataset propio de 50 episodios, util para equipos que quieran validar su pipeline de imitacion antes de escalar.
- Docencia y formacion en robotica: permite ilustrar el ciclo completo de grabacion de datos, entrenamiento y despliegue con LeRobot en un caso de una sola tarea y hardware asequible.
- Evaluacion de generalizacion de politicas VLA: al estar entrenado en una tarea acotada, es util para medir como se comporta π₀ con variaciones de posicion, iluminacion o distractores (aunque no se han publicado tasas de exito).
- Base para experimentos de aumento de datos: el checkpoint puede reentrenarse con nuevos episodios del mismo dataset o con variaciones para estudiar la sensibilidad al numero de demostraciones.
- Integracion en pipelines de investigacion con LeRobot: el formato safetensors y la compatibilidad con lerobot-rollout permiten incorporarlo a flujos automatizados de evaluacion en robot real o simulacion.
- Referencia para publicacion de checkpoints en el Hub: muestra la estructura de model card, metadatos y configuracion de entrenamiento que LeRobot espera para politicas de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.028 millones de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 16 GB, y en bf16/fp16 alrededor de 8 GB, a lo que hay que sumar el coste del backbone vision y de las dos entradas de imagen a 480x640.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100) es un punto de partida razonable para inferencia en bf16, aunque no esta confirmado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, sujeto a verificacion; en GPUs de 8-12 GB requeriria cuantizacion, que no esta documentada.
- Opciones de despliegue: LeRobot (lerobot-rollout para ejecucion en robot, lerobot-train para reentrenamiento); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de politica VLA.
- Latencia y throughput: no disponibles. El modelo opera a 30 FPS en la grabacion del dataset, pero no se ha publicado la latencia de inferencia en robot real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0_combo11_rgb_only (este) | 4.028 M | no disponible | Pick-and-place de vaso en so_follower | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/pi0_base | no disponible en la informacion | no disponible | Politica VLA generalista base | Apache 2.0 (segun modelo base) | Hugging Face (modelo base) |
| π₀ original (Physical Intelligence) | no disponible en la informacion | no disponible | Politica VLA generalista multi-robot | no disponible en la informacion | OpenPI (codigo abierto) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: entrenado unicamente para la tarea "Pick up the glass cup and place it in the red area" con un vaso de cristal y un robot so_follower; no se espera que generalice a otras tareas, objetos o robots.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dataset pequeno: 50 episodios y 14.235 fotogramas son una base limitada; el riesgo de sobreajuste a posiciones, iluminacion y condiciones concretas es alto.
- Dependencia de hardware y calibracion: requiere el robot so_follower, dos camaras con los nombres y resoluciones exactos (front y wrist, 480x640) y una calibracion correcta; cualquier desviacion puede degradar el comportamiento.
- Idiomas: la unica instruccion documentada esta en ingles; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion y comportamientos inseguros: al manipular un vaso de cristal, los fallos de la politica pueden provocar roturas; se recomienda supervision y limites de seguridad en el robot.
- Sesgos: no documentados por el autor; al ser un modelo de robotica, los sesgos relevantes son de dominio (objetos, posiciones, condiciones de iluminacion) mas que linguisticos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base lerobot/pi0_base y del codigo OpenPI.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/pi0_combo11_rgb_only
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guia de π₀ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
