# GinDuck/microduck-gin-sock-s3

## Resumen

microduck-gin-sock-s3 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No es un modelo de lenguaje: se trata de un controlador entrenado por refuerzo que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetado en formato ONNX y cargable directamente en una ranura de política del robot mediante el comando `robotctl policy load`. Su tarea concreta es una marcha (gait) perpetua: el robot camina de forma continua hasta que se le indique lo contrario.

El interés técnico del modelo reside en su proceso de construcción, documentado de forma inusualmente detallada en la model card. La política parte de la trayectoria de otro modelo (microduck-sock-heist-composite-v10 de rumezhak) y aplica sobre ella una búsqueda elitista de cola (tail search) sobre las últimas 60 llamadas, con caché de prefijo para simular únicamente la cola y un tiempo de cruce continuo. El resultado es una mejora marginal pero medible: de 4,675 s a 4,670 s en una réplica local x86.

El repositorio es de tamaño prácticamente nulo (0,0 GB) y acumula 33 descargas sin likes, lo que sugiere un artefacto de nicho dentro de la comunidad de robótica de bajo coste. La licencia y los idiomas no están declarados. El modelo es exclusivamente de simulación: no se han publicado resultados en hardware físico ni benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por refuerzo (reinforcement learning), exportada a ONNX; red de respaldo (fallback net) propia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso, 14 acciones, frecuencia de 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; manifiesto `manifest.json` según esquema 2 del microduck policy manifest |

## Arquitectura y entrenamiento

La política se entrena con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. La arquitectura interna de la red no se detalla en la model card; lo que sí se especifica es la interfaz: 61 dimensiones de observación de entrada, 14 acciones de salida y una frecuencia de control de 50 Hz. El normalizador de observaciones está integrado en el propio `policy.onnx`, de modo que el robot alimenta observaciones en bruto sin preprocesado externo.

El entrenamiento combina varias fuentes. Los seeds 1, 2, 4 y 5 reproducen sin cambios el modelo microduck-sock-heist-composite-v10 de rumezhak (run 01M7N0C6V63JMP4M9FM2G1); a su vez, los seeds 1, 2, 3 y 5 de ese modelo corresponden a nov17-v3 de HlibPlakhtii sobre counter-s1s5 de jrubiosainz, y su seed 4 es la búsqueda de rumezhak partiendo de v5 de lphatnguyen. El seed 3 es trabajo propio sobre esa trayectoria: una búsqueda elitista de cola sobre las últimas 60 llamadas con caché de prefijo (solo se simula la cola) y tiempo de cruce continuo, que mejora el tiempo de 4,675 s a 4,670 s. El código de la caché y de la búsqueda de cola está escrito desde cero, siguiendo el método descrito por HlibPlakhtii y rumezhak. La red de respaldo (fallback net) es propia.

## Capacidades

- Locomoción perpetua del robot microduck: ejecuta una marcha continua hasta recibir una orden de parada.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adecuado para el bucle de control de bajo nivel del robot.
- Carga directa en una ranura de política del daemon mediante `robotctl policy load`.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en bruto.
- Metadatos de despliegue conformes al esquema 2 del manifiesto de políticas de microduck.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un controlador motor, no un modelo generativo.

## Casos de uso

- Demostración de locomoción continua en el microduck: cargar la política en una ranura y dejar que el robot camine de forma indefinida en un entorno controlado, gracias a su naturaleza de marcha perpetua.
- Investigación en optimización de políticas por refuerzo: sirve como caso de estudio reproducible de búsqueda elitista de cola con caché de prefijo sobre una trayectoria existente, con mejora cuantificada de 4,675 s a 4,670 s.
- Punto de partida para experimentos de arena (Microduck Arena): la model card referencia la aplicación QuackPack, que muestra clasificaciones y repeticiones 3D de cada ejecución, lo que permite comparar esta política con otras del ecosistema.
- Validación de pipelines de simulación: al ser un modelo exclusivamente de simulación con réplica local x86 documentada, es útil para verificar la infraestructura de evaluación antes de transferir a hardware.
- Integración en flujos de despliegue del daemon: el manifiesto conforme al esquema 2 permite probar el ciclo completo de carga de políticas en el robot sin escribir código adicional.
- Base para entrenamiento por refuerzo con red de respaldo: la fallback net propia puede reutilizarse como inicialización o como mecanismo de seguridad en nuevas políticas del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El único dato de rendimiento es el tiempo de cruce medido en la réplica local x86: 4,779 s, con intervalo [4,635, 5,095, 4,670, 4,680, 4,815] sobre las semillas evaluadas.

| Metrica | Valor |
|---|---|
| Tiempo de cruce (réplica x86) | 4,779 s |
| Intervalo por semillas | [4,635, 5,095, 4,670, 4,680, 4,815] |
| Mejora del seed 3 (búsqueda de cola) | 4,675 s -> 4,670 s |
| Frecuencia de control | 50 Hz |
| Observación / acción | 61 dimensiones / 14 acciones |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta como política ONNX en el bucle de control del robot, no como un LLM.
- GPU recomendadas: no disponible; la inferencia se realiza en el propio robot o en la réplica de simulación x86.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño mínimo del artefacto, aunque no se especifican requisitos concretos.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-s3`; runtime ONNX para la réplica de simulación.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-sock-s3 | Política RL ONNX (microduck) | 61 / 14 | 50 Hz | no disponible | Hugging Face, 33 descargas |
| microduck-sock-heist-composite-v10 (rumezhak) | Política RL (microduck) | no disponible | no disponible | no disponible | Hugging Face |
| nov17-v3 (HlibPlakhtii) | Política RL (microduck) | no disponible | no disponible | no disponible | Hugging Face |
| counter-s1s5 (jrubiosainz) | Política RL (microduck) | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparables pertenecen al mismo ecosistema y aparecen citados como fuentes directas de la trayectoria de entrenamiento; no se dispone de sus especificaciones detalladas ni de comparaciones de rendimiento independientes.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: no se han publicado resultados en hardware físico, por lo que la transferencia al robot real no está verificada.
- La mejora respecto a la trayectoria base es marginal (4,675 s a 4,670 s) y se midió en una réplica local x86, no en el robot.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribución del artefacto.
- Idiomas no aplicables, pero tampoco se documentan restricciones de uso por región.
- Dependencia de la infraestructura de microduck: requiere el daemon y el esquema 2 del manifiesto de políticas; no es portable a otras plataformas sin adaptación.
- Sin datos de sesgos, alucinación o robustez: al ser un controlador motor, los riesgos relevantes son de seguridad física (caídas, colisiones) y no están evaluados en la información disponible.
- El repositorio no incluye información sobre parámetros de la red ni sobre el proceso de entrenamiento completo, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-s3
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
