# BTX24/BTX24-Bilge-Embedding-1B-INT4-G64

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G64 es una version cuantizada a 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y empaquetado en formato INT4 por el usuario BTX24. El modelo resuelve el problema de generacion de representaciones vectoriales densas para busqueda semantica, similitud de textos, clasificacion y agrupamiento en turco, y su principal atractivo es la reduccion de tamano: el fichero de pesos ocupa 642,6 MiB frente a los 2.418,6 MiB de la version BF16 original, un 73,43 % menos.

La arquitectura es de tipo transformer encoder con cabecera de embedding, derivada del modelo base de 1B parametros. Cada texto se proyecta a un vector de 2048 dimensiones normalizado en L2. La cuantizacion agrupa cada fila de las matrices lineales en bloques de 64 pesos con una escala FP16 por grupo, y empaqueta dos codigos de 4 bits por byte.

Es relevante ahora porque permite desplegar un modelo de embeddings de calidad competitiva en entornos con poca memoria, manteniendo practicamente identicos los rankings de recuperacion respecto a la version INT8 y al original BF16 en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Bilge-embedding-1B), con runtime de cuantizacion INT4 personalizado |
| Parametros totales | 1.267.990.528 pesos cuantizados (113 capas lineales mas el modulo de embedding de palabras) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Limite de entrada por defecto de 384 tokens en el cargador, ajustable mediante `max_length`; el maximo del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | INT4 con grupos de 64 pesos y escala FP16 por grupo (dos codigos de 4 bits por byte) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors con runtime personalizado (`bilge_int4_runtime`, clase `Int4TextEncoder`) |
| Dimension del embedding | 2048, normalizado en L2 |
| Tamano del fichero de pesos | 642,6 MiB |
| Tareas soportadas | `query`, `document`, `sts`, `classification`, `clustering` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BILGEM-AI/Bilge-embedding-1B (revision `fe3d333f21dca7dc28d62bffc9d9a8660f2efd16`), un encoder transformer de aproximadamente 1B parametros orientado a embeddings en turco. La conversion se realizo directamente desde los pesos BF16 originales: se cuantizaron 113 capas lineales y el modulo de embedding de palabras, con un total de 1.267.990.528 pesos. Cada fila de matriz se divide en grupos de 64 pesos, se almacena una escala FP16 por grupo y se empaquetan dos valores de 4 bits por byte.

En inferencia, el cargador `Int4TextEncoder` descomprime las capas lineales a la precision de calculo cuando es necesario y, en la tabla de embeddings de palabras, solo expande las filas correspondientes a los tokens de entrada. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, ni si hubo fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el esquema de cuantizacion por grupos con escalas FP16 y el runtime ligero que evita expandir toda la tabla de embeddings.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones, normalizados en L2, para busqueda semantica y recuperacion de documentos.
- Codificacion asimetrica con tareas diferenciadas: `query` para consultas y `document` para pasajes, lo que mejora la recuperacion en escenarios de pregunta-respuesta.
- Similitud semantica simetrica mediante la tarea `sts`.
- Soporte de clasificacion de textos mediante la tarea `classification`.
- Soporte de agrupamiento (clustering) de textos mediante la tarea `clustering`.
- Capacidad multilingue limitada al turco; no se declaran otros idiomas.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo puramente de representacion.
- No incluye etiquetas think ni modos de pensamiento.

## Casos de uso

- Busqueda semantica en turco sobre corpus de documentacion: se codifican las consultas con `task="query"` y los fragmentos con `task="document"`, y se ordenan por similitud coseno. El modelo es adecuado por su ventana de 384 tokens, suficiente para pasajes cortos y fragmentos de FAQ.
- Atencion al cliente automatizada: el ejemplo publicado por el autor demuestra que distingue correctamente consultas sobre seguimiento de envios, restablecimiento de contrasenas, cambios de reunion e devoluciones, con margenes de separacion claros entre el primer y el segundo resultado.
- Motor de recuperacion para RAG en turco: al ocupar solo 642,6 MiB, puede convivir en la misma GPU que el modelo generador, reduciendo el coste total del pipeline de retrieval-augmented generation.
- Deduplicacion y agrupamiento de tickets de soporte: usando la tarea `clustering`, se agrupan incidencias con el mismo significado para priorizar y enrutar automaticamente.
- Clasificacion de textos en produccion: con la tarea `classification` se pueden etiquetar resenas, correos o mensajes entrantes en categorias predefinidas mediante un clasificador ligero sobre los embeddings.
- Despliegue en entornos con memoria limitada: el fichero de 642,6 MiB cabe en GPUs de consumo y en instancias CPU con RAM moderada, lo que permite ejecutar busqueda semantica en dispositivos edge o en contenedores pequenos.
- Sistemas de recomendacion basados en contenido: se codifican descripciones de productos y preferencias de usuario en el mismo espacio vectorial de 2048 dimensiones para calcular afinidad.

