# DenRakEiw/microduck-sockrates-v8-4612

## Resumen

microduck-sockrates-v8-4612 es una política de control robótico de tipo "perpetuo" para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. El modelo no es un modelo de lenguaje: recibe observaciones de 61 dimensiones (estado de los actuadores, pose y sensores del robot) y emite 14 acciones a 50 Hz, ejecutándose de forma continua hasta que se le indica lo contrario. Se distribuye como un archivo `policy.onnx` con el normalizador de observaciones ya integrado, y un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

El modelo es un *finetune/remix* de `rumezhak/microduck-sock-heist-composite-v20` y está etiquetado con los tags `microduck`, `onnx`, `robotics` y `reinforcement-learning`. Su interés no reside en una innovación arquitectónica propia, sino en que constituye una entrada de competición ("arena entry") para una tarea concreta de locomoción —una carrera de captura de calcetín— con cinco cintas de acción fijas, una por cada semilla oficial, reconocidas a partir de la pose inicial. Las marcas declaradas por el autor son 4,495 s, 4,935 s, 4,485 s, 4,490 s y 4,655 s para las semillas 1 a 5 respectivamente.

Es relevante ahora únicamente dentro del ecosistema de microduck: el autor indica explícitamente que es una entrada de simulación, no apta para un robot real, y que fuera de las poses de inicio contempladas el modelo recurre a una red anterior del propio autor (`songkran-duck_6027`), lo que restringe severamente su generalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible; dimensión de observación 61, acción 14, frecuencia 50 Hz |
| Tipos de cuantización | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se indica número de capas, dimensiones ocultas, tipo de normalización ni mecanismo de atención. Lo que sí se especifica es la interfaz: observaciones crudas de 61 dimensiones, salida de 14 acciones a 50 Hz, y política perpetua que se ejecuta de forma continua. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin normalizar.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La card no aporta número de pasos, volumen de muestras ni algoritmo de RL (PPO, SAC u otro). El componente metodológico dominante no es el entrenamiento desde cero, sino la composición de remixes: las semillas 1, 3 y 4 parten de ejecuciones de `rumezhak/microduck-sock-heist-composite-v20` (con mejoras en los cierres propias del autor), la semilla 2 parte de `alinalabaz/microduck-sock-heist-tape-v11` y la semilla 5 procede de la propia serie `Sockrates v5`. A su vez, las ejecuciones de composite-v20 heredan el primer tramo de `Sockrates v4`, que partía de los composites v18 y v19 de rumezhak. El autor atribuye también créditos a bp-tsuji y HlibPlakhtii por el arranque de sprint, y a lphatnguyen, jrubiosainz y a1rb4Ck.

## Capacidades

- Locomoción cuadrúpeda continua: genera una marcha perpetua a 50 Hz hasta recibir orden de parada.
- Reconocimiento de la pose inicial: distingue las cinco poses de arranque correspondientes a las semillas oficiales 1 a 5.
- Selección de cinta de acción fija por semilla, con un cierre optimizado para cada una.
- Ejecución como política cargada en una ranura del agente `robotctl` del robot microduck.
- Fallback limitado: desde cualquier otra pose de inicio, el modelo decide con la red anterior `songkran-duck_6027`, también del autor.
- No soporta tool calling, agentes conversacionales, capacidades multilingües ni razonamiento multi-paso: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Competición de la arena microduck: el modelo está diseñado como entrada oficial de carrera, reconociendo cada semilla desde su pose de inicio y reproduciendo una cinta de acción optimizada; es adecuado porque respeta las reglas de la arena y las semillas publicadas.
- Reproducción de marcas de referencia en simulación: permite comprobar en un simulador de microduck las marcas declaradas (4,485–4,935 s) y validar la interfaz de observaciones y acciones.
- Validación de infraestructura de políticas: sirve para probar el pipeline `robotctl policy load`, el manifiesto de esquema 2 y la carga de `policy.onnx` con normalizador embebido en un entorno de integración, no en producción.
- Iteración de la serie Sockrates: las cintas de acción fijas actúan como punto de partida hereditario para futuros remixes, tal como se documenta con la cadena v4 → composite v20 → v8.
- Docencia en robótica de control: ilustra cómo una política RL se empaqueta en ONNX, se documenta con un manifiesto y se ejecuta a frecuencia fija, con la advertencia de que el caso concreto está sobreajustado a cinco poses.
- Benchmark de remezcla de políticas: útil para estudios sobre composición de trayectorias y herencia de tramos entre ejecuciones de distintos autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el tiempo oficial por semilla declarado por el autor:

