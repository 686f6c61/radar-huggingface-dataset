# autorobo/pi0_lora_vials_real_v1_b32

## Resumen

`autorobo/pi0_lora_vials_real_v1_b32` es un ajuste fino (LoRA) del modelo fundacional de robotica π₀ (Pi0) de Physical Intelligence, adaptado mediante LeRobot de Hugging Face para una tarea concreta de manipulacion robotica: coger un vial y colocarlo en una gradilla. El modelo base π₀ es una politica generalista Vision-Language-Action (VLA) que combina un modelo de lenguaje preentrenado con un experto de acciones para controlar robots a partir de instrucciones en lenguaje natural e imagenes de camara.

Este checkpoint concreto se ha entrenado sobre el dataset `autorobo/vials_real_v1`, compuesto por 430 episodios y 319.712 fotogramas a 30 FPS, recogidos en un robot `so101_follower` con dos camaras (una ego y una RealSense D455 externa). El resultado es una politica de imitacion especializada que mapea observaciones visuales y de estado articular (6 dimensiones) a acciones de 6 dimensiones.

Es relevante porque demuestra el flujo tipico de adaptacion de un modelo fundacional robotico a una tarea industrial o de laboratorio concreta mediante fine-tuning de bajo rango, un patron cada vez mas comun para desplegar robots de bajo coste en entornos controlados. El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀ (transformer con modelo de lenguaje y experto de acciones); implementacion LeRobot/OpenPI |
| Parametros totales | no disponible (el adaptador LoRA no publica recuento; el modelo base π₀ no declara cifra en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles: "Pick up the vial and place it in the rack") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo base π₀ es una politica VLA generalista que fusiona un modelo de lenguaje preentrenado (para interpretar instrucciones en lenguaje natural) con un modulo experto de acciones que genera comandos motores continuos. La implementacion usada aqui es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. Este checkpoint concreto incorpora un adaptador LoRA sobre `lerobot/pi0_base`, lo que reduce el coste de entrenamiento y el tamano del artefacto frente a un fine-tuning completo.

El entrenamiento se realizo durante 24.000 pasos con batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.1. El dataset `autorobo/vials_real_v1` contiene 430 episodios (319.712 fotogramas a 30 FPS) de una unica tarea de pick-and-place. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset original de π₀ ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robotico visomotor: genera acciones de 6 dimensiones a partir de dos vistas de camara (ego y D455) y del estado articular.
- Ejecucion de instrucciones en lenguaje natural: acepta una descripcion de tarea ("Pick up the vial and place it in the rack") y la sigue.
- Politica de imitacion especializada: aprende una tarea concreta de pick-and-place a partir de demostraciones reales.
- Entrada multimodal visual: procesa dos flujos de imagen de 3x480x640 simultaneamente.
- Integracion con el ecosistema LeRobot: rollout via `lerobot-rollout`, reentrenamiento via `lerobot-train`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, thinking mode, audio ni vision general fuera del control robotico.

## Casos de uso

- Manipulacion de viales en laboratorio: el modelo ejecuta la tarea de coger un vial y depositarlo en una gradilla, adecuado para automatizar rutinas repetitivas en entornos de laboratorio con el robot SO-101.
- Prototipado rapido de politicas con LeRobot: sirve como referencia de un fine-tuning LoRA sobre π₀, util para equipos que quieran replicar el pipeline con sus propios datos.
- Validacion de hardware de bajo coste: permite probar el brazo `so101_follower` con dos camaras en tareas de pick-and-place antes de invertir en robots industriales.
- Benchmark interno de imitacion: al ser un checkpoint reproducible (semilla y configuracion documentadas), puede usarse como linea base para comparar nuevas tecnicas de entrenamiento.
- Investigacion en VLA: punto de partida para estudiar el efecto del fine-tuning LoRA sobre modelos fundacionales roboticos en tareas especificas.
- Automatizacion de tareas pick-and-place en entornos controlados: con las dos camaras y el estado articular, el modelo puede desplegarse en celdas de trabajo donde la posicion de los objetos sea relativamente estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 2,7 GB, lo que sugiere que el adaptador LoRA y los pesos asociados caben en GPUs de consumo, pero el modelo base π₀ completo puede requerir mas memoria.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento se realizo con `--policy.device=cuda`.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (2,7 GB), pero no confirmado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput: no disponibles; el control se ejecuta a 30 FPS segun el dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autorobo/pi0_lora_vials_real_v1_b32` | no disponible (LoRA sobre π₀) | no disponible | Pick-and-place de viales | Apache 2.0 | Hugging Face |
| `lerobot/pi0_base` | no disponible | no disponible | Politica VLA generalista | Apache 2.0 | Hugging Face |
| π₀ original (Physical Intelligence) | no disponible | no disponible | Politica VLA generalista multi-robot | no disponible | OpenPI (codigo abierto) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha entrenado para la tarea "Pick up the vial and place it in the rack"; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion: la model card no reporta tasa de exito ni pruebas en robot real, por lo que se desconoce su fiabilidad.
- Dependencia del hardware: requiere el robot `so101_follower` y dos camaras con nombres y indices concretos (`ego`, `external_D455`); cualquier cambio en la configuracion puede degradar el rendimiento.
- Riesgo de alucinacion motora: como politica de imitacion, puede generar acciones incorrectas ante posiciones, iluminacion o distractores no vistos en el dataset.
- Sesgos del dataset: 430 episodios de una unica tarea y un unico entorno limitan la robustez ante variaciones.
- Idioma: las instrucciones se proporcionan en ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base π₀ y sus dependencias deben verificarse por separado.
- Sin cuantizaciones documentadas: no se ofrecen variantes GGUF ni int8/int4, lo que limita el despliegue en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/pi0_lora_vials_real_v1_b32
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_real_v1
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: no disponible como enlace directo en la informacion proporcionada
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guia de LeRobot para π₀: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_real_v1
