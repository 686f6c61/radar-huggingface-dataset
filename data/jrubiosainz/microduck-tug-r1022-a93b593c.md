# jrubiosainz/microduck-tug-r1022-a93b593c

## Resumen

`microduck-tug-r1022-a93b593c` es una política neuronal para robótica en simulación concebida como entrada para el Tug of War de la Microduck Arena, un espacio de competición alojado por Pollen Robotics en Hugging Face. Lo publica el usuario jrubiosainz y se distribuye en formato ONNX con la librería `microduck`, con `pipeline_tag: robotics`. El autor es explícito en la model card: se trata de una política válida únicamente en simulación y no de un controlador para un robot real.

El modelo es un remix construido por fusión de pesos (`base_model_relation: merge`) a partir de veinte políticas previamente publicadas por alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit. Cada combate de rating parte del mejor resultado publicado para su semilla y aplica una búsqueda propia que modifica unas pocas acciones cerca del final del combate; las primeras 26 acciones de cada combate quedan intactas. El resultado declarado es una distancia media de 169,720854 cm entre las cinco semillas de rating.

Su interés es acotado pero concreto: sirve como referencia de cómo se encadenan fusiones y búsquedas sobre políticas de control de bajo nivel en un benchmark abierto de robótica simulada, y como caso de estudio de trazabilidad de artefactos (hash SHA-256, recibo de réplica en dos procesos independientes, listado de revisiones exactas de las fuentes). El repositorio no ocupa espacio (0,0 GB declarados) y no tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas y dimensiones no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | no aplica |
| Licencia | no disponible para el conjunto; las fuentes declaran en su mayoria ninguna licencia, salvo el trabajo de alexhegit en Apache-2.0, cuyo texto se incluye |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime 1.24.4) |
| Libreria | microduck |
| Pipeline | robotics |
| Relacion con modelos base | merge sobre 20 políticas |
| SHA-256 de la politica | `a93b593cf1e06a8cb090933adb6476509d198d01ad81b96ebf1b9ee0710e7df6` |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna de la red (número de capas, anchuras, función de activación ni representación de observaciones y acciones). Lo que sí consta es el procedimiento de construcción: una fusión de pesos que agrega veinte políticas base, entre ellas `alinalabaz/microduck-tug-rating-v123`, `v66`, `v139`, `v116` y `v150`, además de las políticas de `DenRakEiw`, `rumezhak`, `alexhegit` y del propio autor. La cadena de procedencia documentada más relevante es la del modelo encargado de los combates de copa: `microduck-tug-cup8-a66-g66-centre`, que es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un ajuste menor añadido por jrubiosainz.

El entrenamiento adicional consiste en una búsqueda local sobre la secuencia de acciones: se alteran unas pocas decisiones cerca del final de cada combate, se reproduce la trayectoria con el código de la propia Arena y se conserva la modificación solo si la puntuación mejora. El autor reporta que las primeras 26 acciones de cada combate no se tocan, lo que acota el alcance real de la optimización. No hay datos sobre número de tokens, composición de dataset ni uso de RLHF o DPO, que además no aplican a este tipo de política.

## Capacidades

- Generación de acciones de control de bajo nivel para la tarea de Tug of War en la Microduck Arena, ejecutadas sobre el simulador MuJoCo (versión 3.10.0 en el entorno de validación).
- Política especializada: no es un modelo de propósito general ni un modelo de lenguaje.
- Ejecución en inferencia mediante ONNX Runtime, con resultados reproducibles entre procesos: dos procesos Linux x86_64 independientes obtuvieron los mismos cinco resultados y la misma traza.
- Encadenamiento explícito con políticas base mediante fusión de pesos, con trazabilidad de revisiones en el fichero `NOTICE`.
- No dispone de tool calling, function calling, capacidades multilingües, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Competición en la Microduck Arena: la política se envía como entrada al Tug of War del espacio de Pollen Robotics y se evalúa con el código oficial de la Arena; es su uso previsto y el único documentado.
- Reproducción de resultados de referencia: el hash SHA-256 de la política y el recibo `x86-replay-receipt.json` permiten verificar en una máquina Linux x86_64 que las cinco puntuaciones de rating se reproducen de forma exacta.
- Estudio de fusiones de políticas: sirve como ejemplo práctico de cómo combinar veinte políticas publicadas por autores distintos y medir la ganancia marginal de cada aportación (por ejemplo, las mejoras declaradas de 0,000197 cm, 0,101489 cm, 0,391889 cm y 0,835288 cm en las semillas 1 a 4).
- Búsqueda local sobre trayectorias: el método de alterar acciones finales y conservar solo las que mejoran la puntuación es replicable como línea base para experimentos de optimización de políticas por búsqueda.
- Auditoría de licencias en cadenas de modelos derivados: el repositorio documenta explícitamente qué fuentes no declaran licencia y qué trabajo es Apache-2.0, lo que lo convierte en un caso útil para estudiar cómo gestionar el cumplimiento en fusiones de terceros.
- Docencia e investigación en robótica simulada: como ejemplo de política compacta evaluada en un entorno reproducible, con métricas de distancia por semilla en lugar de benchmarks de lenguaje.

