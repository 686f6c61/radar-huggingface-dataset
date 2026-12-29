# jrubiosainz/microduck-tug-r1241-1b6ca98a

## Resumen

`microduck-tug-r1241-1b6ca98a` es una política de control entrenada para la prueba de Tug of War (tirar de la cuerda) de la Microduck Arena, un banco de pruebas de robótica simulada alojado en Hugging Face Spaces y vinculado al ecosistema Microduck de Pollen Robotics. El modelo lo publica el usuario `jrubiosainz` como entrada de competición en el ranking de la arena, no como un sistema de propósito general.

Técnicamente no es un modelo de lenguaje: es una política neuronal exportada en ONNX que mapea observaciones de la simulación a acciones de control a lo largo de episodios ("bouts"). Su relevancia radica en que documenta un método de mejora por búsqueda local sobre políticas ya publicadas: parte del mejor resultado conocido para cada semilla, modifica acciones cerca del final del episodio y conserva los cambios solo si la puntuación en el simulador oficial aumenta.

El autor advierte explícitamente de que el modelo es solo para simulación y que no es un controlador para un robot real. El repositorio ocupa 0.0 GB, no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política neuronal para control en simulación, exportada en ONNX; la arquitectura interna no está detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica; política de control episódica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible; el autor indica que solo el componente derivado de `alexhegit` es Apache-2.0 y el resto de fuentes no declara licencia |
| Formato de pesos | ONNX (pipeline `microduck`, librería `microduck`, tag `onnx`) |

## Arquitectura y entrenamiento

