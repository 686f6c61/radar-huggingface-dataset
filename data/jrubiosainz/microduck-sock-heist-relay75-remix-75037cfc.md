# jrubiosainz/microduck-sock-heist-relay75-remix-75037cfc

## Resumen

`sock-heist-relay75-remix` es un modelo de politica robótica publicado por el usuario jrubiosainz dentro del ecosistema Microduck, orientado a la tarea denominada Microduck Arena 6 m Sock Heist. No es un modelo de lenguaje: es una política de control exportada en formato ONNX (biblioteca `microduck`, pipeline `robotics`) que reproduce acciones grabadas sobre los cinco puntos de inicio oficiales del entorno de simulación. El repositorio ocupa 0.0 GB y no declara número de parámetros, contexto ni idiomas.

Se trata de un merge y remix sobre cuatro modelos base de la misma familia: `microduck-sock-heist-relay67-remix-df34c2b3`, `microduck-sock-heist-relay61-remix-e2847359`, `DenRakEiw/microduck-sockrates-v16-4473` y `microduck-sock-heist-relay10-remix-5a91b38a`. El autor indica que los seeds 2 y 5 se han acelerado mediante una búsqueda propia (5 ms en cada uno), mientras que el resto de resultados proceden de los modelos originales sin modificar.

Su relevancia es acotada y experimental: es una entrada de competición de simulación, no un controlador para un robot real, y no generaliza a otras tareas de locomoción. El interés principal radica en la metodología de composición de políticas y en la reproducibilidad documentada (tiempos por seed, SHA-256 de la política y fichero de recibos de replay).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control exportada a ONNX (no se especifica la arquitectura interna); biblioteca `microduck` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (los modelos fuente no declaran licencia y el autor no relicencia su trabajo) |
| Formato de pesos | ONNX |
| Modelo base | merge de `microduck-sock-heist-relay67-remix-df34c2b3`, `microduck-sock-heist-relay61-remix-e2847359`, `DenRakEiw/microduck-sockrates-v16-4473` y `microduck-sock-heist-relay10-remix-5a91b38a` |
| Tarea / pipeline | robotics (`microduck-policy`, `microduck-arena`) |
| SHA-256 de la política | `75037cfc5848bc4725ec41e75895891f72673328c5aa09816a9ea9ad7950617a` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que documenta es que la política se obtiene mediante fusión (merge) de cuatro políticas previas de la misma familia Microduck Sock Heist y que dos de los seeds (2 y 5) parten de `sock-heist-relay61-remix-e2847359` y mejoran su tiempo en 5 ms tras una búsqueda propia del autor. El resto de seeds se conservan sin cambios respecto a los modelos citados: seed 1 de `sock-heist-relay67-remix-df34c2b3`, seed 3 de `sockrates-v16-4473` y seed 4 de `sock-heist-relay10-remix-5a91b38a`.

No se indica volumen de datos de entrenamiento, composición del dataset, ni si hubo optimización por refuerzo o ajuste fino aparte de la citada búsqueda. La idea de consulta por fila más cercana se atribuye a `a1rb4Ck/microduck-heist`, lo que sugiere una política basada en reutilización de trayectorias grabadas en lugar de aprendizaje de una política general. El fichero `NOTICE` fija cada fuente a su revisión exacta y `CREDITS` recoge la autoría de las contribuciones.

## Capacidades

