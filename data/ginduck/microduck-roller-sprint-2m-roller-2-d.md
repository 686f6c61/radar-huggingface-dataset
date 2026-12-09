# GinDuck/microduck-roller-sprint-2m-roller-2-d

## Resumen

microduck-roller-sprint-2m-roller-2-d es un checkpoint de politica de aprendizaje por refuerzo entrenada para el robot cuadrupedo de bajo coste microduck, desarrollado por el proyecto de robotica open source de Pollen Robotics. No es un modelo de lenguaje: es una politica de control motor que mapea una observacion de 61 dimensiones a 14 acciones a 50 Hz, disenada para que el robot se desplace sobre ruedas (rollers) en una marcha de sprint a maxima velocidad. El autor del checkpoint es el usuario GinDuck y forma parte de una serie de experimentos de la comunidad en torno al entorno de retos microduck.

La relevancia de este modelo es acotada y muy especifica: sirve como ejemplo reproducible de un pipeline completo de entrenamiento por refuerzo sim-a-real sobre hardware de robotica accesible, con receta de entrenamiento publicada (task_id, commit, seed, numero de entornos paralelos) y formato de despliegue estandarizado (ONNX con normalizador de observaciones embebido y manifiesto de politica). No aporta capacidades de generacion de texto, razonamiento ni vision.

El checkpoint corresponde a la iteracion 5250 de un entrenamiento con 2048 entornos paralelos y semilla 1, iniciado el 2 de noviembre de 2026. Segun la model card, completa cada carrera en aproximadamente 1,5 segundos. El repositorio ocupa 0,0 GB, lo que confirma que se trata de un artefacto de pesos muy pequeno, coherente con una red de politica de pocos cientos de miles de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica de aprendizaje por refuerzo (entrenada con mjlab-microduck 0.1.0); topologia exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de politicas microduck) |

## Arquitectura y entrenamiento

La politica se entrena con mjlab-microduck 0.1.0 (commit base 1efd853be) sobre el repositorio microduck-challenges, rama race-2, commit b44f7ffc9, con task_id Mjlab-RollerSprint2m-MicroDuck. El entrenamiento usa 2048 entornos paralelos, un maximo de 6000 iteraciones, semilla 1 y registro en TensorBoard; el checkpoint publicado corresponde a la iteracion 5250. La receta es compartida por el usuario TheSauceman. La model card advierte explicitamente que el entrenamiento por refuerzo con GPU no es reproducible bit a bit entre maquinas: repetir el comando con el mismo codigo, `uv.lock` y semilla produce una politica comparable, no los mismos pesos.

El contrato de interfaz esta bien definido: observacion de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, y desplazamiento sobre rollers. El normalizador de observaciones esta embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. La politica es de tipo perpetuo: ejecuta la marcha de forma continua hasta recibir una orden de parada, y se carga en una ranura (slot) de politica del demonio robotctl. No se dispone de informacion sobre el numero de tokens (no aplica), la composicion del dataset de entrenamiento ni el uso de RLHF/DPO, que no son pertinentes en este dominio.

## Capacidades

- Control motor de sprint sobre rollers para el robot microduck, con una marcha perpetua que se ejecuta hasta que se le indique lo contrario.
- Mapeo directo de observacion (61 dimensiones) a accion (14 dimensiones) a 50 Hz, adecuado para bucles de control en tiempo real.
- Normalizacion de observaciones integrada en el grafo ONNX, lo que simplifica la integracion en el demonio de control.
- Carga y despliegue mediante el comando `robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-d`.
- Metadatos de entrenamiento completos en `manifest.json` (schema 2), que permiten trazabilidad de la receta.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento. No es un modelo generativo.

## Casos de uso

