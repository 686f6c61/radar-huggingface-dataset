# Hack8org/microduck-sprint-2m-hack8-extreme-speed-v06

## Resumen

microduck-sprint-2m-hack8-extreme-speed-v06 es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el objetivo de ejecutar una marcha (gait) de sprint de forma perpetua hasta que se le indique lo contrario. Lo publica Hack8org dentro de una serie de seis experimentos de sprint que lograron un tiempo de 1,468 segundos en simulación local.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 24 descargas y sin validación en hardware real (el propio autor indica que las pruebas en robot físico están pendientes). No es un modelo de lenguaje ni un modelo fundacional, sino una política de robótica exportada a ONNX y empaquetada con un manifiesto conforme al esquema 2 del daemon microduck. Su interés radica en servir como ejemplo reproducible de un pipeline de RL para locomoción de robots de bajo coste.

El repositorio ocupa 0,0 GB según Hugging Face, lo que es coherente con una política de red neuronal pequeña en formato ONNX. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas, por lo que reproducir el comando con la misma semilla produce una política comparable, no idéntica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico (arquitectura interna no detallada en la model card); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control en tiempo real a 50 Hz; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, dimensiones ocultas ni tipo de capa). Lo que sí se documenta es la interfaz: 61 dimensiones de observación de entrada, 14 dimensiones de acción de salida y una frecuencia de control de 50 Hz. El normalizador de observaciones está integrado en `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. La política es perpetua: se ejecuta de forma continua como una marcha cargada en una ranura (slot) de política del daemon.

El entrenamiento se realizó con aprendizaje por refuerzo en el entorno `Mjlab-Sprint2m-MicroDuck`, sobre la base `mjlab-microduck 0.1.0` (commit `1efd853be`). Se usaron 4096 entornos paralelos, un máximo de 2000 iteraciones, semilla 1 y registro en TensorBoard, con el checkpoint 1500 seleccionado. El autor señala que en seis experimentos de sprint se mejoró el progreso hacia delante, el seguimiento de velocidad y el tiempo en el aire de los pies sin modificar el modelo del motor. No se detallan el número de tokens (no aplica), la composición del dataset ni si hubo RLHF o DPO (no aplica a RL de control).

## Capacidades

- Locomoción cuadrúpeda: ejecuta una marcha de sprint perpetua sobre el robot microduck.
- Seguimiento de velocidad y progreso hacia delante, según los objetivos declarados del experimento.
- Control en tiempo real a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Integración con el daemon microduck mediante `robotctl policy load <slot> <repo>`.
- Normalización de observaciones incluida en el propio ONNX (entrada en bruto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en locomoción de robots de bajo coste: la política sirve como punto de partida para comparar estrategias de RL en el entorno `Mjlab-Sprint2m-MicroDuck` y medir tiempos de sprint en simulación.
- Reproducción de experimentos: el comando documentado (`uv run train ...`) permite regenerar políticas comparables con la misma semilla y el mismo `uv.lock`, útil para validar pipelines de entrenamiento.
- Benchmark interno de simuladores: al fijar 4096 entornos y 2000 iteraciones, se puede usar como referencia de coste computacional y convergencia en RL con GPU.
- Desarrollo de infraestructura de políticas: el formato `policy.onnx` + `manifest.json` (esquema 2) sirve para probar el cargador de políticas del daemon microduck y el flujo de ranuras.
- Educación y demos de RL aplicado a robótica: el repositorio de desafíos (`microduck-challenges`) y la política publicada permiten ilustrar el ciclo completo de entrenamiento, exportación y despliegue.
- Base para experimentos de sim-to-real: aunque las pruebas en hardware están pendientes, la política está pensada para cargarse en el robot real mediante `robotctl`, por lo que es el candidato natural para las primeras pruebas de transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado es el tiempo de 1,468 segundos en simulación local tras seis experimentos de sprint, sin comparación con otras políticas ni métricas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es una red pequeña en ONNX, por lo que la inferencia cabe holgadamente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas para inferencia: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (el tamaño real de los pesos no está documentado).
- Requisitos de entrenamiento: el comando documentado usa 4096 entornos paralelos y 2000 iteraciones en GPU; no se especifica el modelo de GPU ni el tiempo de entrenamiento.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck (`robotctl policy load`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz por requisito del robot.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible. Se trata de una política de RL específica para el robot microduck, sin alternativas documentadas en la ficha ni datos de benchmarks que permitan comparar con otras políticas de locomoción.

## Limitaciones y advertencias

- No validada en hardware real: el autor indica explícitamente que las pruebas en robot físico están pendientes; el rendimiento de 1,468 segundos es solo en simulación local.
- Reproducibilidad limitada: el entrenamiento con RL en GPU no es bit-reproducible entre máquinas; la misma semilla produce políticas comparables, no idénticas.
- Arquitectura interna no documentada: no se detallan capas, parámetros ni tamaño real de los pesos, lo que dificulta evaluar su coste y comportamiento.
- Ámbito muy restringido: solo funciona con el robot microduck y su interfaz de 61 observaciones y 14 acciones a 50 Hz; no es reutilizable fuera de ese ecosistema.
- Sin datos de sesgo, alucinación ni idioma: no aplican por ser un modelo de control, pero tampoco hay evaluación de robustez ante perturbaciones, terreno variable o fallos del motor.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.
- Adopción mínima: 24 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hack8org/microduck-sprint-2m-hack8-extreme-speed-v06
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de desafíos de entrenamiento: https://github.com/hack8-space/microduck-challenges.git (rama `hack8/experiment/extreme-speed-v06`, commit `15c81b9a2`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon microduck (no se proporciona URL directa)
