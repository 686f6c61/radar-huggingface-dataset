# moteml/label-columns-dbpedia

## Resumen

`moteml/label-columns-dbpedia` es un modelo especializado en anotación de tipos de columna (column type annotation, CTA) sobre tablas web, desarrollado por el proyecto moteml. Su tarea consiste en asignar a cada columna de una tabla un tipo de la ontología DBpedia (por ejemplo `dbo:Person`, `dbo:Image` o `dbo:address`), un problema central en la integración y enriquecimiento de datos tabulares.

El modelo se obtiene mediante fine-tuning de `sentence-transformers/all-MiniLM-L12-v2` (un transformer de tipo encoder) y se distribuye en formato ONNX para ejecución en CPU. Con 38,6 millones de parámetros, está diseñado para funcionar en un portátil sin GPU, lo que lo hace adecuado para pipelines de anotación tabular a gran escala con coste de inferencia muy bajo.

Su relevancia actual radica en que, según el autor, alcanza 92,36 de micro-F1 en el conjunto de test de SemTab 2023 Round 2 SOTAB CTA con tipos DBpedia (279 tablas, 681 columnas), un resultado a la altura del mejor publicado (91,0 de TabEmb, basado en un Mistral-7B congelado más una red de grafos), pero con un modelo tres órdenes de magnitud menor y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `sentence-transformers/all-MiniLM-L12-v2`) |
| Parametros totales | 38,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; el autor indica ejecucion en CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria `moteml`) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L12-v2`, un encoder transformer compacto de 38,6 millones de parámetros, y se ajusta para la tarea de anotación de tipos de columna. La inferencia se realiza sobre la tabla completa (no sobre columnas aisladas), de modo que el modelo explota el contexto del conjunto de columnas para asignar tipos. La distribucion es en ONNX y se ejecuta en CPU mediante la libreria `moteml`.

El entrenamiento utiliza el split de entrenamiento de SOTAB V2 para SemTab 2023 (registro Zenodo 8422037, licencia CC BY 4.0): Round 2 CTA DBpedia train, con 85.561 columnas y 46 tipos. Las etiquetas provienen del marcado HTML de los propios sitios web, mapeadas a DBpedia por los autores de SOTAB, sin etiquetado generado por modelos de lenguaje. Se aplicó un único cambio sobre la receta de `label-columns`: las columnas de ficheros de imagen etiquetadas como Website en el marcado se reetiquetaron como Image (1.056 columnas). Los 731 registros de validación se mantuvieron fuera del entrenamiento (el pipeline completo obtuvo 91,9 en validación). No se dispone de información sobre uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Anotación de tipos de columna (CTA) sobre tablas: asigna a cada columna uno de los 46 tipos DBpedia definidos por SOTAB (personas, lugares, organizaciones, obras, productos, eventos y sus propiedades).
- Salida en URIs de DBpedia (`https://dbpedia.org/ontology/Image`), mostradas como `dbo:Image` en la interfaz de línea de comandos.
- Procesamiento de tablas completas: requiere el conjunto de la tabla como entrada, no columnas individuales.
- Integración con pandas y polars mediante `moteml.label_columns(df, types="dbpedia")` (moteml 0.16+) o con una lista de columnas.
- Ejecución en CPU sin GPU gracias al formato ONNX y al tamaño reducido del modelo.
- No se mencionan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo; el modelo es una herramienta de clasificación tabular específica.

## Casos de uso

- Enriquecimiento de catálogos de datos abiertos: anotar automáticamente las columnas de tablas publicadas en portales de datos para vincularlas a clases DBpedia, facilitando la búsqueda semántica y la federación de conjuntos de datos.
- Integración de datos tabulares en pipelines ETL: clasificar columnas de ficheros CSV procedentes de fuentes heterogéneas antes de aplicar esquemas de mapeo, reduciendo la intervención manual en la definición de transformaciones.
- Alineación de tablas web con la web de datos (web tables a knowledge graphs): identificar columnas de personas, lugares u organizaciones en tablas extraídas de páginas web para vincularlas con entidades de DBpedia.
- Anotación masiva en servidores sin GPU: al ejecutarse en CPU con 38,6 millones de parámetros, permite procesar miles de tablas en infraestructura convencional sin coste de aceleradores.
- Evaluación y benchmarking reproducible de CTA: el modelo y el script de puntuación asociados (`moteml/label-columns-bench`, `python score.py --types dbpedia`) sirven como referencia para comparar nuevos métodos sobre el conjunto SOTAB de SemTab 2023.
- Preprocesado para sistemas de pregunta-respuesta sobre tablas: etiquetar tipos de columna permite seleccionar qué columnas son numéricas, de direcciones o de entidades antes de construir índices o consultas.
- Limpieza y normalización de datos empresariales dentro del dominio cubierto: detectar columnas de imágenes, direcciones o páginas web en hojas de cálculo para aplicar validaciones o conversiones específicas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index):

