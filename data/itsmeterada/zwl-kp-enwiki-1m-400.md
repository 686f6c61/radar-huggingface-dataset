# itsmeterada/zwl-kp-enwiki-1m-400

## Resumen

El repositorio `itsmeterada/zwl-kp-enwiki-1m-400` no es un modelo de lenguaje, sino un paquete de conocimiento (knowledge pack) diseñado para alimentar la base de conocimiento offline de la herramienta `local_knowledge` del sistema ZI Edge Intelligence. Contiene extractos de la Wikipedia en inglés correspondientes a los 1.000.000 de artículos más vistos durante octubre de 2026, con los primeros 400 caracteres del texto plano de cada artículo. El paquete está pensado para su uso como base de recuperación de información local, sin conexión a internet.

El pack se distribuye con embeddings precalculados mediante el modelo `intfloat/multilingual-e5-small` (384 dimensiones, normalizados L2 en float16), lo que permite que consultas en otros idiomas, como el japonés, encuentren artículos en inglés. El formato incluye un manifiesto, pasajes en JSONL, un índice de offsets y los vectores de embeddings, según la especificación documentada en el propio repositorio.

Por su naturaleza, este artefacto no genera texto ni razona: es un corpus indexado para búsqueda semántica y recuperación aumentada. Su relevancia radica en que permite desplegar una base de conocimiento enciclopédico de aproximadamente 1,1 GB en entornos con conectividad limitada, a coste de almacenamiento reducido y con licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es un corpus de recuperación (knowledge pack) con embeddings precalculados |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica; cada pasaje tiene 400 caracteres de texto) |
| Tipos de cuantizacion | no disponible (los vectores se almacenan en float16) |
| Idiomas soportados | inglés (contenido); recuperación multilingüe vía embeddings de multilingual-e5-small |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | manifest.json, passages.jsonl, offsets.u64, vectors.f16 |

## Arquitectura y entrenamiento

El paquete no emplea una arquitectura de red neuronal propia. Su componente computacional es el modelo de embeddings `intfloat/multilingual-e5-small`, de 384 dimensiones, que se usa para codificar cada pasaje y normalizar los vectores L2 en float16. La estructura del artefacto consta de cuatro ficheros: un manifiesto con metadatos, un JSONL con los pasajes, un índice de offsets de 64 bits para acceso directo y un fichero binario con los vectores.

La composición del corpus procede del volcado `enwiki-20261101-pages-articles` de Wikimedia. La selección se realizó sobre los 1.000.000 de artículos más vistos en octubre de 2026 según `pageview_complete`, filtrando únicamente agentes de usuario, y excluyendo redirecciones, páginas de desambiguación, la portada y artículos de menos de 120 caracteres. De cada artículo se conservan los primeros 400 caracteres del texto plano, sin marcado. No se documenta ningún proceso de entrenamiento, ajuste fino ni RLHF, ya que no se trata de un modelo entrenado.

## Capacidades

- Recuperación semántica de pasajes enciclopédicos en inglés mediante similitud de embeddings.
- Búsqueda multilingüe: consultas en otros idiomas (por ejemplo, japonés) pueden recuperar artículos en inglés gracias al modelo de embeddings multilingüe.
- Acceso offline: el paquete funciona sin conexión a internet, adecuado para entornos aislados.
- Indexación por popularidad: los artículos están ordenados de más a menos vistos, lo que permite priorizar resultados frecuentes.
- Acceso directo por offsets: el fichero `offsets.u64` permite localizar pasajes sin cargar todo el corpus en memoria.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento multi-paso por sí mismo; estas capacidades dependerían del sistema que consuma el pack.
- Cobertura limitada a los primeros 400 caracteres por artículo, por lo que no sirve para respuestas que requieran detalle extenso.

## Casos de uso

