# DenRakEiw/microduck-sockrates-v14-4591

## Resumen

`DenRakEiw/microduck-sockrates-v14-4591`, conocido como Sockrates v14, es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto Microduck de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal pequeña con 61 dimensiones en la observación y 14 salidas de acción, ejecutada a 50 Hz, que convierte observaciones crudas del robot en comandos de articulación para ejecutar una marcha continua.

El modelo funciona como una "cinta de acciones" fija para cinco semillas oficiales de una competición de simulación denominada sock-heist (registrada como 4,591 s en total), reconocidas a partir de la pose inicial y ejecutadas como secuencia predefinida en lugar de un comportamiento reactivo general. Es el resultado de una cadena de remezclas entre varios autores (jrubiosainz, alinalabaz, rumezhak, dafrost22) que documenta con detalle la procedencia de cada tramo de cada semilla, y se ofrece como un fine-tune de `jrubiosainz/microduck-sock-heist-relay6-47e36eb0`.

Su relevancia es acotada: es una entrada de arena de simulación, el autor indica explícitamente que no está destinada a un robot real, y no tiene descargas ni likes en el momento de la ficha. Aun así, sirve como ejemplo reproducible de políticas pequeñas exportadas a ONNX y empaquetadas con un manifiesto estándar para cargarse en un slot de política del demonio `robotctl`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (tipo no especificado en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (política de control, sin ventana de texto) |
| Tipos de cuantización | no disponible (exportación en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red. Lo que sí se especifica es la interfaz: 61 dimensiones de observación de entrada, 14 dimensiones de acción de salida y frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, de modo que la política consume observaciones sin procesar. La política es perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha cargada en un slot.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear. La model card no aporta detalles sobre número de episodios, algoritmo de RL (PPO u otro), recompensas ni datos de entrenamiento. El modelo procede de búsqueda propia sobre los runs heredados de otros autores, con cinco cintas fijas asociadas a las semillas oficiales 1 a 5, con tiempos respectivos de 4,455 s, 4,905 s, 4,485 s, 4,490 s y 4,620 s. La pose inicial "deep-crouch" de las semillas 1, 2 y 5 deriva de una versión espejada de un arranque de sprint de 2 m.

## Capacidades

- Generación de una marcha continua de 14 comandos de articulación a 50 Hz a partir de 61 entradas de observación.
- Reconocimiento de la pose inicial para seleccionar una de las cinco cintas de acción asociadas a las semillas oficiales.
- Ejecución perpetua como política cargada en un slot del demonio `robotctl`.
- Reproducción determinista de recorridos optimizados de tipo sprint y manipulación de calcetines en la simulación.
- Integración con el formato de manifiesto de política de microduck, esquema 2.
- No soporta texto, código, visión, razonamiento multi-paso, llamadas a herramientas ni capacidades multilingües: no es un modelo generativo de lenguaje.

## Casos de uso

- Reproducción de resultados de la competición sock-heist: cargar la política en el slot correspondiente con `robotctl policy load` permite repetir los tiempos registrados en las cinco semillas oficiales y verificar la trazabilidad de la cadena de remezclas documentada.
- Evaluación de políticas en simulación de microduck: usar la cinta como línea base (baseline) de referencia frente a nuevas búsquedas de RL, al tener tiempos por semilla documentados de forma explícita.
- Pruebas de carga y compatibilidad del formato de manifiesto: el repo incluye `policy.onnx` con normalizador embebido y `manifest.json` conforme al esquema 2, útil para validar el parser del demonio en pipelines de integración.
- Estudio de procedencia y remezcla de modelos: la model card detalla cada tramo de cada semilla hasta sus autores originales (rumezhak, alinalabaz, jrubiosainz, dafrost22), lo que permite analizar cómo se transmiten las mejoras entre versiones.
- Docencia sobre RL aplicado a robótica: ejemplo mínimo de política entrenada con `microduck_rl` exportada a ONNX y desplegada mediante un comando único de `robotctl`.
- Análisis comparativo de marchas: comparar los tiempos de las semillas (entre 4,455 y 4,905 s) y la procedencia de cada tramo para evaluar el efecto acumulado de las búsquedas sucesivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Como único dato cuantitativo de rendimiento, el autor registra un total de 4,591 s con tiempos por semilla de 4,455 s (semilla 1), 4,905 s (semilla 2), 4,485 s (semilla 3), 4,490 s (semilla 4) y 4,620 s (semilla 5).

## Requisitos de hardware

- VRAM estimada: no disponible, aunque la red es pequeña y el repo ocupa 0,0 GB, lo que apunta a un modelo ligero ejecutable en CPU.
- GPU recomendadas: no disponible; no se especifica ninguna.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del artefacto y la naturaleza del modelo, aunque el autor no lo confirma.
- Opciones de despliegue: demonio `robotctl` de microduck mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v14-4591`, con carga del archivo `policy.onnx` y su `manifest.json`.
- Latencia y throughput: la política opera a 50 Hz fijos (20 ms por paso) como especificación de la interfaz; no se aportan mediciones reales de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Disponibilidad | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v14-4591 | Política RL ONNX | 61 obs → 14 acciones @ 50 Hz | Repo 0,0 GB | No disponible |
| jrubiosainz/microduck-sock-heist-relay6-47e36eb0 | Política RL (modelo base del fine-tune) | No disponible | No disponible | No disponible |
| alinalabaz/microduck-sock-heist-tape-v15 | Política RL (cinta) | No disponible | No disponible | No disponible |
| rumezhak/microduck-sock-heist-composite-v20 | Política RL (compuesta) | No disponible | No disponible | No disponible |

La comparativa de rendimiento entre estas variantes no está disponible salvo por la cadena de procedencia indicada en la model card, que atribuye los distintos tramos de cada cinta a estas versiones previas.

## Limitaciones y advertencias

- Uso exclusivo en simulación: el autor advierte explícitamente "simulation only, not for a real robot"; no se recomienda desplegar la política en hardware físico.
- Comportamiento restringido a cinco poses iniciales: fuera de las poses reconocidas, la política recurre a una red anterior denominada `songkran-duck_6027`, cuyo comportamiento para esta competición no está documentado.
- Es esencialmente una cinta pregrabada y no una política reactiva general; no hay evidencia de adaptación a perturbaciones o entornos distintos.
- Licencia no disponible: el repo no declara licencia, lo que en la práctica impide asumir permisos de uso comercial o redistribución y exige contactar con el autor.
- Procedencia compartida: la model card indica que, si algún autor de las piezas originales objeta, se abra una discusión en la página del modelo; conviene revisar esa condición antes de reutilizarla.
- No se especifican arquitectura interna, método exacto de entrenamiento ni métricas de robustez.
- Repo con cambios sin commitear en el momento de la exportación, lo que技術mente reduce la reproducibilidad exacta del entrenamiento.
- Sin métricas de inferencia ni validación independiente: descargas 0 y likes 0 en el momento de la ficha, además de no haber benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v14-4591
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay6-47e36eb0
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`)
- Referencias citadas en la model card: `jrubiosainz/microduck-sock-heist-relay5-5c074b39`, `alinalabaz/microduck-sock-heist-tape-v15`, `alinalabaz/microduck-sock-heist-tape-v14`, `alinalabaz/microduck-sock-heist-tape-v12`, `alinalabaz/microduck-sock-heist-tape-v11`, `alinalabaz/microduck-sprint-tape-v5`, `rumezhak/microduck-sock-heist-composite-v20`, `dafrost22/microduck-rosscomp-shuffle-v1`, `jrubiosainz/microduck-sock-heist-tide-fe6ff63f`, `jrubiosainz/microduck-sock-heist-tide2-815928ba`
