# mosmith3/open-robolab-smolvla

## Resumen

Open RoboLab SmolVLA es un modelo de vision-language-action (VLA) obtenido mediante ajuste fino de `lerobot/smolvla_base` sobre el entorno de simulacion Open RoboLab, un banco de pruebas de robotica de sobremesa de codigo abierto. El modelo recibe dos imagenes de camara (512x512), el estado articular del brazo (6 angulos en radianes mas la apertura del dedo en metros) y una instruccion textual, y devuelve una trayectoria de 50 filas con acciones a 1/30 s de intervalo. Su tarea concreta es colocar un bloque rojo o un cilindro azul sobre una casilla amarilla en simulacion MuJoCo.

Se trata de un ajuste fino parcial: de los aproximadamente 450 millones de parametros del modelo base, solo se entreno la parte de accion (unos 100 millones). El autor lo declara explicitamente como modelo preliminar y solo para simulacion; el brazo real no existe todavia y el modelo nunca se ha probado en hardware fisico. Es relevante como ejemplo reproducible de ajuste fino de un VLA pequeno con datos generados por programa en lugar de demostraciones humanas, ejecutable en una GPU de consumo de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de SmolVLA; transformer multimodal con cabeza de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (solo dos frases de comando fijas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` (commit `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`), un VLA de 450 millones de parametros que combina un codificador visual, un modelo de lenguaje y un modulo de generacion de acciones. En este ajuste fino solo se actualizo la parte de accion, aproximadamente 100 de los 450 millones de numeros. Los datos de entrenamiento consisten en 300 sesiones generadas por un programa en simulacion: 200 tareas completas y 100 correcciones que comienzan entre 8 y 25 mm al lado del objeto, sin ninguna grabacion humana. El entrenamiento duro 20.000 pasos con 8 momentos registrados por paso, en una RTX 3080 de portatil con 8 GB.

Como innovacion respecto al entrenamiento estandar de SmolVLA se anadio una penalizacion pequena por cambios bruscos en los angulos articulares, con peso 0,01, y los numeros de aprendizaje se almacenaron en float32. El programa que genero los datos conoce las posiciones exactas de los objetos, pero el modelo no: solo recibe las dos imagenes, el estado articular y la frase de tarea. Las entradas son `observation.images.camera1` (camara de escena, 512x512), `observation.images.camera2` (camara de muneca, 512x512), `observation.state` (7 numeros: 6 angulos en rad y apertura del dedo en m) y `task` (una de las dos frases). La salida `action` son 50 filas separadas 1/30 s, cada una con 6 angulos y la apertura del dedo. El `config.json` conserva valores heredados del modelo publicado (6 numeros por estado y tres camaras de 256x256) que no tienen efecto.

## Capacidades

- Generacion de trayectorias de accion para un brazo simulado de 6 articulaciones con pinza de un dedo.
- Comprension de dos comandos textuales fijos: `put the red block on the yellow square` y `put the blue cylinder on the yellow square`; cualquier otra redaccion no esta soportada.
- Fusion de dos vistas de camara (escena y muneca) con el estado articular propioceptivo.
- Ejecucion de tareas de pick-and-place en simulacion MuJoCo dentro de Open RoboLab.
- No dispone de tool calling, function calling, modo de razonamiento, vision conversacional, audio ni capacidades de agente multi-paso.
- No detecta cuando ha terminado la tarea ni evita obstaculos; en Open RoboLab un control de movimiento separado aplica los limites y detiene el brazo.

## Casos de uso

- Validacion de pipelines VLA en simulacion: el modelo permite probar de extremo a extremo la cadena de observacion, inferencia y ejecucion en MuJoCo antes de invertir en hardware fisico, gracias a su tamano reducido (1,4 GB) y a que corre en una GPU de 8 GB.
- Generacion de datos sinteticos para ajuste fino: las 300 sesiones programaticas y las 100 correcciones cerca del objeto sirven como plantilla para entrenar otros VLA con datos automaticos en lugar de teleoperacion humana.
- Estudio de suavizado de trayectorias: la penalizacion de jerk con peso 0,01 y las metricas de jitter (28,2 m/s³ frente a 3,8 m/s³ de una demostracion automatica) permiten investigar regularizacion de movimientos en modelos de accion.
- Benchmark de generalizacion limitada: con 40 escenas numeradas no vistas en entrenamiento, el modelo sirve para medir tasa de exito (38/40) y fallos de agarre (2/40) en condiciones controladas de un unico escritorio.
- Docencia y prototipado de robotica: el repositorio Open RoboLab incluye un demo (`python -m open_robolab.vla_demo`) que descarga el modelo automaticamente, adecuado para cursos o pruebas iniciales en Linux o Windows con Python 3.12 a 3.14.
- Referencia para integracion con LeRobot: al usar la libreria `lerobot` y pesos safetensors, puede cargarse en pipelines de LeRobot para comparar politicas de accion sobre el mismo entorno simulado.

## Benchmarks y rendimiento

Resultados medidos en simulacion el 2026-12-30 sobre 40 escenas numeradas no usadas en entrenamiento, comparados con el primer modelo ajustado (entrenado con 48 grabaciones humanas):

| Medida | Primer modelo ajustado | Este modelo |
|---|---|---|
| Tareas completadas | 37 de 40 | 38 de 40 |
| Agarre fallido | 5 de 45 | 2 de 40 |
| Jitter (jerk tipico de la pinza) | 35,7 m/s³ | 28,2 m/s³ |
| Tiempo por tarea completada | 9,9 s | 5,7 s |

Notas del autor: el 38/40 es una estimacion con intervalo de Wilson al 95 % entre 83 % y 99 %; la diferencia de una tarea respecto al primer modelo esta dentro del azar. Los agarres fallidos son demasiado pocos para asegurar diferencia (ambos en la escena 1012). Una demostracion automatica suave tiene 3,8 m/s³ de jerk, por lo que el brazo aun tiembla. La ejecucion se hizo con el runner de Open RoboLab, que encadena cada respuesta con la anterior y sigue 15 de sus 50 filas, contando cada respuesta como si tardara 0,33 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra exacta; el autor indica que el entrenamiento se hizo en una RTX 3080 de portatil con 8 GB y que el modelo ocupa 1,4 GB en disco.
- GPU recomendadas: cualquier NVIDIA con al menos 8 GB; el unico hardware probado es una RTX 3080 de portatil con 8 GB en Linux.
- Cabe en GPU de consumo: si, segun la experiencia del autor con 8 GB; no se documentan pruebas en GPUs de menos VRAM.
- Opciones de despliegue: el demo oficial `open_robolab.vla_demo` con PyTorch para NVIDIA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el runner de evaluacion asume 0,33 s por respuesta, pero es una convencion de medida, no una cifra de rendimiento medida.
- Requisitos de software: Linux o Windows, Python 3.12 a 3.14, unos 6 GB de software mas 1,4 GB del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open RoboLab SmolVLA (este) | 450 M (100 M entrenados) | No disponible | 38/40 tareas en simulacion; jitter 28,2 m/s³ | Apache 2.0 | Hugging Face, libreria `lerobot` |
| `lerobot/smolvla_base` | 450 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face, libreria `lerobot` |
| Primer modelo ajustado de Open RoboLab | No disponible | No disponible | 37/40 tareas; jitter 35,7 m/s³ | No disponible | No disponible |

No se dispone de datos de otros VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preliminar y solo para simulacion: el brazo real no existe y el modelo nunca se ha probado en hardware fisico.
- Solo dos escenas fallaron (1012 y 1021): la pinza bajo 60 a 70 mm al lado del objeto y lo golpeo con un dedo.
- Un unico escritorio: objetos, tamanos, iluminacion y camaras no variaron en entrenamiento; los objetos arrancan a 180-260 mm del brazo. Se espera fallo con otros objetos, posiciones o camaras.
- No sabe cuando ha terminado ni evita obstaculos; en Open RoboLab un control de movimiento separado aplica limites y detiene el brazo. No enviar sus salidas a un brazo real sin esa comprobacion.
- No es portable a otro brazo: los angulos articulares son los de este brazo concreto.
- Solo entiende dos frases exactas; el demo convierte redacciones similares en una de ellas y rechaza el resto.
- Riesgo de alucinacion no aplicable en el sentido textual, pero si de acciones incorrectas fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor pide citar el paper de SmolVLA; el modelo base tambien es Apache 2.0.
- La tasa de exito de 38/40 tiene un intervalo de confianza amplio (83 % a 99 %) y la mejora frente al primer modelo no es estadisticamente significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mosmith3/open-robolab-smolvla
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio Open RoboLab: https://github.com/mosmith3asu/open-robolab
- Guia del demo VLA: https://github.com/mosmith3asu/open-robolab/blob/main/docs/vla-demo.md
- Notas sobre suavidad de movimiento: https://github.com/mosmith3asu/open-robolab/blob/main/docs/vla-steadiness.md
- Instrucciones para repetir el entrenamiento: https://github.com/mosmith3asu/open-robolab/blob/main/docs/vla-steadiness.md#do-it-yourself
- PyTorch para tarjetas NVIDIA: https://pytorch.org/get-started/locally/
