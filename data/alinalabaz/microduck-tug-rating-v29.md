# alinalabaz/microduck-tug-rating-v29

## Resumen

`alinalabaz/microduck-tug-rating-v29` es una política de control para robótica publicada en Hugging Face como un único fichero ONNX que mapea 61 observaciones de entrada a 14 acciones de salida. Forma parte del ecosistema Microduck y se presenta como entrada para la competición de Tug of War de la Microduck Arena, un entorno de simulación promovido por Pollen Robotics. No es un modelo de lenguaje: es un controlador entrenado para una tarea concreta de arrastre (tug) en simulación, y la propia model card advierte explícitamente de que no debe usarse como controlador de un robot real.

La política combina dos mecanismos: cinco "rating tapes" en lazo abierto, que reproducen secuencias de acciones grabadas para los cinco seeds de evaluación de rating, y una red neuronal de cuatro capas entrenada por refuerzo que actúa en el resto de combates, incluidos todos los de copa. La red procede de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`) y ha pasado por siete rondas de ajuste fino por RL del autor, con un cambio máximo en cualquier peso de 0,088 y un normalizador de observaciones sin tocar.

Su relevancia es acotada pero concreta: es un ejemplo de política compacta, exportada a ONNX y optimizada para una métrica de competición concreta, con una puntuación de rating de 169,006673 cm. El repositorio ocupa 0,0 GB, no tiene descargas ni "likes" en el momento de la consulta y se publicó el 26 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas (MLP de política) exportada a ONNX; incluye rama de reproducción de tapes en lazo abierto |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 61 observaciones por paso) |
| Tipos de cuantización | no disponible (los pesos se distribuyen en ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Relación con modelos base | `merge` sobre 17 modelos base listados en la model card |

## Arquitectura y entrenamiento

La política es una red de cuatro capas con normalización de observaciones, heredada de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bd`, cuyas capas ocultas y escala de observación provienen a su vez de `DenRakEiw/microduck-songkran-duck-tug14` en `b4d99d68`. El autor ejecutó siete rondas consecutivas de ajuste fino mediante aprendizaje por refuerzo contra el campo de la copa, con cambios pequeños en todos los pesos (máximo 0,088, típico 0,01) y sin modificar el normalizador. Sobre esa red se añade la lógica de detección de inicio de rating basada en los ángulos articulares de la pose inicial, que selecciona la tape correspondiente y la reproduce en lazo abierto indexada por la acción del paso anterior.

Las cinco rating tapes provienen de grabaciones de terceros y de búsqueda local del autor: seeds 1 y 2 de `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b`; seed 3 de `jrubiosainz/microduck-tug-r27-8ad6477d@09609730`; y seeds 4 y 5 de `DenRakEiw/microduck-git-pull-force-v17f-169006@27a21a7f`. La búsqueda local aportó mejoras de entre 0,00000 y 0,00084 cm. La métrica de rating es un número de 32 bits (posición del marcador cuando el pato de referencia cae al foso), por lo que los incrementos son discretos, del orden de 0,000006 cm.

## Capacidades

- Control de política para la tarea de Tug of War en el entorno de simulación Microduck Arena.
- Reproducción determinista de cinco tapes de rating en lazo abierto, activadas al reconocer la pose inicial del episode.
- Ejecución de la red de política en el resto de combates, incluidos todos los de copa, que arrancan desde un seed aleatorio secreto.
- Salida de 14 acciones por paso a partir de 61 observaciones.
- Ejecución vía ONNX, apta para entornos de inferencia ligeros.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Competición en Microduck Arena: la política se registra como entrada en la competición de Tug of War y se evalúa sobre los cinco seeds de rating y sobre los combates de copa, donde solo actúa la red.
- Investigación en RL aplicado a robótica de simulación: sirve como referencia reproducible de cómo evoluciona una política de cuatro capas tras siete rondas de ajuste fino con cambios acotados en los pesos.
- Estudio de métricas de puntuación discreta: el rating de 32 bits y sus pasos de 0,000006 cm permiten analizar hasta qué punto las mejoras de búsqueda local son detectables en la métrica.
- Integración en pipelines de inferencia ONNX: el formato permite desplegar la política en runtimes ONNX sin dependencias pesadas, útil para entornos de simulación o de evaluación automatizada.
- Comparación de estrategias de búsqueda: las tapes y los porcentajes de mejora registrados permiten comparar búsqueda local frente a ajuste por RL sobre la misma métrica.
- Reproducción de experimentos: la model card documenta el origen de cada tape y cada revisión de los modelos base, lo que facilita auditar y reproducir los resultados de rating.
- Aprendizaje sobre ecosistemas de modelos derivados: es un caso de estudio de fusión y remezcla encadenada entre varios autores (`DenRakEiw`, `jrubiosainz`, `rumezhak`, `alinalabaz`) sobre un mismo linaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el rating de la evaluación Tug of War:

