# DenRakEiw/microduck-quacktum-leap-rollers-v3-own-policy-0876

## Resumen

microduck-quacktum-leap-rollers-v3-own-policy-0876 es una política de control para el robot microduck (un robot articulado de código abierto de Pollen Robotics) orientada a locomoción sobre ruedas ("rollers"). La publica DenRakEiw como entrada de arena en simulación, con la política entrenada mediante aprendizaje por refuerzo (PPO) y exportada a ONNX para su carga en el daemon `robotctl`. El modelo no es un LLM: es una red de política que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz.

La red se entrenó en dos fases: primero imitando la red de marcha de `a1rb4Ck/microduck-roller-2m` como profesor (sin usar sus tablas grabadas) y después optimizando velocidad con PPO en una réplica GPU de la física de la arena. La arquitectura es un MLP con capas ocultas de 384 y 256 neuronas que recibe, además de la observación estándar, velocidad, altura, distancia y giro de rueda.

Su relevancia es acotada pero clara para quien trabaja en RL aplicado a robótica: ilustra el flujo completo de destilación desde una política docente, fine-tuning con PPO y despliegue en un runtime embebido mediante ONNX, todo documentado en un formato de manifiesto de política versionado (schema 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (capas ocultas de 384 y 256 neuronas) sobre observacion de 61 dimensiones; salida de 14 acciones a 50 Hz |
| Parametros totales | no disponible (el repositorio indica 0.0 GB; no se detalla el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica reactiva por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en metadatos; la model card incluye una "regla de honor" no juridica sobre reutilizacion |
| Formato de pesos | ONNX (`policy.onnx`) + manifiesto `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La política es una red neuronal densa (MLP) con dos capas ocultas de 384 y 256 unidades. Toma las 61 dimensiones de observación del microduck y produce 14 acciones a 50 Hz, con el normalizador de observaciones incrustado dentro de `policy.onnx` (se alimenta con observaciones en bruto). A diferencia de la red base, esta entrada añade velocidad, altura, distancia y giro de rueda.

El entrenamiento tuvo dos etapas. En la primera, la red aprendió a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m` como profesor, sin reutilizar las tablas grabadas de ese repositorio. En la segunda, se optimizó la velocidad con PPO sobre una copia GPU de la física de la arena. Durante parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) la entrada previa `quacktum-leap-rollers-v1-0883`, y más tarde la política de `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`, sin reutilizar acciones grabadas de ninguna. Las cinco ejecuciones oficiales se grabaron y se aceleraron con una búsqueda propia. El código de entrenamiento está en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar.

Un detalle relevante: la red entrenada no se incluye en el archivo, porque la arena no proporciona a las entradas la velocidad, altura y distancia que necesita. El archivo reproduce las cinco ejecuciones grabadas, reconocidas a partir de la pose de inicio. Desde cualquier otro inicio, toma el control una red de marcha anterior del autor, no entrenada para rollers.

## Capacidades

- Control de locomoción sobre ruedas para el robot microduck a 50 Hz (61 observaciones, 14 acciones).
- Política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, como una marcha cargada en una ranura de política.
- Reproducción de cinco ejecuciones grabadas en los cinco inicios oficiales de la arena, identificadas por la pose de inicio.
- Inferencia local en ONNX con el normalizador incluido, sin preprocesado externo.
- Integración con el daemon `robotctl` mediante `manifest.json` conforme al schema 2.
- No es un modelo de lenguaje: no hay generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en RL para robótica: sirve como referencia de un pipeline completo de destilación desde una política docente más fine-tuning con PPO, con el código en `pollen-robotics/microduck_rl`.
- Docencia de aprendizaje por imitación más refuerzo: la model card documenta explícitamente qué se imitó (la red de marcha de `a1rb4Ck/microduck-roller-2m`) y qué no se reutilizó (tablas grabadas), lo que facilita reproducir el experimento en clase.
- Integración en agentes de control: cargar la política en una ranura con `sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v3-own-policy-0876` permite sustituir la marcha activa de un microduck físico sin recompilar firmware.
- Evaluación comparativa en arena de simulación: como entrada de arena con cinco inicios oficiales, permite medir ritmo frente a otras políticas de rollers publicadas (v1 de DenRakEiw, `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`).
- Despliegue en hardware de recursos limitados: al ser una política ONNX de MLP pequeño, se integra en el runtime del robot sin necesidad de GPU.
- Base para entrenar políticas propias: la model card autoriza usarla como profesor sin condiciones ("no strings attached") para entrenar nuevas políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un marcador de "0.876 s" en el título de la entrada de arena, sin detallar la métrica ni el método de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 0.0 GB y la política es un MLP de dos capas ocultas (384 y 256), por lo que cabe en memoria de CPU.
- GPU recomendadas: no aplica; el despliegue previsto es en el propio robot microduck mediante el daemon `robotctl` con ONNX.
- ¿Cabe en consumer GPU? Sí, con margen amplio; incluso en CPU.
- Opciones de despliegue: ONNX Runtime a través del daemon `robotctl` de microduck (carga desde ranura de política con `manifest.json` schema 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, más allá de la frecuencia de control de 50 Hz que define el entorno.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v3-own-policy-0876 | MLP 384/256, 61 obs, 14 acciones | no aplica | no disponible (marcador 0.876 s sin detalle) | no disponible en metadatos; regla de honor no juridica | Hugging Face, ONNX |
| a1rb4Ck/microduck-roller-2m | Red de roller y red de marcha; 61 obs, 14 acciones | no aplica | no disponible | no disponible en la informacion | Hugging Face, checkpoint local |
| DenRakEiw/quacktum-leap-rollers-v1-0883 | no disponible | no aplica | no disponible | no disponible | Hugging Face, entrada de arena |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | no disponible | no aplica | no disponible | no disponible | Hugging Face, entrada de arena |

## Limitaciones y advertencias

- Simulación únicamente: la model card indica explícitamente que no debe usarse en un robot real ("not for a real robot").
- El archivo no contiene la red entrenada. Reproduce cinco ejecuciones grabadas reconocidas por la pose de inicio; desde cualquier otro inicio usa una red de marcha antigua no entrenada para rollers.
- La regla de honor de la model card pide renombrar cualquier política derivada como "DenRakEiw's Unpaid Intern" si se editan, pulen o empalman las ejecuciones grabadas. No es una licencia legal, pero conviene documentar el cumplimiento si se publica una derivada.
- Licencia no declarada en los metadatos de Hugging Face: no se puede verificar el marco de uso comercial.
- Repositorio sin descargas ni "likes" y creado el 28 de diciembre de 2026: sin validación comunitaria ni mantenimiento contrastado.
- Exportado desde un checkout con cambios sin confirmar en la rama `denrakeiw-070`, lo que limita la reproducibilidad exacta del entrenamiento.
- El código se escribió con agentes de IA, según el propio autor.
- No hay datos de sesgo, alucinación ni idioma porque no es un modelo de lenguaje ni genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v3-own-policy-0876
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio de referencia del robot: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
