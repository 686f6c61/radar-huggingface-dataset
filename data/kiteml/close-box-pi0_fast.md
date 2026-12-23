# kiteml/close-box-pi0_fast

## Resumen

`kiteml/close-box-pi0_fast` es un checkpoint de politica robotica (vision-language-action) basado en la arquitectura π0-FAST de Physical Intelligence, afinado por kiteml sobre el modelo base `lerobot/pi0fast-base`. El modelo resuelve una tarea concreta de manipulacion bimanual: cerrar una caja utilizando dos brazos OpenYAM, a partir de tres vistas de camara y del estado articular de 14 dimensiones.

Se distribuye a traves de la libreria LeRobot de Hugging Face y cuenta con 3.449.982.704 parametros en pesos completos (unos 3,45 mil millones), con un repositorio de 7,7 GB en formato safetensors. Su relevancia es practica: sirve como ejemplo reproducible de fine-tuning de una politica VLA sobre un dataset propio de robotica, con un pipeline de entrenamiento documentado (5.000 pasos, batch size 1) y un flujo de inferencia estandar dentro de LeRobot.

No se publican tasas de exito, licencia ni idiomas soportados en la informacion disponible. El modelo no es de proposito general: es una politica especializada en una unica tarea y morfologia de robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0-FAST (vision-language-action, politica de robotica) |
| Parametros totales | 3.449.982.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi0fast-base`, la implementacion de π0-FAST en LeRobot, una politica vision-language-action que mapea observaciones multimodales (imagenes de camaras y estado del robot) a acciones continuas de control. La model card no detalla la arquitectura interna (backbone, mecanismo de atencion, tokenizacion de acciones), por lo que esos detalles no estan disponibles en la informacion proporcionada.

El fine-tuning se realizo sobre el dataset `kiteml/dual-openyam-close-box` durante 5.000 pasos con batch size 1, usando la plataforma Kite (kiteml.com). Las entradas son tres imagenes RGB de 3x480x640 (`observation.images.left_wrist`, `observation.images.right_wrist` y `observation.images.top`) mas un vector `observation.state` de 14 dimensiones; la salida es un vector `action` de 14 dimensiones, coherente con dos brazos de 7 grados de libertad. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de control continuo para manipulacion robotica bimanual (vector de 14 dimensiones).
- Percepcion visual multimodal a partir de tres camaras simultaneas (muneca izquierda, muneca derecha y vista cenital) a resolucion 480x640.
- Condicionamiento en el estado articular del robot (14 dimensiones) para control reactivo.
- Ejecucion de una tarea especifica: cerrar una caja con dos brazos OpenYAM.
- Integracion nativa con el ecosistema LeRobot (carga de politica, preprocesadores y postprocesadores).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; al tratarse de una politica de robotica, no aplican en el sentido habitual de un modelo de lenguaje.

## Casos de uso

- Automatizacion de embalaje en linea de produccion: la politica recibe las tres vistas de camara y el estado de los brazos y emite las 14 acciones articulares necesarias para cerrar la caja, integrándose en un bucle de control a frecuencia de control del robot.
- Investigacion en aprendizaje por imitacion bimanual: sirve como referencia reproducible de fine-tuning de π0-FAST sobre un dataset propio, con hiperparametros documentados (5.000 pasos, batch 1) para comparar metodologias.
- Prototipado rapido de tareas de manipulacion con brazos OpenYAM: al estar en formato LeRobot, se carga con `get_policy_class("pi0_fast").from_pretrained(...)` y se prueba directamente sobre el hardware sin conversiones adicionales.
- Benchmark interno de politicas VLA: permite comparar el rendimiento de π0-FAST frente a otros checkpoints de la misma tarea (existe `kiteml/dual-openyam-close-box-pi0_fast` con una model card mas extensa) bajo las mismas condiciones de entrada.
- Generacion de datos sinteticos de demostracion: ejecutando la politica en simulacion o en el robot se pueden recoger trayectorias adicionales para ampliar el dataset `kiteml/dual-openyam-close-box`.
- Formacion de equipos de robotica: ejemplo didactico completo del flujo Kite/LeRobot, desde el dataset hasta la inferencia con preprocesadores y postprocesadores.
- Despliegue en entornos de laboratorio con GPU unica: al tratarse de un modelo de ~3,45 mil millones de parametros, es viable en GPUs de gama alta de consumo para experimentacion, aunque no se publican requisitos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica tasa de exito para este checkpoint ("No success rate is published for this checkpoint").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano (3,45 mil millones de parametros en pesos completos, repositorio de 7,7 GB), la inferencia en precision completa requeriria del orden de 7-8 GB de VRAM solo para pesos, mas el coste de las tres imagenes de entrada y los buffers de la politica.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de gama alta de consumo (por ejemplo, RTX 4090 con 24 GB) y en GPUs de centro de datos (A100, H100) para entrenamiento o inferencia por lotes.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16 GB o mas, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: LeRobot (libreria oficial, con `get_policy_class("pi0_fast").from_pretrained` y `make_pre_post_processors`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/close-box-pi0_fast | 3.449.982.704 | no disponible | Cerrar caja con dos OpenYAM | no disponible | Hugging Face (LeRobot) |
| kiteml/dual-openyam-close-box-pi0_fast | no disponible | no disponible | Cerrar caja con dos OpenYAM | no disponible | Hugging Face (LeRobot) |
| lerobot/pi0fast-base | no disponible | no disponible | Politica VLA base (fine-tuning) | no disponible | Hugging Face (LeRobot) |

La comparativa se limita a los modelos relacionados mencionados en la informacion disponible. No hay datos de rendimiento ni de licencia para establecer una comparacion cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Especializacion extrema: la politica solo ha sido entrenada para cerrar una caja con dos brazos OpenYAM; no generaliza a otras tareas, objetos ni morfologias de robot sin reentrenamiento.
- Sin tasa de exito publicada: no hay evidencia cuantitativa de fiabilidad en la informacion disponible, lo que impide valorar su idoneidad para produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base `lerobot/pi0fast-base` antes de desplegarlo.
- Dataset de entrenamiento pequeno y concreto (5.000 pasos, batch size 1): riesgo de sobreajuste a las condiciones de iluminacion, posiciones y camaras del dataset `kiteml/dual-openyam-close-box`.
- Dependencia de hardware especifico: las entradas y salidas estan definidas para dos brazos OpenYAM con 14 dimensiones de estado y accion; otro robot requerira adaptar la configuracion.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto: no aplican los conceptos habituales de modelos de lenguaje, pero tampoco se documentan modos de fallo de la politica.
- Repositorio con muy poca traccion (5 descargas, 0 likes): no hay comunidad que haya validado el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/close-box-pi0_fast
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/dual-openyam-close-box
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Paper de π0-FAST: https://huggingface.co/papers/2501.09747
- Checkpoint alternativo para la misma tarea: https://huggingface.co/kiteml/dual-openyam-close-box-pi0_fast
- Libreria LeRobot: https://github.com/huggingface/lerobot
- Plataforma Kite: https://kiteml.com
- Documentacion de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
