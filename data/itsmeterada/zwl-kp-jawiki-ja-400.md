# itsmeterada/zwl-kp-jawiki-ja-400

## Resumen

`zwl-kp-jawiki-ja-400` es un paquete de conocimiento (knowledge pack) en japones derivado de la Wikipedia japonesa, publicado por el usuario itsmeterada bajo el paraguas de ZI Edge Intelligence. No es un modelo de lenguaje generativo, sino un artefacto de recuperacion de informacion: un corpus de pasajes con embeddings precalculados pensado para alimentar la herramienta `local_knowledge` de un sistema de inteligencia en el borde (edge) que funciona sin conexion.

El paquete contiene los primeros 400 caracteres del cuerpo de 1.405.359 articulos de la Wikipedia japonesa, extraidos del volcado `jawiki-20261101-pages-articles`, excluyendo redirecciones, paginas de desambiguacion y articulos demasiado cortos. Los textos se almacenan en `passages.jsonl` y los vectores de busqueda semantica en `vectors.f16`, generados con el modelo de embeddings `intfloat/multilingual-e5-small` (384 dimensiones, normalizados en L2 y almacenados en float16).

Su relevancia es practica: permite montar un recuperador semantico sobre conocimiento enciclopedico en japones sin depender de red ni de una base de datos vectorial externa, con un tamano de repositorio de 2,4 GB. La licencia es CC BY-SA 4.0, heredada de la Wikipedia, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de conocimiento (corpus de pasajes + vectores de embeddings); no es un modelo generativo |
| Parametros totales | no disponible (no aplica; el unico componente neuronal es el modelo de embeddings `intfloat/multilingual-e5-small`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; cada pasaje se limita a los primeros 400 caracteres del articulo) |
| Tipos de cuantizacion | Vectores almacenados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `manifest.json`, `passages.jsonl`, `offsets.u64`, `vectors.f16` (especificado en `docs/knowledge-pack-format.md`) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo propio. Su construccion parte de un volcado de la Wikipedia japonesa (`jawiki-20261101-pages-articles`) del que se extraen 1.405.359 articulos, se descartan redirecciones, paginas de desambiguacion y articulos demasiado cortos, y se conservan los primeros 400 caracteres del cuerpo, con los simbolos eliminados. El resultado se serializa en `passages.jsonl` con un indice de offsets (`offsets.u64`) que permite acceso aleatorio a los pasajes.

La capa semantica se genera con `intfloat/multilingual-e5-small`, un modelo de embeddings de 384 dimensiones. Los vectores se normalizan en L2 y se almacenan en float16 en `vectors.f16`, de modo que la busqueda puede resolverse por similitud coseno sobre vectores ya calculados, sin necesidad de reindexar en tiempo de consulta. El paquete se disena como base de conocimiento offline para la herramienta `local_knowledge` de ZI Edge Intelligence.

## Capacidades

- Recuperacion semantica de pasajes enciclopedicos en japones mediante similitud vectorial sobre embeddings de 384 dimensiones.
- Busqueda por similitud coseno con vectores precalculados y normalizados en L2.
- Acceso aleatorio a pasajes mediante el indice de offsets, sin cargar el corpus completo en memoria.
- Funcionamiento completamente offline, orientado a despliegues en el borde sin conectividad.
- Cobertura de 1.405.359 articulos de la Wikipedia japonesa (solo introduccion de 400 caracteres por articulo).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni razonamiento multi-paso por si mismo: es un componente de recuperacion que debe combinarse con un modelo generativo.
- Capacidad multilingue limitada al japones en el corpus, aunque el modelo de embeddings subyacente es multilingue.

## Casos de uso

