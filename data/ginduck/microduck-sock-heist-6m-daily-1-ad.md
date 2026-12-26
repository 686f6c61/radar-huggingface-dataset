# GinDuck/microduck-sock-heist-6m-daily-1-ad

## Resumen

GinDuck/microduck-sock-heist-6m-daily-1-ad es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo open source microduck de Pollen Robotics. Se distribuye como un archivo ONNX autocontenido pensado para cargarse directamente en el demonio del robot mediante `robotctl policy load`, dentro de la competición diaria del repositorio oficial microduck-challenges.

La política es perpetua: no tiene condición de terminación y ejecuta una marcha continua a 50 Hz, consumiendo un vector de observación de 61 dimensiones y emitiendo 14 acciones de control articular. El checkpoint corresponde al día 1 de la rutina diaria de GinDuck, con 300 iteraciones de entrenamiento, y según la model card cubre aproximadamente 6 metros en unos 10 segundos en la tarea de caminata "sock-heist".

El modelo resulta relevante porque ejemplifica una tendencia emergente: políticas de RL de tamaño reducido empaquetadas como artefactos ONNX, reproducibles vía código + seed y listas para desplegar en robótica de bajo coste sin pipeline de traducción ni observación externa. La normalización de observaciones va embebida en `policy.onnx` y el repo ocupa 0,0 GB, lo que indica un artefacto muy ligero, apto para cómputo embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL entrenada con mjlab, salida 14 acciones; arquitectura interna de la red no detallada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no hay indicación de MoE) |
| Longitud de contexto | No aplica (política reactiva de control, vector de observación de 61 dimensiones, sin ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` conforme al esquema 2 del policy manifest de microduck |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo para control locomotor continuo, entrenada en el entorno `Mjlab-SockHeist6m-MicroDuck`, perteneciente al repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). El entrenamiento parte de la base `mjlab-microduck 0.1.0 @ 1efd853be` y se lanzó con `uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 600 --agent.seed 3 --agent.logger tensorboard --agent.run-name daily-1`. El checkpoint publicado corresponde a la iteración 300 de ese run, con seed 3, iniciado el 2026-12-15.

El interfaz de control está fijado a 50 Hz, con un vector de observación de 61 dimensiones y 14 acciones. El modelo es perpetuo (sin condición de terminación) y la normalización de observaciones está horneada dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones crudas. El autor advierte de que el entrenamiento por RL en GPU no es reproducible bit a bit: repetir el mismo código con el mismo seed produce una política comparable, no los mismos pesos.

## Capacidades

- Marcha perpetua y continua a 50 Hz sobre el robot microduck, sin condición de terminación.
- Control de locomoción cuadrúpeda con 14 acciones articulares a partir de 61 observaciones.
- Uso directo con observaciones crudas: la normalización se aplica dentro del ONNX.
- Empaquetado conforme al schema 2 del policy manifest de microduck, cargable en un slot de política por `robotctl policy load`.
- Reproducción de la generación de la política mediante el comando y el seed documentados (política equivalente, no idéntica).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multietapa.

## Casos de uso

- Demostraciones de locomoción en el robot microduck: la política se carga en un slot mediante `robotctl policy load` y el robot camina de forma continua a 50 Hz, útil para validar la cadena de despliegue de políticas de RL en hardware real.
- Competición daily-1 de microduck-challenges: reproduce el checkpoint 300 de seed 3 para comparar la métrica de recorrido (~6 m en ~10 s) contra el resto de competidores.
- Punto de partida para refinamiento: cualquier desarrollador puede reanudar `Mjlab-SockHeist6m-MicroDuck` con `--agent.max-iterations` mayor y el mismo seed para continuar el entrenamiento y obtener una política superior.
- Despliegue en robótica embebida de bajo coste: el artefacto ONNX es muy pequeño (el repo pesa 0,0 GB), por lo que corre en el ordenador de a bordo del microduck sin infraestructura adicional.
- Investigación en sim2real: corre como baseline reproducible y permite aislar el efecto de cambios de seed, número de entornos o iteraciones manteniendo fijo el resto del pipeline (`uv.lock` idéntico).
- Seguimiento de la marcha desde QuackPack: según la model card, la aplicación iPhone QuackPack permite seguir carreras y copas de la Arena, lo que convierte esta política en un participante observable dentro de la competición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento en la model card es el descrito por el autor: "about 10 s over 6 m", es decir, aproximadamente 6 metros recorridos en unos 10 segundos, sin protocolo de evaluación detallado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo pesa 0,0 GB, lo que sugiere un artefacto de magnitud de kilobytes a pocos megabytes; no hay datos de parámetros).
- GPU recomendadas: no disponible; el despliegue documentado es en el propio robot microduck vía `robotctl`, no requiere GPU dedicada.
- Cabe en consumer GPU: sí, con alta probabilidad, dado que la inferencia es a 50 Hz sobre un ONNX muy pequeño; no obstante, el dato no está documentado.
- Opciones de despliegue: daemon `robotctl` de microduck (`robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-ad`) con `policy.onnx` y `manifest.json` (schema 2).
- Latencia y throughput: control a 50 Hz en tiempo real (20 ms por paso de control); no se publica latencia medida del runtime ONNX.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas de microduck en esta búsqueda, keypoints ni benchmarks comparativos.

| Modelo | Política | Observación / acciones | Frecuencia | Formato | Licencia |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-ad | Perpetua (sin terminación) | 61-D / 14 | 50 Hz | ONNX + manifest schema 2 | No disponible |
| (otros checkpoints daily-1 / Arena) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica licencia, por lo que el uso comercial y la redistribución quedan en un limbo legal; conviene consultar al autor antes de reutilizar los pesos.
- Reproducibilidad limitada: aunque el código, `uv.lock` y seed estén fijados, el entrenamiento RL en GPU no es reproducible bit a bit; no se puede regenerar exactamente el mismo vector de pesos.
- Alcance muy concreto: la política solo ejecuta la marcha perpetua de la tarea sock-heist; no generaliza a otras tareas, terrenos ni a otros robots sin reentrenamiento.
- Sin condición de terminación: al ser perpetua, el robot seguirá ejecutando la marcha hasta que se le retire el slot o se cargue otra política; hay que prever un mecanismo de parada en el sistema que la hospeda.
- Sin documentación de arquitectura ni número de parámetros: imposible estimar coste computacional exacto, sensibilidad a cuantización o requisitos de memoria a priori.
- Riesgo de alucinación no aplica (no es un LM), pero sí existe riesgo de fallo de marcha en dominios de observación no representados en el entrenamiento o con el robot descalibrado.
- Contexto y multilenguaje no aplican: no admite ventana de texto ni entrada lingüística.
- Confianza baja en los datos publicados: el repositorio tiene 0 descargas y 0 likes, y la model card es deliberadamente escueta; trátese la afirmación "about 10 s over 6 m" como declaración del autor sin evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ad
- Repositorio de retos de microduck: https://github.com/pollen-robotics/microduck-challenges
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Base de entrenamiento (referencia): mjlab-microduck 0.1.0 @ 1efd853be (no se proporciona URL directa)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
