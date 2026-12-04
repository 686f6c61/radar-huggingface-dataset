# itsmeterada/zwl-kp-enwiki-2m-400

## Resumen

zwl-kp-enwiki-2m-400 es un paquete de conocimiento (knowledge pack) publicado por el usuario itsmeterada en Hugging Face, no un modelo de lenguaje. Consiste en una seleccion de los 2 millones de articulos mas vistos de la Wikipedia en ingles durante octubre de 2026, de los que se extraen los primeros 400 caracteres del texto plano de cada articulo, junto con embeddings vectoriales precalculados. Esta pensado para alimentar la base de conocimiento offline (`local_knowledge`) de ZI Edge Intelligence, una herramienta de recuperacion documental local.

El paquete resuelve el problema de disponer de una base de conocimiento enciclopedica consultable sin conexion, con busqueda semantica multilingue: los embeddings se generan con intfloat/multilingual-e5-small (384 dimensiones, normalizados L2, en float16), de modo que preguntas en japones pueden recuperar articulos en ingles. El repositorio ocupa 2,3 GB y se distribuye bajo licencia CC BY-SA 4.0.

Es relevante para desarrolladores que construyen asistentes RAG en entornos con conectividad limitada o que necesitan una fuente de conocimiento generalista de bajo coste, preempaquetada y con formato documentado (manifest.json, passages.jsonl, offsets.u64, vectors.f16). No incluye pesos de red neuronal propios: el unico componente vectorial es la matriz de embeddings asociada a los pasajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de datos: pasajes de texto + embeddings densos (no es un modelo generativo) |
| Parametros totales | No aplica (no es un modelo neuronal); el modelo de embeddings usado es intfloat/multilingual-e5-small |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; cada pasaje contiene los primeros 400 caracteres del articulo |
| Tipos de cuantizacion | No aplica; los vectores se almacenan en float16 |
| Idiomas soportados | Texto en ingles (en); recuperacion multilingue via embeddings e5-small |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | manifest.json, passages.jsonl, offsets.u64, vectors.f16 (no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado con el sentido habitual. El paquete se construye a partir del volcado enwiki-20261101-pages-articles de Wikimedia. La seleccion cubre los 2.000.000 de articulos mas vistos en octubre de 2026 segun pageview_complete (solo agentes de usuario), excluyendo redirecciones, paginas de desambiguacion, la portada y articulos de menos de 120 caracteres. De cada articulo se extraen los primeros 400 caracteres de texto plano, con el marcado eliminado, y se ordenan por numero de visitas descendente.

La capa vectorial se genera con intfloat/multilingual-e5-small, un modelo de embeddings de 384 dimensiones; los vectores resultantes se normalizan en L2 y se almacenan en float16. El formato de almacenamiento esta documentado en docs/knowledge-pack-format.md e incluye un manifiesto, un fichero JSONL de pasajes, un indice de offsets en enteros de 64 bits y la matriz de vectores. No hay informacion sobre procesos de RLHF, DPO ni ajuste fino, porque no aplica a un paquete de datos.

## Capacidades

- Recuperacion semantica de pasajes enciclopedicos en ingles mediante similitud de embeddings.
- Busqueda multilingue: preguntas en otros idiomas, como japones, pueden recuperar articulos en ingles gracias al modelo e5-small.
- Consulta offline sin dependencia de red, integrada en la herramienta `local_knowledge` de ZI Edge Intelligence.
- Ordenacion por popularidad: los articulos mas visitados aparecen primero, lo que facilita priorizar resultados.
- Formato estructurado y documentado que permite indexacion directa y lectura por offsets.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente por si mismo.

## Casos de uso

- Asistente RAG offline: el paquete se carga como base documental y un LLM local genera respuestas citando los pasajes recuperados por similitud vectorial, util en entornos sin internet.
- Busqueda semantica en aplicaciones de escritorio: integracion del indice de embeddings en un cliente local para resolver consultas de cultura general con latencia baja y sin llamadas a API.
- Enriquecimiento de pipelines de recuperacion: uso de los pasajes como corpus de contexto en sistemas que ya dispongan de un generador, aprovechando el formato JSONL y el indice de offsets.
- Filtrado y deduplicacion de conocimiento: el orden por visitas y la exclusion de desambiguaciones facilitan construir listas de entidades populares para tareas de normalizacion.
- Evaluacion de sistemas de embeddings: el paquete sirve como banco de pruebas para medir recuperacion multilingue con e5-small sobre un corpus real y grande.
- Prototipado rapido de demos: al ser un artefacto de 2,3 GB con formato documentado, permite montar una demo de busqueda enciclopedica en pocas horas.
- Base para investigacion sobre sesgo de popularidad: al estar ordenado por visitas, permite analizar que temas dominan el conocimiento general disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 2,3 GB para el repositorio completo.
- VRAM: no requiere GPU para almacenar los datos; la matriz de vectores en float16 puede residir en RAM o en GPU segun el motor de busqueda elegido.
- GPU recomendadas: cualquiera con suficiente memoria para el indice si se usa busqueda vectorial acelerada (por ejemplo, RTX 3060 en adelante); tambien funciona en CPU.
- Cabe en GPU de consumo: si, el indice vectorial de 2 millones de vectores de 384 dimensiones en float16 ocupa del orden de 1,5 GB, por lo que cabe en GPUs de 8 GB o menos.
- Opciones de despliegue: el paquete no incluye servidor de inferencia; se integra en la herramienta `local_knowledge` de ZI Edge Intelligence o en motores propios que lean los ficheros JSONL, offsets y vectores (por ejemplo, FAISS, hnswlib o busqueda por producto interno con NumPy).
- Latencia y throughput: no disponibles; dependen del motor de recuperacion y del hardware.

## Comparativa con modelos similares

| Alternativa | Tipo | Tamano | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zwl-kp-enwiki-2m-400 | Paquete de conocimiento con embeddings | 2,3 GB | 2M articulos, primeros 400 caracteres | CC BY-SA 4.0 | Hugging Face |
| Volcado completo de Wikipedia en ingles | Corpus de texto | Decenas de GB | Todos los articulos, texto completo | CC BY-SA 4.0 | dumps.wikimedia.org |
| intfloat/multilingual-e5-small | Modelo de embeddings | Aproximadamente 118M parametros | No contiene corpus; genera vectores | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene los primeros 400 caracteres de cada articulo, por lo que la informacion es parcial y puede truncar datos clave.
- El texto esta unicamente en ingles; la recuperacion multilingue depende de la calidad del modelo e5-small y puede degradarse en idiomas poco representados.
- La seleccion por popularidad introduce sesgo hacia temas de actualidad y cultura popular en detrimento de temas tecnicos o cientificos menos visitados.
- No es un modelo generativo: no responde preguntas por si mismo, solo recupera pasajes.
- Riesgo de desactualizacion: corresponde al volcado de noviembre de 2026 y no se actualiza automaticamente.
- La licencia CC BY-SA 4.0 exige atribucion y compartir igual; el uso comercial es posible pero con obligaciones de atribucion a los autores de Wikipedia.
- No se han publicado evaluaciones de calidad de recuperacion ni tasas de exito, por lo que su rendimiento real en produccion es desconocido.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/itsmeterada/zwl-kp-enwiki-2m-400
- Volcado de Wikipedia en ingles: https://dumps.wikimedia.org/enwiki/20261101/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo de embeddings intfloat/multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
