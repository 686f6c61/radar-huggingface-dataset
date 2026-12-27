# GinDuck/microduck-sock-heist-6m-daily-1-ah

## Resumen

`sock-heist-6m-daily-1-ah` es una política de control entrenada por el usuario GinDuck para el robot bípedo microduck de Pollen Robotics. No es un modelo de lenguaje, sino una red neuronal de robótica que mapea una observación de 61 dimensiones a 14 acciones discretas a 50 Hz, pensada para ejecutarse de forma continua ("perpetua") como una marcha cargada en una ranura de política del robot.

Se trata de un checkpoint (el 340) de la rama `daily-1` del reto `Mjlab-SockHeist6m-MicroDuck`, entrenado con aprendizaje por refuerzo a 4096 entornos paralelos durante 600 iteraciones máximas y con semilla 3. El modelo se distribuye en formato ONNX y sigue el esquema 2 del manifiesto de políticas de microduck, con el normalizador de observaciones embebido en el propio `policy.onnx`.

Su relevancia es acotada: es un artefacto experimental de un reto de locomoción diaria, con 0 descargas y 0 likes en el momento de la consulta. Resulta útil como referencia de transferencia sim-to-real para hardware microduck y como ejemplo reproducible de un pipeline de entrenamiento RL con uv.lock y commits fijados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal orientada a robótica (arquitectura concreta no disponible); 61-D de observación y 14 acciones a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

El modelo es una política de refuerzo (reinforcement learning) para el robot microduck, entrenada en el entorno `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`. El comando de entrenamiento usa `uv run train` con `num-envs 4096`, `max-iterations 600`, `seed 3`, logger `tensorboard` y `run-name daily-1`, sobre la base `mjlab-microduck 0.1.0 @ 1efd853be` en la rama `daily-1`, commit `32c69bc64`. El checkpoint publicado es el 340 y el entrenamiento comenzó el 2026-12-15T07:43:15Z.

La política recibe una observación de 61 dimensiones y produce 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el archivo ONNX (se alimentan observaciones en bruto). La tarjeta advierte de que el entrenamiento RL con GPU no es bit-reproducible entre máquinas: con el mismo código, `uv.lock`, comando y semilla se obtiene una política comparable, no idénticos pesos. La model card describe el resultado como una marcha ("walker") entrenada con una semilla nueva que logra aproximadamente "10 s over 6 m", dato que debe interpretarse como cifra del autor y no como métrica validada.

## Capacidades

- Locomoción continua del robot microduck mediante una política perpetua cargada en una ranura de política.
- Mapeo directo de 61 observaciones a 14 acciones a 50 Hz, sin capa de preprocesado externa gracias al normalizador embebido.
- Carga mediante el comando `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-ah`.
- Ejecución como marcha para el reto "sock heist" de 6 m sobre el suelo.
- Distribución en ONNX, apta para motores de inferencia compatibles con ese formato.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión, tool calling ni razonamiento multi-paso.
- Seguimiento de carreras y copas de Arena mediante la aplicación QuackPack para iPhone (enlace en la tarjeta).

## Casos de uso

- Despliegue en hardware microduck: cargar la política en una ranura con `robotctl` para que el robot ejecute una marcha continua, aprovechando que el archivo ONNX incluye el normalizador y acepta observaciones en bruto.
- Evaluación sim-to-real: ejecutar la marcha en el robot físico y comparar el recorrido con el resultado del entorno de entrenamiento para medir la brecha entre simulación y realidad.
- Competición en las carreras de Arena: usar esta política como participante en las pruebas de 6 m y comparar tiempos frente a otros checkpoints de la misma rama `daily-1`.
- Reproducción de experimentos RL: reconstruir el entrenamiento con el repositorio `microduck-challenges`, el commit `32c69bc64`, el `uv.lock` y la semilla 3 para generar políticas comparables y estudiar la sensibilidad al hardware.
- Integración en pipelines de inferencia ONNX: servir la política desde un runtime ONNX sobre una máquina de control a 50 Hz, sin dependencias del framework de entrenamiento.
- Material didáctico de RL para robótica: usar el manifiesto de política, el comando de entrenamiento y el checkpoint como ejemplo reproducible de un ciclo completo entrenamiento-despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única cifra aportada por el autor en la model card es aproximada ("about 10 s over 6 m") para el recorrido de 6 m del reto, sin metodología ni condiciones detalladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es 0.0 GB y no se publica el número de parámetros).
- GPU recomendadas: no disponibles; al ser una política de 61 entradas y 14 salidas es previsible que se ejecute en la propia máquina de control del robot, pero no hay datos confirmados.
- Encaje en GPU de consumo: no confirmado por falta de datos de arquitectura y tamaño.
- Opciones de despliegue: runtime compatible con ONNX y el daemon `robotctl` del microduck (carga en ranuras de política). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, herramientas pensadas para modelos de lenguaje.
- Latencia y throughput estimados: no disponible; la frecuencia de control indicada es de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GinDuck/microduck-sock-heist-6m-daily-1-ah` | Política RL para microduck (ONNX) | No aplica | Autor: ~10 s sobre 6 m | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints de `daily-1` (misma rama) | Políticas RL para microduck | No aplica | No disponible | no disponible | No identificados en la información proporcionada |
| Políticas base del reto `Mjlab-SockHeist6m-MicroDuck` | Políticas RL para microduck | No aplica | No disponible | Ligada a `microduck-challenges` (no confirmada) | Repositorio `pollen-robotics/microduck-challenges` |

No se dispone de modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se indica la licencia del repositorio ni del checkpoint, por lo que el uso comercial no está autorizado de forma explícita.
- Sin métricas de evaluación publicadas: la única cifra de rendimiento es aproximada y procede del propio autor.
- Reproducibilidad limitada: el entrenamiento RL en GPU no es bit-reproducible, por lo que replicar el pipeline da pesos distintos.
- Especificidad de hardware y tarea: la política está ajustada al microduck y al reto "sock heist" de 6 m; no se garantiza su transferencia a otras morfologías o terrenos.
- Arquitectura y número de parámetros no disponibles, lo que impide estimar costes de inferencia con rigor.
- Se trata de un checkpoint concreto (340) de una rama "daily" experimental; el autor no documenta estabilidad ni seguridad en caídas.
- Riesgo de alucinación y sesgos: no aplican en el sentido de un modelo de lenguaje, pero la política puede fallar en condiciones fuera de la distribución de entrenamiento sin aviso explícito.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ah
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
