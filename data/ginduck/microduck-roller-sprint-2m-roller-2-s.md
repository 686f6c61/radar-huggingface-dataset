# GinDuck/microduck-roller-sprint-2m-roller-2-s

## Resumen

microduck-roller-sprint-2m-roller-2-s es una política de control por refuerzo (reinforcement learning) entrenada para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es una política perpetua de locomoción que hace que el robot se desplace sobre ruedas (rollers) priorizando la velocidad sobre el patinaje, con un tiempo de finalización declarado de entre 1,5 y 1,6 segundos en las pruebas del autor. El checkpoint lo publica el usuario GinDuck dentro de la segunda tanda de entrenamientos "roller" y sigue una receta compartida por TheSauceman.

Técnicamente se trata de un controlador que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, distribuido en formato ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que el robot puede alimentarlo con observaciones en crudo. El repositorio es de tamaño despreciable (0,0 GB) y está pensado para cargarse directamente en una ranura de política del demonio robotctl del microduck.

Su relevancia es acotada pero clara para quien trabaja con robótica de bajo coste y aprendizaje por refuerzo: ofrece un artefacto reproducible (misma semilla, mismo commit, mismo lockfile) que sirve como referencia de sprint rápido sobre ruedas dentro de la Microduck Arena, y documenta de forma explícita el pipeline de entrenamiento con mjlab.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal de control; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

Parámetros operativos adicionales:

| Parametro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | perpetua (se ejecuta hasta recibir orden de parada) |
| task_id | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 4750 |
| Semilla | 1 |
| Commit de entrenamiento | b44f7ffc9 (rama race-2) |
| Base de simulacion | mjlab-microduck 0.1.0 @ 1efd853be |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, tipo de activación ni si emplea memoria recurrente). Lo que sí se documenta es el procedimiento de entrenamiento: se usó el framework mjlab con el entorno `Mjlab-RollerSprint2m-MicroDuck`, 2048 entornos paralelos, un máximo de 6000 iteraciones del agente y semilla 1, con registro en TensorBoard bajo el nombre de ejecución `roller-2`. El checkpoint publicado corresponde a la iteración 4750, por debajo del máximo configurado.

La política se entrenó para locomoción sobre ruedas con objetivo de sprint, es decir, maximizar velocidad de desplazamiento abandonando el comportamiento de patinaje de ejecuciones anteriores. El normalizador de observaciones está integrado en el propio `policy.onnx`, lo que simplifica el despliegue: el consumidor no necesita replicar la normalización por separado. El autor advierte de que el entrenamiento por refuerzo con GPU no es reproducible bit a bit entre máquinas, por lo que repetir el comando con la misma semilla produce una política comparable, no idéntica.

## Capacidades

- Locomoción perpetua sobre ruedas del microduck a 50 Hz, con política que se ejecuta de forma continua hasta recibir una orden de parada.
- Control de sprint: optimizada para minimizar tiempo de recorrido (1,5 a 1,6 segundos en pruebas del autor), no para estética de movimiento.
- Consumo directo de observaciones en crudo gracias al normalizador embebido en el ONNX.
- Integración con el demonio robotctl mediante carga en una ranura de política.
- Compatibilidad con el manifiesto de políticas schema 2 del ecosistema microduck.
- Reproducibilidad del pipeline de entrenamiento documentada (commit, lockfile, semilla y comando).
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un controlador motor, no un modelo generativo.

## Casos de uso

