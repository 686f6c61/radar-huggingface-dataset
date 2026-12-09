# GinDuck/microduck-hill-climb-1m5-hill-2-g

## Resumen

`GinDuck/microduck-hill-climb-1m5-hill-2-g` es una politica de control entrenada por refuerzo para el robot cuadrupedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de un checkpoint de una politica de locomocion que resuelve una tarea concreta: subir una rampa inclinada (hill climb a 1,5 m de altura, segun el identificador de la tarea). El autor, GinDuck, lo publica como parte de su segunda incursion de entrenamiento (run "hill-2"), y corresponde a un checkpoint temprano de esa ejecucion (paso 500).

El modelo se distribuye como un fichero ONNX (`policy.onnx`) con el normalizador de observaciones ya integrado, acompanado de un `manifest.json` que sigue el esquema 2 del manifiesto de politicas de microduck. La politica es "perpetua": una vez cargada en una ranura del daemon `robotctl`, se ejecuta de forma continua como una marcha hasta que se le indique lo contrario. Trabaja a 50 Hz con un espacio de observacion de 61 dimensiones y un espacio de accion de 14 dimensiones.

Su relevancia es acotada pero concreta: demuestra el flujo completo de entrenamiento con refuerzo (entorno `Mjlab-HillClimb1m5-MicroDuck`, 4096 entornos paralelos, 3000 iteraciones maximas) y despliegue en hardware real mediante un pipeline reproducible basado en `uv`, con semilla fija y commit de codigo identificado. El repositorio ocupa 0,0 GB y acumula 28 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control por aprendizaje por refuerzo (entrenada con mjlab); no se especifica la topologia de red en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Espacio de observacion | 61 dimensiones |
| Espacio de accion | 14 dimensiones |
| Frecuencia de control | 50 Hz |
| Tarea | `Mjlab-HillClimb1m5-MicroDuck` (subida de rampa a 1,5 m) |
| Checkpoint | paso 500, semilla 1 |
| Entornos de entrenamiento | 4096 en paralelo |
| Iteraciones maximas | 3000 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia de la red neuronal de la politica (numero de capas, unidades ocultas ni funcion de activacion). Lo que si se documenta es el proceso de entrenamiento: la politica se entrena con aprendizaje por refuerzo en el simulador mjlab, sobre la tarea `Mjlab-HillClimb1m5-MicroDuck`, usando 4096 entornos simulados en paralelo, un maximo de 3000 iteraciones, semilla 1 y registro en TensorBoard con el nombre de ejecucion `hill-2`.

El entrenamiento se realizo sobre la base `mjlab-microduck 0.1.0` (commit `1efd853be`) y el repositorio `microduck-challenges`, rama `race-2`, commit `b44f7ffc9`, con fecha de inicio 2026-11-02T13:27:35Z. El autor advierte explicitamente que el proceso no es reproducible bit a bit entre maquinas: repetir el entrenamiento con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, pero no identica. El normalizador de observaciones esta embebido en el propio ONNX, de modo que el robot debe alimentar observaciones en crudo.

## Capacidades