- Despliegue en el robot fisico microduck: cargar el checkpoint en una ranura de politica con `robotctl policy load` y ejecutar la marcha de sprint sobre rollers para pruebas de velocidad en pista.
- Reproduccion de experimentos de RL: clonar microduck-challenges en el commit b44f7ffc9, sincronizar con `uv sync` y lanzar el comando de entrenamiento documentado para obtener una politica comparable y estudiar la variabilidad entre semillas y maquinas.
- Benchmarking de recetas de control: comparar esta marcha de sprint (aproximadamente 1,5 s por carrera) con otros checkpoints de la misma serie roller para evaluar el efecto de la receta de TheSauceman frente a la marcha de skating.
- Integracion en el ecosistema Microduck Arena: usar el checkpoint como entrada para las repeticiones 3D y clasificaciones de la aplicacion QuackPack, que muestra cada carrera y cada copa.
- Base para ajuste fino o destilacion: partir de esta politica como inicializacion para entrenar variantes (otra velocidad, otra superficie, otra carga) reutilizando el mismo contrato de observacion y accion.
- Validacion de pipelines sim-a-real: emplear el ONNX con normalizador embebido como caso de prueba de la cadena de despliegue del demonio robotctl y del esquema de manifiesto version 2.
- Docencia y divulgacion en robotica de bajo coste: ilustrar un ciclo completo de entrenamiento por refuerzo masivo en paralelo (2048 entornos) hasta despliegue en hardware real con un robot accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es que la politica completa cada carrera en aproximadamente 1,5 segundos, sin especificar la longitud de la pista ni las condiciones de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,0 GB y el artefacto es un unico `policy.onnx`, por lo que la huella de memoria es del orden de megabytes y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible. Para inferencia en el robot, el calculo se ejecuta en el propio hardware del microduck o en el host del demonio robotctl; para reentrenar, la receta usa 2048 entornos paralelos, lo que requiere una GPU de datacenter (A100, H100 o similar), aunque el autor no especifica el hardware empleado.
- Cabe en GPU consumer: si, para inferencia; para entrenamiento con 2048 entornos paralelos no es viable en GPU consumer tipica.
- Opciones de despliegue: demonio robotctl de microduck (carga por ranura de politica) y runtime ONNX estandar; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de control opera a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia de inferencia del ONNX ni de throughput de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-roller-sprint-2m-roller-2-d (GinDuck) | Politica RL para microduck sobre rollers | no disponible | no aplica | ~1,5 s por carrera (declarado) | no disponible | Hugging Face |
| Otros checkpoints de la serie roller del mismo autor | Politica RL para microduck sobre rollers | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Politicas del repositorio microduck-challenges (comunidad) | Politicas RL para microduck | no disponible | no aplica | no disponible | segun repositorio | GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye especificaciones de modelos comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts y no admite tool calling; cualquier uso fuera del control motor del microduck carece de sentido.
- La politica es especifica del hardware y la configuracion declarados (microduck, 61 observaciones, 14 acciones, 50 Hz, rollers); cambios en el robot, la superficie o la carga pueden degradar o invalidar la marcha.
- El entrenamiento no es reproducible bit a bit: la misma receta y semilla producen pesos distintos en maquinas distintas, lo que complica la auditoria exacta del resultado.
- Licencia no disponible: no puede asumirse permiso para uso comercial; es necesario contactar con el autor antes de cualquier explotacion comercial.
- Idiomas no disponibles: no aplica, pero implica que no hay soporte multilingue ni procesamiento de lenguaje natural.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de comportamiento fuera de distribucion ante observaciones no vistas durante el entrenamiento, con posibles caidas o movimientos erraticos.
- El checkpoint corresponde a la iteracion 5250 de un maximo de 6000; no se documenta si es el mejor checkpoint de la ejecucion ni su curva de recompensa.
- Solo 21 descargas y 0 likes en el momento de la consulta: validacion externa practicamente nula.
- El aviso de la model card sobre la aplicacion QuackPack es material promocional de terceros (iMundo) y no constituye documentacion tecnica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-d
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentacion del manifiesto de politicas (referenciada en la model card): `docs/policy-manifest.md` dentro del repositorio del demonio
- Aplicacion Microduck Arena (QuackPack): https://www.imundo.ch/quackpack/
