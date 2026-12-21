# moteml/label-columns-91

## Resumen

label-columns-91 es un modelo especializado en anotación de tipos de columna (column type annotation) sobre tablas, desarrollado por moteml. Se trata de un ajuste fino de sentence-transformers/all-MiniLM-L12-v2 (45,5 millones de parámetros) que clasifica columnas de una tabla en uno de los 91 tipos schema.org originales del benchmark SOTAB V1, como `Product/name`, `price`, `DateTime`, `telephone` o `Photograph`.

El modelo resuelve el problema de asignar un tipo semántico a cada columna de una tabla web sin depender de cabeceras ni nombres de tabla: lee únicamente los valores de la columna y el contexto de la tabla completa. Su relevancia radica en que supera en 2,6 puntos de micro-F1 al mejor resultado publicado en el test completo de SOTAB V1 (ArcheType-LLAMA+, basado en LLaMA-7B), con un modelo tres órdenes de magnitud menor que se ejecuta en la CPU de un portátil.

Se distribuye en formato ONNX y mediante la librería `moteml`, con licencia Apache 2.0, lo que facilita su integración en pipelines de anotación de datos tabulares en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de sentence-transformers/all-MiniLM-L12-v2) |
| Parametros totales | 45,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX, orientada a CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria `moteml`) |

## Arquitectura y entrenamiento

El modelo parte de sentence-transformers/all-MiniLM-L12-v2, un transformer encoder de 12 capas y 45,5 millones de parámetros, y se ajusta para la tarea de clasificación de tipos de columna. La inferencia opera sobre los valores de las columnas y necesita la tabla completa como contexto, no una única columna aislada.

El entrenamiento se realizó exclusivamente sobre el split de entrenamiento de SOTAB (WDC Schema.org Table Annotation Benchmark, V1): 130.471 columnas en 46.790 tablas, con 91 tipos schema.org. Las etiquetas provienen del marcado schema.org de los propios sitios web, sin etiquetado generado por modelos de lenguaje. Los 16.840 registros de validación se mantuvieron fuera del entrenamiento (el pipeline completo obtuvo 90,91 en validación). No se usaron pesos de otros modelos label-columns ni datos de SOTAB V2. No se documenta en la información disponible si hubo fases de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Anotación de tipos de columna en tablas: asigna a cada columna uno de los 91 tipos schema.org de SOTAB V1.
- Clasificación basada solo en valores: no requiere cabeceras ni nombres de tabla.
- Procesamiento de la tabla completa como contexto para resolver columnas ambiguas.
- Ejecución en CPU mediante ONNX, sin necesidad de GPU.
- Integración con pandas y polars a través de `moteml.label_columns(df, types="schema.org-91")` (moteml 0.16+).
- Interfaz de línea de comandos: `moteml label columns table.csv --types schema.org-91`.
- Soporte de tool calling, agentes, visión, audio, razonamiento multi-paso o modo de pensamiento: no disponible (el modelo está orientado exclusivamente a la tarea de anotación de columnas).

## Casos de uso

- Enriquecimiento de catálogos de datos empresariales: dado un conjunto de tablas exportadas de bases de datos o hojas de cálculo, el modelo etiqueta cada columna con su tipo schema.org para poblar un catálogo con metadatos semánticos sin revisión manual.
- Integración de datos web en pipelines ETL: al ingerir tablas extraídas de la web, el modelo identifica columnas de precio, fecha, teléfono o nombre de producto y permite mapearlas automáticamente a un esquema destino.
- Preparación de datos para motores de búsqueda o recomendación: la anotación de tipos permite indexar columnas y construir filtros facetados sobre tablas heterogéneas.
- Validación de calidad de datos: detectar columnas cuyo tipo declarado no coincide con el tipo inferido a partir de los valores, como una columna etiquetada como precio que contiene fechas.
- Anotación masiva en servidores sin GPU: al ejecutarse en CPU con ONNX, el modelo es adecuado para procesar lotes de tablas en entornos de bajo coste o en el propio portátil de un analista.
- Investigación en anotación de tablas: como línea base reproducible (script `score.py` del dataset moteml/label-columns-bench) para comparar nuevos métodos sobre el test completo de SOTAB V1.
- Generación de esquemas schema.org para datos estructurados: a partir de tablas de producto, evento o negocio local, el modelo facilita la creación de marcado schema.org para SEO.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test completo de SOTAB CTA (V1, 91 tipos): 7.026 tablas y 15.040 columnas.

