# GinDuck/microduck-sprint-2m-sprint-2-c

## Resumen

microduck-sprint-2m-sprint-2-c es una política de control entrenada por el usuario GinDuck para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, empaquetada como grafo ONNX y distribuida con el formato de manifiesto de políticas del daemon `robotctl`. Su propósito es generar una marcha (gait) de tipo sprint, orientada a velocidad bruta, que el robot ejecuta de forma perpetua hasta recibir otra orden.

El checkpoint corresponde al paso 2500 de un entrenamiento de 3000 iteraciones iniciado el 2 de noviembre de 2026, dentro de la segunda tanda de entrenamiento del autor ("sprint 2"), sobre la receta compartida por TheSauceman y el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges` (rama `race-2`, commit `b44f7ffc9`). Según la model card, la política completa cada carrera en aproximadamente 1,2 segundos.

Su relevancia es acotada pero concreta: forma parte del ecosistema de retos de locomoción de microduck (Microduck Arena) y sirve como ejemplo reproducible de un pipeline de RL con MuJoCo/mjlab, 4096 entornos paralelos y exportación a ONNX con normalizador de observaciones embebido. El repositorio ocupa 0,0 GB y acumula 18 descargas, sin likes, lo que sitúa el artefacto en la categoría de checkpoint experimental más que de política de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal de control) exportada a ONNX; topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (distribución en ONNX, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones embebido; metadatos en `manifest.json` (schema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Checkpoint | 2500 (de 3000 iteraciones máximas) |
| Semilla | 1 |
| Entorno de entrenamiento | `Mjlab-Sprint2m-MicroDuck`, base `mjlab-microduck 0.1.0 @ 1efd853be` |
| Entornos paralelos | 4096 |
| Tarea | Locomoción tipo sprint (perpetua) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, tipo de activación ni si emplea memoria recurrente). Lo que sí se documenta es el contrato de interfaz: la política consume observaciones crudas de 61 dimensiones y emite 14 acciones a 50 Hz, y el normalizador de observaciones está integrado en el propio `policy.onnx`, de modo que el consumidor no debe preprocesar las observaciones. El artefacto se carga en una ranura de política del daemon mediante `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2-c`, y se describe como política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario.

El entrenamiento se realizó con aprendizaje por refuerzo en simulación (mjlab sobre MuJoCo, según la base declarada) con 4096 entornos paralelos, hasta 3000 iteraciones, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `sprint-2`. La receta procede de TheSauceman y el objetivo declarado es la velocidad bruta, con una inclinación explícita hacia la carrera. El autor advierte que el proceso no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos. No se especifican número de tokens ni composición de dataset porque no aplica; tampoco se documentan fases de RLHF o DPO, ajenas a este dominio.

## Capacidades

- Generación de marcha de sprint perpetua para el cuadrúpedo microduck, con finalización de carrera en aproximadamente 1,2 segundos según la model card.
- Control de locomoción a 50 Hz con 14 acciones y observaciones de 61 dimensiones.
- Inferencia autocontenida en ONNX: el normalizador de observaciones va embebido, por lo que acepta observaciones crudas del robot.
- Integración con el daemon de microduck mediante el manifiesto de política en schema 2 y el comando `robotctl policy load`.
- Reproducibilidad del pipeline de entrenamiento documentada (rama, commit, semilla, comando y `uv.lock`).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; es exclusivamente una política motora.

## Casos de uso

- Despliegue directo en el robot microduck: cargar el checkpoint en una ranura de política con `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2-c` y dejar que el robot ejecute la marcha de sprint de forma continua; es adecuado porque el artefacto ya incluye el normalizador y cumple el manifiesto schema 2 que espera el daemon.
- Participación en la Microduck Arena: emplear esta política como entrada en las competiciones de velocidad del ecosistema, donde el criterio principal es el tiempo de carrera y el modelo declara alrededor de 1,2 segundos por recorrido.
- Línea base para comparación de recetas de entrenamiento: al estar documentados rama, commit, semilla y comando, sirve para medir el efecto de variaciones en recompensa o hiperparámetros frente a la receta de TheSauceman.
- Pruebas de integración del daemon `robotctl`: un checkpoint pequeño en ONNX con manifiesto schema 2 es útil para validar el flujo de carga de políticas, el mapeo de observaciones y el bucle de control a 50 Hz en un banco de pruebas.
- Reproducción de experimentos de RL en simulación: el comando con 4096 entornos y 3000 iteraciones permite replicar el entrenamiento en otra máquina y obtener una política de rendimiento comparable, útil para docencia o validación de infraestructura.
- Evaluación de robustez de marchas rápidas: al priorizar velocidad bruta, la política permite estudiar en simulación y en hardware los compromisos entre rapidez, estabilidad y desgaste del robot en recorridos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es el tiempo de finalización de carrera de aproximadamente 1,2 segundos, sin desglose de distancia, terreno, número de ensayos ni varianza. No se proporcionan métricas de recompensa, tasa de caídas ni comparación numérica con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la topología de la red no se documenta, por lo que no puede calcularse una cifra fiable.
- GPU recomendadas: no disponibles. Para el entrenamiento, el comando declara 4096 entornos paralelos, lo que en la práctica exige una GPU de datacenter (A100, H100 o similar); el autor no especifica el hardware empleado.
- Viabilidad en GPU de consumo: no confirmada. La inferencia de una política de control a 50 Hz suele ser ligera, pero no hay datos publicados que permitan afirmar que cabe en una RTX 4090 u otra GPU de consumo.
- Opciones de despliegue: el artefacto está en ONNX y se ejecuta mediante el daemon de microduck (`robotctl`); también puede ejecutarse con ONNX Runtime en un host externo. No se distribuyen variantes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso de control). No se publican latencias de inferencia por paso ni throughput medido.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-sprint-2m-sprint-2-c | Política RL para microduck, checkpoint 2500 | 61 / 14 | 50 Hz | no disponible | Hugging Face, 18 descargas |
| Otros checkpoints de la misma tanda "sprint 2" de GinDuck | Política RL para microduck | no disponible | 50 Hz (por el entorno) | no disponible | no disponible en la información proporcionada |
| Políticas de la receta de TheSauceman | Política RL para microduck | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables, por lo que la comparación cuantitativa no es posible con la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al optimizar velocidad bruta, es esperable un compromiso con la estabilidad y la suavidad de la marcha, pero el autor no publica análisis al respecto.
- Riesgo de fallo en hardware real: el entrenamiento es en simulación (mjlab/MuJoCo) y no se documenta ninguna fase de ajuste en el robot físico ni pruebas de sim-a-real.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento no es bit-reproducible entre máquinas; los pesos exactos no pueden regenerarse a partir de la semilla.
- Licencia no disponible: no se declara licencia, lo que impide determinar si el uso comercial está permitido. Debe tratarse como artefacto sin garantías jurídicas hasta consultar al autor.
- Checkpoint intermedio: corresponde al paso 2500 de un máximo de 3000, por lo que no es necesariamente la versión final ni la mejor de la tanda.
- Ámbito restringido: solo funciona con la interfaz de observación y acción de microduck (61/14) y no es reutilizable en otros robots sin reentrenamiento.
- Ausencia de métricas: sin benchmarks, tasas de éxito ni análisis de varianza, la evaluación de robustez queda a cargo del usuario.
- Idiomas y contexto: no aplica; el modelo no procesa texto ni mantiene contexto conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-c
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges (rama `race-2`, commit `b44f7ffc9`)
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