- Asistente de consulta enciclopédica offline: el pack se integra en la herramienta `local_knowledge` para responder preguntas generales sobre temas populares sin conexión, usando la recuperación semántica sobre los pasajes indexados.
- Despliegue en entornos con conectividad restringida: en instalaciones aisladas o de borde, el paquete de 1,1 GB proporciona una base de conocimiento básica sin depender de APIs externas.
- Enrutamiento y desambiguación de entidades: los primeros 400 caracteres de cada artículo suelen contener la definición inicial, útiles para identificar entidades y temas antes de derivar a fuentes más completas.
- Soporte multilingüe en buscadores internos: gracias a los embeddings de multilingual-e5-small, un usuario que consulte en otro idioma puede recuperar artículos en inglés, lo que facilita la búsqueda en equipos internacionales.
- Filtrado y priorización por popularidad: al estar ordenados por visitas, los resultados pueden priorizar temas de interés general, útil en sistemas de sugerencias o preguntas frecuentes.
- Prototipado rápido de pipelines RAG: el formato JSONL y los vectores precalculados permiten montar un sistema de recuperación aumentada en pocas horas, sin necesidad de generar embeddings propios.
- Evaluación de sistemas de recuperación: sirve como corpus de referencia para comparar estrategias de búsqueda semántica sobre un conjunto acotado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 1,1 GB para el repositorio completo (texto, offsets y vectores en float16).
- VRAM: no requiere GPU para la recuperación si los vectores se cargan en CPU; para búsquedas a gran escala puede residir en memoria RAM (del orden de 1 GB o menos, según el subconjunto cargado).
- GPU recomendadas: no aplica para el pack; el modelo de embeddings `multilingual-e5-small` puede ejecutarse en CPU o en GPUs de gama baja (por ejemplo, GTX 1650 o superiores) si se recalculan vectores.
- Cabe en cualquier equipo consumer: el corpus completo ocupa alrededor de 1 GB de disco y puede cargarse en memoria en equipos con 4 GB de RAM o más.
- Opciones de despliegue: la herramienta `local_knowledge` de ZI Edge Intelligence; también puede consumirse con scripts propios que lean `passages.jsonl` y `vectors.f16`, o integrarse en frameworks de recuperación como FAISS o hnswlib si se reindexan los vectores.
- Latencia y throughput: no disponibles; dependerán del índice y del hardware. Con búsqueda por fuerza bruta sobre 1 millón de vectores de 384 dimensiones en float16, la latencia esperada es del orden de milisegundos a decenas de milisegundos en CPU moderna.

## Comparativa con modelos similares

| Artefacto | Tipo | Cobertura | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| itsmeterada/zwl-kp-enwiki-1m-400 | Knowledge pack con embeddings | 1M artículos, primeros 400 caracteres | 1,1 GB | CC BY-SA 4.0 | Hugging Face |
| Volcado completo de Wikipedia en inglés | Corpus bruto | Todos los artículos, texto completo | Decenas de GB | CC BY-SA 4.0 | dumps.wikimedia.org |
| KILT / Wikipedia passage collections | Corpus para recuperación | Subconjunto de pasajes | Variable | CC BY-SA | Investigación |
| Índices FAISS precalculados sobre Wikipedia | Índice vectorial | Depende del conjunto | Variable | Según fuente | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas por sí mismo, solo recupera pasajes; cualquier respuesta final depende del sistema que lo consuma.
- Cobertura truncada: solo se conservan los primeros 400 caracteres de cada artículo, insuficiente para preguntas que requieran detalle, secciones específicas o datos posteriores a la introducción.
- Sesgo de popularidad: la selección por páginas vistas sobrerrepresenta temas de actualidad y cultura popular frente a temas técnicos o de nicho.
- Idioma: el contenido está únicamente en inglés; la recuperación multilingüe depende del modelo de embeddings, no de traducción del contenido.
- Riesgo de desactualización: corresponde al volcado de noviembre de 2026; no refleja cambios posteriores.
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero exige atribución y compartir bajo la misma licencia las obras derivadas; es necesario revisar las obligaciones de atribución a los autores de cada artículo.
- Calidad variable: los extractos provienen de texto plano sin marcado, por lo que pueden contener errores de limpieza o frases incompletas al truncar a 400 caracteres.
- Sin garantías de exactitud: al ser contenido enciclopédico, puede incluir errores o sesgos presentes en Wikipedia; no debe usarse como fuente única en dominios críticos.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/itsmeterada/zwl-kp-enwiki-1m-400
- Volcado de Wikipedia en inglés: https://dumps.wikimedia.org/enwiki/20261101/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Especificación del formato: docs/knowledge-pack-format.md (referenciada en la model card, no enlazada externamente)
