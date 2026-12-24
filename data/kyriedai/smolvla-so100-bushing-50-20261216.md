# KyrieDai/smolvla-so100-bushing-50-20261216

## Resumen

KyrieDai/smolvla-so100-bushing-50-20261216 es un ajuste fino (fine-tuning) de SmolVLA, el modelo de vision-lenguaje-accion (VLA) ligero de LeRobot, especializado en una unica tarea robotica: agarrar un casquillo de goma cilindrico con dos rebordes circulares usando un brazo SO-100. El autor es KyrieDai y el modelo se publica en la libreria LeRobot con el pipeline `robotics`, entrenado mediante aprendizaje por imitacion sobre 50 demostraciones del dataset `KyrieDai/so100_bushing_50`.

El repositorio no contiene un unico modelo final, sino diez checkpoints intermedios guardados cada 2.000 pasos de entrenamiento (de 2.000 a 20.000), junto con el estado de entrenamiento (optimizador, scheduler, RNG y contador de pasos) para reanudar el ajuste. El modelo base es `lerobot/smolvla_base`, un VLA compacto disenado para controlar robots de bajo coste con hardware asequible, lo que lo hace relevante para la comunidad de robotica open source que trabaja con brazos SO-100/SO-101.

Es un ejemplo representativo del flujo actual de LeRobot: partir de un VLA preentrenado, ajustarlo con pocas demostraciones (50 episodios) y publicar checkpoints periodicos para evaluar el compromiso entre pasos de entrenamiento y rendimiento en hardware real. No se proporcionan datos de licencia, idiomas ni parametros explicitos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) SmolVLA, ajustada sobre `lerobot/smolvla_base`; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (instruccion de tarea en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |
| Tamano del repositorio | 13,2 GB (10 checkpoints + estados de entrenamiento) |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | KyrieDai/so100_bushing_50 (50 demostraciones) |
| Checkpoints | 10 (pasos 2.000 a 20.000, cada 2.000) |
| Entradas | `observation.images.top`, `observation.images.wrist`; estado del robot de 6 dimensiones |
| Salidas | accion de 6 dimensiones, chunks de 50 pasos, horizonte de ejecucion de 10 pasos |
| Hiperparametros | batch global 64, seed 42, aumento de imagen |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolVLA (`lerobot/smolvla_base`), un modelo de vision-lenguaje-accion que combina observaciones visuales (camara superior y camara de muneca), el estado del robot y una instruccion textual en lenguaje natural para predecir acciones de control. La arquitectura interna concreta (backbone de vision, LLM y cabeza de accion) no se detalla en la informacion proporcionada, por lo que no se puede confirmar el numero de parametros ni la composicion exacta de capas.

El entrenamiento se realizo por imitacion (imitation learning) sobre 50 demostraciones del dataset `KyrieDai/so100_bushing_50`, con una unica instruccion de tarea: "Grab the cylindrical rubber part with two raised circular rims". Se guardaron diez checkpoints cada 2.000 pasos hasta 20.000, con estado de entrenamiento para reanudar. Las politicas generan chunks de 50 pasos con un horizonte de ejecucion configurado de 10 pasos, y se aplico aumento de imagen durante el entrenamiento. El autor indica explicitamente que ningun checkpoint esta designado como el de mejor rendimiento, lo que sugiere que la evaluacion en hardware debe hacerla el usuario.

## Capacidades

- Control robotico por imitacion: genera acciones de 6 dimensiones para un brazo SO-100 a partir de dos vistas de camara y el estado del robot.
- Condicionamiento por instruccion textual: acepta una instruccion en lenguaje natural ("Grab the cylindrical rubber part with two raised circular rims") para definir la tarea.
- Prediccion de chunks de accion: emite secuencias de 50 pasos con horizonte de ejecucion de 10, lo que reduce la frecuencia de inferencia necesaria.
- Entrada multimodal de vision: dos camaras (`top` y `wrist`) como observaciones.
- Reanudacion de entrenamiento: los checkpoints incluyen estado de optimizador, scheduler, RNG y contador de pasos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generacion de texto general ni multilingueismo; el modelo esta especializado en una unica tarea de manipulacion.

## Casos de uso

- Recogida automatizada de casquillos de goma en linea de montaje: el modelo ejecuta la tarea de agarre sobre un brazo SO-100 tras recibir la instruccion textual, adecuado porque fue ajustado especificamente con 50 demostraciones de esa pieza y ese brazo.
- Banco de pruebas de aprendizaje por imitacion con pocos datos: sirve para estudiar como evoluciona el rendimiento entre 2.000 y 20.000 pasos con solo 50 episodios, comparando checkpoints en hardware real.
- Prototipado de robotica de bajo coste: al partir de SmolVLA y ejecutarse con LeRobot, permite validar politicas VLA en brazos SO-100 economicos sin entrenar desde cero.
- Reanudacion y ajuste continuo: los estados de entrenamiento permiten extender el entrenamiento o cambiar hiperparametros partiendo de un checkpoint concreto (por ejemplo, el de 20.000 pasos).
- Investigacion en chunking de acciones: el modelo usa chunks de 50 pasos con horizonte de 10, util para evaluar estrategias de ejecucion de acciones en politicas VLA.
- Validacion de calibracion y mapeo de camaras: el autor recomienda comprobar el mapeo de camaras y la calibracion de articulaciones antes de evaluar en hardware, lo que lo convierte en un caso practico de verificacion de pipelines de robotica.
- Demostracion docente de fine-tuning VLA: ejemplo reproducible de ajuste de SmolVLA con un dataset pequeno y publicacion de checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no designa ningun checkpoint como mejor rendimiento y no incluye metricas de exito ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 13,2 GB, pero incluye 10 checkpoints y estados de entrenamiento; el tamano de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; SmolVLA esta disenado para ser ligero, pero no se confirma en la ficha.
- Opciones de despliegue: LeRobot (libreria oficial del modelo), con carga del directorio `pretrained_model` que incluye modelo, configuracion, preprocesador, postprocesador y estadisticas de normalizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el autor recomienda mantener juntos modelo, configuracion, preprocesador, postprocesador y estadisticas de normalizacion, y verificar el mapeo de camaras (`observation.images.top`, `observation.images.wrist`) y la calibracion de articulaciones antes de la evaluacion en hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KyrieDai/smolvla-so100-bushing-50-20261216 | VLA ajustado a tarea de agarre SO-100 | no disponible | no disponible | no disponible | Hugging Face (LeRobot), 0 descargas |
| lerobot/smolvla_base | VLA base de LeRobot | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otros VLA de robotica (p. ej. OpenVLA, pi0) | VLA generalistas | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion |

La comparativa cuantitativa no esta disponible: no hay datos de parametros, contexto ni rendimiento para este modelo ni para alternativas en la informacion proporcionada. La diferencia principal frente al modelo base es la especializacion en una tarea concreta (agarre de casquillo de goma con SO-100) mediante 50 demostraciones.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo se ha ajustado para una tarea y una instruccion concretas; no es un VLA generalista.
- Dataset muy pequeno: 50 demostraciones limitan la generalizacion a variaciones de posicion, iluminacion o piezas no vistas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse al autor antes de produccion.
- Idiomas no disponibles: la instruccion de tarea esta en ingles y no se documenta soporte multilingue.
- Ningun checkpoint marcado como mejor: el autor indica explicitamente que no hay un modelo de referencia; hay que evaluar en hardware.
- Riesgo de fallo por calibracion: el autor advierte de verificar el mapeo de camaras y la calibracion de articulaciones antes de la evaluacion fisica.
- Riesgo de alucinacion/acciones erroneas: en robotica, una politica mal generalizada puede producir movimientos incorrectos; se recomienda evaluacion supervisada.
- Rutas de entrenamiento abreviadas: las rutas del equipo de entrenamiento en los ficheros de configuracion se abrevian a `~`, lo que puede requerir ajustes al reanudar.
- Sin metricas publicadas: no hay tasas de exito ni benchmarks que respalden el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216
- Dataset de entrenamiento: https://huggingface.co/datasets/KyrieDai/so100_bushing_50
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Revision de checkpoints (commit): https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216/tree/16f9b450bc0b0a78df0fe038784f3dce8bc41c16
- Checkpoint 20.000 (ejemplo): https://huggingface.co/KyrieDai/smolvla-so100-bushing-50-20261216/tree/16f9b450bc0b0a78df0fe038784f3dce8bc41c16/checkpoints/020000/pretrained_model
