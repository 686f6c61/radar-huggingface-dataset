# DenRakEiw/microduck-sockrates-v11-4607

## Resumen
microduck-sockrates-v11-4607 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como entrada de una competición ("arena entry") de simulación. Se trata de un modelo de refuerzo (reinforcement learning) exportado a ONNX que implementa una política perpetua de locomoción a 50 Hz con 61 dimensiones de observación y 14 acciones, entrenada para una carrera concreta del tipo "sock heist" y calibrada con cinco secuencias fijas de acciones, una por cada semilla oficial del entorno.

El modelo no es un modelo de lenguaje ni tiene arquitectura transformer con parámetros de atención: es una política de control embebida, derivada mediante fine-tuning de alinalabaz/microduck-sock-heist-tape-v14 y compuesta a partir de runs previos de otros autores (jrubiosainz, rumezhak, dafrost22). El objetivo declarado es alcanzar tiempos de entre 4,485 s y 4,915 s según la semilla, con la mejor marca de 4,607 s que da nombre al checkpoint. Es relevante como ejemplo de cultura de "remix" de políticas ligeras para robótica: checkpoints diminutos, trazabilidad explícita de autoría y despliegue directo en robot real mediante el daemon `robotctl`.

La model card advierte de que el modelo es exclusivamente de simulación y no debe usarse en un robot físico real. El tamaño del repositorio es de 0,0 GB, lo que confirma que se trata de un artefacto mínimo (política ONNX más manifiesto), no de un modelo con pesos de gran volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control por aprendizaje por refuerzo (RL), exportada a ONNX; dimensiones confirmadas: 61 de observacion y 14 de accion a 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica con ventana de observacion fija de 61 dimensiones) |
| Tipos de cuantizacion | no disponible; exportacion en ONNX |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones integrado) y `manifest.json` conforme al schema 2 del policy manifest de microduck |

Tabla complementaria de metadatos:

| Campo | Valor |
|---|---|
| ID de Hugging Face | DenRakEiw/microduck-sockrates-v11-4607 |
| Autor | DenRakEiw |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | alinalabaz/microduck-sock-heist-tape-v14 |
| Relacion con base | finetune |
| Repo de entrenamiento | pollen-robotics/microduck_rl |
| Rama | denrakeiw-070 |
| Commit | 6c0b5d452 |
| Tamano del repositorio | 0,0 GB |
| Creacion | 2026-12-26T06:59:35.000Z |
| Ultima actualizacion | 2026-12-26T06:59:40.000Z |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
La model card describe una política perpetua ("perpetual policy") para microduck: recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, es decir, un ciclo de control de 20 ms. El artefacto exportado es `policy.onnx`, con integración de la normalización de observaciones en el propio grafo, de modo que la política consume observaciones sin procesar. El manifiesto `manifest.json` sigue el schema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon. No se especifican en la información disponible la arquitectura interna de la red (número de capas, tipo de capas, etc.), el número de parámetros ni la función de recompensa.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La línea de linaje documentada es un remix con atribución explícita: las semillas 1 (4,495 s) y 5 (4,650 s) se toman sin cambios de `alinalabaz/microduck-sock-heist-tape-v14`; la semilla 2 (4,915 s, mejorada aquí) incorpora un primer tramo nuevo basado en una salida en cúclillas profunda espejada de `dafrost22/microduck-rosscomp-shuffle-v1` (un sprint de 2 m tomado de `alinalabaz/microduck-sprint-tape-v5`), adaptado por búsqueda propia para que el pato pare unos 7 cm más adelante en la luz roja, y un segundo tramo que sigue el run de Sockrates v9 sobre `alinalabaz/microduck-sock-heist-tape-v11`; las semillas 3 y 4 (4,485 s y 4,490 s) proceden de Sockrates v8, iniciado sobre `rumezhak/microduck-sock-heist-composite-v20`. Como fallback, desde cualquier otra pose de inicio, la red antigua propia `songkran-duck_6027` camina. La card cita además contribuciones de bp-tsuji y HlibPlakhtii (movimiento de inicio de sprint) y de lphatnguyen y a1rb4Ck, y ofrece el mecanismo de discusión de Hugging Face para objeciones de autoría.

