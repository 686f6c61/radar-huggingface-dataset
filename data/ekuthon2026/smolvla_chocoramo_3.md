# Ekuthon2026/smolvla_chocoramo_3

## Resumen

smolvla_chocoramo_3 es un modelo de vision-lenguaje-accion (VLA) compacto, resultado del ajuste fino del modelo base lerobot/smolvla_base sobre un conjunto de datos propio de imitacion robotica. Lo desarrolla el usuario Ekuthon2026 en el contexto de LeRobot, la libreria de Hugging Face para aprendizaje automatico en robotica real. El modelo resuelve el problema de mapear observaciones visuales y de estado articular a comandos de accion de bajo nivel, es decir, convierte lo que ve y siente un brazo robotico en las seis dimensiones de accion que necesita para ejecutar una tarea concreta.

El modelo tiene 450.046.176 parametros (unos 450 millones) y esta especializado en una unica tarea: "chocoramo", ejecutada sobre un robot de tipo so_arm101 con dos camaras (muneca y estatica). No es un modelo de proposito general, sino una politica de imitacion entrenada con 16.129 fotogramas a 50 FPS procedentes de 26 episodios de demostracion. Su relevancia radica en que demuestra el flujo completo de LeRobot: grabar datos, ajustar un VLA compacto y desplegarlo en hardware de consumo.

La arquitectura subyacente es SmolVLA, presentada en el paper arXiv:2506.01844, que combina un codificador visual-lenguaje con un decodificador de acciones y esta pensada para ejecutarse en GPUs de gama consumer. La licencia es Apache 2.0, lo que facilita su reutilizacion y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer con codificador VLM y decodificador de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de robotica; la entrada textual es la instruccion de tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion compacto que acopla un codificador visual-lenguaje preentrenado con un decodificador que genera secuencias de acciones. La politica consume dos flujos de imagen de 480x480 (camara de muneca y camara estatica), un vector de estado de 6 dimensiones y una instruccion de tarea en lenguaje natural, y produce un vector de accion de 6 dimensiones. El ajuste fino se realizo desde lerobot/smolvla_base con la libreria LeRobot 0.6.0.

El entrenamiento se hizo por imitacion supervisada sobre el dataset Ekuthon2026/chocoramoez: 26 episodios, 16.129 fotogramas a 50 FPS, todos ellos de la tarea "chocoramo". La configuracion fue de 30.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refuerzo; se trata de aprendizaje por imitacion puro. Tampoco se detalla la composicion del dataset mas alla del numero de episodios y fotogramas.

## Capacidades

- Generacion de acciones motoras de 6 dimensiones para un brazo so_arm101 a partir de observaciones visuales y de estado.
- Percepcion visual mediante dos camaras simultaneas (muneca y estatica) a resolucion 480x480.
- Condicionamiento por instruccion de tarea en lenguaje natural (la tarea "chocoramo").
- Ejecucion de politicas de imitacion en bucle cerrado sobre el robot real mediante `lerobot-rollout`.
- Ajuste fino adicional desde el modelo base con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento; es una politica robotica especializada, no un LLM conversacional.
- Capacidades multilingues: no disponibles; la unica cadena de texto relevante es el nombre de la tarea.

## Casos de uso

- Manipulacion robotica de un objeto concreto ("chocoramo") con un brazo so_arm101: el modelo traduce las imagenes de las dos camaras y el estado articular en comandos de accion para completar la tarea tras el entrenamiento por imitacion.
- Reproduccion de demostraciones grabadas: util para validar que el pipeline de captura de datos (26 episodios, 50 FPS) produce politicas ejecutables en el robot fisico.
- Prototipado de flujos de imitacion en LeRobot: sirve como ejemplo de referencia para equipos que quieran grabar su propio dataset y ajustar smolvla_base con la misma receta (30.000 pasos, batch 32, lr 1e-4).
- Despliegue en hardware de consumo: al tener unos 450 millones de parametros, puede ejecutarse en una GPU consumer, lo que permite experimentar sin infraestructura de datacenter.
- Investigacion en VLA compactos: base para comparar el rendimiento de SmolVLA en tareas de pick-and-place o manipulacion de objetos con datasets pequenos.
- Educacion y demostraciones: el comando `lerobot-rollout` con `--duration=60` permite mostrar la politica en vivo en ferias, clases o videos de validacion.
- Base para ajustes finos posteriores: al estar licenciado Apache 2.0 y derivar de smolvla_base, se puede reentrenar con nuevos datasets manteniendo el mismo formato de observaciones y acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en safetensors (7,9 GB de repo, que incluye pesos y posiblemente optimizador/checkpoints), la inferencia en precision completa requiere del orden de 2 a 4 GB de VRAM, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: no disponibles en la documentacion; por el tamano del modelo es plausible ejecutarlo en GPUs consumer, pero no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, dado el tamano, pero no confirmado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs y no a politicas roboticas.
- Latencia y throughput: no disponibles. El dataset se grabo a 50 FPS, lo que sugiere que la politica debe operar en ese orden de frecuencia, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_chocoramo_3 | 450 M | no disponible | Politica VLA para tarea "chocoramo" en so_arm101 | Apache 2.0 | Hugging Face (24 descargas) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Modelo base VLA de proposito general para robotica | no disponible en la informacion | Hugging Face |
| Otros VLA comparables (p. ej. pi0, OpenVLA) | no disponible en la informacion | no disponible | Politicas VLA de robotica | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo ha sido entrenado para la tarea "chocoramo" sobre un robot so_arm101 con dos camaras concretas; no generaliza a otras tareas, objetos ni configuraciones de camara sin reentrenamiento.
- Dataset muy pequeno: 26 episodios y 16.129 fotogramas, lo que limita la robustez frente a variaciones de iluminacion, posicion de objetos o distracciones.
- Sin resultados de evaluacion: no hay tasas de exito publicadas, por lo que no se puede afirmar su fiabilidad en produccion.
- Riesgo de sobreajuste a las condiciones exactas de grabacion (posiciones, fondo, iluminacion).
- Sesgos: no documentados, pero al ser un modelo de imitacion hereda los sesgos de las demostraciones humanas y del entorno de captura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base smolvla_base y el paper asociado deben citarse segun corresponda; conviene revisar la licencia del modelo base.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni conversacion.
- La ejecucion en robot real implica riesgos fisicos; se recomienda validar en entornos controlados y con limites de seguridad en el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ekuthon2026/smolvla_chocoramo_3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ekuthon2026/chocoramoez
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ekuthon2026/chocoramoez
