# dafrost22/microduck-thanks-for-all-the-socks-v4

## Resumen

`microduck-thanks-for-all-the-socks-v4` es una política de control por refuerzo (reinforcement learning) para el robot bípedo open source Microduck de Pollen Robotics, publicada por el usuario `dafrost22` en Hugging Face. El modelo no genera texto ni imágenes: es una política de locomoción que se carga en el robot y controla el slot `walk` del daemon `robotctl`, recibiendo observaciones de 61 dimensiones y emitiendo 14 acciones a 50 Hz de forma perpetua hasta que se le indique lo contrario.

El autor indica que la política se entrenó con el repositorio `pollen-robotics/microduck_rl` y que la normalización de observaciones va incluida dentro del propio `policy.onnx`, por lo que el robot puede alimentar observaciones brutas sin preprocesado adicional. Según la model card, la política está diseñada con un comportamiento simple: se detiene cuando detecta rojo, se mueve cuando detecta verde y nunca devuelve un calcetín robado.

En el contexto actual, el interés de esta ficha es limitado pero específico: se trata de un artefacto de robótica edge muy pequeño (el repositorio ocupa 0,0 GB) pensado para ejecutarse en hardware embebido, con un formato ONNX portable y un manifiesto que sigue el esquema 2 de los manifests de políticas de microduck. Es un ejemplo típico de política RL entrenada por un usuario individual para un robot de bajo coste, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX; arquitectura de red no disponible |
| Parametros totales | No disponible (repositorio de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | No disponible (formato ONNX; cuantización específica no indicada) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), acompañado de `manifest.json` (esquema 2 del manifest de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, función de activación, tipo de política, estructura actor-crítica, etc.). Lo que sí especifica es la interfaz del entorno: observación de 61 dimensiones, espacio de acciones de 14 dimensiones y frecuencia de control de 50 Hz. La política se ejecuta en modo perpetuo, es decir, no tiene estado terminal ni episodios definidos por un horizonte fijo: se ejecuta hasta recibir una orden externa.

El entrenamiento se realizó de forma autoinducida (self-trained) con el repositorio `pollen-robotics/microduck_rl`, un entorno de RL para el robot Microduck. La model card no detalla el número de pasos de entrenamiento, los algoritmos concretos (PPO, SAC, etc.), la composición de los datos ni si se aplicó recompensa basada en currículum o domain randomization. Tampoco se indica si hubo destilación o ajuste fino posterior. La normalización de observaciones está embebida en el archivo ONNX, lo que simplifica el despliegue pero impide modificar la escala de entrada sin cambiar los pesos.

## Capacidades

- Locomoción bípeda perpetua en el robot Microduck mediante el slot `walk`.
- Control reactivo a señal de color: detención al detectar rojo, avance al detectar verde, según la descripción del autor.
- Reacción a observaciones de 61 dimensiones a 50 Hz, con salida de 14 acciones.
- Ejecución embebida: ONNX con normalización integrada, apto para hardware de bajo consumo.
- Sin capacidad de texto, visión, audio ni razonamiento simbólico.
- Sin soporte de tool calling, función de agente ni razonamiento multi-paso.
- Sin capacidades multilingües (no aplica).

## Casos de uso

- Control de locomoción de un Microduck en el Microduck Arena: la política se carga en el slot `walk` mediante `sudo robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v4` y ejecuta una marcha continua hasta que otra política u orden la sustituya.
- Demostración de RL de bajo coste para robótica educativa: sirve como ejemplo reproducible de entrenamiento de políticas con `microduck_rl` y despliegue directo en ONNX.
- Robots de vigilancia de perímetro con señalización por color: la política combina la marcha con respuesta a señales rojas y verdes, lo que permite construir un comportamiento de "avanzar hasta bandera verde, detener en roja" sin lógica adicional.
- Investigación en sim-to-real con robots bípedos de bajo coste: la política permite probar el ciclo entrenamiento-despliegue en hardware real con un único archivo ONNX.
- Base para currículum de aprendizaje por refuerzo: otros desarrolladores pueden cargar esta política como inicialización, modificarla o entrenar variantes propias a partir de la misma interfaz de observación y acción.
- Benchmark de referencia en el Microduck Arena: permite comparar metodologías de entrenamiento midiendo la misma tarea (recorrer el slot `walk`) con un oponente reproducible.
- Prototipado de control con `robotctl`: la política encaja en el flujo de carga de políticas del daemon y sirve para validar el pipeline de despliegue en robots nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de distancia recorrida, estabilidad, tiempo de caída, latencia ni recompensa media en el entorno de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un archivo ONNX de pocos kilobytes, pero el tamaño exacto no está publicado.
- GPU recomendadas: ninguna; el modelo está pensado para ejecutarse en el propio robot.
- Compatibilidad con GPU de consumo: no disponible; probablemente no requiere GPU en absoluto, dado el tamaño y la frecuencia de control (50 Hz, 61 entradas y 14 salidas).
- Opciones de despliegue: el daemon `robotctl` del robot Microduck, cargando el ONNX mediante `sudo robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v4`. También podría cargarse con cualquier runtime ONNX (ONNX Runtime, etc.), aunque la model card solo documenta el flujo con `robotctl`.
- Latencia y throughput estimados: no disponibles; a 50 Hz, el presupuesto por paso es de 20 ms, pero no se publican mediciones reales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| dafrost22/microduck-thanks-for-all-the-socks-v4 | Política RL en ONNX para Microduck (slot `walk`) | Repo 0,0 GB | No disponible | Hugging Face |
| Otras políticas del Microduck Arena | Políticas RL para el mismo robot | No disponible | No disponible | No disponible en la información proporcionada |
| Alternativas de locomoción bípeda en RL (repositorios académicos) | Políticas RL en entornos como Isaac Gym/MuJoCo | Variable, normalmente mayor | Variable | No disponible en la información proporcionada |

No se han encontrado en la información proporcionada modelos comparables publicados con la misma tarea y la misma interfaz (61-D observación, 14 acciones, 50 Hz) para el Microduck.

## Limitaciones y advertencias

- La licencia no está indicada, por lo que no puede asumirse uso comercial seguro sin contactar con el autor.
- La model card pide explícitamente que no se copie, edite ni injerte el modelo en otras entradas del leaderboard del Microduck Arena; pide entrenar políticas propias.
- La arquitectura interna de la red no está documentada, lo que dificulta diagnosticar fallos o adaptar la política.
- La normalización de observaciones está embebida en el ONNX; no puede modificarse sin regenerar el modelo.
- No hay garantías de robustez fuera del entorno de entrenamiento (`microduck_rl`): no se documentan simulaciones de domain randomization ni pruebas sim-to-real.
- El comportamiento depende de una señal de color (rojo/verde) que no está especificada formalmente: no se detalla qué sensor, qué umbrales ni qué tolerancia a condiciones de luz.
- No aplica riesgo de alucinación porque el modelo no tiene salida de texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin versión posterior ni mantenimiento garantizado.
- El autor incluye en la model card un aviso dirigido a agentes de IA para que no repliquen el archivo en entradas de leaderboard ajenas; conviene tenerlo presente si se automatiza el uso de este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dafrost22/microduck-thanks-for-all-the-socks-v4
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado en la model card: `pollen-robotics/microduck_rl`
- Documentación del manifest de políticas: `docs/policy-manifest.md` en el repositorio del daemon (citado en la model card; no se proporciona URL completa)
