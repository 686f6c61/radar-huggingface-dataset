# DenRakEiw/microduck-songkran-duck-tug13

## Resumen

Microduck-songkran-duck-tug13 es una politica de control por refuerzo (reinforcement learning) entrenada para el robot cuadrupedo de bajo coste MicroDuck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una politica de comportamiento ("perpetual policy") que se ejecuta de forma continua hasta que se le indica lo contrario, pensada para una tarea concreta de tirar de la cuerda (Tug of War) dentro del entorno de simulacion Mjlab. El autor del repositorio es DenRakEiw y el artefacto se distribuye en formato ONNX con una libreria propia llamada microduck.

El modelo resuelve un problema de control motor: a partir de una observacion de 61 dimensiones (estado de articulaciones, sensores y marcadores de la tarea) genera 14 acciones a una frecuencia de 50 Hz, es decir, 20 milisegundos por paso de control. La politica incorpora el normalizador de observaciones dentro del propio fichero `policy.onnx`, de modo que el consumidor puede alimentar observaciones en crudo sin preprocesado adicional. Se carga en una ranura de politica del demonio del robot mediante el comando `robotctl policy load`.

Es relevante ahora porque forma parte del ecosistema de retos comunitarios de microduck (microduck-challenges), donde distintas politicas compiten entre si como oponentes en el simulador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0.0 GB, lo que sugiere que los pesos pueden no estar publicados o son extremadamente ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning exportada a ONNX (arquitectura de red no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de politicas microduck |

## Arquitectura y entrenamiento

La politica se entreno mediante aprendizaje por refuerzo en el simulador Mjlab, dentro de la tarea `Mjlab-TugOfWar-MicroDuck`, usando el repositorio `pollen-robotics/microduck-challenges` (rama `denrakeiw-070`, commit `6c0b5d452`). El entrenamiento partio de la base `mjlab-microduck 0.1.0 @ 1efd853be` y se reanudo desde el checkpoint `model_19600.pt` del run `2026-12-07_22-06-01_tw75-t3`, alcanzando el checkpoint `21000` con semilla `71`. La configuracion usa 2048 entornos en paralelo y un maximo de 1500 iteraciones del agente.

El entrenamiento incorpora un mecanismo de "sparring" con politicas oponentes: durante el entrenamiento se cargan politicas ONNX de otros participantes (titan-v1, c5-rumezhak, c5-suraj-phanindra, c5-GinDuck, c5-jrubiosainz, c5-SSH111111, c5-lphatnguyen, c5-nootxlm) con pesos de mezcla especificos, lo que constituye una forma de curriculum por auto-juego contra oponentes externos. Tambien se aplican curriculos sobre la tasa de accion, el sesgo de pose de cabeza y el rango del centro de masas, ademas de una funcion de recompensa compuesta con terminos de `settle-gap`, `back-pull`, `track-linear-velocity`, `head-pose-tracking`, `heading-hold`, `pit-margin-reward` y `marker-verdict`. El autor advierte que el entrenamiento no es bit-reproducible entre maquinas: misma semilla y mismo codigo producen una politica comparable, no identica.

## Capacidades

- Control motor continuo de un cuadrupedo MicroDuck con observacion de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecucion perpetua: la politica corre de forma indefinida hasta que se le ordena parar, sin horizonte de episodio fijo.
- Comportamiento de tirar de la cuerda (Tug of War) entrenado especificamente contra oponentes del ecosistema microduck-challenges.
- Normalizacion de observaciones integrada en el artefacto ONNX, sin preprocesado externo.
- Carga en caliente en una ranura de politica del demonio del robot mediante `robotctl policy load`.
- Compatibilidad con el manifiesto de politicas microduck esquema 2.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es una politica de control, no un modelo generativo.

## Casos de uso

- Competicion en el reto Tug of War de microduck: la politica se carga en una ranura del robot y compite contra otras politicas en el simulador o en hardware, aprovechando su entrenamiento especifico contra oponentes del ecosistema.
- Benchmarking de politicas rivales: al ser un oponente entrenado contra ocho politicas distintas, sirve como sparring fijo para evaluar el rendimiento de nuevas politicas en condiciones controladas.
- Investigacion en aprendizaje por refuerzo multiagente: el pipeline de entrenamiento con mezcla de oponentes ONNX y curriculos de recompensa es un caso de estudio reproducible para experimentos de auto-juego con oponentes externos.
- Validacion de despliegue sim-a-real: la politica exportada a ONNX con normalizador integrado permite probar la transferencia del simulador Mjlab al robot fisico MicroDuck mediante el demonio `robotctl`.
- Demostraciones educativas de robotica de bajo coste: el MicroDuck y sus politicas permiten ilustrar control por refuerzo en un cuadrupedo asequible en talleres y cursos.
- Pruebas de infraestructura de politicas: el manifiesto esquema 2 y la carga en ranuras permiten validar el sistema de gestion de politicas del demonio antes de desplegar politicas en produccion.
- Generacion de datos de comportamiento: la politica perpetua puede ejecutarse durante periodos largos para recoger trazas de observacion-accion utiles para imitacion o analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 0.0 GB y no se detalla el numero de parametros de la red.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizo con 2048 entornos en paralelo y 1500 iteraciones, lo que tipicamente requiere GPU de datacenter, pero no se especifica el modelo concreto.
- Cabe en GPU consumer: no disponible; al ser una politica de control de baja dimensionalidad (61 observaciones, 14 acciones), es probable que quepa en CPU o en GPU consumer, pero no se confirma en la informacion.
- Opciones de despliegue: ONNX Runtime mediante el demonio microduck (`robotctl policy load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: la politica opera a 50 Hz (20 ms por paso de control); no se proporcionan cifras de latencia de inferencia ni throughput medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-songkran-duck-tug13 | Politica RL ONNX para MicroDuck | no disponible | no aplica | no disponible | Hugging Face (0 descargas) |
| titan-v1 (oponente citado) | Politica RL para MicroDuck | no disponible | no aplica | no disponible | referenciada en el entrenamiento |
| c5-rumezhak (oponente citado) | Politica RL para MicroDuck | no disponible | no aplica | no disponible | referenciada en el entrenamiento |
| c5-GinDuck (oponente citado) | Politica RL para MicroDuck | no disponible | no aplica | no disponible | referenciada en el entrenamiento |

No se dispone de datos de rendimiento ni de especificaciones tecnicas detalladas de las politicas oponentes en la informacion proporcionada, por lo que la comparativa se limita a su existencia y uso como sparring.

## Limitaciones y advertencias

- Es una politica de control especifica para la tarea Tug of War del MicroDuck; no es un modelo de lenguaje ni un modelo generativo y no debe evaluarse como tal.
- No hay informacion sobre sesgos; al ser una politica entrenada en simulacion, puede presentar comportamientos no deseados o fragiles ante condiciones no vistas.
- Riesgo de sobreajuste al conjunto de oponentes de entrenamiento: el rendimiento contra politicas no incluidas en el sparring puede degradarse.
- El entrenamiento no es bit-reproducible: misma semilla y codigo producen pesos distintos, lo que complica la auditoria exacta del modelo.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial o redistribucion.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente publicados o que el artefacto es minimo; conviene verificar la integridad de `policy.onnx` antes de desplegar.
- El autor indica que el modelo se exporto desde un checkout con cambios sin commitear, lo que reduce la trazabilidad del artefacto final.
- No se especifican idiomas ni soporte multilingue porque no aplica; cualquier evaluacion linguistica seria erronea.
- Para produccion en robot fisico, la transferencia sim-a-real no esta validada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Commit de entrenamiento: `6c0b5d452` en la rama `denrakeiw-070` de microduck-challenges
- Base de entrenamiento: `mjlab-microduck 0.1.0 @ 1efd853be`
