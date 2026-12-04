# itsmeterada/zwl-kp-enwiki-2m-800

## Resumen

`zwl-kp-enwiki-2m-800` es un paquete de conocimiento (knowledge pack) publicado por el usuario itsmeterada en Hugging Face, no un modelo de lenguaje. Consiste en un volcado estructurado de la Wikipedia en ingles con los 2 millones de articulos mas visitados durante octubre de 2026, del que se extraen los primeros 800 caracteres de texto plano de cada entrada. Su proposito es servir como base de conocimiento offline para la herramienta `local_knowledge` de ZI Edge Intelligence, un sistema de recuperacion aumentada (RAG) pensado para funcionar sin conexion.

El paquete incluye embeddings precalculados con `intfloat/multilingual-e5-small` (384 dimensiones, normalizados L2, en float16), lo que permite que consultas en otros idiomas, como el japones, recuperen articulos en ingles mediante similitud coseno. El repositorio ocupa 2,9 GB y se distribuye bajo licencia CC BY-SA 4.0, la misma que el texto original de Wikipedia.

Es relevante para desarrolladores que necesiten una base factual de consulta local sin depender de APIs externas, con una huella de almacenamiento moderada y un formato binario optimizado para busqueda vectorial. No contiene pesos de red neuronal ni capacidad generativa: es exclusivamente un corpus indexado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de datos: corpus + embeddings precalculados) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (pasajes de 800 caracteres) |
| Tipos de cuantizacion | No aplica; vectores almacenados en float16 |
| Idiomas soportados | Ingles (contenido); recuperacion multilingue via embeddings e5-small |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `manifest.json`, `passages.jsonl`, `offsets.u64`, `vectors.f16` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un artefacto de datos construido a partir del volcado `enwiki-20261101-pages-articles` de Wikimedia. La seleccion cubre los 2 millones de articulos mas vistos en octubre de 2026 segun `pageview_complete` (solo agentes de usuario), excluyendo redirecciones, paginas de desambiguacion, la portada y articulos de menos de 120 caracteres. De cada articulo se conservan los primeros 800 caracteres de texto plano, con el marcado eliminado.

El indice vectorial se genera con `intfloat/multilingual-e5-small`, un modelo de embeddings de 384 dimensiones, con normalizacion L2 y almacenamiento en float16. El formato se compone de cuatro ficheros: `manifest.json` (metadatos), `passages.jsonl` (texto de los pasajes), `offsets.u64` (indices de desplazamiento para acceso aleatorio) y `vectors.f16` (matriz de embeddings). El orden de los pasajes es de mayor a menor numero de visitas. La documentacion del formato se referencia como `docs/knowledge-pack-format.md`.

## Capacidades

- Recuperacion de pasajes de Wikipedia en ingles mediante busqueda vectorial sobre 2 millones de articulos.
- Consultas multilingues: los embeddings de e5-small permiten que preguntas en otros idiomas recuperen articulos en ingles.
- Acceso aleatorio eficiente al texto gracias al fichero de offsets de 64 bits.
- Integracion con la herramienta `local_knowledge` de ZI Edge Intelligence para RAG offline.
- Cobertura factual amplia de temas populares (los mas consultados en octubre de 2026).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni modo thinking.

## Casos de uso

- Asistente offline de consulta factual: el sistema recupera el pasaje relevante del corpus y lo presenta o lo inyecta en un LLM local para responder sin conexion, apoyandose en los 800 caracteres iniciales de cada articulo.
- RAG en despliegues edge: al ocupar 2,9 GB y usar float16, el paquete cabe en dispositivos con almacenamiento limitado y permite busqueda vectorial local sin servicios externos.
- Busqueda multilingue sobre contenido ingles: un usuario que pregunte en japones obtiene articulos en ingles gracias a los embeddings de e5-small, util en herramientas de traduccion o estudio.
- Enriquecimiento de pipelines de agentes: el pack puede actuar como fuente de contexto para agentes que necesiten datos enciclopedicos verificables y con licencia compatible.
- Prototipado rapido de sistemas RAG: sirve como corpus de prueba con formato documentado y metadatos claros para validar recuperadores y rerankers.
- Educacion y divulgacion: permite construir demos de recuperacion de conocimiento sin depender de APIs de pago ni de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 2,9 GB para el repositorio completo; los vectores float16 de 2 millones de pasajes de 384 dimensiones ocupan aproximadamente 1,5 GB.
- VRAM: no requiere GPU para el almacenamiento; la busqueda vectorial puede ejecutarse en CPU con librerias como FAISS o hnswlib.
- GPU recomendadas: no aplica para el pack; si se usa e5-small para codificar consultas, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, el modelo de embeddings e5-small es ligero y el indice puede mantenerse en RAM.
- Opciones de despliegue: FAISS, hnswlib, Chroma, Qdrant o cualquier motor que acepte vectores float16; integracion con la herramienta `local_knowledge` de ZI Edge Intelligence.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Caracteristica | zwl-kp-enwiki-2m-800 | Wikipedia dump completo | KILT / Wikipedia passages |
|---|---|---|---|
| Tipo | Pack de conocimiento con embeddings | Volcado bruto | Benchmark/corpus de pasajes |
| Tamano | 2,9 GB | Decenas de GB | Variable |
| Cobertura | 2 M articulos, 800 caracteres | Todos los articulos, texto completo | Subconjunto de pasajes |
| Embeddings incluidos | Si (e5-small, 384 d) | No | No |
| Licencia | CC BY-SA 4.0 | CC BY-SA 4.0 | CC BY-SA 4.0 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene los primeros 800 caracteres de cada articulo, por lo que la informacion puede estar truncada y carecer de detalles o secciones posteriores.
- La seleccion se basa en popularidad de octubre de 2026, lo que sesga la cobertura hacia temas de actualidad y cultura popular frente a temas especializados.
- El contenido esta en ingles; la recuperacion multilingue depende de la calidad de los embeddings de e5-small y puede fallar en consultas muy especificas.
- Riesgo de desactualizacion: el volcado corresponde a noviembre de 2026 y no refleja cambios posteriores.
- Licencia CC BY-SA 4.0: el uso comercial exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar las obligaciones antes de integrarlo en productos.
- No es un modelo generativo: no responde preguntas por si mismo, solo recupera pasajes; requiere un LLM o logica adicional para sintetizar respuestas.
- Riesgo de alucinacion indirecta si el sistema que lo consume presenta pasajes recuperados como respuestas sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/itsmeterada/zwl-kp-enwiki-2m-800
- Volcado de Wikipedia: https://dumps.wikimedia.org/enwiki/20261101/
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
