# Damirchik/pi05-aloha-mix-v1

## Resumen

pi05-aloha-mix-v1 es un fine-tuning del modelo base lerobot/pi05_base, un modelo de politica visuomotora (vision-language-action, VLA) orientado a control robotico. Lo desarrolla el usuario Damirchik y se distribuye a traves de Hugging Face con la libreria LeRobot 0.7.0. El modelo resuelve el problema de generar trayectorias de control para un robot bimanual de estilo ALOHA, tomando como entrada tres imagenes RGB sincronizadas y el estado articular actual, y produciendo una secuencia de objetivos de articulaciones absolutos.

Se trata de un checkpoint de investigacion publicado sin validacion en hardware real: el propio autor indica que el modelo no se ha probado todavia en el robot. El repositorio ocupa 16,6 GB en pesos fp32 y el checkpoint util se encuentra en el subdirectorio `step_010000/`. El modelo deriva de la familia pi0.5 de Physical Intelligence y conserva la licencia Gemma del modelo base.

La relevancia es acotada: es un artefacto de experimentacion para el ecosistema LeRobot, no un modelo listo para produccion. No hay datos publicados de rendimiento, benchmarks ni evaluaciones cerradas, y el numero de descargas y likes es cero en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5; no disponible el detalle interno de capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo opera sobre observaciones puntuales, no sobre texto largo) |
| Tipos de cuantizacion | no disponible; los pesos publicados estan en fp32 |
| Idiomas soportados | no disponible (las instrucciones de tarea son en ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria lerobot) |
| Entradas | 3 imagenes RGB [1, 3, 480, 640] float32 en [0, 1] + estado articular [1, 14] float32 + prompt de tarea |
| Salidas | Chunk de acciones [1, 50, 14] con objetivos articulares absolutos a 30 Hz |
| Frecuencia de control | 30 Hz |
| Tamano del repositorio | 16,6 GB |
| Modelo base | lerobot/pi05_base |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de lerobot/pi05_base, la implementacion en LeRobot de la familia pi0.5 de Physical Intelligence. La arquitectura es de tipo vision-language-action: un backbone de vision y lenguaje que condiciona la generacion de acciones motoras. El modelo consume tres camaras (vista superior y munecas izquierda y derecha), el vector de posiciones articulares y una instruccion en lenguaje natural, y emite un chunk de 50 pasos de acciones a 30 Hz.

El entrenamiento se realizo con LeRobot 0.7.0 sobre un dataset mixto de tareas ALOHA (de ahi el sufijo "mix"), con al menos dos tareas documentadas: recoger una lata de judias verdes y dejarla en un cuenco verde, y doblar un pano. No se especifica el numero de episodios, tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO. El checkpoint publicado corresponde al paso 10.000 (`step_010000/`). Los preprocesadores y posprocesadores incluidos en el repositorio realizan las conversiones de espacio de observacion y accion, de modo que el usuario entrega observaciones crudas y recibe objetivos absolutos.

## Capacidades

- Generacion de trayectorias de control bimanual para robots de 14 articulaciones (7 por brazo: waist, shoulder, elbow, forearm_roll, wrist_angle, wrist_rotate, gripper).
- Percepcion visual multi-camara: procesa simultaneamente vista superior y dos vistas de muneca a 480x640.
- Condicionamiento por instruccion en lenguaje natural (prompts en ingles).
- Prediccion de chunks de accion de 50 pasos, lo que reduce la frecuencia de inferencia necesaria para control a 30 Hz.
- Control de pinza con rango normalizado de 0 a 0,1 y articulaciones en radianes.
- No dispone de tool calling, function calling, razonamiento multi-paso textual, ni capacidades de audio o vision general fuera del contexto robotico.

## Casos de uso

- Investigacion en manipulacion bimanual: servir como punto de partida para fine-tuning sobre nuevos datasets ALOHA con LeRobot 0.7.0, aprovechando que el pipeline de pre/post-procesado ya esta incluido.
- Reproduccion de experimentos pi0.5: comparar el comportamiento de un fine-tuning especifico frente al modelo base lerobot/pi05_base en tareas de picking and placing.
- Benchmarking de infraestructura de inferencia robotica: medir latencia real de `predict_action_chunk` con tres camaras a 480x640 en una GPU concreta.
- Pruebas de integracion con simuladores ALOHA: validar el formato de observacion y accion antes de desplegar en hardware fisico.
- Desarrollo de politicas de doblado de tejidos: la tarea "Fold the cloth" permite estudiar el comportamiento del modelo en manipulacion deformable.
- Docencia y formacion: ejemplo didactico de un pipeline VLA completo con LeRobot, desde la descarga del checkpoint hasta la ejecucion del chunk de acciones.
- Base para aumentar datos: combinar este checkpoint con datasets propios y reentrenar, dado que la licencia Gemma permite uso comercial con condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta tasas de exito, ni en simulacion ni en robot real, y senala explicitamente que el checkpoint no se ha probado en hardware.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan 16,6 GB, por lo que la inferencia requiere al menos 17-20 GB de VRAM contando activaciones y las tres imagenes de entrada.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp32; una RTX 3090 de 24 GB podria ser suficiente en el limite.
- GPU de consumo: cabe en RTX 4090 y RTX 3090; no cabe en tarjetas de 16 GB o menos en fp32.
- Despliegue: la libreria oficial es LeRobot 0.7.0 (`pip install "lerobot[pi]==0.7.0"`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos VLA.
- Latencia y throughput: no disponibles; dependen de la GPU y del coste del backbone de vision, no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Damirchik/pi05-aloha-mix-v1 | no disponible | no disponible | VLA bimanual ALOHA | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base pi0.5 | no disponible en esta ficha | Hugging Face |
| OpenVLA | 7B (reportado por el proyecto) | no disponible | VLA de proposito general | no disponible en esta ficha | Hugging Face |
| pi0 (Physical Intelligence) | no disponible | no disponible | VLA de proposito general | no disponible en esta ficha | no disponible |

La comparativa es orientativa: no se dispone de datos de rendimiento de ninguno de los modelos en la informacion proporcionada, por lo que solo se comparan categoria y disponibilidad.

## Limitaciones y advertencias

- No validado en robot real: el autor afirma que el checkpoint no se ha probado en hardware, por lo que su comportamiento fisico es desconocido.
- Sin benchmarks ni tasas de exito publicadas; imposible estimar fiabilidad.
- Solo dos tareas documentadas ("Pick up the green beans can..." y "Fold the cloth."); el vocabulario de instrucciones esta muy acotado.
- Dependencia estricta del formato de entrada: tres camaras concretas, estado de 14 articulaciones y orden articular especifico; cualquier desviacion invalida la inferencia.
- Riesgo de alucinacion motora: como todo modelo generativo de acciones, puede producir trayectorias fisicamente invalidas o inseguras; requiere limites de par, paradas de emergencia y supervision.
- Sesgos desconocidos: no se documenta la composicion demografica ni la variabilidad de escenas del dataset de entrenamiento.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones de uso y obligaciones de atribucion; revisar antes de desplegar.
- Idiomas: las instrucciones de tarea estan en ingles; no hay soporte multilingue documentado.
- Repositorio de 16,6 GB en fp32: la descarga y el almacenamiento son costosos y no hay versiones cuantizadas publicadas.
- Cero descargas y cero likes: sin comunidad que haya validado el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Damirchik/pi05-aloha-mix-v1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Libreria LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot
- Licencia Gemma: https://ai.google.dev/gemma/terms
