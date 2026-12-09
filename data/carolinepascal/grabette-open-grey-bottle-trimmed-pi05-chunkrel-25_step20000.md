# CarolinePascal/grabette-open-grey-bottle-trimmed-pi05-chunkrel-25_step20000

## Resumen

`grabette-open-grey-bottle-trimmed-pi05-chunkrel-25_step20000` es un modelo de vision-lenguaje-accion (VLA) publicado por la usuaria CarolinePascal en Hugging Face, resultado de un ajuste fino del modelo base `lerobot/pi05_base` de Physical Intelligence. Pi05 (π₀.₅) es la evolucion de π₀ disenada para generalizacion en entornos abiertos; esta version concreta ha sido entrenada para una unica tarea robotica: abrir una botella gris. El modelo se distribuye a traves de la libreria LeRobot y se ejecuta sobre el robot `grabette` con dos camaras.

El modelo consume dos imagenes de 360x480 pixeles (camaras izquierda y derecha) mas un vector de estado de 4 dimensiones, y produce un vector de accion de 16 dimensiones. Cuenta con 4.143.404.816 parametros (aproximadamente 4,1 mil millones) almacenados en formato safetensors, aunque el repositorio ocupa 489,7 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento.

Su relevancia es acotada: no es un modelo de proposito general sino una politica de imitacion especializada, entrenada con 99 episodios y 23.695 fotogramas a 30 FPS sobre un unico dataset local. Resulta util como ejemplo reproducible de ajuste fino de pi05 con LeRobot, pero no como modelo de razonamiento o generacion de texto. No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi05, implementacion LeRobot del repositorio OpenPI de Physical Intelligence |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robotico; la tarea se especifica en ingles: "open the grey bottle") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | grabette |
| Camaras de entrada | left_cam0, right_cam0 (3, 360, 480) |
| Entrada de estado | observation.state (4,) |
| Salida de accion | action (16,) |
| Tamano del repositorio | 489,7 GB |
| Libreria | lerobot 0.6.1 |
| Dataset de entrenamiento | local/open-grey-bottle-trimmed_act_graspproj_480x360 |
| Episodios / fotogramas | 99 episodios / 23.695 fotogramas a 30 FPS |
| Pasos de entrenamiento | 20.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de `lerobot/pi05_base`, un VLA de Physical Intelligence que combina percepcion visual y comprension del lenguaje con generacion de acciones motoras. La implementacion utilizada es la de LeRobot, adaptada del repositorio OpenPI. La politica recibe dos flujos de imagen (camaras izquierda y derecha), un vector de estado propioceptivo de 4 dimensiones y una instruccion en lenguaje natural, y emite un vector de accion de 16 dimensiones que se ejecuta sobre el robot `grabette`.

El entrenamiento se realizo mediante imitacion (behavior cloning) sobre un dataset local de 99 episodios y 23.695 fotogramas grabados a 30 FPS, todos correspondientes a la tarea "open the grey bottle". Se ejecutaron 20.000 pasos con batch de 16, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, usando LeRobot 0.6.1. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; tampoco se detalla la composicion exacta del dataset mas alla del nombre del repositorio. El sufijo `chunkrel-25` del identificador sugiere alguna configuracion de chunking relativo con tamano 25, aunque el autor no lo describe explicitamente.

## Capacidades

- Control robotico de imitacion para una unica tarea: abrir una botella gris sobre el robot `grabette`.
- Percepcion visual estereo a partir de dos camaras de 360x480 pixeles.
- Fusion de estado propioceptivo de 4 dimensiones con imagenes para generar acciones de 16 dimensiones.
- Condicionamiento por instruccion en lenguaje natural (la tarea se pasa como texto: "open the grey bottle").
- Ejecucion en bucle cerrado mediante `lerobot-rollout` con estrategia base.
- No dispone de capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes multi-paso ni vision de proposito general.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Automatizacion de una tarea de manipulacion especifica: abrir una botella gris en un entorno controlado con el robot `grabette`, usando las dos camaras y el estado propioceptivo como unica entrada. Es adecuado porque el modelo fue entrenado exactamente para esa tarea y ese hardware.
- Banco de pruebas para ajuste fino de pi05 con LeRobot: sirve como referencia reproducible de un pipeline completo (dataset, entrenamiento, rollout) con hiperparametros documentados (20.000 pasos, batch 16, lr 2,5e-05).
- Investigacion en imitation learning: permite reproducir el flujo de entrenamiento de una politica VLA sobre un dataset pequeno (99 episodios) y comparar variantes de chunking o configuracion.
- Demostraciones de robotica en laboratorio: util para validar la integracion de camaras estereo y estado de 4 dimensiones en el bucle de control a 30 FPS.
- Generacion de datos sinteticos de politica: el modelo puede ejecutarse con `lerobot-rollout` para producir trayectorias que luego se analicen o se reutilicen en experimentos de evaluacion.
- Docencia y formacion: ejemplo concreto de como se estructura una model card de LeRobot, que entradas y salidas espera y como se lanza el entrenamiento y la inferencia.
- Prototipado de tareas de apertura de recipientes: punto de partida para ajustar el modelo a botellas de otras formas o colores mediante fine-tuning adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota "No evaluation results have been provided for this policy yet". No se dispone de tasas de exito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 4,14 mil millones de parametros, una estimacion orientativa en fp16 seria de unos 8-9 GB solo para pesos, a los que habria que sumar el estado del optimizador si se entrena y los buffers de imagen; no obstante, el autor no publica cifras.
- GPU recomendadas: no disponible. La configuracion de entrenamiento usa `--policy.device=cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada. Por tamano de parametros podria caber en GPUs de 16-24 GB, pero el repositorio de 489,7 GB sugiere artefactos adicionales que complican la estimacion.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grabette-open-grey-bottle-trimmed-pi05 (este) | 4.143.404.816 | no disponible | Abrir botella gris con robot grabette | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible en la informacion proporcionada | no disponible | VLA base de proposito general para robotica | no disponible en la informacion proporcionada | Hugging Face |
| π₀ (pi0) de Physical Intelligence | no disponible en la informacion proporcionada | no disponible | VLA predecesor de pi05 | no disponible en la informacion proporcionada | Repositorio OpenPI |

No se dispone de datos suficientes para comparar rendimiento, contexto o parametros con alternativas de la misma categoria mas alla del modelo base declarado.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para la tarea "open the grey bottle" sobre el robot `grabette`; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito ni validacion en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dataset muy pequeno: 99 episodios y 23.695 fotogramas limitan la robustez ante variaciones de iluminacion, posicion del objeto o distracciones.
- Dependencia de hardware concreto: requiere el robot `grabette` y dos camaras con los nombres `left_cam0` y `right_cam0`; los indices y puertos deben coincidir con los de entrenamiento.
- Repositorio de gran tamano (489,7 GB): la descarga y el almacenamiento pueden ser costosos; conviene revisar que artefactos contiene antes de clonarlo.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto: la model card no los documenta; al ser un modelo de accion, el riesgo principal es ejecutar movimientos incorrectos, no generar texto erroneo.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo base `lerobot/pi05_base` puede tener condiciones propias que conviene verificar antes de redistribuir.
- Ausencia de datos de cuantizacion: no se documentan formatos GGUF ni int8/int4, lo que limita el despliegue en hardware de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-open-grey-bottle-trimmed-pi05-chunkrel-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/open-grey-bottle-trimmed_act_graspproj_480x360
- Blog de pi05 en Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/open-grey-bottle-trimmed_act_graspproj_480x360
