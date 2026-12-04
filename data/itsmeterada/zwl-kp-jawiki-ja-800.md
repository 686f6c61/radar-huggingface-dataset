# itsmeterada/zwl-kp-jawiki-ja-800

## Resumen

zwl-kp-jawiki-ja-800 no es un modelo de lenguaje generativo, sino un paquete de conocimiento (knowledge pack) en formato de recuperacion semantica, publicado por el usuario itsmeterada bajo el identificador ZI Edge Intelligence. Contiene los primeros 800 caracteres del cuerpo de texto de 1.405.359 articulos de la Wikipedia en japones, extraidos del volcado jawiki-20261101, con el objetivo de servir como base de conocimiento offline para la herramienta `local_knowledge` de un sistema de inferencia en el borde.

El paquete combina el texto plano de los articulos con vectores de embedding de 384 dimensiones generados mediante intfloat/multilingual-e5-small, normalizados en L2 y almacenados en float16. La estructura se reparte en cuatro ficheros: `manifest.json`, `passages.jsonl`, `offsets.u64` y `vectors.f16`, descritos en la documentacion `docs/knowledge-pack-format.md` del propio autor. El repositorio ocupa 3,3 GB.

Su relevancia es practica: permite dotar a un asistente local de un corpus enciclopedico en japones sin depender de red, mediante busqueda por similitud vectorial sobre pasajes cortos. No incluye pesos de transformer, no genera texto y no se ejecuta como modelo en vLLM, llama.cpp ni Ollama; se consume como indice de recuperacion junto a un modelo de embeddings y un generador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de conocimiento con indice vectorial (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica, no es MoE) |
| Longitud de contexto | no disponible (pasajes truncados a 800 caracteres por articulo) |
| Tipos de cuantizacion | Vectores almacenados en float16; texto en UTF-8 sin cuantizar |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | manifest.json, passages.jsonl, offsets.u64, vectors.f16 |
| Modelo de embeddings | intfloat/multilingual-e5-small (384 dimensiones, L2 normalizado) |
| Numero de articulos | 1.405.359 |
| Tamano del repositorio | 3,3 GB |
| Fuente del corpus | jawiki-20261101-pages-articles (volcado de Wikimedia) |

## Arquitectura y entrenamiento

No existe entrenamiento de un transformer en este artefacto. El proceso de construccion parte del volcado jawiki-20261101-pages-articles, del que se eliminan redirecciones, paginas de desambiguacion y articulos demasiado cortos, quedando 1.405.359 entradas. De cada articulo se conservan los primeros 800 caracteres del cuerpo, con la notacion y los simbolos de wikitexto eliminados, y el resultado se serializa como pasajes en `passages.jsonl`.

Cada pasaje se vectoriza con intfloat/multilingual-e5-small, un modelo de embeddings de 384 dimensiones, y los vectores resultantes se normalizan en L2 y se guardan en float16 dentro de `vectors.f16`. El fichero `offsets.u64` actua como indice de desplazamientos para acceder a cada pasaje sin cargar el JSONL completo en memoria, y `manifest.json` describe la version, el modelo de embeddings y los parametros del paquete. La recuperacion se plantea como busqueda por similitud coseno (equivalente a producto escalar tras la normalizacion) sobre el conjunto de vectores.

## Capacidades

- Recuperacion semantica de pasajes enciclopedicos en japones mediante similitud vectorial.
- Busqueda offline sin dependencia de servicios externos ni de red.
- Acceso aleatorio a pasajes mediante el indice de offsets, apto para lectura parcial en memoria.
- Integracion como backend de la herramienta `local_knowledge` de ZI Edge Intelligence.
- Cobertura de 1.405.359 articulos de la Wikipedia japonesa en su seccion introductoria.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling por si mismo; es un componente consumido por herramientas externas.
- No dispone de modo thinking ni de capacidades de audio.
- Capacidad multilingue limitada al japones en el corpus; las consultas pueden plantearse en otros idiomas solo si el modelo de embeddings las alinea, algo no garantizado por el paquete.

## Casos de uso

