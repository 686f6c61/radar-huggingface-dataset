# jrubiosainz/microduck-tug-r1518-db00bee9

## Resumen

`jrubiosainz/microduck-tug-r1518-db00bee9` es una política de control para robótica simulada dentro de Microduck Arena, una competición de "Tug of War" (tirar de la cuerda) gestionada en Hugging Face Spaces por Pollen Robotics. El modelo lo publica el usuario `jrubiosainz` y se distribuye en formato ONNX bajo la librería `microduck`, con la etiqueta de pipeline `robotics`.

No es un modelo de lenguaje ni un controlador para un robot real: se trata de una política entrenada exclusivamente en simulación (MuJoCo) que compite en la arenas de Microduck resolviendo rondas de puntuación ("rating bouts") por semillas. La versión r1518 es un "search remix": parte de los mejores resultados publicados por otros autores y añade una búsqueda limitada sobre las últimas acciones de cada ronda.

Su relevancia actual es la depuración de metodologías de ajuste fino y búsqueda sobre políticas ligeras de robótica simulada, con verificación reproducible en dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica en simulación (arquitectura interna detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación en ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia; el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (según tags y librería declarada) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (capas, tamaño de embedding, tipo de red). Los tags describen una "microduck-policy" orientada a la arena de robótica de Microduck, evaluada con el pipeline `robotics` y ejecutada en ONNX Runtime sobre el código de la Arena.

El entrenamiento combina una cadena de modelos base fusionados (`base_model_relation: merge`) de autores como alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit. Sobre esa mezcla, el autor aplica una búsqueda propia ("search remix"): cada ronda de puntuación parte del mejor resultado publicado para esa semilla, se modifica un pequeño conjunto de acciones cerca del final de la ronda y se re-ejecuta en el código de la Arena; el cambio solo se conserva si mejora la puntuación. Las primeras 26 acciones de cada ronda permanecen sin cambios. El resto de rondas (incluidas las de copa) usa la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de política para la tarea "Tug of War" en Microduck Arena (simulación MuJoCo).
- Generación de trayectorias de acciones por ronda, evaluables por semilla (seeds 1 a 5 en las rondas de puntuación).
- Reutilización de políticas base mediante merge de modelos (`base_model_relation: merge`).
- Ejecución en CPU x86_64 en ONNX Runtime (verificado en dos procesos independientes).
- No soporta tool calling, function calling, agentes, multilingüismo ni capacidades multimodales.

## Casos de uso

- Evaluación de políticas en Microduck Arena: el modelo se sube como entrada de la competición en el Space oficial para medir la distancia de tirón en rondas por semilla (media reportada: 169.841292 cm).
- Reproducibilidad de resultados: el repositorio incluye un recibo de replay (`x86-replay-receipt.json`) y un SHA-256 de la política (`db00bee91e98fab58ff10e270b634fa94dac83e19d16dde1cb8479634f98f333`) que permiten verificar ejecuciones idénticas en dos procesos Linux x86_64.
- Investigación de búsqueda local sobre políticas entrenadas: el método de modificar las últimas acciones y aceptar solo mejoras puede reproducirse como baseline metodológico para experimentos de optimización post-hoc.
- Comparación de técnicas de fine-tuning y merge: al partir de políticas de alinalabaz, DenRakEiw, rumezhak y alexhegit, sirve como punto de partida para estudiar qué aporta cada aproximación en el entorno de la Arena.
- Benchmarking interno de infraestructura de inferencia ONNX: usar la política como carga fija para medir latencia en MuJoCo 3.10.0 + ONNX Runtime 1.24.4 sobre runner x86_64.
- Educación y demostraciones de robótica simulada: ilustra el flujo completo (política → simulación → métrica) en un entorno abierto y de bajo coste computacional.

## Benchmarks y rendimiento

| Ronda | Distancia (cm) | Fuente base | Aporte de la búsqueda |
|---|---|---|---|
| Seed 1 | 169.77597 | DenRakEiw `git-pull-force-v19-169841158` | sin cambios |
| Seed 2 | 169.23400 | jrubiosainz `tug-r806-21fea38e` | sin cambios |
| Seed 3 | 170.02033 | alinalabaz `tug-rating-v205` | sin cambios |
| Seed 4 | 170.76600 | alinalabaz `tug-rating-v157` (170.31189 cm) | +0.454110 cm |
| Seed 5 | 169.41016 | alinalabaz `tug-rating-v206` | +0.000006 cm |
| **Media** | **169.841292** | — | — |

Las rondas de copa (cup) se ejecutan con la red de `microduck-tug-cup8-a66-g66-centre`, no con esta política.

## Requisitos de hardware

- Modelo muy ligero (repo de 0.0 GB): la inferencia se realiza en CPU x86_64 con ONNX Runtime 1.24.4 sin requerir GPU, según la evidencia del autor.
- GPU recomendada: no disponible; el diseño apunta a ejecución en CPU.
- Cabe en cualquier máquina: la evidencia se generó en dos procesos Linux x86_64 independientes con numpy 2.4.1 y MuJoCo 3.10.0.
- Opciones de despliegue: ONNX Runtime (verificado por el autor); vLLM, llama.cpp, Ollama o TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Política | Distancia media/ancla | Relación con esta | Licencia |
|---|---|---|---|
| DenRakEiw `microduck-git-pull-force-v19-169841158` | 169.77597 cm (Seed 1) | Modelo base | no disponible |
| jrubiosainz `microduck-tug-r806-21fea38e` | 169.23400 cm (Seed 2) | Modelo base | no disponible |
| alinalabaz `microduck-tug-rating-v205` | 170.02033 cm (Seed 3) | Modelo base | no disponible |
| alinalabaz `microduck-tug-rating-v157` | 170.31189 cm (base) → 170.76600 cm (remix) | Modelo base | no disponible |
| alinalabaz `microduck-tug-rating-v206` | 169.41016 cm (base) → 169.41016 cm (remix) | Modelo base | no disponible |
| **r1518 (esta versión)** | **169.841292 cm (media)** | Mezcla + búsqueda | no disponible |

## Limitaciones y advertencias

- **Solo simulación**: el propio autor indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe usarse en robots físicos.
- **Alcance funcional limitado**: es una política específica de la tarea Tug of War de Microduck Arena; no sirve para otras tareas ni entornos.
- **Licencias**: las fuentes declaran no tener licencia; no se relicencia su trabajo. Solo el trabajo de alexhegit es Apache-2.0 con texto incluido en el repositorio. Cualquier uso comercial debe revisar caso por caso las licencias de las fuentes y de la Arena.
- **Riesgo de sobreajuste a semillas**: los resultados están reportados para las semillas 1 a 5 de las rondas de puntuación; el rendimiento en otras semillas no está documentado.
- **Aporte marginal de la búsqueda**: en la Seed 5 la mejora es de 0.000006 cm y en tres de cinco semillas no hay cambios; el salto real proviene de las políticas base.
- **Sin documentación de arquitectura**: no se especifican parámetros, capas ni procedimiento de entrenamiento, lo que dificulta su reproducción.
- **Sesgos y alucinaciones**: no aplica al tratarse de una política de control; no obstante, no se ha auditado su comportamiento fuera del entorno simulado.
- **Verificación limitada a x86_64**: la evidencia se limita a dos ejecuciones en runner 5 con las versiones indicadas; no se ha probado en ARM u otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1518-db00bee9
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `DenRakEiw/microduck-git-pull-force-v19-169841158`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v19-169841158
- Modelo base `alinalabaz/microduck-tug-rating-v205`: https://huggingface.co/alinalabaz/microduck-tug-rating-v205
- Modelo base `alinalabaz/microduck-tug-rating-v157`: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Modelo base `alinalabaz/microduck-tug-rating-v206`: https://huggingface.co/alinalabaz/microduck-tug-rating-v206
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Recibo de replay en el repositorio: `x86-replay-receipt.json`
- Aviso de licencias en el repositorio: `NOTICE`