## Benchmarks y rendimiento

Los únicos resultados publicados son las distancias obtenidas en los combates de rating de la Arena, no benchmarks de lenguaje o de razonamiento. Se comparan con los resultados anteriores del mismo autor en la misma semilla:

| Combate de rating | Distancia (cm) | Origen | Ganancia de la busqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Seed 3 | 170,01936 | `alinalabaz/tug-rating-v139` (169,62747 cm) | +0,391889 cm |
| Seed 4 | 170,30984 | `alinalabaz/tug-rating-v116` (169,47455 cm) | +0,835288 cm |
| Seed 5 | 169,32176 | `alinalabaz/tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,720854 | — | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de modelos de lenguaje, por no ser aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio se declara como 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero no se indican parámetros ni tamaño real del fichero.
- GPU recomendadas: no especificadas. La validación documentada se realizó en CPU sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en el runner 5 de la Arena.
- Compatibilidad con GPU de consumo: presumiblemente sí por el reducido tamaño declarado del repositorio, aunque no hay confirmación del autor ni pruebas publicadas con CUDA o ROCm.
- Opciones de despliegue: ONNX Runtime (versión usada en la réplica, 1.24.4) junto con MuJoCo 3.10.0 y el código de la Microduck Arena.
- Latencia y throughput: no disponibles.
- Reproducibilidad: verificada en dos procesos Linux x86_64 separados, con resultados y traza idénticos.

## Comparativa con modelos similares

| Modelo | Relacion | Distancia declarada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1022-a93b593c` | Este modelo (merge + busqueda) | 169,720854 cm de media | no disponible | Repo Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Fuente de la semilla 1 | 169,71912 cm | no disponible | Repo Hugging Face |
| `alinalabaz/microduck-tug-rating-v139` | Fuente de la semilla 3 | 169,62747 cm | no disponible | Repo Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | Fuente de la semilla 4 | 169,47455 cm | no disponible | Repo Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Base de la cadena de cup | no disponible | no disponible | Repo Hugging Face |

La comparación se limita a las políticas que documenta el propio autor; no hay datos de contexto, parámetros ni rendimiento en otras tareas para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Política exclusivamente de simulación: el autor advierte de forma explícita que no es un controlador para un robot real.
- Las mejoras atribuidas a la búsqueda son muy pequeñas en varias semillas (0,000197 cm en la semilla 1) y nulas en la semilla 5; cabe preguntarse si son significativas más allá del ruido de la métrica.
- Licencia no disponible: las fuentes, salvo el trabajo de alexhegit en Apache-2.0, no declaran licencia, y el autor indica que no reotorga licencia sobre ellas ni pidió permiso previo a esos autores. Esto introduce riesgo legal para uso comercial o redistribución.
- La fusión agrega veinte políticas de cinco autores distintos, lo que complica el cumplimiento de atribución y la trazabilidad en producción.
- No aplica para tareas de lenguaje, visión, audio, tool calling ni agentes; cualquier uso en esos dominios quedaría fuera de su ámbito.
- No hay información sobre sesgos, alucinación o comportamiento fuera de la distribución de los combates de la Arena.
- Los parámetros, la arquitectura interna y los requisitos de cómputo no están documentados, lo que dificulta predecir el comportamiento en hardware distinto al del runner de la Arena.
- La reproducibilidad solo se certifica en Linux x86_64 con las versiones concretas de numpy, MuJoCo y ONNX Runtime indicadas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1022-a93b593c
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de cup: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la semilla 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de la semilla 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de la semilla 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v139
- Fuente de la semilla 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Fuente de la semilla 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Cadena de procedencia de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own y https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Ficheros de evidencia citados en el repo: `x86-replay-receipt.json` y `NOTICE` (en la raíz del repositorio)
