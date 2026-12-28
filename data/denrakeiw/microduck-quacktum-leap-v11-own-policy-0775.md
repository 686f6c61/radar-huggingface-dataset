# DenRakEiw/microduck-quacktum-leap-v11-own-policy-0775

## Resumen

`DenRakEiw/microduck-quacktum-leap-v11-own-policy-0775` es una política de control para el robot bípedo de código abierto microduck (61 dimensiones de observación, 14 acciones, 50 Hz), desarrollada por el usuario DenRakEiw como un finetune de `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. Se trata de una entrada para la Arena de simulación del proyecto, no de un modelo entrenado para operar un robot físico: el propio autor lo etiqueta como "simulation only, not for a real robot".

La política se entrenó en dos fases: primero aprendió a caminar a partir de la red base publicada por dafrost22, y después se optimizó para velocidad mediante PPO en una copia GPU de la física de la Arena, usando como referencia de ritmo dos políticas de jrubiosainz (`microduck-sprint-d60-own-policy-2d36c605` y `microduck-sprint-d61-own-policy-3c183e89`) sin reutilizar sus acciones grabadas. La red es más pequeña que la base (dos capas ocultas de 256 neuronas) y añade observaciones de altura, velocidad y distancia.

Es relevante como ejemplo de flujo de trabajo de RL aplicado a robótica de bajo coste dentro de un ecosistema comunitario (microduck, Pollen Robotics), con artefactos ONNX y un manifiesto de política versionado. Sin embargo, el repositorio ocupa 0,0 GB, no publica pesos entrenados y no tiene descargas ni likes en el momento de la consulta, lo que limita su utilidad práctica más allá de la reproducción de las cinco trayectorias grabadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP de dos capas ocultas de 256 neuronas (según la model card); entrenada con PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política reactiva de 61-D de observación a 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documenta cuantización) |
| Idiomas soportados | no aplica (modelo de control robótico; el perfil de HF no indica idiomas) |
| Licencia | no disponible (la model card menciona una "house rule" de atribución, no una licencia formal) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, schema 2) |

## Arquitectura y entrenamiento

Una red MLP más pequeña que la política base de dafrost22 (dos capas ocultas de 256 neuronas), con una entrada de 61 dimensiones que incluye altura, velocidad y distancia, y 14 acciones a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que la política recibe observaciones sin procesar. El entrenamiento partió de la política `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y se afinó con PPO en una copia GPU de la física de la Arena, con el ritmo de dos políticas de sprint de jrubiosainz como referencia (sin usar sus acciones).

No se documentan el número de tokens de entrenamiento ni el tamaño del dataset (en RL normalmente no aplican), pero sí se indica que el código se escribió con agentes de IA y que el entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

Es importante señalar una peculiaridad: la model card afirma explícitamente que **la red entrenada no está incluida en el archivo**, porque la Arena no proporciona a las entradas las observaciones de altura, velocidad y distancia que necesita. En su lugar, el archivo reproduce las cinco carreras grabadas, reconocidas por la pose de inicio; desde cualquier otra pose de partida actúa la política anterior del autor, `songkran-duck_6027`.

## Capacidades

- Generación de trayectorias de locomoción para el robot bípedo microduck en un entorno de simulación (Arena).
- Política perpetua: se ejecuta hasta recibir instrucción de parada; funciona como un gait cargado en una ranura de política.
- Replay de cinco carreras grabadas en las cinco posiciones de inicio oficiales de la Arena.
- Fallback a la política `songkran-duck_6027` para poses de inicio distintas de las cinco oficiales.
- Integración con el daemon de microduck mediante `policy.onnx` y `manifest.json` (schema 2).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- **Evaluación comparativa en la Arena de microduck**: cargar la política con `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v11-own-policy-0775` y comparar tiempos de las cinco posiciones oficiales frente a otras entradas.
- **Reproducción de demostraciones**: usar el replay de las cinco carreras grabadas para inspeccionar o visualizar el comportamiento de la política sin necesidad de ejecutar inferencia sobre la red.
- **Punto de partida para finetuning**: reutilizar la política como red base (equivalente al rol que la card atribuye a la política de dafrost22) para entrenar nuevas políticas con PPO en entornos simulados.
- **Experimentación de RL en robótica low-cost**: probar variantes de política sobre el robot microduck en simulación antes de validar en hardware, teniendo en cuenta que el autor indica que no está pensada para un robot real.
- **Investigación sobre entrenamiento asistido por agentes de IA**: estudio de casos de flujos de entrenamiento escritos con agentes de IA, con trazabilidad en el repositorio y la rama de entrenamiento.
- **Validación de pipelines de exportación ONNX para control robótico**: comprobar la compatibilidad de manifiestos schema 2 y del normalizador embebido en `policy.onnx` en el daemon de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica un resultado de referencia parcial: el tiempo de 0,775 s en las carreras grabadas (implícito en el nombre del repo y mencionado en la descripción como "Quacktum Leap v11, 0.775 s"), junto con la etiqueta "simulation only, not for a real robot".

## Requisitos de hardware

- **Inferencia de la red**: no disponible. El autor no publica la red entrenada; el archivo solo contiene el replay en ONNX.
- **GPU recomendadas**: no disponible. Al ser una política pequeña de tipo MLP (dos capas de 256), normalmente bastaría hardware muy modesto (CPU o GPU integrada), pero no hay datos de inferencia publicados.
- **Consumer GPU**: previsiblemente sí (una red de ese tamaño cabe en cualquier GPU consumer), aunque no está documentado.
- **Despliegue**: daemon `robotctl` (comando `robotctl policy load <slot> ...`), carga de `policy.onnx` con normalizador embebido y `manifest.json` schema 2. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Observaciones |
|---|---|---|
| `dafrost22/microduck-rosscomp-hill-get-your-own-policy` | Modelo base del finetune | Red más grande con la que se aprendió el comportamiento inicial de marcha; el autor lo cita como base del entrenamiento |
| `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` | Diplomática de sprint usada como referencia de ritmo | Se usó su ritmo (distancia/tiempo) como referencia; no se usan sus acciones grabadas |
| `jrubiosainz/microduck-sprint-d61-own-policy-3c183e89` | Diplomática de sprint usada como referencia de ritmo | Misma relación que la anterior |

## Limitaciones y advertencias

- **Solo simulación**: la model card lo advierte de forma explícita ("not for a real robot").
- **Pesos de la red no incluidos**: el repositorio no contiene la red entrenada; solo replay de cinco carreras grabadas y un fallback a `songkran-duck_6027` para otras poses de inicio.
- **Licencia no disponible**: no hay licencia formal declarada; la card incluye una "house rule" basada en el honor: si se modifica o empalma el replay, la política resultante debe llamarse "DenRakEiw's Unpaid Intern". No hay base jurídica clara para uso comercial.
- **Cobertura de entradas reducida**: la política responde a las cinco posiciones de inicio oficiales de la Arena; fuera de ellas se delega en una política anterior distinta.
- **Sin datos de idiomas, cuantización, benchmarks ni rendimiento**: imposible recomendar la política con base empírica más allá de las cifras del propio autor.
- **Repositorio vacío (0,0 GB) y sin métricas de uso**: no hay evidencia de validación comunitaria.
- **Entrenamiento con cambios sin confirmar**: exportado de un checkout con cambios sin commitear, lo que dificulta la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v11-own-policy-0775
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