| Sistema | Micro-F1 | Weighted F1 | Notas |
|---|---|---|---|
| label-columns-91 | 88,57 | 88,42 | Modelo de 45,5 M parámetros, CPU |
| ArcheType-LLAMA+ | 85,97 | 85,97 | LLaMA-7B ajustado en SOTAB, con remapeo de etiquetas basado en reglas |
| DODUO | 84,82 | no disponible | Resultado publicado |
| TURL | 78,96 | no disponible | Resultado publicado |

Los resultados no están verificados por un tercero (`verified: false`). El autor indica que la evaluación se ejecutó una sola vez el 16 de diciembre de 2026, con la receta de label-columns sin cambios, y que la ventaja (2,60 y 2,45 puntos) es aproximadamente cuatro veces el rango del intervalo de confianza al 95 % del test (±0,6 puntos). En un conjunto distinto de SOTAB (24.275 tablas y 64.884 columnas etiquetadas, con un split no especificado en el artículo), REVEAL+ reporta 88,74 de micro-F1 (Ding, Sun, Shi, arXiv 2508.17203, 2025, tabla 3), un número no directamente comparable con el test completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU mediante ONNX (tamaño del repositorio: 0,2 GB).
- GPU recomendadas: no se requieren; cualquier GPU puede usarse, pero no es el escenario previsto.
- Cabe en consumer GPU: sí, con un consumo de memoria muy reducido (45,5 M de parámetros).
- Opciones de despliegue: librería `moteml` (Python y CLI), formato ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Micro-F1 en SOTAB V1 (test completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-columns-91 | 45,5 M | no disponible | 88,57 | Apache 2.0 | Hugging Face (ONNX, librería moteml) |
| ArcheType-LLAMA+ | 7 B (LLaMA-7B ajustado) | no disponible | 85,97 | no disponible en la información proporcionada | Publicación académica (PVLDB 17(9), 2024) |
| DODUO | no disponible | no disponible | 84,82 | no disponible | Publicación académica |
| TURL | no disponible | no disponible | 78,96 | no disponible | Publicación académica |

La comparativa muestra que label-columns-91 obtiene el mejor resultado publicado en el test completo de SOTAB V1 con un modelo de 45,5 M de parámetros, frente a sistemas basados en LLaMA-7B o modelos de representación tabular de mayor coste computacional.

## Limitaciones y advertencias

- Cobertura limitada a 91 tipos: solo los tipos schema.org usados en las tablas web de SOTAB (productos, eventos, negocios locales, recetas, ofertas de empleo, personas y sus propiedades). Columnas empresariales como cuentas contables o identificadores de proveedor no están entre ellos.
- Solo lee valores: no usa cabeceras ni nombres de tabla, por lo que columnas con valores ambiguos (números planos, códigos cortos) pueden recibir un tipo incorrecto aunque la cabecera lo aclarase.
- Convenciones de SOTAB V1: incluye tipos amplios como Text, Thing e Integer que V2 eliminó, y carece de los siete tipos de descripción de V2.
- Desequilibrio por frecuencia: los tipos comunes se predicen mucho mejor que los raros.
- Requiere la tabla completa como entrada, no una columna aislada.
- Solapamiento en el test: aproximadamente el 30 % de las columnas del test se solapan completamente con columnas de entrenamiento (según una tesis de la University of Alberta), lo que afecta a todos los sistemas evaluados en este test.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual (es un clasificador), pero sí existe riesgo de etiquetas incorrectas en columnas ambiguas.
- Licencia: Apache 2.0, permite uso comercial. Los datos de SOTAB no se redistribuyen y su página no declara licencia.
- Caveat para producción: los resultados no están verificados por terceros; conviene reproducirlos con el script de evaluación antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/label-columns-91
- Modelo base label-columns: https://huggingface.co/moteml/label-columns
- Dataset de evaluación: https://huggingface.co/datasets/moteml/label-columns-bench
- Modelo base MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Benchmark SOTAB: https://webdatacommons.org/structureddata/sotab/
- Referencia ArcheType: Feuer et al., PVLDB 17(9), 2024, tabla 3
- Referencia SOTAB: Korini, Peeters, Bizer, SemTab 2022, CEUR-WS Vol-3320
- Referencia REVEAL+: Ding, Sun, Shi, arXiv 2508.17203, 2025, tabla 3
