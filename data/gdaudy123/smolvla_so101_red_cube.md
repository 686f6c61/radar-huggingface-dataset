# gdaudy123/smolvla_so101_red_cube

## Resumen

SmolVLA para SO-101 red cube pick-and-place es un modelo de vision-lenguaje-accion (VLA) afinado a partir de `lerobot/smolvla_base` por el usuario gdaudy123. Resuelve una tarea concreta de robotica manipulativa: recoger un cubo rojo y depositarlo en una caja con un brazo seguidor SO-101, usando unicamente una camara de muneca. El modelo se distribuye como fine-tune experimental dentro del ecosistema LeRobot, con licencia Apache 2.0.

El entrenamiento consistio en 20.000 pasos sobre 60 demostraciones originales, con batch 64, aumento de ruido articular de 2 grados y el codificador visual entrenado. El autor reporta un 95% de acierto direccional en evaluacion offline, pero un fallo en ejecucion real: el brazo se posicionaba sobre el cubo sin llegar a agarrarlo. Es, por tanto, una ficha de referencia para entender el estado de un fine-tune fallido y el comportamiento de los VLA pequenos en tareas de pick-and-place.

La relevancia actual es metodologica: documenta con detalle el proceso de fine-tuning de SmolVLA sobre un dataset propio, los checkpoints intermedios y la brecha entre metricas offline y rendimiento en hardware real, un problema central en robotica de aprendizaje por imitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (vision-lenguaje-accion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (instrucciones en ingles en la tarea de ejemplo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA de la familia SmolVLA disenado para control de robots con entrada visual y consignas en lenguaje natural. El fine-tune conserva la arquitectura base y anade una cabeza de accion adaptada al brazo SO-101. La entrada visual es una unica camara de muneca, alimentada como `camera1`, y la tarea se especifica con la instruccion "pick up the red cube and place it in the box".

El entrenamiento se realizo durante 20.000 pasos con batch 64 sobre las 60 demostraciones originales del dataset `gdaudy123/so101_red_cube`, sin recortar las pausas. Se aplico aumento de ruido articular de 2 grados y se entreno el codificador visual. Se reservaron los episodios 5, 15, 25, 35, 45 y 55 como conjunto de validacion y se guardaron checkpoints cada 2.500 pasos en carpetas numeradas, siendo el ultimo el modelo final. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de acciones de control para un brazo seguidor SO-101 en tareas de pick-and-place.
- Percepcion visual a partir de una camara de muneca.
- Seguimiento de instrucciones en lenguaje natural para especificar la tarea.
- Prediccion de trayectorias de agarre y colocacion (con las limitaciones observadas en ejecucion real).
- Fine-tune especializado en un unico objeto (cubo rojo) y una unica tarea.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en aprendizaje por imitacion: sirve como caso de estudio de un fine-tune de SmolVLA sobre un dataset propio, documentando checkpoints y evaluacion offline frente a ejecucion real.
- Reproduccion de experimentos de robotica: el codigo de entrenamiento y evaluacion en el repositorio de GitHub permite replicar el pipeline con el dataset publicado.
- Analisis de la brecha offline/online: util para estudiar por que un modelo con 95% de acierto direccional offline falla al agarrar en hardware real.
- Base para fine-tunes posteriores: al estar licenciado Apache 2.0 y derivar de `smolvla_base`, puede reutilizarse como punto de partida para tareas de manipulacion similares.
- Docencia en robotica de aprendizaje: ejemplo concreto de configuracion de tarea, camara y aumento de datos en LeRobot.
- Benchmark interno de VLA pequenos: sirve como referencia de rendimiento en una tarea acotada de pick-and-place con un solo objeto.

## Benchmarks y rendimiento

El autor reporta una unica metrica cualitativa: 95% de acierto en la direccion predicha en evaluacion offline. En ejecucion real el modelo se posicionaba sobre el cubo pero no llegaba a agarrarlo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 7,3 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: no disponible en la model card; por tamano de repo, una GPU consumer con 8-16 GB podria alojar los pesos, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, segun el tamano del repo, pero no confirmado por el autor.
- Opciones de despliegue: libreria LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VLA de control roboticо.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_red_cube | no disponible | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general base | no disponible | Hugging Face |
| Otros VLA de LeRobot | no disponible | no disponible | Manipulacion robotica | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo falla en la tarea real: se posiciona sobre el cubo pero no lo agarra, pese al 95% de acierto direccional offline.
- Especializado en un unico objeto (cubo rojo) y una unica tarea; no generaliza a otros objetos ni escenarios.
- Entrenado con una sola camara de muneca; no usa vision estereo ni camaras externas.
- Dataset pequeno (60 demostraciones) con pausas no recortadas, lo que puede introducir sesgos en la politica aprendida.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo de control roboticо.
- Riesgo de sobreajuste a las condiciones de iluminacion y posicion del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento real no esta validado para produccion.
- No se documentan idiomas soportados ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdaudy123/smolvla_so101_red_cube
- Dataset: https://huggingface.co/datasets/gdaudy123/so101_red_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo (app de control, entrenamiento y evaluacion): https://github.com/gdaud123/so101-smolvla
- Pagina de proyecto: https://gabrieldaudy.netlify.app/projects
