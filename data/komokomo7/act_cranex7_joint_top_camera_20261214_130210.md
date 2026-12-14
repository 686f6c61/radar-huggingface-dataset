# komokomo7/act_cranex7_joint_top_camera_20261214_130210

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales. Este checkpoint concreto, publicado por el usuario komokomo7 bajo el identificador `act_cranex7_joint_top_camera_20261214_130210`, ha sido entrenado con LeRobot sobre un dataset propio de teleoperacion (`cranex7_gc_on20261214_124626`) para un robot Cranex7 con camara cenital y control articular.

El modelo resuelve el problema de la generacion de politicas de manipulacion a partir de demostraciones humanas: en lugar de aprender un mapeo paso a paso, aprende a predecir bloques de acciones coherentes, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de contacto. Es relevante para desarrolladores de robotica que quieran replicar o adaptar una politica de imitacion sobre hardware propio usando el ecosistema LeRobot.

El checkpoint pesa aproximadamente 0,2 GB, contiene 51.672.712 parametros y se distribuye en formato safetensors con licencia Apache 2.0. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto conversacional, sino que consume observaciones visuales y estado articular para emitir acciones motoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer encoder-decoder con CVAE |
| Parametros totales | 51.672.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de action chunk definido en configuracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT combina un transformer encoder-decoder con un componente de autoencoder variacional condicional (CVAE) que modela la variabilidad de las demostraciones humanas. El encoder procesa las observaciones (imagenes de la camara cenital y estado articular del robot) y el decoder genera un chunk de acciones futuras de forma conjunta, lo que mitiga el problema de la prediccion de acciones individuales con alta frecuencia de control. La innovacion principal del metodo es precisamente el "action chunking": predecir varias acciones a la vez reduce el error de compounding y permite tasas de exito elevadas en tareas de manipulacion.

El entrenamiento se realizo con LeRobot sobre el dataset `komokomo7/cranex7_gc_on20261214_124626`, compuesto por episodios de teleoperacion del robot Cranex7. No se dispone de informacion sobre el numero de episodios, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion adicional. No consta el uso de RLHF ni DPO, algo esperable en un metodo de aprendizaje por imitacion supervisado.

## Capacidades

- Generacion de politicas de control motor a partir de observaciones visuales y estado articular.
- Prediccion de action chunks (secuencias cortas de acciones) para control estable.
- Aprendizaje por imitacion a partir de datos de teleoperacion.
- Integracion con el pipeline de LeRobot para entrenamiento, evaluacion y despliegue.
- Control articular del robot Cranex7 con camara cenital como unica entrada visual.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No incorpora modo thinking, vision general, audio ni otras capacidades multimodales fuera de la percepcion visual de la tarea.

## Casos de uso

- Manipulacion robotica repetitiva: el modelo puede ejecutar tareas de pick-and-place aprendidas de demostraciones humanas, prediciendo chunks de acciones que reducen el jitter y mejoran la precision en el punto de agarre.
- Investigacion en aprendizaje por imitacion: sirve como linea base reproducible para comparar variantes de ACT, cambios en el dataset o estrategias de augmentation sobre el mismo hardware Cranex7.
- Prototipado rapido de politicas con LeRobot: un equipo puede reentrenar el checkpoint con `lerobot-train` sobre su propio dataset y evaluar con `lerobot-record` en pocas horas.
- Automatizacion de tareas de ensamblaje ligero: gracias al control articular y a la camara cenital, es adecuado para tareas que requieren posicionamiento preciso sobre una superficie de trabajo.
- Docencia y formacion en robotica: el modelo y su pipeline asociado permiten ilustrar el ciclo completo de teleoperacion, entrenamiento y evaluacion de una politica.
- Benchmark interno de hardware: al estar entrenado para un robot concreto, sirve para validar la cadena de adquisicion de datos, calibracion de camara y latencia de control antes de escalar a tareas mas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en fp32 el modelo ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090 o superiores; tambien es viable en CPU para inferencia de baja frecuencia.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integracion con el stack de Hugging Face; no se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cranex7_joint_top_camera (este) | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible | no disponible |
| VQ-BeT | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos metodos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta entrenado para un robot Cranex7 concreto con camara cenital; no es directamente transferible a otro hardware sin reentrenamiento.
- El dataset de entrenamiento es privado del autor y no se documenta su tamano ni diversidad, lo que impide evaluar el riesgo de sobreajuste.
- Riesgo de alucinacion en el sentido de acciones no validas fisicamente: la politica puede generar comandos fuera de rango si la observacion difiere de la distribucion de entrenamiento.
- No hay informacion sobre sesgos, cobertura de escenarios ni robustez ante cambios de iluminacion o posicion de objetos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa lenguaje.
- Para uso en produccion es imprescindible validar la politica en el robot real con un protocolo de evaluacion propio y limites de seguridad fisicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/komokomo7/act_cranex7_joint_top_camera_20261214_130210
- Dataset de entrenamiento: https://huggingface.co/datasets/komokomo7/cranex7_gc_on20261214_124626
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
