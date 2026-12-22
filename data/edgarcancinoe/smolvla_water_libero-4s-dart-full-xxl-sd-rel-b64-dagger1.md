# edgarcancinoe/smolvla_water_libero-4s-dart-full-xxl-sd-rel-b64-dagger1

## Resumen

`smolvla_water_libero-4s-dart-full-xxl-sd-rel-b64-dagger1` es un modelo de politica visio-lenguaje-accion (VLA) para robotica, desarrollado por edgarcancinoe como fine-tuning de `HuggingFaceVLA/smolvla_libero` (la variante de SmolVLA entrenada sobre el benchmark LIBERO). Resuelve una tarea concreta de manipulacion: un brazo robotico Panda en una escena LIBERO personalizada debe interpretar la instruccion "Water the left / middle / right plant", agarrar una jarra, verter agua en la planta indicada y devolver la jarra a su posicion original.

El modelo parte de SmolVLA-LIBERO y se adapta mediante datos propios capturados con 48 videos de telefono de las manos del autor, reproyectados en simulacion con posiciones de jarra desplazadas y recuperaciones generadas con DART. Sobre esa base se aplica una ronda de DAgger con el dataset `water_pour_dagger1` (8.000 pasos, batch 64). La innovacion principal es una "memoria de agarre": el estado del robot incluye donde se agarro la jarra, de modo que la politica puede devolverla a su sitio.

Con 604,9 millones de parametros de pesos completos y un repositorio de 1,2 GB, es un modelo pequeno y desplegable en GPU de consumo, pero requiere el codigo del proyecto (no LeRobot estandar) porque la memoria de agarre no forma parte de la libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, fine-tuning de HuggingFaceVLA/smolvla_libero) |
| Parametros totales | 604.934.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles: "Water the left / middle / right plant") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA de la familia SmolVLA/LIBERO, una politica visio-lenguaje-accion que combina un backbone de vision-lenguaje con un modulo de accion para producir comandos motores a partir de observaciones visuales y una instruccion textual. El fine-tuning se realizo sobre `HuggingFaceVLA/smolvla_libero`, partiendo de datos de vertido del autor reejecutados en simulacion con jarras desplazadas y recuperaciones DART, y se completo con una ronda de DAgger sobre `edgarcancinoe/water_pour_dagger1` (8.000 pasos, batch 64).

La modificacion tecnica clave es la memoria de agarre: el estado del robot incluye la posicion en la que se agarro la jarra, permitiendo que la politica la devuelva a su ubicacion original al terminar el vertido. Esta extension no forma parte de LeRobot estandar, por lo que la inferencia debe hacerse con el codigo del proyecto `smart-pouring`. El nombre del checkpoint codifica la configuracion de entrenamiento (4s, DART, full, xxl, sd, rel, b64, dagger1), aunque la model card no detalla el significado de cada sufijo.

## Capacidades

- Control robotico guiado por lenguaje: ejecuta instrucciones del tipo "Water the left / middle / right plant" en una escena LIBERO personalizada.
- Manipulacion de tres fases: agarrar la jarra, verter en la planta indicada y devolver la jarra a su posicion.
- Memoria de agarre para recolocar el objeto donde se tomo.
- Generalizacion a posiciones de jarra no vistas durante el entrenamiento (con degradacion de rendimiento).
- Recuperacion de errores aprendida via DART y DAgger.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Riego autonomo de plantas en laboratorio: el modelo ejecuta la instruccion de verter agua en una de tres plantas con un 68% de exito en posiciones de jarra entrenadas, adecuado para experimentos de manipulacion en simulacion.
- Investigacion en VLA y aprendizaje por imitacion: sirve como punto de partida reproducible para estudiar fine-tuning de SmolVLA con pocos datos (48 videos) y tecnicas de recuperacion (DART, DAgger).
- Evaluacion de generalizacion espacial: permite medir la caida de rendimiento cuando la jarra aparece en posiciones nuevas (33% de exito en tarea completa frente al 68% en posiciones entrenadas).
- Benchmark de manipulacion en LIBERO: util como baseline especializado en tareas de vertido dentro de escenas LIBERO personalizadas.
- Prototipado de politicas con memoria de estado: el mecanismo de memoria de agarre es un ejemplo practico de como aumentar el estado del robot para tareas de recolocacion.
- Validacion de pipelines de simulacion: el script `run relative-eval` con `--jobs 8` permite lanzar evaluaciones paralelas de 360 ensayos (3 semillas x 120, 90 s cada uno) para comparar checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (360 ensayos en simulacion: 3 semillas x 120, 90 s cada uno):

| Escenario | Grasp | Water | Full task |
|---|---|---|---|
| Posiciones de jarra entrenadas | 97% | 79% | 68% |
| Posiciones de jarra nuevas | 94% | 56% | 33% |
| Todas | 96% | 68% | 50% |

SmolVLA-LIBERO sin ajustar obtiene un 0% en la misma evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 604,9 millones de parametros y pesos safetensors en un repositorio de 1,2 GB, la inferencia en precision completa ronda los 2-3 GB de VRAM (estimacion a partir del tamano de pesos, no publicada por el autor).
- GPU recomendadas: no disponibles; por tamano, cabe en GPU de consumo como RTX 4090 o RTX 3090.
- Cabe en consumer GPU: si, segun el tamano de pesos; no hay requisitos oficiales publicados.
- Opciones de despliegue: el proyecto `smart-pouring` con `uv sync` y `./run relative-eval libero-4s-dart-full-xxl-sd-rel-b64-dagger1 --jobs 8`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la memoria de agarre impide usar LeRobot estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_water_libero-4s-dart-full-xxl-sd-rel-b64-dagger1 | 604,9 M | no disponible | 50% tarea completa (68% en posiciones entrenadas) | apache-2.0 | Hugging Face (lerobot) |
| SmolVLA-LIBERO (base) | no disponible | no disponible | 0% en la tarea de vertido evaluada | no disponible | Hugging Face (HuggingFaceVLA/smolvla_libero) |
| Otros VLA de la familia SmolVLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: 50% de exito en tarea completa en el conjunto global; cae al 33% con posiciones de jarra no vistas.
- Dependencia de codigo externo: la memoria de agarre no esta en LeRobot estandar, por lo que no se puede cargar con el pipeline generico.
- Entrenado con datos muy reducidos (48 videos de manos) y en una unica escena LIBERO personalizada; la generalizacion a otras tareas, objetos o entornos no esta demostrada.
- Solo se documentan instrucciones en ingles para tres plantas (izquierda, centro, derecha); no hay soporte multilingue declarado.
- Riesgo de fallo en el agarre o en el vertido en configuraciones no vistas; no se documentan mecanismos de seguridad fisica.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en la informacion disponible.
- No se han publicado datos de sesgos, alucinacion textual ni comportamiento fuera de la tarea de vertido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edgarcancinoe/smolvla_water_libero-4s-dart-full-xxl-sd-rel-b64-dagger1
- Modelo base: https://huggingface.co/HuggingFaceVLA/smolvla_libero
- Dataset de DAgger: https://huggingface.co/datasets/edgarcancinoe/water_pour_dagger1
- Codigo del proyecto: https://github.com/edgarcancinoe/smart-pouring
- Video: https://www.youtube.com/watch?v=8vDlrYa82Xw
- Pagina del proyecto: https://edgarcancinoe.github.io/projects/smart_pouring.html