- Asistente conversacional offline en japones: el sistema embebe la consulta del usuario con multilingual-e5-small, recupera los pasajes mas proximos del indice y los inyecta como contexto en un LLM generador local, aportando datos enciclopedicos sin conexion.
- Respuesta a preguntas factuales sobre cultura, geografia o historia de Japon: la recuperacion sobre 1,4 millones de articulos permite localizar la introduccion del articulo relevante y fundamentar la respuesta con texto de origen verificable.
- Desambiguacion de entidades en pipelines de NLP japones: dado un termino, la busqueda vectorial devuelve los articulos candidatos y sus primeras lineas, utiles para enlazar menciones a entidades de Wikipedia.
- Enriquecimiento de un RAG domestico de bajo consumo: al usar embeddings de 384 dimensiones en float16, el indice cabe en equipos modestos y se puede consultar en CPU, lo que lo hace adecuado para dispositivos de borde.
- Generacion de resumenes de contexto para agentes: los pasajes recuperados sirven como memoria externa de un agente que necesita conocimiento general sobre Japones sin entrenar ni ajustar un modelo.
- Filtrado y preprocesado de corpus para investigacion: el paquete permite muestrear rapidamente introducciones de articulos para tareas de clasificacion, topic modeling o evaluacion de sistemas de recuperacion en japones.
- Base para evaluaciones de retrieval: al estar el corpus y los embeddings fijados en un volcado concreto (jawiki-20261101), sirve como referencia reproducible en pruebas de recuperacion semantica en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 3,3 GB para el repositorio completo; el fichero `vectors.f16` concentra la mayor parte del peso y puede mapearse en memoria.
- Memoria RAM: la carga completa de los vectores en float16 requiere del orden de varios GB, proporcional al numero de pasajes y a 384 dimensiones; el acceso por offsets permite lecturas parciales sin cargar todo el JSONL.
- GPU: no requiere GPU para el almacenamiento; la generacion de embeddings de consulta con multilingual-e5-small puede ejecutarse en CPU o en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) con latencia de milisegundos por consulta.
- Cabe en equipos consumer: si, tanto en CPU como en GPU de gama media, siempre que se disponga de RAM o almacenamiento suficiente para el indice.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de transformer; el consumo se realiza mediante la herramienta `local_knowledge` del autor o mediante codigo propio que lea `manifest.json`, `offsets.u64` y `vectors.f16` y realice busqueda por producto escalar.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la implementacion de busqueda y del hardware.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zwl-kp-jawiki-ja-800 | Paquete de conocimiento con embeddings | 3,3 GB | 1.405.359 articulos ja, 800 caracteres | CC BY-SA 4.0 | Hugging Face |
| Volcado jawiki-20261101-pages-articles | Corpus bruto de Wikipedia | no disponible | Wikipedia japonesa completa | CC BY-SA 4.0 | dumps.wikimedia.org |
| intfloat/multilingual-e5-small | Modelo de embeddings | no disponible | Multilingue | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado con otros paquetes de conocimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene los primeros 800 caracteres de cada articulo: la informacion detallada, las secciones avanzadas y las referencias quedan fuera del paquete.
- Excluye redirecciones, paginas de desambiguacion y articulos demasiado cortos, por lo que ciertas consultas pueden no tener pasaje asociado.
- El corpus esta fijado al volcado jawiki-20261101; no se actualiza automaticamente y puede quedar desfasado respecto a la Wikipedia actual.
- La calidad de recuperacion depende del modelo de embeddings empleado; consultas en idiomas distintos del japones pueden degradar la precision.
- Riesgo de sesgo heredado del contenido de Wikipedia: cobertura desigual por temas y posibles sesgos editoriales de la comunidad.
- Riesgo de alucinacion si el generador que consume los pasajes no se limita al contexto recuperado; el paquete en si no genera texto.
- Licencia CC BY-SA 4.0: el uso comercial exige atribucion a los autores de Wikipedia y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- No es un modelo ejecutable: no puede cargarse en frameworks de inferencia de LLM y no ofrece generacion, razonamiento ni tool calling por si mismo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsmeterada/zwl-kp-jawiki-ja-800
- Volcado de Wikipedia japonesa: https://dumps.wikimedia.org/jawiki/20261101/
- Licencia CC BY-SA 4.0 (japones): https://creativecommons.org/licenses/by-sa/4.0/deed.ja
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