- Locomocion cuadrupeda sobre rampa inclinada: la politica ha completado la subida en las cinco pruebas realizadas por el autor.
- Control continuo "perpetuo": se ejecuta como una marcha cargada en una ranura de politica hasta que se le indique lo contrario.
- Procesamiento de observaciones en crudo: el normalizador integrado en el ONNX elimina la necesidad de preprocesar las 61 dimensiones de observacion en el host.
- Generacion de 14 acciones de control a 50 Hz, adecuadas para los actuadores del microduck.
- Despliegue directo en robot mediante el comando `robotctl policy load <slot> GinDuck/microduck-hill-climb-1m5-hill-2-g`.
- Integracion con el ecosistema de manifiestos de politica de microduck (esquema 2), lo que permite su carga estandarizada por el daemon.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Demostracion de subida de rampa en robot real: cargar la politica en una ranura con `robotctl policy load` y dejar que el microduck ascienda la rampa de 1,5 m de forma autonoma; es el escenario para el que fue entrenada y validada en cinco pruebas.
- Benchmark de referencia para nuevos entrenamientos: al ser un checkpoint temprano (paso 500) de una ejecucion documentada, sirve como linea base para comparar politicas posteriores de la misma tarea o de tareas de escalada similares.
- Validacion del pipeline de simulacion a realidad: permite comprobar en hardware la transferencia de una politica entrenada en mjlab con 4096 entornos, verificando que el normalizador embebido y el manifiesto esquema 2 funcionan de extremo a extremo.
- Pruebas de integracion del daemon `robotctl`: util para verificar la carga de politicas por ranura, la gestion de manifiestos y el ciclo de ejecucion continua en un entorno controlado.
- Docencia e investigacion en aprendizaje por refuerzo aplicado a robotica: ejemplo reproducible (con las salvedades de no determinismo) de un flujo completo de entrenamiento con `uv`, semilla fija y commit identificado, adecuado para cursos o laboratorios.
- Replays y analisis en la Microduck Arena: la politica puede visualizarse como replay 3D en la aplicacion QuackPack, lo que facilita la inspeccion cualitativa de la marcha y la comparacion con otras politicas del leaderboard.
- Punto de partida para ajuste fino: al ser un checkpoint intermedio, puede emplearse como inicializacion para entrenamientos posteriores de la misma tarea con menos iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es cualitativo: la politica alcanzo la cima de la rampa en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una politica de control en ONNX de un repositorio de 0,0 GB, la huella es previsiblemente minima (del orden de kilobytes a pocos megabytes), pero no se confirma en la informacion.
- GPU recomendadas: no disponible. La inferencia de politicas de este tipo suele ejecutarse en CPU o en GPUs embebidas del propio robot; no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: daemon `robotctl` de microduck (carga por ranura de politica); el formato ONNX permite inferencia con ONNX Runtime, pero la informacion no detalla otras opciones.
- Latencia y throughput: no disponibles; el unico requisito temporal documentado es la frecuencia de control de 50 Hz (periodo de 20 ms por ciclo).
- Entrenamiento (no inferencia): el autor uso 4096 entornos simulados en paralelo durante hasta 3000 iteraciones; no se especifica el hardware empleado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas de microduck con las que comparar parametros, contexto o rendimiento, ni datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Es un checkpoint temprano (paso 500) de la ejecucion "hill-2"; el autor lo describe como una version anterior dentro de su segundo entrenamiento, por lo que puede existir una politica posterior con mejor comportamiento.
- Alcance muy restringido: resuelve una unica tarea (subida de rampa a 1,5 m) en un unico robot (microduck) y no es transferible a otros dominios sin reentrenamiento.
- No reproducible bit a bit: el propio autor advierte que el mismo comando y semilla en otra maquina producen pesos distintos; no debe tratarse como un artefacto determinista.
- Validacion limitada: solo cinco pruebas de subida reportadas por el autor; no hay evaluacion estadistica ni pruebas en condiciones variables (superficies, cargas, iluminacion, desgaste de actuadores).
- Sin datos de robustez: no se documenta el comportamiento ante perturbaciones, empujes laterales o fallos de sensores.
- Idiomas y sesgos: no aplica, al no ser un modelo de lenguaje; no hay riesgo de alucinacion textual, pero si de fallo de control ante observaciones fuera de distribucion.
- Repositorio de 0,0 GB y 28 descargas: la adopcion es minima, por lo que no hay evidencia comunitaria de robustez en produccion.
- Dependencia del ecosistema microduck: el manifiesto sigue el esquema 2 del daemon, por lo que cambios de version en `robotctl` podrian romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-g
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges (rama `race-2`, commit `b44f7ffc9`)
- Aplicacion QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card, sin URL directa en la informacion disponible)