- Replay de acciones grabadas sobre los cinco puntos de inicio oficiales de Microduck Arena 6 m Sock Heist.
- Ejecución en simulación (MuJoCo) a través del runner del Arena.
- Rendimiento documentado por seed en segundos, con media de 4.467 s medida dos veces en Linux x86_64.
- Reproducibilidad verificable mediante SHA-256 de la política y el recibo `x86-replay-receipt.json`.
- No es un caminante general: no se declara generalización a otras tareas ni a condiciones distintas de los cinco starts oficiales.
- No se declara soporte de tool calling, agentes, visión, audio ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reproducción de resultados de competición: sirve como entrada de referencia para validar el pipeline del Microduck Arena, ya que los tiempos por seed y el SHA-256 permiten comparar ejecuciones en el mismo runner (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Integración de pruebas de regresión en simulación: al ser un ONNX pequeño, puede ejecutarse en CI para detectar cambios en el entorno del Arena que alteren los tiempos esperados por seed.
- Línea base para nuevas variantes: los seeds 2 y 5 acelerados 5 ms respecto a `sock-heist-relay61-remix-e2847359` sirven como punto de partida para búsquedas posteriores sobre la misma política.
- Estudio de técnicas de merge de políticas: el repositorio documenta qué seed proviene de qué modelo base, lo que permite aislar el efecto de la fusión frente a la búsqueda propia.
- Análisis de sensibilidad al punto de inicio: los cinco tiempos (4.280, 4.770, 4.370, 4.450 y 4.465 s) cuantifican la variabilidad entre starts en una misma política.
- Verificación de trazabilidad de procedencia: `NOTICE` y `CREDITS` permiten auditar las revisiones de los modelos fuente en trabajos que estudien cadenas de derivación dentro del ecosistema Microduck.

## Benchmarks y rendimiento

La model card proporciona los tiempos de la tarea (Microduck Arena 6 m Sock Heist) por seed, medidos dos veces en Linux x86_64 con el runner 5 del Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4):

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4.280 | `jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3`, sin cambios |
| 2 | 4.770 | parte de `sock-heist-relay61-remix-e2847359` (4.775 s); búsqueda propia: 5 ms mejor |
| 3 | 4.370 | `DenRakEiw/microduck-sockrates-v16-4473`, sin cambios |
| 4 | 4.450 | `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a`, sin cambios |
| 5 | 4.465 | parte de `sock-heist-relay61-remix-e2847359` (4.470 s); búsqueda propia: 5 ms mejor, start incluido |
| Media | 4.467 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de una política de control y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y se distribuye como ONNX, por lo que el consumo debe ser reducido, pero no se publica cifra concreta.
- GPU recomendadas: no especificadas. La referencia de ejecución documentada es Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0; no se indica si el runner es CPU o GPU.
- GPU de consumo: es razonable asumir compatibilidad con hardware modesto dado el tamaño del repo, pero no está confirmado en la documentación.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) junto con MuJoCo 3.10.0 para el entorno de simulación y el runner del Microduck Arena.
- Latencia y throughput: no disponibles como métrica de inferencia; sólo se publican los tiempos de finalización de la tarea por seed (media 4.467 s).

## Comparativa con modelos similares

| Modelo | Relación | Tiempo medio por seed (s) | Notas |
|---|---|---:|---|
| `jrubiosainz/microduck-sock-heist-relay61-remix-e2847359` | Modelo base de los seeds 2 y 5 | 4.775 / 4.470 (en los seeds citados) | Mismo entorno; esta entrada mejora 5 ms en cada uno |
| `jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3` | Modelo base del seed 1 | 4.280 | Seed 1 reproducido sin cambios |
| `DenRakEiw/microduck-sockrates-v16-4473` | Modelo base del seed 3 | 4.370 | Seed 3 reproducido sin cambios |
| `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a` | Modelo base del seed 4 | 4.450 | Seed 4 reproducido sin cambios |
| `a1rb4Ck/microduck-heist` | Inspiración metodológica | no disponible | Origen de la idea de búsqueda por fila más cercana |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Diseñado exclusivamente para simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Sólo funciona sobre los cinco puntos de inicio oficiales y reproduce acciones grabadas; no es un caminante general ni generaliza a tareas distintas.
- Licencias sin declarar: los modelos fuente no declaran licencia y el autor no relicencia su trabajo; el repositorio se ampara en los Términos de Servicio de Hugging Face y no se pidió permiso previo a los autores, que pueden objetar.
- Riesgo de sobreajuste a la configuración del entorno: los tiempos dependen del runner 5 y de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios en el entorno pueden invalidar los resultados.
- Trazabilidad dependiente de terceros: la atribución del seed 3 recae en DenRakEiw y la de la metodología en a1rb4Ck/microduck-heist; cualquier reclamación de licencia debería resolverse en esos repositorios.
- No hay información sobre sesgos, alucinación o soporte idiomático porque el modelo no es lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay75-remix-75037cfc
- Modelo base (`sock-heist-relay67-remix-df34c2b3`): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3
- Modelo base (`sock-heist-relay61-remix-e2847359`): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay61-remix-e2847359
- Modelo base (`sockrates-v16-4473`): https://huggingface.co/DenRakEiw/microduck-sockrates-v16-4473
- Modelo base (`sock-heist-relay10-remix-5a91b38a`): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a
- Inspiración metodológica: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card: `x86-replay-receipt.json`, `NOTICE` y `CREDITS` (alojados en el propio repositorio de Hugging Face)
