# devabuilds/forge-30.22B-E2

## Resumen

Forge 30.22B-E2 es un modelo de clasificación de texto y toma de decisiones tipadas desarrollado por devabuilds, publicado como adaptador de scoring sobre el checkpoint Forge 30.22B. Devuelve una distribución de probabilidad sobre un menú de opciones suministrado, un juicio binario sí/no o una puntuación según una rúbrica. El modelo tiene 30.218.525.952 parámetros lógicos e incluye las filas de respuesta y los factores sin fusionar.

La arquitectura se apoya en el modelo padre Torchcast Decision 31B (revisión fijada 9f59dd971a096d7082690a5cda5aa63561473fc9). El cargador elimina la capa 14 original y pliega actualizaciones LoRA de rango 16 promediadas en 15 proyecciones de los cuatro bloques finales. La longitud máxima de prompt es de 16.384 tokens, y el modelo lee los logits de opción en el último token de entrada. Está orientado a inglés y se publica bajo licencia Apache 2.0.

La relevancia de esta release radica en su política de serving E2: no se aplicó entrenamiento adicional, sino una política que eleva la mayoría binaria por debajo de 0,801 hasta 0,801 en su lado original, reduciendo las abstenciones a costa de aumentar la confianza aparente en decisiones ambiguas. La distribución sin proyectar se conserva en el campo `forecast`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Torchcast Decision 31B) con adaptador LoRA de rango 16 plegado en los cuatro bloques finales; capa 14 eliminada |
| Parametros totales | 30.218.525.952 lógicos (incluye filas de respuesta y factores sin fusionar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de prompt máximo |
| Tipos de cuantizacion | BF16 (no se documentan otras cuantizaciones) |
| Idiomas soportados | Inglés (en); cobertura multilingüe no verificada |
| Licencia | Apache 2.0 |
| Formato de pesos | No especificado explícitamente; el repositorio pesa 0,0 GB y requiere el padre fijado más un cargador offline propio |

## Arquitectura y entrenamiento

Forge 30.22B-E2 parte del checkpoint original Forge 30.22B y de su padre Torchcast Decision 31B. El cargador elimina la capa 14 del modelo original y pliega actualizaciones LoRA de rango 16, promediadas, en 15 proyecciones de los cuatro bloques finales. El modelo lee los logits de opción en el último token de entrada y devuelve una distribución sobre el menú de opciones proporcionado; el padre puede agrupar menús de más de 26 opciones. La longitud máxima de prompt es de 16.384 tokens, y los estados demasiado largos se acortan, lo que puede perder evidencia.

El entrenamiento se basa en DecisionBank (jgeuter/DecisionBank, revisión fbeee67758966fe78bfb008b28fc771924c0bc71) y en decisiones sintéticas. El subconjunto escrito es CC BY-SA 4.0. No se redistribuyen registros de entrenamiento ni de benchmark. La release E2 no aplica entrenamiento adicional: es una política de serving sobre el checkpoint existente. La política por defecto mueve una mayoría binaria por debajo de 0,801 hasta 0,801 en su lado original; los empates exactos quedan sin resolver. Para uso probabilístico se puede pasar `--forecast` o `load("../parent", commit=False)`. No se usa ningún identificador de benchmark para la predicción.

## Capacidades

- Clasificación de texto con distribución sobre un menú de opciones suministrado (choice).
- Juicio binario sí/no con regla de abstención configurable.
- Puntuación según rúbrica (score rubric).
- Decisiones tipadas (typed-decisions) mediante el adaptador de scoring.
- Integración con JevBench a través de `jevbench.adapters.conformance.check_adapter`.
- Soporte de menús amplios (el padre puede agrupar más de 26 opciones).
- Modo probabilístico opcional (`--forecast`) que preserva la distribución sin proyectar.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Enrutado de tickets de soporte: dado un estado textual y un menú de colas (facturación, envíos, etc.), el modelo devuelve una distribución sobre las opciones y permite asignar el ticket a la cola más probable; el modo `--forecast` conserva la incertidumbre para umbrales de escalado.
- Moderación binaria con abstención: para decidir si un contenido cumple o no una política, la regla de abstención en 0,801 evita forzar decisiones en casos ambiguos, y los empates exactos quedan sin resolver para revisión humana.
- Evaluación con rúbricas: puntuar respuestas o resúmenes según una rúbrica ordinal, contando la respuesta por su nivel más probable, útil en pipelines de control de calidad.
- Conformidad con JevBench: validar adaptadores y comparar predicciones sobre paneles archivados mediante `check_adapter` y `adapter.run(task)`, que devuelve una distribución nativa y el uso real de tokens de entrada.
- Clasificación de actualizaciones operativas: procesar estados como "The delivery was rescheduled to Friday" y decidir la cola o acción correspondiente en flujos de logística.
- Investigación en calibración de decisiones: el campo `forecast` y la política E2 permiten estudiar el efecto de la proyección de confianza sobre la calibración (Brier) en paneles como JevBench o English OpenDecisions.

## Benchmarks y rendimiento

Predicciones archivadas en A100 a partir de los mismos factores aprendidos, reprocesadas localmente con la política E2. La tabla mide acuerdo exacto con la etiqueta superior tras la regla de abstención binaria; las respuestas ordinales se cuentan por su nivel más probable. Ninguno de los recuentos representa inteligencia oficial, capacidad, resultado sellado ni ranking.

| Panel previamente inspeccionado | Original | E2 | Brier E2 |
|---|---:|---:|---:|
| JevBench público, 231 | 222 | 224 | 0,05787 |
| Subconjunto English OpenDecisions, 331 | 304 | 308 | 0,11187 |

Todas las filas se usaron durante el desarrollo o se inspeccionaron históricamente. El cambio principal es un menor número de abstenciones; no mejora la predicción superior subyacente y la calibración puede empeorar. La precisión en GPU, las versiones de dependencias y los kernels pueden afectar a los resultados. La cobertura más amplia de idiomas, imagen y vídeo no está verificada para este checkpoint.

## Requisitos de hardware

- VRAM estimada: el padre completo en BF16 requiere una GPU con 80 GB o más recomendada; el cargador dividido original necesita dos GPU CUDA de 40 GB cada una.
- GPU recomendadas: A100 80 GB (usada para las predicciones archivadas), H100 80 GB; dos A100 40 GB para el cargador dividido.
- GPU consumer: no cabe en GPU consumer de forma práctica con 30.218 millones de parámetros en BF16.
- Opciones de despliegue: cargador offline propio (`serve.py`) con Python 3.12 y PyTorch con CUDA; opción `--eager` para omitir la captura de CUDA graph; integración con JevBench mediante `from serve import load`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con alternativas de la misma categoría en la información proporcionada. El único punto de referencia documentado es el propio modelo padre Torchcast Decision 31B, del que este checkpoint deriva y del que requiere la revisión fijada 9f59dd971a096d7082690a5cda5aa63561473fc9.

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| Forge 30.22B-E2 | 30.218.525.952 lógicos | 16.384 tokens | Apache 2.0 | Este modelo |
| Torchcast Decision 31B | no disponible | no disponible | no disponible | Padre requerido (revisión fijada) |
| Forge 30.22B | no disponible | no disponible | no disponible | Checkpoint original del que deriva E2 |

## Limitaciones y advertencias

- La política E2 reduce abstenciones pero no mejora la predicción superior subyacente; la calibración puede empeorar y aumenta la confianza aparente en decisiones ambiguas.
- Los empates exactos en juicios binarios quedan sin resolver.
- Los estados que superan los 16.384 tokens se acortan, lo que puede perder evidencia.
- Todas las filas de los paneles de evaluación se usaron durante el desarrollo o se inspeccionaron históricamente; los resultados no son una evaluación ciega.
- La cobertura multilingüe, de imagen y de vídeo no está verificada; el modelo está orientado a inglés.
- Requiere el padre fijado Torchcast Decision 31B y revisar ambos repositorios antes de ejecutar código; el cargador verifica el manifiesto y los factores del padre.
- La precisión en GPU, las versiones de dependencias y los kernels pueden alterar los resultados.
- El subconjunto escrito de DecisionBank es CC BY-SA 4.0; el código y los factores son Apache 2.0. No se redistribuyen registros de entrenamiento ni de benchmark.
- No se implica respaldo de Torchcast AI ni de Google.
- No se documentan capacidades de generación libre, agentes, tool calling ni visión; el pipeline es text-classification.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devabuilds/forge-30.22B-E2
- Modelo padre Torchcast Decision 31B (revisión fijada): https://huggingface.co/torchcast-ai/torchcast-decision-31b/tree/9f59dd971a096d7082690a5cda5aa63561473fc9
- Checkpoint original Forge 30.22B: https://huggingface.co/devabuilds/forge-30.22B/tree/c350732dcdd4753596d275b9417b2a1e15ba6716
- Model card original de Forge 30.22B: https://huggingface.co/devabuilds/forge-30.22B/blob/c350732dcdd4753596d275b9417b2a1e15ba6716/README.md
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank/tree/fbeee67758966fe78bfb008b28fc771924c0bc71
- JevBench (adaptadores): https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/docs/ADAPTERS.md