- Asistente offline en japones: el paquete actua como capa de recuperacion para que un LLM local responda con contexto enciclopedico verificado, sin salida a internet.
- Busqueda semantica en dispositivos sin red: util en entornos aislados (kioscos, dispositivos industriales, sistemas embebidos) donde se necesita consultar conocimiento general en japones.
- Enriquecimiento de prompts (RAG): recuperar los pasajes mas similares a la consulta del usuario e insertarlos como contexto antes de la generacion, reduciendo alucinaciones en temas enciclopedicos.
- Desambiguacion de entidades: dado un termino en japones, recuperar su definicion de introduccion para resolver referencias en pipelines de procesamiento de lenguaje natural.
- Filtrado y clasificacion de documentos: usar los embeddings para agrupar o etiquetar textos japoneses por similitud con pasajes de referencia.
- Prototipado rapido de sistemas de preguntas y respuestas: al incluir vectores ya calculados, se evita el coste de indexar 1,4 millones de articulos en cada iteracion.
- Base para evaluacion de recuperadores: corpus de referencia para medir la calidad de distintos modelos de embeddings sobre japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 2,4 GB; se recomienda ese espacio libre como minimo, mas margen para indices auxiliares.
- Memoria: los vectores en float16 para 1.405.359 pasajes de 384 dimensiones ocupan aproximadamente 1,08 GB (1.405.359 x 384 x 2 bytes); el resto corresponde a textos y metadatos. Un despliegue que mantenga los vectores en RAM requiere del orden de 1-2 GB adicionales al proceso.
- GPU: no es necesaria para la busqueda si los embeddings ya estan calculados; basta CPU. Solo se requiere GPU para recalcular embeddings de consultas con `intfloat/multilingual-e5-small`, tarea que cabe en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) e incluso en CPU con latencias aceptables.
- Cabe en GPU consumer: si, aunque el caso tipico es CPU con los vectores precargados.
- Opciones de despliegue: lectura directa de `manifest.json`, `passages.jsonl`, `offsets.u64` y `vectors.f16` segun `docs/knowledge-pack-format.md`; busqueda por similitud coseno con NumPy, FAISS o hnswlib; integracion en la herramienta `local_knowledge` de ZI Edge Intelligence. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | zwl-kp-jawiki-ja-400 | Knowledge packs de Wikipedia en otros idiomas (genericos) | Base vectorial construida a partir de un dump propio |
|---|---|---|---|
| Tipo | Corpus + embeddings precalculados | Corpus + embeddings precalculados | Corpus + embeddings a medida |
| Idioma | Japones | Segun el pack | Configurable |
| Volumen | 1.405.359 articulos, 400 caracteres cada uno | Variable | Variable |
| Modelo de embeddings | intfloat/multilingual-e5-small (384 dim.) | Variable | A eleccion |
| Licencia | CC BY-SA 4.0 | Habitualmente CC BY-SA | Depende del dump de origen |
| Esfuerzo de despliegue | Bajo (artefacto listo para usar) | Bajo | Alto (requiere indexacion) |

No se dispone de datos de rendimiento comparativo entre este paquete y alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre los primeros 400 caracteres de cada articulo: no contiene el cuerpo completo, por lo que la recuperacion puede ser insuficiente para consultas detalladas.
- Corpus limitado al japones; no sirve para consultas en otros idiomas aunque el modelo de embeddings sea multilingue.
- No es un modelo generativo: no produce respuestas por si mismo, solo pasajes recuperables.
- Licencia CC BY-SA 4.0: impone atribucion y compartir igual; el uso comercial requiere revisar las obligaciones de la licencia y atribuir a los autores de la Wikipedia japonesa.
- Riesgo de sesgo y desactualizacion inherente a la Wikipedia y al volcado `jawiki-20261101`; los articulos pueden contener errores o sesgos editoriales.
- Sin datos de benchmarks ni evaluacion de calidad de recuperacion publicados; el rendimiento real depende del modelo de embeddings y de la consulta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se documentan pipelines de Hugging Face ni integraciones con frameworks de inferencia estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsmeterada/zwl-kp-jawiki-ja-400
- Volcado de Wikipedia japonesa de origen: https://dumps.wikimedia.org/jawiki/20261101/
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
- Formato del paquete: `docs/knowledge-pack-format.md` (incluido en el repositorio)