No se dispone de la arquitecnica interna de la red (capas, dimensiones, entrada/salida exactas). Lo que sí consta es el procedimiento de construcción: el modelo resulta de un merge (`base_model_relation: merge`) sobre veinte modelos base de distintos autores, entre ellos `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v176`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v150` y la cadena `rumezhak/microduck-tug-cup7-tug14-search-own` → `DenRakEiw/microduck-songkran-duck-tug14`.

La innovación declarada es una búsqueda local episódica sobre los bouts de puntuación (rating): cada uno de los cinco bouts parte del mejor resultado publicado para su semilla y se aplica una búsqueda que altera unas pocas acciones cerca del final, conservando el cambio si la puntuación mejora al replicarlo con el código propio de la arena. Las primeras 26 acciones de cada bout permanecen intactas. Las mejoras reportadas son pequeñas y desiguales: +0.000197 cm en la semilla 1, sin cambios en las semillas 2, 3 y 5, y +0.025707 cm en la semilla 4. El resto de bouts (todos los de copa) los ejecuta directamente la red de `microduck-tug-cup8-a66-g66-centre`.

El autor publica además una huella de integridad: SHA-256 de la política `1b6ca98a94c2a183ebffe654e47078dfb9faab12c538602d6d8ab11448437d73`, y una recepción de repetición (`x86-replay-receipt.json`) con dos procesos separados de Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que producen los mismos cinco resultados y la misma traza.

## Capacidades

- Control de una política en la simulación de Tug of War de la Microduck Arena (entorno MuJoCo).
- Ejecución de bouts de rating con cinco semillas documentadas y bouts de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Exportación a ONNX para inferencia con ONNX Runtime.
- Reproducibilidad verificada mediante huella SHA-256 y repetición en dos procesos independientes.
- Búsqueda local de acciones sobre bouts existentes como método de mejora.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente, multilingüismo, visión ni audio.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: se carga el ONNX en el runner de la arena y se comparan los cinco bouts de rating (media de 169.726548 cm) con los de otros participantes.
- Investigación en optimización de políticas por búsqueda: sirve como ejemplo reproducible de búsqueda local restringida a las acciones finales de un episodio, con criterio de aceptación basado en el simulador oficial.
- Reproducción de resultados externos: la huella SHA-256 y el archivo de recepción permiten validar que una ejecución local de ONNX Runtime 1.24.4 con MuJoCo 3.10.0 ofrece la misma traza.
- Punto de partida para remixes: al derivar de veinte modelos base, es útil como consulta documentada de la cadena de autoría y revisiones antes de construir una nueva entrada.
- Referencia de trazabilidad de licencias: el `NOTICE` del repositorio recoge las revisiones exactas de cada fuente, útil para auditar la procedencia de pesos en un entorno de competición abierta.
- Referencia de práctica de bajo coste computacional: al ser un repositorio de 0.0 GB con inferencia ONNX, puede ejecutarse en el runner estándar de la arena sin GPU dedicada documentada.

## Benchmarks y rendimiento

Resultados de los bouts de rating documentados por el autor:

| Bout | Semilla | Resultado (cm) | Origen y aporte de la búsqueda |
|---|---|---|---|
| 1 | Seed 1 | 169.71931 | parte de `alinalabaz/tug-rating-v123` (169.71912 cm); añade 0.000197 cm |
| 2 | Seed 2 | 169.23400 | parte de `jrubiosainz/tug-r806-21fea38e` (169.23400 cm); sin cambios |
| 3 | Seed 3 | 170.02007 | parte de `alinalabaz/tug-rating-v176` (170.02007 cm); sin cambios |
| 4 | Seed 4 | 170.33760 | parte de `alinalabaz/tug-rating-v157` (170.31189 cm); añade 0.025707 cm |
| 5 | Seed 5 | 169.32176 | parte de `alinalabaz/tug-rating-v150` (169.32176 cm); sin cambios |
| Media | — | 169.726548 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta en ONNX Runtime sobre CPU.
- GPU recomendadas: no disponibles; el entorno validado es Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de aceleración GPU.
- GPU de consumo: no disponible; la evidencia proporcionada corresponde a ejecución en CPU con dos procesos independientes.
- Despliegue: ONNX Runtime es la única opción documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponibles; se documenta únicamente que dos procesos separados producen la misma traza.

## Comparativa con modelos similares

| Modelo | Ámbito | Resultado de rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1241-1b6ca98a` | entrada de rating y copa en Microduck Arena | media 169.726548 cm en 5 semillas | no disponible (solo `alexhegit` es Apache-2.0) | pública en Hugging Face, 0 descargas y 0 likes |
| `alinalabaz/microduck-tug-rating-v123` | entrada de rating | 169.71912 cm en seed 1 | no declarada | pública en Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | entrada de rating | 169.23400 cm en seed 2 | no declarada | pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v176` | entrada de rating | 170.02007 cm en seed 3 | no declarada | pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v157` | entrada de rating | 170.31189 cm en seed 4 | no declarada | pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v150` | entrada de rating | 169.32176 cm en seed 5 | no declarada | pública en Hugging Face |

Los modelos comparables pertenecen todos al mismo espacio de la Microduck Arena; no se dispone de comparaciones con modelos ajenos a ese banco de pruebas.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para simulación y no es un controlador para un robot real.
- Las mejoras sobre los modelos base son marginales: 0.000197 cm en la semilla 1, 0.025707 cm en la semilla 4 y sin cambios en las semillas 2, 3 y 5; el resultado medio depende en gran medida de los bouts heredados.
- La licencia no está declarada. Solo el componente derivado de `alexhegit` es Apache-2.0 con su texto de licencia incluido; el resto de fuentes no se relicencia y, según el autor, no se pidió permiso a sus autores antes de publicar esta entrada. Existe riesgo legal para uso comercial o redistribución.
- Riesgo de sobreajuste al simulador y a la configuración concreta del runner de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no hay garantía de comportamiento fuera de ese entorno ni de mayor robustez general.
- No se documentan sesgos, coberturas idiomáticas ni capacidades de texto porque no aplican a una política de control.
- No se publican parámetros totales, arquitectura interna, cuantizaciones ni datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO); cualquier integración en producción requiere revisar el `NOTICE`, el `x86-replay-receipt.json` y la huella SHA-256 del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1241-1b6ca98a
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- `alinalabaz/microduck-tug-rating-v150`: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- `alinalabaz/microduck-tug-rating-v157`: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- `alinalabaz/microduck-tug-rating-v176`: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- `jrubiosainz/microduck-tug-r806-21fea38e`: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- `alinalabaz/microduck-tug-cup8`: https://huggingface.co/alinalabaz/microduck-tug-cup8
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
