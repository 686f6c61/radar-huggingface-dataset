# mrpero23/pi05_sort1

## Resumen

`mrpero23/pi05_sort1` es un modelo de vision-lenguaje-accion (VLA) para robotica, obtenido mediante ajuste fino de `lerobot/pi05_base`, la implementacion en LeRobot del modelo π₀.₅ de Physical Intelligence. El modelo resuelve una tarea concreta de manipulacion: clasificar cubos por color ("sort cubes based on colors") sobre un robot de tipo `so_follower` equipado con tres camaras (`fix`, `fix1`, `grip`).

El ajuste se ha realizado con 100 episodios y 140.937 fotogramas a 30 FPS, durante 15.000 pasos con AdamW, batch de 24 y tasa de aprendizaje 2,5e-05. El repositorio ocupa 73,5 GB y se distribuye bajo licencia Gemma. Es relevante como ejemplo reproducible de adaptacion de un VLA de proposito general a una tarea de laboratorio concreta mediante imitation learning con LeRobot.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | so_follower |
| Camaras | fix, fix1, grip |
| Entrada observation.state | STATE, shape (6,) |
| Entradas visuales | 3 imagenes de (3, 480, 640) |
| Salida action | ACTION, shape (6,) |
| Tamano del repositorio | 73,5 GB |
| Descargas | 12 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un VLA derivado de π₀.₅ (Pi05) de Physical Intelligence, una familia disenada para generalizacion en entornos abiertos, adaptada en la implementacion open source de LeRobot a partir del repositorio OpenPI. La arquitectura concreta (tipo de transformer, mecanismo de atencion, encoder visual) no se detalla en la informacion disponible.

El ajuste fino se realizo sobre el dataset `mrpero23/sort1_20261220_122137`, con 100 episodios, 140.937 fotogramas a 30 FPS y la tarea "sort cubes based on colors". La configuracion de entrenamiento fue: 15.000 pasos, batch size 24, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.7.0. No se indica si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens o composicion del dataset.

## Capacidades

- Generacion de acciones de robot (politica de control) a partir de observaciones multimodales: estado articular de 6 dimensiones y tres imagenes RGB de 480x640.
- Percepcion visual mediante tres camaras simultaneas (fija, fija secundaria y de pinza).
- Ejecucion de tareas de manipulacion aprendidas por imitacion: clasificacion de cubos por color.
- Control de robots del tipo `so_follower` mediante el pipeline de rollout de LeRobot.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue.

## Casos de uso

- Clasificacion de cubos por color en laboratorio: el modelo ejecuta directamente la tarea para la que fue entrenado sobre un `so_follower` con tres camaras, usando `lerobot-rollout` con `--task="sort cubes based on colors"`.
- Banco de pruebas de imitation learning: sirve como referencia reproducible para comparar configuraciones de entrenamiento (pasos, batch, learning rate) en tareas de sorting.
- Prototipado de politicas VLA: permite validar el flujo completo de LeRobot (grabacion de datos, entrenamiento, rollout) antes de escalar a tareas mas complejas.
- Investigacion en generalizacion de VLA: al derivar de π₀.₅, permite estudiar como un ajuste fino pequeno (100 episodios) adapta un modelo de proposito general a una tarea nueva.
- Automatizacion de tareas de pick-and-place con objetos coloreados: el modelo produce acciones de 6 dimensiones adecuadas para pinzas y brazos de 6 grados de libertad.
- Educacion y formacion en robotica: ejemplo completo y documentado de fine-tuning de un VLA con LeRobot 0.7.0, util para cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=mrpero23/pi05_sort1`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa 73,5 GB, lo que da una idea del espacio en disco necesario, aunque no de la VRAM de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrpero23/pi05_sort1 | no disponible | no disponible | sin evaluacion publicada | gemma | Hugging Face (12 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| π₀.₅ (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible en la informacion | blog y OpenPI |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta ajustado a una unica tarea ("sort cubes based on colors") y a un robot concreto (`so_follower`); no se espera generalizacion fuera de ese dominio.
- No hay resultados de evaluacion publicados: el rendimiento real en tareas de sorting es desconocido.
- Requiere que las camaras y sus nombres (`fix`, `fix1`, `grip`) coincidan exactamente con las claves de observacion usadas en entrenamiento.
- Licencia Gemma: existen restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no disponibles; el modelo no es de texto general.
- El dataset de entrenamiento es pequeno (100 episodios) y de un unico autor, lo que limita la diversidad de condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrpero23/pi05_sort1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/mrpero23/sort1_20261220_122137
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mrpero23/sort1_20261220_122137
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