- Carreras y competiciones en la Microduck Arena: la política está pensada como participante de sprint sobre ruedas; se carga en una ranura y se deja correr para medir tiempo de recorrido frente a otros checkpoints.
- Referencia base para experimentos de RL: sirve como punto de partida reproducible (mismo commit y semilla) para comparar variaciones de recompensa, número de entornos o iteraciones en el entorno `Mjlab-RollerSprint2m-MicroDuck`.
- Validación de pipelines de despliegue: útil para probar de extremo a extremo la carga de políticas vía `robotctl policy load` y verificar que el manifiesto schema 2 se interpreta correctamente en el demonio.
- Docencia y demostraciones de locomoción sobre ruedas: un artefacto pequeño y de carga rápida que ilustra cómo una política entrenada en simulación se transfiere a un robot físico de bajo coste.
- Benchmark de infraestructura de simulación: al estar documentados los parámetros de entrenamiento (2048 entornos, 6000 iteraciones), permite medir rendimiento de máquinas y configuraciones de mjlab con una carga de trabajo concreta.
- Pruebas de integración continua en robótica: el tamaño ínfimo del repositorio y el formato ONNX facilitan incluirlo en tests automatizados que verifiquen la validez del grafo y del manifiesto sin necesidad de hardware.

## Benchmarks y rendimiento

El autor solo reporta una métrica de comportamiento: tiempo de finalización de aproximadamente 1,5 a 1,6 segundos en sus propias pruebas. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni equivalentes de robótica) en la información disponible.

| Metrica | Valor |
|---|---|
| Tiempo de finalizacion (pruebas del autor) | 1,5 a 1,6 s |
| Frecuencia de control | 50 Hz |
| Checkpoint | 4750 |
| Entornos de entrenamiento | 2048 |

## Requisitos de hardware

- Inferencia: al ser una política de 61 entradas y 14 salidas en ONNX, la carga computacional es mínima; el cuello de botella es el bucle de control a 50 Hz, no el cómputo de la red.
- VRAM estimada para inferencia: no disponible; por el tamaño del artefacto (repo de 0,0 GB) es previsible que quepa en cualquier GPU consumer e incluso en CPU, aunque no se documenta.
- GPU recomendadas: no disponible. Para el entrenamiento, el autor cita GPU sin especificar modelo; el comando usa 2048 entornos paralelos, lo que en la práctica exige una GPU de gama alta (A100, H100 o similar), aunque no se confirma.
- Cabe en GPU consumer: no confirmado, pero el tamaño del artefacto sugiere que sí para inferencia.
- Opciones de despliegue: ONNX Runtime y el demonio robotctl del microduck (`sudo robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-s`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles más allá de la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints de la misma tanda (roller-2) ni de políticas comparables de la Microduck Arena en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este checkpoint se distingue de ejecuciones anteriores del mismo autor por abandonar el patinaje en favor del sprint, y comparte receta con TheSauceman.

| Modelo | Tipo | Enfoque | Tiempo reportado | Licencia |
|---|---|---|---|---|
| roller-sprint-2m-roller-2-s | Política RL sobre ruedas | Sprint | 1,5-1,6 s | no disponible |
| Checkpoints previos "roller" del mismo autor | Política RL sobre ruedas | Patinaje | no disponible | no disponible |
| Otras políticas de microduck-challenges | Política RL | Variable | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no razona y no responde a instrucciones en lenguaje natural; cualquier uso fuera del control motor del microduck carece de sentido.
- El rendimiento reportado (1,5-1,6 s) procede de las pruebas del propio autor, sin protocolo de evaluación independiente ni condiciones detalladas.
- Entrenado en simulación (mjlab); el rendimiento en el robot físico puede degradarse por diferencias de dinámica, desgaste de ruedas o calibración.
- La política es perpetua y no incorpora parada autónoma: requiere una orden externa para detenerse.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de integrarlo en productos.
- Reproducibilidad limitada: el propio autor advierte de que el RL con GPU no es reproducible bit a bit; los pesos publicados no se pueden regenerar de forma idéntica.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática porque no aplican a este tipo de artefacto, pero tampoco hay información sobre robustez ante perturbaciones externas.
- Dependencia del ecosistema microduck y de la versión del manifiesto schema 2; cambios en el demonio robotctl podrían romper la compatibilidad.
- Repositorio con 28 descargas y 0 likes: validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-s
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (referenciado en la model card)
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
