# adambuttrick/ror-set-point-matching-fast

## Resumen

ROR set point matching fast es un modelo especializado en enlazado de entidades (entity linking) que asigna cadenas de afiliación institucional a cero, uno o varios registros del Research Organization Registry (ROR), en su versión v2.14. Lo desarrolla adambuttrick y se distribuye bajo licencia MIT. No es un modelo generativo: es un pipeline de recuperación y ranking compuesto por un retriever, un modelo de conjuntos (set model) basado en embeddings multilingües, y un reviewer final que decide qué registros ROR se devuelven para cada cadena de entrada.

La variante "fast" se construye sobre los pesos de intfloat/multilingual-e5-base y jhu-clsp/mmBERT-base, y está pensada para maximizar el throughput en tareas de desambiguación de afiliaciones a gran escala. Según la model card, procesa 3.139 cadenas distintas por segundo en una NVIDIA H200, frente a las 623 del modelo completo en el mismo trabajo, lo que supone una aceleración de aproximadamente 5,03×. El precio de esa velocidad es una precisión ligeramente inferior en las cuatro pruebas publicadas.

El modelo resuelve un problema concreto y recurrente en bibliometría y ciencia de datos: normalizar afiliaciones institucionales heterogéneas (universidades, centros de investigación, hospitales) a identificadores ROR estables. Es relevante para pipelines de deduplicación, análisis de producción científica y enriquecimiento de metadatos, donde el volumen de cadenas hace inviable la revisión manual. El repositorio ocupa 1,8 GB y el índice de recuperación puede requerir más de 24 GB de memoria GPU al cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de recuperación y ranking: retriever, set model sobre embeddings multilingües (E5/mmBERT), scorer y reviewer; no es un transformer generativo único |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | multilingüe (heredado de multilingual-e5-base); lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (scorer.safetensors, reviewer.safetensors, router.safetensors) y artefactos del retriever y set model |

## Arquitectura y entrenamiento

El sistema combina varias etapas. Un retriever recupera 32 candidatos ROR para cada cadena de afiliación; un índice léxico añade hasta diez candidatos más. Un modelo pequeño (scorer) puntúa los candidatos usando características del retriever, de la cadena y de los registros. Después, un reviewer lee la cadena junto con cuatro candidatos si la segunda puntuación está por debajo de 0,1, u ocho en caso contrario; además incorpora cada candidato restante cuya primera puntuación sea al menos 0,5. El reviewer devuelve cada registro con una puntuación final de al menos 0,4377. Los pesos del set model se apoyan en intfloat/multilingual-e5-base y jhu-clsp/mmBERT-base.

El entrenamiento excluyó por texto normalizado los dos splits de validación y los cuatro de test, y también las etiquetas positivas de entrenamiento de 1.255 instituciones, manteniendo el registro completo disponible para búsqueda. Se entrenaron cinco matchers sobre distintos grupos de instituciones, cada uno puntuando filas de instituciones que no había visto como etiquetas positivas. La pasada final usó semilla 1363 y 9.395 cadenas: 7.516 ejemplos ordinarios y 1.879 ejemplos difíciles. El conjunto exacto está en el split `institution_replay` del dataset de entrenamiento.

## Capacidades

- Enlazado de cadenas de afiliación a cero, uno o varios identificadores ROR v2.14.
- Recuperación de candidatos mediante retriever denso más índice léxico.
- Ranking y revisión final con umbrales calibrados por reglas.
- Procesamiento multilingüe de afiliaciones, heredado de los modelos base.
- Salida en JSONL con el ID de entrada, los `ror_ids` seleccionados y sus puntuaciones `p`.
- Ejecución por lotes de alto throughput con workers léxicos paralelos.
- Verificación de integridad de pesos y registro contra `manifest.json`.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Normalización de afiliaciones en bases bibliográficas: procesar millones de cadenas de autores y resolverlas a ROR para construir índices institucionales consistentes, aprovechando el rendimiento de más de 3.000 cadenas por segundo en H200.
- Enriquecimiento de metadatos en repositorios: mapear las afiliaciones de registros DataCite y OpenAlex a ROR antes de agregaciones, con exact match superior al 91% en las pruebas publicadas.
- Deduplicación de instituciones: agrupar variantes de nombre de una misma organización a partir de los `ror_ids` devueltos, reduciendo entidades duplicadas en catálogos internos.
- Análisis de producción científica: calcular rankings y colaboraciones institucionales a partir de identificadores ROR estables en lugar de cadenas libres.
- Integración en pipelines ETL de editoriales: ejecutar el matcher como paso de un flujo por lotes con `uv run python -m ror_set_point.inference.match` y consumir la salida JSONL.
- Auditoría de calidad de datos: comparar las puntuaciones `p` con revisiones humanas para detectar afiliaciones ambiguas o mal formadas, dado que el modelo devuelve varios candidatos cuando corresponde.
- Procesamiento de afiliaciones en instituciones no vistas: usar el modelo en registros de organizaciones ausentes del entrenamiento, con una recall de enlace del 89,57% micro y 88,84% macro en el test de instituciones no vistas.