| Conjunto de test | Metrica | label-columns-dbpedia | Mejor publicado | Otros comparables |
|---|---|---|---|---|
| SemTab 2023 Round 2, SOTAB CTA con tipos DBpedia (279 tablas, 681 columnas) | micro-F1 | 92,36 | 91,0 (TabEmb) | TorchicTab 89,72; REVEAL 86,1; Doduo 85,2 |

Notas del autor: la puntuación se obtuvo una sola vez, el 15 de diciembre de 2026, con reglas y número objetivo fijados antes de abrir el test. La ventaja de 1,36 puntos sobre TabEmb queda dentro del intervalo de confianza del 95 % del test (±2,0 puntos), por lo que debe leerse como "igual o por encima del mejor número publicado". TabEmb se entrenó sobre el mismo split (46 clases, 37.631 tablas de entrenamiento, 279 tablas de test). En validación (731 columnas), el pipeline completo obtuvo 91,9.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo está pensado para CPU (formato ONNX, 38,6 millones de parámetros, repositorio de 0,1 GB).
- GPU recomendadas: no son necesarias; el autor indica explícitamente ejecución en CPU de portátil.
- Cabe en cualquier equipo consumer: sí, en CPU sin requisitos especiales de memoria.
- Opciones de despliegue: librería `moteml` (Python, con soporte para pandas y polars) y su interfaz de línea de comandos `moteml label columns table.csv --types dbpedia`; el formato ONNX permite otros runtimes ONNX si se dispone de ellos, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / base | Enfoque | micro-F1 (SOTAB CTA DBpedia, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-columns-dbpedia | 38,6 M (MiniLM-L12-v2) | Encoder compacto en ONNX, CPU | 92,36 | Apache 2.0 | Hugging Face (moteml) |
| TabEmb | Mistral-7B congelado + red de grafos | LLM congelado + graph network | 91,0 | no disponible | publicado (arXiv 2604.18939) |
| TorchicTab | no disponible | no disponible | 89,72 | no disponible | publicado (SemTab 2023) |
| REVEAL | no disponible | no disponible | 86,1 | no disponible | publicado (SemTab 2023) |
| Doduo | no disponible | no disponible | 85,2 | no disponible | publicado (SemTab 2023) |

La comparativa se limita a los números publicados en SemTab 2023 y en el artículo de TabEmb citados por el autor; no se dispone de detalles de arquitectura, licencia ni disponibilidad de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Cobertura restringida a 46 tipos DBpedia: los tipos que SOTAB mapea desde tablas web (personas, lugares, organizaciones, obras, productos, eventos y sus propiedades). Columnas empresariales como cuentas contables o identificadores de proveedor no están entre ellos.
- Solo lee valores: no utiliza cabeceras ni nombres de tabla. Una columna de valores ambiguos (números planos, códigos cortos) puede recibir un tipo incorrecto aunque su cabecera lo aclarase.
- Convenciones de etiquetado de SOTAB: una columna de ficheros de imagen se etiqueta como Image y una dirección de página web como Website.
- Desequilibrio por frecuencia: los tipos comunes se predicen mucho mejor que los raros.
- Requiere la tabla completa como entrada; no está diseñado para clasificar una columna aislada.
- Entrenado solo con el split de entrenamiento; los 731 registros de validación quedaron fuera (pipeline completo: 91,9 en validación).
- El resultado de 92,36 micro-F1 no está verificado de forma independiente (`verified: false`) y la ventaja sobre TabEmb (1,36 puntos) cae dentro del margen de ±2,0 puntos del test.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de asignación errónea de tipos en columnas ambiguas.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos; el modelo base (`all-MiniLM-L12-v2`) también es Apache 2.0, y los datos de entrenamiento SOTAB V2 están bajo CC BY 4.0 (ver NOTICE).
- Idiomas soportados: no disponibles; el modelo opera sobre valores de tablas y no se documenta cobertura lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-columns-dbpedia
- Modelo relacionado (schema.org): https://huggingface.co/moteml/label-columns
- Dataset de evaluación: https://huggingface.co/datasets/moteml/label-columns-bench
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- SOTAB V2 para SemTab 2023 (Zenodo): https://zenodo.org/records/8422037
- Resultados de SemTab 2023: CEUR-WS Vol-3557
- Artículo de TabEmb: arXiv 2604.18939
