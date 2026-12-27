# DenRakEiw/microduck-quacktum-leap-v5-own-policy-0783

## Resumen

Microduck-quacktum-leap-v5-own-policy-0783 es una política de control para el robot bípedo microduck, desarrollada por el usuario DenRakEiw como fine-tuning de la política publicada por dafrost22 en `microduck-rosscomp-hill-get-your-own-policy`. El modelo resuelve la tarea de locomoción (marcha bípeda a 50 Hz) sobre observaciones de 61 dimensiones y devuelve 14 acciones de control articular, entrenada mediante aprendizaje por refuerzo (PPO) en una réplica en GPU de la física de la "Arena" de simulación.

El artefacto publicado no contiene la red neuronal entrenada, sino una reproducción de cinco carreras grabadas en los cinco puntos de salida oficiales de la Arena, reconocidas a partir de la pose inicial. Para cualquier otra pose de partida, el archivo recurre a una red anterior del autor (`songkran-duck_6027`). La red propia, más pequeña que la de partida, tiene dos capas ocultas de 256 unidades y observa además altura, velocidad y distancia; se entrenó primero imitando la marcha del modelo base y después optimizando velocidad con PPO.

Es relevante dentro del ecosistema microduck por su carácter de entrada de competición en simulación (0,783 s) y por el formato de distribución: un `policy.onnx` con normalizador integrado y un `manifest.json` conforme al esquema 2 del demonio `robotctl`, que permite cargarlo directamente en un slot de política del robot mediante `robotctl policy load`. No está destinado a un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (política de control), dos capas ocultas de 256; exportada a ONNX con normalizador de observaciones integrado |
| Parametros totales | No disponible (la red entrenada no se incluye en el repositorio; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la política opera a 50 Hz con observaciones de 61 dimensiones y 14 acciones |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (política robótica, no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2 de microduck) |

## Arquitectura y entrenamiento

Se trata de una política de control en bucle cerrado para el robot bípedo microduck (observación de 61 dimensiones, 14 acciones, frecuencia de 50 Hz). La red propia del autor es más pequeña que la del modelo base: dos capas ocultas de 256 unidades. Además de las observaciones habituales, recibe altura, velocidad y distancia, magnitudes que la Arena no facilita a las entradas. El normalizador de observaciones está incorporado en `policy.onnx`, de modo que se alimentan observaciones en bruto.

El entrenamiento se realizó en dos fases: primero imitación de la marcha de la red publicada por dafrost22, y después optimización de velocidad con PPO en una copia en GPU de la física de la Arena. Durante parte del entrenamiento se usó la velocidad (distancia sobre tiempo) de `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` como referencia, sin emplear acciones grabadas de ese modelo ni carreras grabadas de dafrost22. El código se desarrolló con agentes de IA. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

Punto técnico importante: el archivo no contiene la red entrenada, sino la reproducción de cinco carreras grabadas en los cinco puntos de salida oficiales, identificadas por la pose inicial. Fuera de esas poses, el sistema ejecuta la red anterior `songkran-duck_6027`.

## Capacidades

- Generación de una marcha bípeda perpetua (se ejecuta hasta que se detiene) mediante carga en un slot de política del demonio `robotctl`.
- Control en bucle a 50 Hz con observaciones de 61 dimensiones y salida de 14 acciones.
- Normalización de observaciones integrada en el grafo ONNX (entrada en bruto).
- Reconocimiento de las cinco poses de salida oficiales de la Arena y reproducción de las cinco carreras grabadas.
- Ejecución de la red entrenada cuando el danés no coincide con ninguna pose oficial, mediante la red anterior del autor (songkran-duck_6027).
- Soporte de entrenamiento posterior por terceros: el autor invita explícitamente a usarla como base ("como maestro") para entrenar nuevas políticas.
- No soporta generación de texto, código, visión, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política robótica.

## Casos de uso

- Competición en la Arena de simulación: la política reproduce las cinco carreras oficiales con un tiempo registrado de 0,783 s, lo que la hace apta como entrada de ranking en la simulación.
- Banco de pruebas para entrenamiento propio: el autor permite explícitamente partir de este modelo para entrenar políticas nuevas en `pollen-robotics/microduck_rl`, útil como inicialización en experimentos de RL.
- Validación de infraestructura de carga de políticas: el par `policy.onnx` + `manifest.json` (esquema 2) permite probar el comando `robotctl policy load <slot> <repo>` en un banco de pruebas del demonio.
- Estudio de imitación más optimización PPO: el historial de entrenamiento (imitación de la marcha de dafrost22 y después PPO con referencia de velocidad de jrubiosainz sin usar sus acciones) sirve como caso documentado de ese flujo en la rama `denrakeiw-070`.
- Referencia para comparar políticas de marcha: al ser un fine-tuning de `microduck-rosscomp-hill-get-your-own-policy`, se puede usar para evaluar cuánto mejora una red más pequeña (2×256) con entrada de altura, velocidad y distancia frente a la base.
- Demostraciones en simulación: las cinco carreras grabadas permiten reproducir una marcha representativa en presentaciones o reproducciones de la Arena sin ejecutar la red propia.
- Edición y empalme de carreras: el autor permite pulir, editar o empalmar las carreras grabadas, bajo la condición de nombrar al resultado "DenRakEiw's Unpaid Intern" (regla de honor, no de licencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento explícito en la model card es el tiempo de competición: 0,783 s en la Arena, en simulación. No se detallan métricas por punto de salida, recompensas, número de pasos de entrenamiento ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- Inferencia en robot/simulador: política de red con dos capas ocultas de 256 unidades y ONNX; el coste computacional es muy bajo y no requiere GPU en ejecución.
- VRAM estimada: no disponible (el archivo publicado no incluye la red; reproduce carreras grabadas).
- GPU recomendadas para ejecución: cualquier CPU o embedded; no se especifican GPUs.
- GPU para entrenamiento: el autor indica que se entrenó con PPO en una copia en GPU de la física de la Arena, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí, por el tamaño de la red (no hay más datos de memoria ni de latencia).
- Opciones de despliegue: demonio microduck vía `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v5-own-policy-0783`; ejecución ONNX en cualquier runtime compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la frecuencia operativa está fijada a 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Red / tamano | Entrada | Referencia de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v5-own-policy-0783 | Política RL microduck, fine-tuning | 2 capas ocultas de 256 | 61 obs + altura, velocidad y distancia; 14 acciones | 0,783 s en Arena (simulación); cinco carreras grabadas | No disponible | Hugging Face; 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política base microduck | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política microduck (referencia de velocidad) | No disponible | No disponible | Usada como referencia de ritmo; su tiempo no se detalla | No disponible | Hugging Face |

No se dispone de más datos de comparación (métricas, licencias ni descargas de los modelos citados) en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente "simulation only, not for a real robot".
- El repositorio no contiene la red entrenada. La política propia solo actúa desde las cinco poses de salida oficiales de la Arena; desde cualquier otra pose se ejecuta la red anterior `songkran-duck_6027`.
- Solapamiento de nombres: la política publicada se denomina "v5" y "own-policy-0783", pero la ejecución fuera de las poses oficiales no usa la red v5.
- El peso del repositorio es 0,0 GB, coherente con la ausencia de la red; no es un artefacto de entrenamiento completo.
- Licencia no disponible: no hay términos legales explícitos para uso comercial. El autor añade una "regla de honor" informal para quienes editen o empalmen las carreras grabadas (nombrar al resultado "DenRakEiw's Unpaid Intern"), no exigible legalmente por no figurar como licencia.
- Idiomas no disponibles: no es un modelo de lenguaje; no aplican sesgos lingüísticos ni riesgo de alucinación textual, aunque sí puede haber desajustes de pose o de física no documentados.
- No se proporcionan datos de reproducibilidad del entrenamiento (hiperparámetros, semillas, versiones de entorno) ni métricas de generalización fuera de los cinco puntos de salida.
- El código de entrenamiento se exportó desde un checkout con cambios sin confirmar en `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`.
- La cuenta con 0 descargas y 0 likes y un tamaño de repositorio nulo sugiere un artefacto de competición recién publicado, no validado por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v5-own-policy-0783
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de velocidad (no se usan sus acciones): https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
