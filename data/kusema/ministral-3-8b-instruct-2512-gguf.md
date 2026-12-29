# kusema/Ministral-3-8B-Instruct-2512-GGUF

## Resumen

Ministral-3-8B-Instruct-2512-GGUF es un espejo (mirror) sin modificaciones de la cuantizacion GGUF Q4_K_M del modelo Ministral 3 8B Instruct (version 2512) de Mistral AI, publicado por los autores de Kusema, una aplicacion de dictado para Windows. El repositorio no contiene un modelo nuevo ni un reentrenamiento: reproduce byte a byte el archivo original de `mistralai/Ministral-3-8B-Instruct-2512-GGUF` en la revision `0102285ad796bd99af90f58de616092e5630e970`, con el mismo tamano y SHA-256, para que la aplicacion pueda verificar la integridad tras cada descarga.

El modelo subyacente es un transformer denso de Mistral AI con 8.489.553.920 parametros en pesos completos (aproximadamente 8,5 mil millones), afinado para instrucciones y conversacion, con licencia Apache 2.0. Su interes practico reside en que el formato GGUF permite ejecutarlo en local con llama.cpp en equipos de consumo, sin GPU dedicada o con GPU de gama media, lo que lo hace apto para tareas de limpieza de dictado, resumenes de reuniones y preguntas y respuestas sobre documentos en escritorio.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y su propia model card recomienda usar la fuente original salvo que se necesite esta copia concreta. Los datos de arquitectura interna, contexto, cuantizaciones adicionales e idiomas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles; familia Ministral de Mistral AI) |
| Parametros totales | 8.489.553.920 (8,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 5,2 GB |
| Tamano del archivo Q4_K_M | 5.198.911.904 bytes (SHA-256 `33e7a72cf5e6e2cfc2f2847075acc013d68bba023e35310cef86b5cf8fdca761`) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512 |
| Revision del original | 0102285ad796bd99af90f58de616092e5630e970 |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo es un transformer de 8,49 mil millones de parametros de Mistral AI, afinado para instrucciones y conversacion (`pipeline_tag: text-generation`, conversacional). No se dispone de datos sobre numero de capas, dimension de atencion, mecanismos de atencion (GQA, sliding window), composicion del dataset de entrenamiento, numero de tokens vistos, ni sobre si se aplico RLHF, DPO u otra fase de alineamiento.

Tampoco se documentan innovaciones tecnicas especificas del checkpoint 2512. Lo unico verificable tecnicamente en este repositorio es la cuantizacion Q4_K_M, que comprime los pesos originales a aproximadamente 4,5-5 bits por parametro y da como resultado un archivo de 5,2 GB, apto para inferencia en CPU y GPU mediante llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct (el tag `conversational` aparece en el Hub).
- Limpieza de dictados, redaccion de notas de reunion y respuesta a preguntas, segun el caso de uso declarado por los autores del espejo (Kusema).
- Integracion con llama.cpp y compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, codigo, matematicas y vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se lista ningun idioma en los metadatos.

## Casos de uso

- Limpieza de texto dictado en escritorio: Kusema lo emplea para corregir transcripciones de voz antes de insertarlas en otras aplicaciones; el motor llama.cpp permite ejecutarlo en local con el archivo Q4_K_M de 5,2 GB. Es el uso para el que existe este espejo.
- Redaccion de actas de reunion: a partir de transcripciones, el modelo genera resumenes y listas de acciones en un flujo local, sin enviar datos a un servicio externo, algo relevante para reuniones confidenciales.
- Preguntas y respuestas sobre documentos en local: ejecutado con llama.cpp u Ollama en un portatil, evita costes de API en consultas frecuentes sobre notas personales o ficheros internos.
- Integracion en aplicaciones de escritorio con verificacion de integridad: el repositorio publica SHA-256 y bytes exactos, de modo que un instalador puede comprobar la descarga antes de ejecutar el modelo.
- Prototipado de chatbots fuera de linea: gracias a la licencia Apache 2.0 y al formato GGUF, permite desarrollar asistentes embebidos sin GPU, con despliegue en CPU.
- Evaluacion comparativa de cuantizaciones Q4_K_M: sirve como referencia fija (mismo SHA-256 que el original) para medir calidad y latencia de una cuantizacion de ~5 bits por parametro en hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del archivo Q4_K_M: alrededor de 5,5-6 GB considerando pesos (5,2 GB) mas cache KV y overhead; la cifra exacta depende de la longitud de contexto, que no se proporciona.
- GPU recomendadas: no disponibles en la informacion; por tamano, el archivo cabe en GPUs de consumo con 8 GB o mas de VRAM (p. ej., RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090), aunque estas compatibilidades no estan confirmadas por el autor.
- Ejecucion en CPU: viable con llama.cpp, el caso declarado por Kusema (aplicacion de dictado en Windows).
- Opciones de despliegue: llama.cpp (formato GGUF) y servidores compatibles con la API de OpenAI; vLLM, TGI u Ollama no se mencionan en la informacion.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 5,2 GB para el unico archivo GGUF presente en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark | Disponibilidad |
|---|---|---|---|---|---|---|
| kusema/Ministral-3-8B-Instruct-2512-GGUF | 8,49 B | no disponible | Apache 2.0 | GGUF (Q4_K_M) | no disponible | Espejo en HF, 0 descargas |
| mistralai/Ministral-3-8B-Instruct-2512 | 8,49 B | no disponible | Apache 2.0 | pesos originales | no disponible | Repositorio oficial de Mistral AI |
| mistralai/Ministral-3-8B-Instruct-2512-GGUF | 8,49 B | no disponible | Apache 2.0 | GGUF | no disponible | Repositorio oficial (fuente de este espejo) |

No se dispone de datos de otros modelos comparables (contexto, benchmarks,年下半年) en la informacion proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Es un espejo no oficial: los autores de Kusema no crearon ni entrenaron el modelo y no estan afiliados a Mistral AI; su model card recomienda usar la fuente original salvo que se necesite una copia verificada concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye ningun proceso de mantenimiento o actualizacion declarado; queda fijado a la revision `0102285ad796bd99af90f58de616092e5630e970`.
- Solo se ofrece una cuantizacion (Q4_K_M), con la perdida de calidad inherente a la compresion a ~4,5-5 bits por parametro frente a los pesos originales.
- Los datos de longitud de contexto, idiomas y benchmarks no estan disponibles, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas o idiomas distintos del ingles (no confirmado).
- Riesgo de alucinacion y sesgos: propios de un modelo de lenguaje de 8,5 B en modo instruct; la model card no documenta mitigaciones y los autores del espejo advierten que las salidas son borradores que el usuario debe revisar.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni politicas de uso aceptable en la informacion proporcionada.
- El modelo subyacente dejaria de recibir mejoras si no se actualiza manualmente la revision del original.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/kusema/Ministral-3-8B-Instruct-2512-GGUF
- Fuente original GGUF: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF/tree/0102285ad796bd99af90f58de616092e5630e970
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Aplicacion Kusema: https://github.com/neulinc/kusema
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