## Benchmarks y rendimiento

Resultados publicados en la model card (exact match mide respuestas completas; precision, recall y F1 cuentan enlaces individuales):

| Test | Cadenas | Exact match | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Affiliations | 1.947 | 91,53% | 96,28% | 93,79% | 95,02% |
| DataCite | 3.000 | 94,00% | 97,50% | 95,47% | 96,47% |
| OpenAlex sample | 40.000 | 91,13% | 95,80% | 93,88% | 94,83% |
| Unseen institutions | 1.957 | 84,31% | 94,63% | 87,37% | 90,85% |

En el test de instituciones no vistas, el modelo encontró 1.572 de 1.755 enlaces (89,57% micro recall, 88,84% macro recall). La pasada final de entrenamiento aumentó la precisión y redujo la recall en las cuatro pruebas; en el test de instituciones no vistas eliminó 11 enlaces incorrectos a un coste neto de diez enlaces correctos. En cuanto a velocidad, la model card reporta 3.139 cadenas distintas por segundo en H200 frente a 623 del modelo completo (aceleración 5,03×), y una comprobación de release con los archivos del repositorio midió 3.257 cadenas por segundo frente a 640 del modelo completo estricto (5,09×). Los tiempos incluyen recuperación, puntuación y salida JSON en memoria, y excluyen carga de modelo, indexación y acceso a disco.

## Requisitos de hardware

- VRAM: la carga del índice puede requerir más de 24 GB de memoria GPU según la model card.
- GPU probada: NVIDIA H200 para las mediciones de throughput publicadas.
- GPU consumer: no disponible; el requisito de memoria del índice hace improbable su ejecución en GPUs de consumo convencionales.
- Despliegue: paquete `ror-set-point-matching` instalado con `uv sync --extra gpu` en Linux con CUDA; ejecución mediante `python -m ror_set_point.inference.match`.
- Throughput: 3.139 cadenas por segundo en H200 (3.257 en la comprobación de release) con 21 workers léxicos.
- Latencia individual: no disponible.
- Almacenamiento: repositorio de 1,8 GB más el dataset de registros ROR descargado aparte.

## Comparativa con modelos similares

| Modelo | Enfoque | Throughput (H200) | Precisión | Licencia |
|---|---|---:|---|---|
| ror-set-point-matching-fast | Retriever + set model + reviewer | 3.139 cadenas/s | Inferior en las cuatro pruebas | MIT |
| ror-set-point-matching (completo, estricto) | Mismo pipeline, modelos de fases 3 y 4 | 623 cadenas/s | Superior en las cuatro pruebas | MIT |
| Otros enlazadores de afiliaciones a ROR | no disponible | no disponible | no disponible | no disponible |

La model card indica que el modelo fast tuvo menor precisión que el completo en las cuatro pruebas y remite a `evaluation/results.csv` para la comparación de los tres modelos por fuente y script. No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Menor precisión que el modelo completo en las cuatro pruebas publicadas; la pasada final de entrenamiento priorizó precisión a costa de recall.
- Las puntuaciones `p` provienen del reviewer y no deben interpretarse como probabilidades calibradas.
- Rendimiento más bajo en instituciones no vistas (exact match 84,31% frente a más del 91% en las otras pruebas).
- El índice puede superar los 24 GB de VRAM, lo que limita el despliegue en hardware modesto.
- Debe usarse el conjunto completo de archivos de la misma release; mezclar versiones puede romper la coherencia del pipeline.
- El modelo está acotado a ROR v2.14; cambios en el registro pueden requerir reconstruir el índice.
- No es un modelo generativo: no admite tool calling, agentes ni tareas fuera del enlazado de afiliaciones.
- Licencia MIT para los pesos E5 y mmBERT; los términos de las fuentes de datos se detallan en la model card del dataset.
- No se han publicado datos sobre sesgos lingüísticos o geográficos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/ror-set-point-matching-fast
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/adambuttrick/ror-set-point-matching-train-validation-test
- Repositorio del proyecto: https://github.com/adambuttrick/ror-set-point-matching
- Guía de entrenamiento: https://github.com/adambuttrick/ror-set-point-matching/blob/main/docs/training-5-fast.md
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
