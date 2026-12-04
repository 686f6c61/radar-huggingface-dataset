# itsmeterada/zwl-kp-enwiki-1m-800

## Resumen

`zwl-kp-enwiki-1m-800` es un paquete de conocimiento (knowledge pack) publicado por el usuario itsmeterada en Hugging Face. No es un modelo de lenguaje: es un conjunto de datos estructurado que empaqueta el texto inicial de un millón de artículos de la Wikipedia en inglés, pensado para alimentar la base de conocimiento offline de la herramienta `local_knowledge` del sistema ZI Edge Intelligence. El repositorio ocupa aproximadamente 1,5 GB y se distribuye bajo licencia CC BY-SA 4.0.

El contenido procede del volcado `enwiki-20261101-pages-articles` de Wikimedia. La selección se hizo a partir del millón de artículos más vistos durante octubre de 2026, excluyendo redirecciones, páginas de desambiguación, la portada y artículos de menos de 120 caracteres. De cada artículo se conservan los primeros 800 caracteres de texto plano, sin marcado.

La pieza técnica más relevante es la inclusión de embeddings precalculados con `intfloat/multilingual-e5-small` (384 dimensiones, normalizados L2 en float16), lo que permite recuperación semántica multilingüe: una consulta en japonés puede localizar artículos en inglés. El paquete está pensado para despliegues sin conectividad, donde se necesita una base factual compacta y con búsqueda vectorial local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de datos, no modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (pasajes de 800 caracteres) |
| Tipos de cuantizacion | No aplica; vectores almacenados en float16 |
| Idiomas soportados | Ingles (contenido); recuperacion multilingue via modelo de embeddings |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `manifest.json`, `passages.jsonl`, `offsets.u64`, `vectors.f16` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un artefacto de datos derivado de un volcado de Wikipedia. El pipeline documentado consta de cuatro ficheros: un `manifest.json` con metadatos, un `passages.jsonl` con los pasajes de texto, un `offsets.u64` con índices de desplazamiento para acceso directo y un `vectors.f16` con los embeddings. La especificación del formato se remite a `docs/knowledge-pack-format.md`, no incluido en la información disponible.

Los embeddings se generaron con `intfloat/multilingual-e5-small`, un modelo de 384 dimensiones que produce vectores normalizados L2 almacenados en float16. Esta decisión reduce el espacio y acelera la búsqueda por similitud coseno. La ordenación de los pasajes es por número de visitas descendente, lo que permite truncar el paquete a los primeros N artículos sin perder los más consultados. No hay información sobre procesos de filtrado de calidad adicionales, deduplicación semántica ni validación de los embeddings.

## Capacidades

- Almacenamiento de hasta 1.000.000 de pasajes de texto en inglés de la Wikipedia.
- Recuperación semántica mediante embeddings de 384 dimensiones generados con `multilingual-e5-small`.
- Consultas multilingües: preguntas en japonés (y presumiblemente otros idiomas cubiertos por el modelo de embeddings) pueden recuperar artículos en inglés.
- Acceso indexado por offsets para lectura directa de pasajes sin cargar todo el fichero en memoria.
- Ordenación por popularidad para priorizar contenido de mayor demanda.
- Integración como base de conocimiento offline en la herramienta `local_knowledge` de ZI Edge Intelligence.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente por sí mismo.

## Casos de uso

- Asistente offline en dispositivos sin conectividad: el paquete se carga localmente y la herramienta `local_knowledge` resuelve consultas factuales sobre temas populares sin depender de internet.
- Recuperación aumentada (RAG) en inglés: se consulta el índice vectorial para recuperar pasajes de contexto que alimenten a un LLM generador, reduciendo alucinaciones en dominios cubiertos por la Wikipedia.
- Búsqueda multilingüe en aplicaciones de soporte: un usuario formula la pregunta en su idioma y el sistema recupera el artículo en inglés gracias a los embeddings multilingües de e5-small.
- Prototipado rápido de sistemas de preguntas y respuestas: el formato compacto (1,5 GB) permite montar un demo de QA factual en una máquina de desarrollo sin infraestructura pesada.
- Enriquecimiento de bases de datos internas: los pasajes y embeddings sirven como fuente de contexto para clasificación temática o etiquetado de documentos.
- Evaluación de pipelines de recuperación: al estar ordenado por popularidad y con offsets, es útil como corpus de referencia para medir recall y latencia de sistemas de búsqueda vectorial.
- Despliegue en edge computing: el tamaño contenido y el uso de float16 lo hacen viable en dispositivos con almacenamiento limitado y sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 1,5 GB para el repositorio completo.
- Memoria RAM: suficiente para cargar el índice de offsets y, opcionalmente, los vectores en memoria; el acceso por offsets permite lectura parcial sin cargar todo el corpus.
- GPU: no requiere GPU para la recuperación si se usa búsqueda por similitud sobre CPU; una GPU consumer (por ejemplo, RTX 3060 o superior) acelera la búsqueda vectorial a gran escala.
- Cabe en cualquier equipo de desarrollo convencional; no requiere A100 ni H100.
- Opciones de despliegue: la herramienta `local_knowledge` de ZI Edge Intelligence; alternativamente, cualquier motor de búsqueda vectorial (FAISS, hnswlib, Qdrant) que ingiera `vectors.f16` y `passages.jsonl`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Paquete | Contenido | Embeddings | Tamano | Licencia |
|---|---|---|---|---|
| zwl-kp-enwiki-1m-800 | 1M articulos, primeros 800 caracteres | e5-small, 384 dim, float16 | ~1,5 GB | CC BY-SA 4.0 |
| Volcado completo enwiki | Todos los articulos, texto completo | No incluidos | Decenas de GB | CC BY-SA 4.0 |
| KILT / Wikipedia passages | Pasajes de Wikipedia para retrieval | No incluidos por defecto | Variable | CC BY-SA 4.0 |

No se dispone de información sobre otros paquetes equivalentes del mismo autor ni sobre comparativas de rendimiento publicadas.

## Limitaciones y advertencias

- Solo cubre los primeros 800 caracteres de cada artículo: la información más allá de ese umbral no está disponible, lo que puede truncar secciones clave.
- Sesgo de selección por popularidad: los artículos menos vistos, aunque relevantes en nichos técnicos o científicos, quedan fuera.
- Contenido exclusivamente en inglés; la recuperación multilingüe depende de la calidad del modelo e5-small y puede degradarse en idiomas poco representados.
- Riesgo de desactualización: el volcado es de noviembre de 2026 y no se actualiza automáticamente.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual; su uso comercial es posible pero con obligaciones de licencia derivada.
- No es un modelo generativo: no produce respuestas por sí mismo, solo recupera pasajes.
- No se documentan procesos de filtrado de vandalismo, sesgos de contenido ni verificación factual de los artículos.
- El formato depende de `docs/knowledge-pack-format.md`, no incluido en la información disponible, lo que dificulta la integración fuera de ZI Edge Intelligence.

## Enlaces

- Hugging Face: https://huggingface.co/itsmeterada/zwl-kp-enwiki-1m-800
- Volcado de Wikipedia: https://dumps.wikimedia.org/enwiki/20261101/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
