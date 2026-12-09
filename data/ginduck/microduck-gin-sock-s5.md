# GinDuck/microduck-gin-sock-s5

## Resumen

microduck-gin-sock-s5 es una política de control motriz para el robot cuadrúpedo de código abierto microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y distribuida en formato ONNX. No se trata de un modelo de lenguaje, sino de un controlador de locomoción que mapea observaciones de 61 dimensiones a 14 acciones de actuador a 50 Hz, concebido para ejecutarse de forma continua (perpetua) en el robot real o en simulación.

El modelo lo publica el usuario GinDuck en Hugging Face bajo la librería microduck y el pipeline robotics. La model card indica que las semillas 1 a 4 reproducen el trabajo previo de jrubiosainz ("Microduck Sock Heist - P1 s4 1f0fc5ae") y las ejecuciones en las que este se basa, mientras que la semilla 5 es una ejecución propia de GinDuck que sigue el movimiento de la semilla 2 desde el inicio, hallada mediante búsqueda en la física de la Arena.

Su relevancia es acotada: es una contribución a la comunidad de la Microduck Arena, orientada a experimentar con marchas (gaits) de RL sobre hardware asequible. El repositorio es de tamaño 0.0 GB y acumula 33 descargas, sin likes, lo que sugiere un artefacto de nicho más que un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motriz (RL); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. Se sabe que es una política de aprendizaje por refuerzo entrenada en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. La interfaz es explícita: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con una política de tipo perpetuo que se ejecuta hasta recibir instrucción contraria y se carga en una ranura (slot) de política del robot.

Un detalle técnico relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. El entrenamiento se realizó en simulación; la semilla 5 se obtuvo mediante búsqueda en la física de la Arena para replicar el movimiento de la semilla 2. No se especifican número de tokens, composición del dataset, ni uso de RLHF o DPO, que en este contexto no aplican.

## Capacidades

- Locomoción continua del microduck: genera una marcha perpetua a 50 Hz hasta que se le indique lo contrario.
- Control de 14 actuadores a partir de observaciones de 61 dimensiones.
- Ejecución en simulación y despliegue en robot real mediante `robotctl policy load`.
- Reproducción de trayectorias de referencia (la semilla 5 sigue el movimiento de la semilla 2).
- Integración con el manifiesto de políticas microduck (esquema 2).
- Sin capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como política de referencia para comparar marchas y reproducir experimentos de la Microduck Arena.
- Despliegue en el microduck físico: se carga en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-s5` para obtener una marcha perpetua.
- Reproducción de resultados: las semillas 1 a 4 permiten replicar el trabajo de jrubiosainz y validar la física de la simulación.
- Benchmarking de políticas: al ser un artefacto ONNX autocontenido, facilita medir latencia y estabilidad de la marcha frente a otras políticas.
- Docencia y divulgación: robot de bajo coste y código abierto, adecuado para demostrar pipelines de RL en hardware real.
- Desarrollo de variantes: la semilla 5 como punto de partida para búsquedas adicionales en la física de la Arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño apto para cómputo embebido.
- GPU recomendadas: no disponible; probablemente no requiere GPU dedicada para inferencia.
- Compatibilidad con GPU de consumo: presumiblemente sí, dado el tamaño, aunque no se confirma en la información.
- Opciones de despliegue: ONNX Runtime (formato policy.onnx) y el daemon microduck con `robotctl`.
- Latencia y throughput: no disponibles; el control opera a 50 Hz.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas comparables de la Microduck Arena con parámetros, contexto o licencia documentados.

## Limitaciones y advertencias

- Solo simulación según la model card: no hay evidencia documentada de validación en hardware físico más allá de la carga vía robotctl.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sin información sobre sesgos, alucinación o idiomas, por no ser un modelo de lenguaje.
- El rendimiento depende de la física de la Arena y de la reproducibilidad de las semillas; pequeñas variaciones pueden alterar la marcha.
- Artefacto de nicho con 33 descargas y 0 likes: soporte y mantenimiento inciertos.
- La normalización de observaciones está embebida; alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-s5
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama talent-3, commit debcfcae0)
- Documentación del manifiesto: docs/policy-manifest.md en el repositorio del daemon
- QuackPack (Arena Microduck): https://www.imundo.ch/quackpack/
