# knight7024/smolvla_pick_and_place_hair_roll_final

## Resumen

SmolVLA es un modelo compacto de vision-language-action (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. Esta ficha concreta, `knight7024/smolvla_pick_and_place_hair_roll_final`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un dataset propio de 60 episodios centrado en una unica tarea de pick-and-place: recoger un rulo de pelo y depositarlo dentro de una caja. El modelo resultante tiene 450 millones de parametros y ocupa 0,9 GB en el repositorio, lo que lo hace desplegable en hardware de consumo.

La relevancia de este tipo de politicas radica en que demuestran el flujo completo de imitacion end-to-end: grabar demostraciones con un robot SO-100/SO-101, entrenar una politica VLA y ejecutarla en bucle cerrado con `lerobot-rollout`. No es un modelo de proposito general, sino una politica especializada y de nicho, util como referencia para quien quiera replicar el pipeline en sus propios objetos y tareas.

Conviene subrayar que no se han publicado resultados de evaluacion en la model card, por lo que el rendimiento real de la politica no esta cuantificado de forma oficial. La licencia Apache 2.0 permite uso comercial, pero la especializacion extrema limita su aplicabilidad fuera del escenario entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer multimodal con experto de accion) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica configuracion MoE en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robotica; instrucciones en ingles en el ejemplo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA combina un codificador visual y de lenguaje con un modulo de generacion de acciones, siguiendo el diseno descrito en el paper arXiv:2506.01844. La politica consume tres camaras (dos a 256x256 y una a 480x640, etiquetada como `empty_camera_0`) mas un vector de estado de 6 dimensiones, y produce un vector de accion tambien de 6 dimensiones. El modelo esta pensado para inferencia en hardware de consumo, lo que justifica su tamano contenido de 450M de parametros.

El fine-tuning se realizo sobre el dataset `knight7024/pick_and_place_hair_roll_final`, compuesto por 60 episodios y 43.285 frames a 30 FPS, con una unica tarea instruida en lenguaje natural. La configuracion de entrenamiento reportada es de 100.000 pasos, batch size 4, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.0. No se documenta en la informacion proporcionada si hubo RLHF, DPO ni detalles sobre la composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Control robotico de manipulacion end-to-end a partir de imagenes y estado propioceptivo.
- Ejecucion de una tarea concreta de pick-and-place guiada por instruccion en lenguaje natural ("Pick up the hair roller and place it inside the box.").
- Fusion multimodal de tres flujos de camara mas estado del robot en una unica politica.
- Salida de acciones continuas de 6 dimensiones compatible con el robot `so_follower`.
- Integracion nativa con el stack LeRobot (`lerobot-rollout`, `lerobot-train`).
- Reentrenamiento y fine-tuning sobre nuevos datasets mediante `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Replicacion de pipeline de imitacion: sirve como ejemplo completo de grabacion de datos, entrenamiento y despliegue en un robot SO-100/SO-101, util para equipos que quieran montar su primer flujo VLA.
- Automatizacion de una celda de pick-and-place concreta: la politica ejecuta la tarea de recoger el rulo y colocarlo en la caja en bucle cerrado, adecuada para demostraciones o entornos controlados con el mismo objeto.
- Base para fine-tuning en tareas propias: al partir de `lerobot/smolvla_base` y estar bajo Apache 2.0, se puede reentrenar con un dataset nuevo siguiendo el comando `lerobot-train` documentado.
- Benchmark interno de infraestructura robotica: permite validar camaras, calibracion y latencia del robot antes de invertir en datasets mayores.
- Docencia y prototipado en robotica: el tamano de 450M y 0,9 GB facilita ejecutarlo en estaciones de trabajo con una sola GPU consumer.
- Pruebas de robustez visual: al depender de tres camaras, sirve para estudiar como afectan cambios de iluminacion o posicion del objeto en una politica VLA pequena.
- Evaluacion comparativa de metodos de imitacion: util como linea base frente a otras politicas LeRobot sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (450M parametros, 0,9 GB en safetensors) es esperable que quepa en GPUs consumer de 8 GB o menos, aunque no se confirma en la informacion.
- GPU recomendadas: no especificadas; el modelo base se describe como desplegable en hardware de consumo.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no se documenta una lista concreta.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) y entrenamiento con `lerobot-train`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_pick_and_place_hair_roll_final | 450M | no disponible | Pick-and-place de rulo de pelo | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base para fine-tuning | no disponible en la informacion | Hugging Face |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Politicas de imitacion | no disponible | Hugging Face / LeRobot |

La comparacion cuantitativa con alternativas no es posible con los datos proporcionados; solo se confirma que este modelo es un fine-tuning de `lerobot/smolvla_base`.

## Limitaciones y advertencias

- Especializacion extrema: entrenado para una unica tarea y un unico objeto; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito ni pruebas de robustez, por lo que el rendimiento real es desconocido.
- Dependencia de configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento; un montaje distinto invalida la politica.
- Dependencia del robot: disenado para `so_follower`; no se garantiza su funcionamiento en otras plataformas.
- Riesgo de sobreajuste: 60 episodios y 100.000 pasos de entrenamiento sugieren alta sensibilidad a posiciones, iluminacion y distractores no vistos.
- Sin datos de sesgos, alucinacion o multilingue: al ser una politica robotica, estas categorias no aplican igual que en LLM, pero tampoco se documentan.
- Licencia Apache 2.0 permite uso comercial, pero la utilidad practica queda limitada al escenario entrenado.
- Modelo de nicho con muy pocas descargas (31) y sin likes: no hay validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knight7024/smolvla_pick_and_place_hair_roll_final
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/knight7024/pick_and_place_hair_roll_final
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=knight7024/pick_and_place_hair_roll_final