| Métrica | Valor | Referencia comparada |
|---|---|---|
| Rating (cm) | 169,006673 | `tug-rating-v28` del mismo autor: 169,006584; `DenRakEiw/git-pull-force-v17f-169006`: 169,006659 |
| Rating por seed (cm) | seed 1: 169,05690; seed 2: 169,12675; seed 3: 168,82380; seed 4: 169,46824; seed 5: 168,55767 | no disponible |
| Mejora de búsqueda local sobre las tapes | entre +0,00000 y +0,00084 cm | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la red es un MLP de cuatro capas en ONNX, por lo que la huella de memoria será mínima, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles; no se documenta hardware de referencia. Por la naturaleza de la política (inferencia ONNX de pequeñas dimensiones) la ejecución en CPU es viable.
- GPU de consumo: cabe con holgura en cualquier GPU de consumo; se desconoce el modelo mínimo probado.
- Opciones de despliegue: runtime ONNX; la librería declarada es `microduck`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El repositorio no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v29` | Política ONNX (MLP de 4 capas + tapes) | 169,006673 | ONNX | no disponible | Este modelo |
| `alinalabaz/microduck-tug-rating-v28` | Política ONNX | 169,006584 | ONNX | no disponible | Red idéntica; rating ligeramente inferior |
| `DenRakEiw/microduck-git-pull-force-v17f-169006` | Política ONNX | 169,006659 | ONNX | no disponible | Origen de las tapes de seeds 4 y 5; líder en el momento de construcción |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política ONNX | no disponible | ONNX | no disponible | Origen de las tapes de seeds 1 y 2 (vía `git-pull-force-v17b`) |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX | no disponible | ONNX | no disponible | Punto de partida de la red de la copa |

## Limitaciones y advertencias

- Aviso explícito del autor: el modelo es solo para simulación y no es un controlador para un robot real.
- Solo está validado en la tarea y el entorno de Microduck Arena Tug of War; no hay evidencia de transferencia a otros dominios ni a hardware.
- Las ratings tapes son específicas de cada seed de rating; un combate de copa no las activa, por lo que el rendimiento en copa depende exclusivamente de la red.
- La métrica de rating tiene precisión limitada por un entero de 32 bits y pasos de 0,000006 cm, lo que reduce la resolución práctica de las mejoras.
- No se especifica licencia, lo que impide determinar si existe permiso para uso comercial o redistribución.
- El repositorio no tiene descargas ni "likes", y no se han publicado benchmarks ni especificaciones de hardware.
- Riesgo de alucinación, sesgos y cobertura idiomática no aplican al no tratarse de un modelo de lenguaje.
- Algunos pesos de las ratings tapes provienen de creaciones que el autor atribuye a terceros; la cadena de procedencia es larga y conviene verificarla en las model cards originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v29
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelos base citados: `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `DenRakEiw/microduck-songkran-duck-tug14`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `DenRakEiw/microduck-git-pull-force-v17f-169006`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-rating-h-27147739`, `jrubiosainz/microduck-tug-rating-r25-2066e92b`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `DenRakEiw/microduck-git-pull-force-rating-v3-169003`, `DenRakEiw/microduck-git-pull-force-rating-v4-169004`, `DenRakEiw/microduck-git-pull-force-v16-169004`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `DenRakEiw/microduck-git-pull-force-v17c-169006`, `DenRakEiw/microduck-git-pull-force-v17e-169006`
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
