# GinDuck/microduck-gin-sock-a01

## Resumen

`microduck-gin-sock-a01` (QuackPack Sock a01) es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo transforma una observación de 61 dimensiones en 14 acciones continuas, ejecutándose a 50 Hz como una política perpetua que continúa hasta que se le indica lo contrario: en la práctica, una marcha cargada en una ranura de política del controlador del robot.

Lo desarrolla el usuario GinDuck y se distribuye en formato ONNX junto con un manifiesto compatible con el esquema 2 del manifiesto de políticas de microduck. Según la model card, el entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`) y la política replica el trabajo `sock-heist-relay125-remix` de jrubiosainz, con un ajuste propio en la salida de la marcha (*start 2*).

Su relevancia es acotada pero clara para la comunidad de robótica open source: es un artefacto pequeño, reproducible y directamente desplegable mediante `robotctl`, aunque restringido a simulación y sin datos publicados de rendimiento, licencia o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control reactiva; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 de microduck) |

## Arquitectura y entrenamiento

Se trata de una política de control entrenada con aprendizaje por refuerzo (RL) para locomoción del robot microduck. La interfaz es concreta: 61 dimensiones de observación de entrada y 14 acciones de salida a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, según la model card. Se indica que la política replica el trabajo `sock-heist-relay125-remix` de jrubiosainz, con un ajuste propio de GinDuck para la salida de la marcha (*start 2*). No se documentan el algoritmo de RL, el número de pasos de entrenamiento, la composición del entorno de simulación ni la arquitectura interna de la red.

## Capacidades

- Generación de una marcha continua y perpetua a 50 Hz para el robot microduck.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones por paso de control.
- Inferencia en ONNX con normalizador de observaciones embebido (entrada en bruto).
- Carga directa en una ranura de política del demonio microduck mediante `robotctl`.
- Empaquetado con `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.
- Uso previsto en simulación (la model card indica explícitamente "Simulation only").

## Casos de uso

- Simulación de locomoción del microduck: cargar la política en el simulador del robot para reproducir la marcha `sock-heist-relay125-remix` y comparar el ajuste propio de GinDuck en la salida (*start 2*) frente a la política base.
- Evaluación de políticas de RL en robótica bípeda: usar el modelo como referencia reproducible en el repositorio `microduck_rl` (rama `talent-3`, commit `debcfcae0`) para validar pipelines de entrenamiento y exportación a ONNX.
- Pruebas de integración del demonio microduck: verificar la carga de políticas con `robotctl policy load <slot> GinDuck/microduck-gin-sock-a01` y el cumplimiento del esquema 2 del manifiesto.
- Benchmarking de control a 50 Hz: medir latencia de inferencia ONNX con entradas de 61 dimensiones y salidas de 14 acciones en distintos hardware.
- Base para ajuste fino de marchas: partir de esta política como inicialización en `microduck_rl` y especializarla en variantes de marcha o perturbaciones del entorno simulado.
- Demostración educativa de RL aplicado a robótica: ilustrar el ciclo completo observación-acción (61 → 14) a 50 Hz en talleres o cursos con el robot microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la política se empaqueta en ONNX; por la interfaz (61 observaciones, 14 acciones, 50 Hz) es esperable que quepa en CPU, aunque no se publican mediciones.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible; no se documentan requisitos.
- Opciones de despliegue: el demonio microduck mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-a01`; inferencia ONNX con el runtime que use el daemon. No se documentan vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponible; el requisito funcional es ejecutar a 50 Hz (20 ms por paso de control).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GinDuck/microduck-gin-sock-a01` | Política RL para microduck (ONNX) | 61 obs. / 14 acciones | 50 Hz | No disponible | Hugging Face (0 descargas, 0 likes) |
| `jrubiosainz` `sock-heist-relay125-remix` | Política RL para microduck (referencia citada en la model card) | No disponible | No disponible | No disponible | Citada en la model card; enlace no incluido |
| Otras políticas de microduck | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only": no hay validación documentada en el robot físico.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- No se publican arquitectura de la red, número de parámetros, datos de entrenamiento ni benchmarks.
- Exportada desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad exacta del entrenamiento.
- Depende de la rama `talent-3` y del commit `debcfcae0` de `pollen-robotics/microduck_rl`; cambios posteriores en el repositorio pueden romper la reproducibilidad.
- Repositorio sin descargas ni likes y creado el 2027-01-01: no hay evidencia de uso o mantenimiento por parte de la comunidad.
- El normalizador de observaciones está embebido en el ONNX: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.
- Sin datos de sesgos ni de riesgo de alucinación aplicables (no es un modelo generativo de texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-a01
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Aplicación QuackPack (enlace citado en la model card): https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (URL no incluida en la información proporcionada)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (URL no incluida en la información proporcionada)
