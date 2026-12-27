# DenRakEiw/microduck-gradient-ascent-v8-own-policy-0709

## Resumen

`DenRakEiw/microduck-gradient-ascent-v8-own-policy-0709` es una política de control para el robot educativo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como un finetune de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. Consiste en un paquete de inferencia (ONNX y manifiesto) que reproduce cinco carreras pregrabadas en el simulador Arena, no en un modelo de lenguaje ni en una red neuronal generalista.

El repositorio no contiene los pesos del agente entrenado: según la model card, la Arena no proporciona al agente las observaciones de altura, velocidad y distancia que necesita su red, por lo que el fichero solamente reproduce las cinco trayectorias grabadas reconocidas por la pose inicial. Ante cualquier otra pose de inicio, el paquete recurre a una política anterior del propio autor (`songkran-duck_6027`).

Su relevancia es acotada: es un ejemplo de flujo de trabajo de aprendizaje por refuerzo (PPO sobre una réplica GPU de la física de la Arena) y de empaquetado de políticas en el formato de microduck, pero está explícitamente marcado como «simulation only, not for a real robot» y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 2 capas ocultas de 256 neuronas (según model card); exportada a ONNX. Política de refuerzo (PPO) para control robótico |
| Parametros totales | No disponible (la arquitectura de 2x256 se aplica a la red entrenada, que no se incluye en el repo; el ONNX desplegado reindexa carreras grabadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; observación de 61 dimensiones a 50 Hz según la model card |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje); la model card no declara idiomas |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |
| Espacio de acciones | 14 acciones a 50 Hz |
| Libreria / runtime | `microduck` (pipeline `robotics`) |
| Tamano del repositorio | 0.0 GB según Hugging Face |

## Arquitectura y entrenamiento