| Semilla | Tiempo oficial | Origen de partida |
|---|---|---|
| 1 | 4,495 s | rumezhak/microduck-sock-heist-composite-v20 (cierre propio) |
| 2 | 4,935 s | alinalabaz/microduck-sock-heist-tape-v11 (cierre propio, tiempo sin cambio) |
| 3 | 4,485 s | rumezhak/microduck-sock-heist-composite-v20, cierre iniciado desde los últimos pasos de las otras ejecuciones |
| 4 | 4,490 s | rumezhak/microduck-sock-heist-composite-v20 (cierre propio) |
| 5 | 4,655 s | Sockrates v5, ejecución propia |

No se proporcionan tiempos de modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio presenta un tamaño de 0,0 GB y el modelo se distribuye como `policy.onnx`, por lo que no hay datos de huella en memoria.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible por ausencia de datos de tamaño del modelo; por la interfaz (61→14, 50 Hz) es compatible con ejecución en el propio robot o en CPU, pero esto no está confirmado en la card.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-sockrates-v8-4612` en el robot; exportación ONNX, ejecutable con el runtime ONNX en un entorno que reproduzca el simulador de microduck. No se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso); el autor no publica jitter, latencia ni desviaciones medidas.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto / interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sockrates-v8-4612 | Este modelo | no disponible | 61 obs / 14 acc, 50 Hz | no disponible | ONNX + manifiesto |
| rumezhak/microduck-sock-heist-composite-v20 | Modelo base | no disponible | no disponible; misma plataforma microduck | no disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v11 | Fuente de la semilla 2 | no disponible | no disponible; misma plataforma microduck | no disponible | Hugging Face |
| songkran-duck_6027 (del autor) | Red de respaldo fuera del dominio | no disponible | no disponible; misma plataforma microduck | no disponible | no disponible |

No hay datos de parámetros, contexto ni rendimiento comparativo de esas alternativas en la información disponible, por lo que no puede establecerse una comparación cuantitativa.

## Limitaciones y advertencias

- El autor declara explícitamente que es una entrada de simulación y que no debe usarse en un robot real.
- La política está sobreajustada a cinco poses de inicio: fuera de ellas recurre a `songkran-duck_6027`, una red anterior del propio autor, con comportamiento no documentado.
- Las cinco cintas de acción son fijas; no hay evidencia de adaptación a perturbaciones, cambios de terreno o variación de la dinámica del robot.
- Licencia no disponible: el uso comercial y la redistribución están sin definir, lo que es un riesgo para cualquier despliegue.
- El propio autor abre la puerta a reclamaciones de otros autores ("if any author objects, please open a discussion here"), señal de que la cadena de créditos no está cerrada formalmente.
- El modelo se exportó desde un checkout con cambios sin confirmar del repositorio `pollen-robotics/microduck_rl`, lo que dificulta la reproducibilidad exacta del entrenamiento.
- No se documenta ningún tipo de evaluación de seguridad, sesgos o robustez (sesgos de atribución de resultados entre autores sí aparecen, pero no sesgos algorítmicos).
- No se indican requisitos de memoria ni hardware, por lo que las estimaciones de despliegue son inviables con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v8-4612
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v20
- Fuente de la semilla 2: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v11
- Repositorio del robot y del SDK: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio de microduck