## Benchmarks y rendimiento

El autor publica una evaluacion de recuperacion sobre cuatro consultas en turco y cinco documentos, comparando la version INT4-G64 con INT8 y BF16. Las metricas comparan los vectores del mismo texto entre versiones (similitud coseno media) y la coincidencia del primer resultado.

| Version | Fichero de pesos | Coseno medio con el original (4 consultas) | Coseno medio con el original (5 documentos) | Mismo primer resultado | Documento esperado en primera posicion |
|---|---:|---:|---:|---:|---:|
| BF16 | 2.418,6 MiB | Referencia | Referencia | Referencia | 4/4 |
| INT8 | 1.211,4 MiB | 0,999782 | 0,999809 | 4/4 | 4/4 |
| INT4-G64 | 642,6 MiB | 0,976686 | 0,979425 | 4/4 | 4/4 |

Puntuaciones de similitud coseno entre consulta y documento recuperado:

| Consulta | Primer resultado | INT8 | INT4 | Segundo resultado | INT8 | INT4 |
|---|---|---:|---:|---|---:|---:|
| Kargom hala gelmedi, nerede? | Kargo takibi | 0,4598 | 0,4583 | Fatura | 0,3369 | 0,3260 |
| Hesabima giremiyorum, sifremi nasil yenilerim? | Parola yenileme | 0,5672 | 0,5714 | Toplanti | 0,1726 | 0,1735 |
| Toplanti yarina mi alindi? | Toplanti | 0,5548 | 0,5638 | Fatura | 0,1937 | 0,1821 |
| Satin aldigim urunu geri gondermek istiyorum. | Iade | 0,5709 | 0,5675 | Fatura | 0,4224 | 0,4446 |

En las cuatro consultas, INT4 e INT8 devolvieron los mismos dos primeros documentos. En la consulta de devolucion, el margen entre el primer y el segundo resultado se reduce de 0,1485 en INT8 a 0,1229 en INT4. El alcance de estos resultados es de cuatro consultas y cinco documentos; no se han publicado resultados de benchmarks estandar como MMLU, MTEB o similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 642,6 MiB; el runtime expande las capas lineales a la precision de calculo, por lo que el pico de memoria es superior al tamano en disco. El autor no midio el consumo pico de memoria ni la latencia en la ejecucion de referencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre deberia ser suficiente para el modelo cuantizado, aunque no se dispone de mediciones oficiales. Para lotes grandes conviene una GPU de datacenter (A100, H100, L40S) por ancho de banda de memoria.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060 y superiores), aunque el requisito exacto no esta medido.
- Opciones de despliegue: el paquete requiere el runtime propio `bilge_int4_runtime` con `transformers==4.57.1`, `torch`, `accelerate`, `safetensors` y `huggingface_hub`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en la informacion proporcionada. El cargador solo expande las filas del embedding de palabras presentes en la entrada, lo que reduce trabajo en secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G64 | ~1,27B (cuantizados INT4) | 384 tokens por defecto, ajustable | 2048 | Turco | bilge-community-1.0 | Hugging Face, runtime propio |
| BTX24-Bilge-Embedding-1B-INT8 | ~1,27B (INT8) | 384 tokens por defecto, ajustable | 2048 | Turco | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (BF16) | ~1,27B | No disponible | 2048 | Turco | bilge-community-1.0 | Hugging Face |
| Otros modelos de embeddings multilingues de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada, por lo que la comparativa se limita a las tres versiones del mismo modelo base.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; su uso en castellano u otros idiomas no esta soportado ni evaluado.
- La evaluacion publicada se limita a cuatro consultas y cinco documentos, un conjunto demasiado pequeno para extraer conclusiones robustas sobre calidad en produccion.
- La cuantizacion INT4 reduce la similitud coseno con el original a 0,9767 de media, y en la consulta de devolucion el margen entre el primer y el segundo resultado cae de 0,1485 a 0,1229, lo que puede aumentar la confusion en dominios con documentos muy proximos semanticamente.
- Riesgo de alucinacion no aplica en sentido estricto al ser un modelo de embeddings, pero si existe riesgo de recuperar documentos irrelevantes cuando la consulta queda fuera del dominio de entrenamiento.
- La licencia bilge-community-1.0 esta etiquetada como "other"; es necesario revisar el texto completo en el enlace de licencia antes de un uso comercial.
- El modelo requiere un runtime personalizado (`bilge_int4_runtime`) y una version concreta de transformers (4.57.1); no es compatible directamente con pipelines estandar de sentence-transformers ni con servidores de inferencia convencionales.
- No se han medido latencia ni pico de memoria, lo que impide garantizar acuerdos de nivel de servicio en produccion sin una evaluacion propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Version INT8 de BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT8
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64/blob/main/retrieval_results.json
- Fichero de licencia del repositorio: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G64/blob/main/LICENSE
