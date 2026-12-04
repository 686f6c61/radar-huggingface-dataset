# autorobo/pi0_lora_vials_all_v1_b32

## Resumen

pi0_lora_vials_all_v1_b32 es un ajuste fino mediante LoRA del modelo fundacional de robotica pi0 (Pi0) de Physical Intelligence, publicado por el usuario autorobo a traves de la libreria LeRobot de Hugging Face. Se trata de una politica Vision-Language-Action (VLA) especializada en una unica tarea de manipulacion: coger un vial y colocarlo en una gradilla. El modelo base pi0 es un modelo generalista que interpreta entradas visuales, instrucciones en lenguaje natural y genera acciones motoras para distintos robots.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje general, sino un checkpoint de imitacion entrenado sobre un dataset propio de 621 episodios y 387.069 fotogramas a 30 FPS, con el robot so101_follower y dos camaras (ego y external_D455). El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0, lo que permite reutilizacion comercial con atribucion.

Al ser un ajuste LoRA sobre pi0_base, hereda la arquitectura del modelo fundacional, pero la model card no detalla parametros totales, longitud de contexto ni composicion del dataset de preentrenamiento. La informacion disponible se limita a la configuracion de entrenamiento y a las especificaciones de entrada y salida del policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi0 de Physical Intelligence; ajuste LoRA sobre lerobot/pi0_base |
| Parametros totales | no disponible (la model card no lo indica; el repo pesa 2,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el modelo recibe instrucciones en lenguaje natural, pero no se especifican idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA del checkpoint lerobot/pi0_base, que a su vez es la implementacion en LeRobot del modelo pi0 original de Physical Intelligence, adaptada desde el repositorio OpenPI. pi0 es una politica generalista Vision-Language-Action: combina un codificador visual, un modelo de lenguaje que interpreta la instruccion y un decodificador de acciones que emite comandos motores continuos. La model card no detalla la arquitectura interna (numero de capas, dimension del transformer, mecanismo de atencion) ni el volumen de datos de preentrenamiento del modelo base.

El ajuste se realizo sobre el dataset autorobo/vials_all_v1, compuesto por 621 episodios y 387.069 fotogramas a 30 FPS, con la tarea "Pick up the vial and place it in the rack". La configuracion de entrenamiento fue de 24.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot 0.6.1. No se documenta si hubo RLHF, DPO ni ninguna etapa de alineacion adicional; se trata de aprendizaje por imitacion supervisado sobre demostraciones.

Las entradas del policy son el estado del robot (vector de 6 dimensiones) y dos imagenes de 3x480x640 (camaras ego y external_D455); la salida es un vector de accion de 6 dimensiones. El robot objetivo es el so101_follower.

## Capacidades

- Generacion de acciones motoras continuas de 6 dimensiones para el robot so101_follower.
- Percepcion visual multimodal a partir de dos camaras simultaneas (ego y external_D455) a 480x640.
- Interpretacion de instrucciones en lenguaje natural para condicionar la tarea (la model card usa la instruccion "Pick up the vial and place it in the rack").
- Ejecucion de una tarea especifica de manipulacion: coger un vial y colocarlo en una gradilla.
- Control en bucle cerrado a 30 FPS, segun la frecuencia del dataset de entrenamiento.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingues ni de audio.

## Casos de uso

- Automatizacion de laboratorio: el policy puede ejecutar la tarea de recogida y colocacion de viales en gradillas dentro de un flujo de trabajo de laboratorio, sustituyendo la manipulacion manual repetitiva con el robot so101_follower.
- Prototipado de pipelines de imitacion: sirve como referencia para equipos que quieran entrenar sus propias politicas VLA con LeRobot partiendo de pi0_base y un dataset propio de demostraciones.
- Validacion de hardware so101: permite comprobar la integracion de camaras, calibracion y puerto del robot antes de invertir en datasets mayores.
- Investigacion en manipulacion robotica: util como baseline especializado en una tarea de pick-and-place para comparar tecnicas de ajuste fino (LoRA frente a entrenamiento completo).
- Demostraciones y docencia: el comando lerobot-rollout permite reproducir la politica en vivo durante sesiones formativas sobre aprendizaje por imitacion.
- Pruebas de robustez visual: al depender de dos camaras, permite estudiar como afectan cambios de iluminacion, posicion de objetos o distracciones al rendimiento de una politica VLA ajustada.
- Base para ajustes posteriores: al ser un LoRA sobre pi0_base, puede servir como punto de partida para fine-tunings en tareas relacionadas dentro del mismo entorno de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,7 GB en safetensors, lo que da una cota inferior orientativa, pero la model card no especifica requisitos de memoria ni cuantizaciones.
- GPU recomendadas: no disponible. La guia de LeRobot recomienda ejecutar con `--policy.device=cuda`, pero no se detallan modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: LeRobot, mediante el comando `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a politicas roboticas.
- Latencia y throughput: no disponibles. La frecuencia del dataset es de 30 FPS, pero no se garantiza que la inferencia alcance esa tasa en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/pi0_lora_vials_all_v1_b32 | no disponible | no disponible | Pick-and-place de viales con so101_follower | apache-2.0 | Hugging Face (24 descargas) |
| lerobot/pi0_base | no disponible | no disponible | Politica VLA generalista | no disponible en la informacion proporcionada | Hugging Face |
| pi0 original (Physical Intelligence) | no disponible | no disponible | Politica VLA generalista multi-robot | no disponible en la informacion proporcionada | OpenPI (codigo abierto) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a la relacion de dependencia: este checkpoint es un ajuste LoRA del modelo base lerobot/pi0_base, que a su vez implementa pi0.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha entrenado para la tarea "Pick up the vial and place it in the rack" con el robot so101_follower; no se espera que generalice a otras tareas, objetos o morfologias sin reentrenamiento.
- Dependencia de hardware concreto: requiere el robot so101_follower y dos camaras con los nombres y resoluciones exactos del entrenamiento (ego y external_D455 a 480x640); un montaje distinto invalida la politica.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su fiabilidad en produccion.
- Riesgo de sobreajuste al entorno: al entrenarse sobre 621 episodios de un unico dataset, es probable que sea sensible a cambios de iluminacion, posiciones de objetos o distracciones no vistas durante el entrenamiento.
- Sesgos: no documentados, pero al derivar de un modelo base entrenado con datos no especificados, puede heredar sesgos visuales o de instrucciones de dicho preentrenamiento.
- Alucinacion: en el contexto de politicas roboticas, el riesgo se traduce en acciones fisicas incorrectas o inseguras, no en texto inventado; no hay evaluacion de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base pi0 y su implementacion en OpenPI pueden tener condiciones adicionales que la model card no detalla.
- Idiomas: no se especifica que idiomas entiende para las instrucciones de texto, lo que limita su uso mas alla del ingles de la tarea documentada.
- Fecha de creacion futura: el repositorio figura creado el 2026-11-27, dato que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/pi0_lora_vials_all_v1_b32
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
- Blog de pi0 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Guia de pi0 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
