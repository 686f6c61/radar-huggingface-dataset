# jrubiosainz/microduck-sock-heist-relay-6192e006

## Resumen

`microduck-sock-heist-relay-6192e006` es una política de robótica simulada publicada por el usuario `jrubiosainz` para la competición Microduck Arena 6 m Sock Heist. Se trata de un modelo de tipo `microduck-policy`, distribuido en formato ONNX y orientado exclusivamente a simulación: no controla un robot real.

Técnicamente no es un modelo de lenguaje ni una red entrenada de propósito general, sino una política que replica acciones registradas ("tape") sobre los cinco arranques oficiales de la arena. El remix mezcla dos modelos base: `alinalabaz/microduck-sock-heist-tape-v13` (del que hereda el archivo de partida) y `DenRakEiw/microduck-sockrates-v7-4615`. Los seeds 1, 2, 4 y 5 son reproducciones sin cambios de ejecuciones publicadas por otros jugadores; solo el seed 3 se modifica mediante búsqueda propia del autor, con 62 de sus 250 filas alteradas.

El interés radica en el resultado agregado: un tiempo medio de 4,613 s en los cinco arranques, medido con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en Linux x86_64. El repositorio tiene 0 GB de tamaño, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política para el entorno Microduck Arena; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (los modelos fuente declaran que no tienen licencia) |
| Formato de pesos | ONNX |

Datos adicionales disponibles: pipeline `robotics`, librería `microduck`, SHA-256 de la política `6192e006d1465d703730edb888b70796d8e0a0faebeda4862be4b63322d74236`. Tamaño del repositorio: 0,0 GB.

## Arquitectura y entrenamiento

La model card no describe ninguna arquitectura neuronal: define la pieza como una política que reproduce acciones registradas en los cinco arranques oficiales del circuito 6 m Sock Heist. El autor indica explícitamente que no es un "walker" general y que la idea de búsqueda por fila más cercana ("nearest-row lookup") sigue la aproximación de `a1rb4Ck/microduck-heist`. El artefacto se exporta a ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0.

El proceso de construcción combina dos bases mediante un merge y una etapa de búsqueda propia sobre el seed 3: 250 filas en total, de las que 62 se modifican para reducir el tiempo de 4,500 s a 4,495 s. Para el resto de seeds se reutiliza el archivo de `alinalabaz/microduck-sock-heist-tape-v13` sin cambios, según la tabla publicada en la model card.

## Capacidades

- Replica de cinco trayectorias deterministas (seeds 1 a 5) sobre el entorno Microduck Arena 6 m Sock Heist.
- Ejecución en simulación con el runner 5 de la Arena sobre Linux x86_64, con reproducibilidad verificada (mismos tiempos y traza en dos mediciones).
- Exportación a ONNX, lo que permite inferencia mediante ONNX Runtime.
- Búsqueda por fila más cercana para seleccionar acciones registradas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador válido para hardware físico.

## Casos de uso

- Evaluación de entradas en Microduck Arena: la política se carga en el runner 5 para obtener un tiempo medio de 4,613 s en los cinco arranques oficiales y comparar contra otras entradas del circuito.
- Reproducción Verificada de Resultados: el fichero `x86-replay-receipt.json` y el SHA-256 publicado permiten auditar que una ejecución coincide con la del autor (mismos tiempos y traza).
- Estudio de técnicas de búsqueda sobre trayectorias: el seed 3 modifica 62 de 250 filas para ganar 5 ms, lo que constituye un caso concreto de optimización local sobre un tape existente.
- Análisis de remezclas y atribución: la tabla de seeds documenta qué tramo viene de `sockrates-v7-4615`, `sockrates-v6-4617` o `tape-v13`, útil para estudiar cómo se combinan políticas entre autores.
- Integración en pipelines de simulación en Python: el artefacto ONNX se puede cargar directamente con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 para análisis offline.
- Referencia metodológica para el "nearest-row lookup": el autor cita `a1rb4Ck/microduck-heist` como fuente de la idea, de modo que la entrada sirve como implementación reproducible de ese enfoque.

## Benchmarks y rendimiento

Resultados publicados en la model card (tiendas por seed, en segundos):

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,495 | DenRakEiw, `sockrates-v7-4615`, sin cambios, a través de `tape-v13` de alinalabaz |
| 2 | 4,935 | alinalabaz, `tape-v11`, sin cambios, a través de `sockrates-v6-4617` de DenRakEiw y `tape-v13` |
| 3 | 4,495 | Parte de `sockrates-v7-4615` de DenRakEiw (4,500 s); la búsqueda propia lo deja 5 ms más rápido |
| 4 | 4,490 | DenRakEiw, `sockrates-v6-4617`, sin cambios, a través de `tape-v13` de alinalabaz |
| 5 | 4,650 | alinalabaz, `tape-v13`, sin cambios |

Media: 4,613 s. Medición realizada dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es 0,0 GB, pero no se publica el tamaño del único artefacto ONNX.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible, aunque se reporta ejecución en CPU x86_64 con el runner 5.
- Opciones de despliegue: ONNX Runtime 1.24.4 con el runner 5 de Microduck Arena, sobre MuJoCo 3.10.0; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan más allá de los tiempos de captura de bandera por seed (entre 4,490 s y 4,935 s).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo en el circuito | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay-6192e006` | Remix / tape ONNX | Media 4,613 s (x86_64, runner 5) | No declarada | Público en Hugging Face, 0 descargas |
| `alinalabaz/microduck-sock-heist-tape-v13` | Tape base | 4,650 s en seed 5 según la tabla anterior | No declarada | Público |
| `DenRakEiw/microduck-sockrates-v7-4615` | Política base | 4,495 s en seed 1 | No declarada | Público |
| `a1rb4Ck/microduck-heist` | Referencia metodológica citada | no disponible | no disponible | no disponible |

No se han publicado comparativas formales con otras entradas de la Microduck Arena en la información disponible.

## Limitaciones y advertencias

- Solo simulación: el propio autor advierte que no es un controlador para un robot real.
- No generaliza: replica acciones sobre los cinco arranques oficiales y no funciona como "walker" general fuera de ese conjunto.
- La mayor parte del mérito corresponde a terceros: los seeds 1, 2, 4 y 5 provienen de ejecuciones publicadas por alinalabaz y DenRakEiw; la contribución propia se limita al seed 3.
- Licencias sin definir: los modelos fuente no declaran licencia, la entrada no relicencia su trabajo, y el autor no pidió permiso previo a alinalabaz ni a DenRakEiw. Existe un aviso de que, si algún autor se opone, se abra una discusión en el repositorio.
- Contenido mínimo de créditos: se citan `CREDITS` y `NOTICE` con revisiones fijadas, pero el repo ocupa 0,0 GB y no se listan pesos ni cifras de parámetros.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el determinismo está condicionado a la versión del runner, numpy, MuJoCo y ONNX Runtime indicadas.
- Rendimiento marginal: la ganancia del remix es de 5 ms (de 4,500 s a 4,495 s) y se ha validado solo en Linux x86_64; no hay datos de otros sistemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay-6192e006
- Modelo base 1: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v13
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v7-4615
- Referencia metodológica citada: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros de referencia en la model card: `x86-replay-receipt.json`, `CREDITS`, `NOTICE` (en el propio repositorio)
