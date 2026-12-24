# GinDuck/microduck-gin-sock-d24

## Resumen

microduck-gin-sock-d24 es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario GinDuck bajo el nombre QuackPack Sock d24. Se trata de un modelo de refuerzo entrenado en simulación, exportado a ONNX y empaquetado con el formato de manifiesto propio de microduck, no de un modelo de lenguaje: su entrada es una observación de 61 dimensiones y su salida son 14 acciones a 50 Hz.

El modelo resuelve el problema de generar una marcha perpetua ("perpetual policy") que se ejecuta de forma continua hasta que un operador la detiene, cargándola en una ranura de política del daemon robotctl. Según la model card, replica el entorno `songkran-duck-sock-heist-4668` de DenRakEiw y, en la semilla 4, los últimos pasos corresponden a una búsqueda propia de GinDuck.

Su relevancia es acotada: es una contribución de la comunidad al ecosistema microduck, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con el repositorio de pesos ocupando 0.0 GB según los metadatos de Hugging Face. No hay información pública sobre arquitectura de red, número de parámetros, dataset de entrenamiento ni métricas de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; estructura de red no especificada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 61 dimensiones, salida de 14 acciones a 50 Hz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica: control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal de la política. Lo que sí se especifica es la interfaz: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con el normalizador de observaciones incluido dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. El artefacto se carga en una ranura de política mediante `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-d24`.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y fue exportado desde un checkout con cambios sin confirmar. La model card indica que el modelo replica el replay `songkran-duck-sock-heist-4668` de DenRakEiw y que en la semilla 4 los últimos pasos provienen de una búsqueda propia del autor. No se indica número de pasos de entrenamiento, recompensa, algoritmo de RL ni composición del conjunto de datos.

## Capacidades

- Control de locomoción bípeda continua: política perpetua que se ejecuta hasta recibir orden de parada.
- Generación de marcha ("gait") cargable directamente en una ranura de política del robot microduck.
- Inferencia en ONNX con normalización de observaciones integrada en el propio grafo.
- Compatibilidad con el esquema 2 de manifiestos de política de microduck.
- No dispone de generación de texto, razonamiento simbólico, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Demostraciones de locomoción en microduck: cargar la política en una ranura con `robotctl policy load` y ejecutar una marcha continua durante sesiones de exhibición o pruebas de laboratorio.
- Evaluación comparativa de políticas: usar el modelo como línea base frente a otras políticas entrenadas en el mismo repositorio `microduck_rl` para comparar estabilidad y consumo de batería en el robot físico.
- Investigación en RL aplicado a robótica de bajo coste: reproducir el pipeline de entrenamiento en la rama `talent-3` y analizar el efecto de la réplica del entorno `songkran-duck-sock-heist-4668` sobre la política final.
- Benchmarking de inferencia embebida: medir latencia de `policy.onnx` a 50 Hz en el hardware de control del robot para validar el presupuesto temporal del bucle de control.
- Integración en el ecosistema QuackPack: el autor enlaza una aplicación iOS para seguir carreras y copas de la Arena, por lo que la política puede emplearse como participante en esas competiciones simuladas.
- Pruebas de regresión del daemon: utilizar una política perpetua conocida para verificar que el ciclo de carga, arranque y parada de `robotctl` funciona correctamente tras cambios en el daemon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0.0 GB y no se especifica el número de parámetros de la red.
- GPU recomendadas: no disponible. Al ejecutarse sobre el robot microduck mediante `robotctl`, el destino previsto es el hardware de control del propio robot, no una GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `robotctl policy load <slot> GinDuck/microduck-gin-sock-d24` sobre el daemon de microduck; el artefacto es un `policy.onnx`, por lo que también podría ejecutarse con cualquier runtime de ONNX Runtime si se reproduce la interfaz de 61 observaciones y 14 acciones a 50 Hz.
- Latencia y throughput: no disponibles. El requisito implícito es completar cada inferencia dentro del periodo de 20 ms que impone la frecuencia de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-d24 | Política RL para microduck (ONNX) | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face, 0 descargas |
| Otras políticas de microduck en `pollen-robotics/microduck_rl` | Políticas RL para microduck | misma interfaz (61-D / 14 acciones) | 50 Hz | no disponible | repositorio de entrenamiento |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguna de las alternativas, por lo que la comparativa se limita a la interfaz y la disponibilidad.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only": el modelo está pensado para simulación y no hay evidencia publicada de transferencia al robot físico.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- El repositorio de pesos aparece con un tamaño de 0.0 GB en los metadatos, por lo que conviene verificar que los ficheros `policy.onnx` y `manifest.json` estén realmente presentes antes de integrarlo.
- Los pesos se exportaron desde un checkout con cambios sin confirmar en la rama `talent-3`, lo que reduce la reproducibilidad exacta del entrenamiento.
- La política es perpetua por diseño: requiere un mecanismo externo de parada y no incorpora criterios propios de finalización de tarea.
- No hay datos sobre sesgos, robustez ante perturbaciones, comportamiento ante fallos de sensor ni estabilidad a largo plazo.
- Sin métricas de recompensa, tasa de caídas ni comparación con otras políticas, no es posible evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-d24
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`; sin URL directa en la información disponible)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa en la información disponible)