## Capacidades
- Locomoción perpetua del robot microduck a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Ejecución de cinco secuencias fijas de acciones ("tapes"), una por semilla oficial, reconocidas a partir de la pose de inicio.
- Tiempos registrados por semilla: semilla 1, 4,495 s; semilla 2, 4,915 s; semilla 3, 4,485 s; semilla 4, 4,490 s; semilla 5, 4,650 s; mejor marca declarada en el nombre del checkpoint: 4,607 s.
- Control de parada fina: en la semilla 2 la búsqueda ajusta la detención aproximadamente 7 cm más adelante en la luz roja.
- Política de respaldo: desde poses de inicio distintas de las cinco reconocidas, la red `songkran-duck_6027` camina.
- Despliegue directo con `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v11-4607`; el normalizador va embebido en `policy.onnx`.
- No dispone de las capacidades de un modelo de lenguaje: no hay generación de texto, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso
- Evaluación de políticas en competición simulada: el modelo sirve para medir y comparar tiempos de carrera por semilla (4,485 s a 4,915 s) en el entorno de la arena, con cinco tapes diferenciados desde la pose de inicio.
- Investigación en transferencia por remix de políticas ligeras: permite auditar cómo la composición de tramos de distintos autores (alinalabaz, jrubiosainz, rumezhak, dafrost22) afecta al tiempo final, con trazabilidad explícita en la card.
- Control de locomoción en el daemon microduck: se carga en un slot de política mediante `robotctl` y se ejecuta como política perpetua a 50 Hz; útil para pruebas de integración del pipeline `robotctl` y del formato de manifiesto schema 2.
- Pruebas de normalización embebida: al llevar el normalizador dentro de `policy.onnx`, es adecuado para validar que el daemon alimenta observaciones sin procesar y que la política responde de forma consistente.
- Benchmark de robustez al cambio de pose inicial: su fallback a `songkran-duck_6027` permite comprobar el comportamiento del sistema cuando las condiciones de arranque no coinciden con las cinco esperadas.
- Fine-tuning inicial para nuevas variantes de la tarea: al ser un artefacto ONNX mínimo y con linaje documentado, sirve como punto de partida reproducible para derivar nuevos checkpoints en `pollen-robotics/microduck_rl`.
- Docencia y demostración de RL aplicado a control robótico de bajo coste computacional: el tamaño del repositorio (0,0 GB) y la simplicidad del pipeline hacen viable reproducir el flujo completo en un entorno de laboratorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos publicados son los tiempos de carrera por semilla, que se recogen a continuación:

| Semilla | Tiempo | Origen del tramo |
|---|---|---|
| 1 | 4,495 s | Sin cambios desde alinalabaz/microduck-sock-heist-tape-v14 |
| 2 | 4,915 s | Mejorada aquí; primer tramo adaptado de dafrost22/microduck-rosscomp-shuffle-v1 (vía alinalabaz/microduck-sprint-tape-v5), segundo tramo de Sockrates v9 |
| 3 | 4,485 s | Run propio de Sockrates v8 sobre rumezhak/microduck-sock-heist-composite-v20 |
| 4 | 4,490 s | Run propio de Sockrates v8 sobre rumezhak/microduck-sock-heist-composite-v20 |
| 5 | 4,650 s | Sin cambios desde alinalabaz/microduck-sock-heist-tape-v14 |

Mejor marca declarada en el checkpoint: 4,607 s (nombre `sockrates-v11-4607`).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,0 GB, por lo que el artefacto es de tamaño despreciable y la inferencia es viable en CPU.
- GPU recomendadas: no disponible. Al tratarse de una política ONNX ligera de 61 entradas y 14 salidas, la inferencia puede ejecutarse en CPU embebida del robot o en cualquier GPU de consumo; no se documenta una GPU recomendada.
- GPU de consumo: compatible con cualquier GPU de consumo actual; el cuello de botella no es el hardware de inferencia sino la frecuencia de control (50 Hz, es decir, 20 ms por ciclo).
- Opciones de despliegue: daemon `robotctl` de microduck (`sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v11-4607`); ejecución ONNX estándar; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 50 Hz (20 ms por ciclo) según la especificación de la política; el throughput máximo no está publicado.

## Comparativa con modelos similares
No hay datos de rendimiento publicado de otras políticas más allá de los tiempos de las semillas citadas. Se comparan las políticas del linaje con los datos disponibles:

| Modelo | Relación | Contexto/observación | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v11-4607 | Finetune de tape-v14 | 61-D obs, 14 acciones, 50 Hz | 4,485 s a 4,915 s según semilla; 4,607 s como mejor marca | no disponible |
| alinalabaz/microduck-sock-heist-tape-v14 | Modelo base | no disponible | Semillas 1 y 5: 4,495 s y 4,650 s | no disponible |
| jrubiosainz/sock-heist-tide-fe6ff63f | Fuente citada de tape-v14 | no disponible | no disponible | no disponible |
| rumezhak/microduck-sock-heist-composite-v20 | Fuente de las semillas 3 y 4 | no disponible | no disponible | no disponible |
| dafrost22/microduck-rosscomp-shuffle-v1 | Fuente del sprint de 2 m usado en semilla 2 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo simulación: la model card declara explícitamente "simulation only, not for a real robot". No debe emplearse en un robot físico.
- Ausencia de licencia: no se indica licencia, por lo que no puede asumirse permiso para uso comercial ni redistribución.
- Dependencia de la pose inicial: las cinco secuencias fijas se reconocen a partir de la pose de arranque; desde cualquier otra pose se recurre a la red antigua `songkran-duck_6027`.
- Entrenamiento desde un checkout con cambios sin confirmar (commit `6c0b5d452` en la rama `denrakeiw-070`), lo que compromete la reproducibilidad exacta.
- Linaje de autoría complejo y sujeto a reclamación: la card invita a abrir una discusión si algún autor objeto.
- No se documentan sesgos ni riesgos de alucinación, porque no es un modelo de lenguaje; no obstante, el rendimiento está ajustado a un entorno y una tarea concretos y no se garantiza generalización a otras tareas.
- Ausencia de datos de parámetros, arquitectura interna, cuantización e idiomas: no disponible.
- Sin métricas de robustez publicadas ante variaciones de física, retardo de observación o ruido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v11-4607
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Modelo de sprint citado: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- Modelo compuesto citado: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Modelo de salida en cúclillas espejada: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Referencia del formato de manifiesto: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (no se proporciona URL directa)