La red entrenada por el autor es una red de dos capas ocultas de 256 neuronas que recibe altura, velocidad y distancia además de la observación estándar del microduck (61 dimensiones, 14 acciones, 50 Hz). El proceso de entrenamiento consistió en: (1) inicialización a partir de la política incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy` para aprender a caminar, y (2) entrenamiento posterior con PPO en una copia GPU de la física de la Arena para optimizar velocidad. Como referencia de ritmo (distancia sobre tiempo) se citan las políticas de `jrubiosainz` (`microduck-hill-d36-own-policy-64d902d3`, `microduck-hill-d46-own-policy-d22fe3a6`, `microduck-hill-d49-own-policy-9e9856ae`), sin reutilizar acciones grabadas de ellas. La model card afirma que no se emplea ninguna carrera grabada de `dafrost22`.

El artefacto publicado, sin embargo, no exporta esa red: el `.onnx` reindexa y reproduce las cinco carreras grabadas en los cinco puntos de inicio oficiales, reconocidas por la pose inicial, y aplica un ajuste de búsqueda propio para hacerlas más rápidas. Para poses distintas, el paquete delega en la política más antigua `songkran-duck_6027`. El normalizador de observaciones está integrado en `policy.onnx`, de modo que se le deben pasar observaciones brutas. El autor indica que el código se escribió con agentes de IA y que el entrenamiento corresponde al repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (exportado desde un checkout con cambios sin confirmar).

## Capacidades

- Control de locomoción perpetua del microduck: la política se ejecuta indefinidamente hasta que se le indique lo contrario («perpetual policy», bucle de 50 Hz).
- Reproducción de las cinco carreras grabadas en los cinco puntos de inicio oficiales de la Arena, con un tiempo declarado de 0,709 s.
- Selección de comportamiento según la pose inicial: las cinco poses oficiales activan las trayectorias grabadas; cualquier otra recurre a `songkran-duck_6027`.
- Inferencia con normalizador integrado en el fichero ONNX (observaciones en bruto).
- Carga directa en el daemon del robot mediante `robotctl policy load`.
- No soporta tool calling, agentes, razonamiento en lenguaje natural, visión, audio ni capacidades multilingües; es exclusivamente una política de control motor.

## Casos de uso

- Evaluación de políticas de refuerzo en simulación: usar el paquete como referencia de ritmo en la Arena para comparar trayectorias de nuevos agentes en los cinco puntos de inicio oficiales.
- Punto de partida para finetune (destilación): la model card invita expresamente a entrenar políticas propias a partir de este paquete como profesor, sin restricciones declaradas.
- Empaquetado y despliegue con el daemon `robotctl`: sirve como ejemplo funcional de manifiesto schema 2 y de carga de una política en un slot de control del microduck.
- Pruebas de integración de la librería `microduck`: validar el pipeline de carga de ONNX, el formateo de observaciones de 61 dimensiones y la frecuencia de 50 Hz.
- Docencia y divulgación de RL robótico: ilustrar el bucle entrenamiento con PPO en copia GPU de la física, exportación a ONNX y comparación por ritmo.
- Benchmarking interno del repositorio `microduck_rl`: verificar reproducibilidad de las carreras y del tiempo de referencia de 0,709 s en entornos con la misma versión de la Arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el dato de ritmo de las cinco carreras: 0,709 s en los cinco puntos de inicio oficiales de la Arena (simulación). No se proporcionan métricas de distancia, velocidad media, consumo, tasa de éxito ni comparaciones numéricas con las políticas de referencia de `jrubiosainz`.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,0 GB y contiene un ONNX de inferencia para 61 observaciones y 14 acciones, por lo que la huella es mínima (órdenes de kilobytes a pocos megabytes).
- GPU recomendadas: no disponibles. Por el tamaño descrito, la inferencia cabe en CPU; en la model card se menciona una «copia GPU» solo para el entrenamiento con PPO.
- Cabe en GPU de consumo: sí, con total seguridad por el tamaño del artefacto, aunque no se indica modelo concreto.
- Opciones de despliegue: el daemon del microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v8-own-policy-0709`; como ONNX estándar, puede ejecutarse con ONNX Runtime. vLLM, llama.cpp, Ollama y TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: la política está diseñada para 50 Hz (20 ms por paso); no se publican medidas de latencia real ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-gradient-ascent-v8-own-policy-0709` | Política RL (ONNX, replay de carreras) | No disponible (red entrenada 2x256 no incluida) | 61 obs / 14 acciones / 50 Hz | No disponible | 0,709 s en 5 inicios; solo simulación |
| `dafrost22/microduck-rosscomp-hill-get-your-own-policy` | Política RL base | No disponible | 61 obs / 14 acciones / 50 Hz | No disponible | Modelo base del finetune; invita a seguir entrenando |
| `jrubiosainz/microduck-hill-d36-own-policy-64d902d3` | Política RL | No disponible | 61 obs / 14 acciones / 50 Hz | No disponible | Usada como referencia de ritmo |
| `jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` | Política RL | No disponible | 61 obs / 14 acciones / 50 Hz | No disponible | Usada como referencia de ritmo |
| `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` | Política RL | No disponible | 61 obs / 14 acciones / 50 Hz | No disponible | Usada como referencia de ritmo |

No hay datos públicos de parámetros, licencia ni resultados comparativos para estos modelos en la información disponible.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente «simulation only, not for a real robot».
- El agente entrenado no está en el archivo: el ONNX reproduce carreras grabadas y requiere la pose inicial oficial para reconocerlas; fuera de esos cinco inicios ejecuta una política antigua (`songkran-duck_6027`), no la red nueva.
- Dependencia de corrección de física: los tiempos dependen de una copia GPU de la física de la Arena; cambios en el simulador pueden invalidar la reproducción.
- Licencia no disponible en Hugging Face, lo que impide confirmar condiciones de uso comercial; la model card incluye una «house rule» honorífica de nomenclatura si se retocan o empalman las carreras.
- Reproducibilidad: el entrenamiento se exportó desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), por lo que no es trazable al 100 %.
- Código generado con agentes de IA según el propio autor; no se han publicado pruebas ni auditorías.
- Sin benchmarks públicos, sin registro de descargas ni likes y con fecha de publicación en el momento de la consulta: madurez y soporte comunitario no verificables.
- No es un modelo de lenguaje: no aplican capacidades de generación de texto, razonamiento simbólico ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v8-own-policy-0709
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Referencia de ritmo 3: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado en la model card: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); URL no disponible en la información proporcionada.
