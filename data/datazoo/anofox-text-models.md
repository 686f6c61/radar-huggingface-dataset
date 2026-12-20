# datazoo/anofox-text-models

## Resumen

Anofox text models es un repositorio de datazoo que agrupa tres modelos de texto convertidos y empaquetados para su uso dentro de `anofox-tabular`, una extensión de análisis tabular sobre DuckDB. No es un modelo único, sino una colección de artefactos derivados de modelos upstream de terceros (IBM Granite, intfloat y Fastino) con pesos en formatos propios (`granite-f32-v1`, `e5-f32-v1`, `gliner2-q8-v1`), orientados a dos tareas concretas: generación de embeddings de texto y extracción de entidades nombradas.

El repositorio tiene un tamaño de 2,0 GB e incluye, para cada modelo, los pesos, el grafo de cómputo, el mapa de tensores, el tokenizador, la configuración, la licencia y la model card original del autor upstream. La licencia global es `other` con nombre `per-model-license`: cada modelo conserva la licencia de su autor original (Apache-2.0, MIT y Apache-2.0 respectivamente).

Su relevancia práctica radica en que permite ejecutar búsqueda semántica y extracción de entidades directamente sobre datos tabulares dentro de DuckDB, sin depender de un servicio externo de inferencia, con artefactos verificados por SHA-256 y tamaño en bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección de tres modelos: dos encoders de embeddings y un modelo de extracción de entidades tipo GLiNER) |
| Parametros totales | No disponible de forma agregada; el modelo `granite-embedding-278m-multilingual` indica 278M en su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32 (modelos de embedding) y q8 (modelo de extracción); formatos propios `granite-f32-v1`, `e5-f32-v1`, `gliner2-q8-v1` |
| Idiomas soportados | No disponible (el modelo `granite-embedding-278m-multilingual` es multilingüe según su nombre; `gliner2-multi-v1` también lo indica) |
| Licencia | `other` / `per-model-license`: Apache-2.0 (granite), MIT (multilingual-e5-small), Apache-2.0 (gliner2) |
| Formato de pesos | Formatos propios de anofox (`granite-f32-v1`, `e5-f32-v1`, `gliner2-q8-v1`), con grafo, mapa de tensores, tokenizador y config; tags del repo: onnx, ggml |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte y empaqueta modelos de terceros para `anofox-tabular`. Los tres componentes son:

- `granite-embedding-278m-multilingual` (tarea `embed`): modelo de embeddings de IBM Granite, 278M parámetros, multilingüe, licencia Apache-2.0.
- `multilingual-e5-small` (tarea `embed`): modelo de embeddings multilingüe de intfloat, licencia MIT.
- `gliner2-multi-v1` (tarea `extract`): modelo de extracción de entidades de Fastino, cuantizado a q8, licencia Apache-2.0.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste (RLHF/DPO) en la información proporcionada; esos detalles corresponden a las model cards upstream, que el repositorio incluye como `UPSTREAM_CARD.md` pero cuyo contenido no se ha facilitado. Los tags del repositorio mencionan onnx, ggml y duckdb, lo que sugiere artefactos de inferencia portables pensados para ejecutarse dentro del motor analítico DuckDB.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud (modelos `granite-embedding-278m-multilingual` y `multilingual-e5-small`).
- Extracción de entidades nombradas (NER) mediante `gliner2-multi-v1`, con pipeline `token-classification` y `entity-extraction`.
- Soporte multilingüe en los modelos cuyo nombre lo indica (`multilingual-e5-small`, `granite-embedding-278m-multilingual`, `gliner2-multi-v1`).
- Integración con DuckDB a través de `anofox-tabular` para operar sobre columnas de texto en tablas.
- Artefactos verificados por SHA-256 y tamaño en bytes para cada modelo.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica sobre tablas en DuckDB: usar los modelos de embeddings para vectorizar columnas de texto y recuperar registros por similitud semántica sin salir del motor analítico.
- Deduplicación y agrupación de registros: generar embeddings de nombres de clientes o productos y agrupar por distancia vectorial para detectar duplicados.
- Extracción de entidades en pipelines de datos: aplicar `gliner2-multi-v1` sobre columnas de texto libre para poblar columnas estructuradas con personas, organizaciones o lugares.
- Enriquecimiento de catálogos: vectorizar descripciones de productos para construir recomendaciones o búsqueda por lenguaje natural dentro de un almacén DuckDB.
- Anonimización o etiquetado previo: detectar entidades sensibles en textos tabulares antes de exportar datos.
- Clasificación y clustering exploratorio: usar los embeddings como características de entrada para modelos posteriores de clustering o clasificación sobre datos tabulares.
- Procesamiento local sin servicios externos: ejecutar embeddings y extracción de entidades en el mismo entorno donde residen los datos, evitando enviar texto a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 2,0 GB, que incluye los tres modelos y sus artefactos auxiliares.
- VRAM estimada: no disponible de forma explícita; los modelos de embedding en f32 de cientos de millones de parámetros requieren del orden de 1-2 GB de memoria cada uno, y el modelo de extracción en q8 es más ligero, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponibles; al tratarse de modelos pequeños de embedding y extracción, son compatibles con GPU de consumo, aunque no se especifica.
- Opciones de despliegue: integración con `anofox-tabular` sobre DuckDB; los tags mencionan onnx y ggml, pero no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anofox-text-models (colección) | No disponible (incluye 278M) | No disponible | Embeddings + extracción de entidades | Per-model-license (Apache-2.0, MIT) | Hugging Face, integrado en anofox-tabular |
| ibm-granite/granite-embedding-278m-multilingual | 278M | No disponible | Embeddings multilingües | Apache-2.0 | Hugging Face (upstream) |
| intfloat/multilingual-e5-small | No disponible | No disponible | Embeddings multilingües | MIT | Hugging Face (upstream) |
| fastino/gliner2-multi-v1 | No disponible | No disponible | Extracción de entidades | Apache-2.0 | Hugging Face (upstream) |

La comparativa relevante es con los propios modelos upstream: anofox-text-models no aporta pesos nuevos, sino conversiones a formatos propios para su uso en `anofox-tabular`. Para uso general fuera de DuckDB, los modelos upstream son la referencia directa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo embeddings y extracción de entidades.
- La licencia global es `other` con `per-model-license`; el uso comercial depende de la licencia de cada componente (Apache-2.0 y MIT en los tres casos listados), pero debe verificarse en cada `LICENSE` y `NOTICE` incluidos.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado en tareas de extracción y embeddings, pero posible en etiquetas de entidades), idiomas exactos soportados ni longitud de contexto.
- Los formatos de pesos son propios de anofox (`granite-f32-v1`, `e5-f32-v1`, `gliner2-q8-v1`), por lo que no son directamente cargables con librerías estándar sin usar `anofox-tabular`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación comunitaria.
- La fecha de creación y actualización indicada es 2026-12-20, posterior a la fecha habitual de referencia; conviene verificar la vigencia de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/datazoo/anofox-text-models
- Licencia y model card del repositorio: https://huggingface.co/datazoo/anofox-text-models/blob/main/README.md
- Modelo upstream Granite: https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual
- Modelo upstream E5: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo upstream GLiNER2: https://huggingface.co/fastino/gliner2-multi-v1
