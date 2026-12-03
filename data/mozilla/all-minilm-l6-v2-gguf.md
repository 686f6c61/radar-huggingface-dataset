# Mozilla/all-MiniLM-L6-v2-GGUF

## Resumen

`Mozilla/all-MiniLM-L6-v2-GGUF` es una conversion al formato GGUF del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, publicada por Mozilla para su uso con llama.cpp. El modelo original, desarrollado por el equipo de sentence-transformers, transforma texto en vectores densos de 384 dimensiones mediante mean pooling y normalizacion L2, y esta pensado para busqueda semantica y calculo de similitud entre textos. La conversion la realizo el usuario infil00p manteniendo la licencia Apache-2.0 del original.

Se trata de un modelo encoder tipo BERT de 22.565.376 parametros, muy ligero (el repositorio completo ocupa 0,1 GB), lo que lo hace adecuado para entornos con recursos limitados, despliegues en CPU y aplicaciones de recuperacion de informacion a gran escala. La relevancia de esta version GGUF radica en que permite ejecutar el modelo con el ecosistema llama.cpp (llama-server, llama-embedding), sin depender de PyTorch ni de la libreria sentence-transformers, y con soporte de cuantizacion Q8_0 que reduce el tamano a la mitad.

El contexto maximo del modelo es de 512 tokens, aunque la version original de sentence-transformers trunca las entradas a 256 tokens. Esta diferencia es importante para reproducir exactamente los embeddings del modelo de referencia. El modelo solo esta entrenado y evaluado para ingles, aunque el tokenizador WordPiece procesa texto latino acentuado sin problemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM) |
| Parametros totales | 22.565.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en GGUF; 256 tokens en sentence-transformers (`max_seq_length`) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16: 46,2 MB; Q8_0: 25,3 MB) |
| Dimension del embedding | 384 |
| Pooling | Mean pooling (almacenado en metadatos GGUF), normalizacion L2 |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 (commit `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`) |
| Conversor | llama.cpp `convert_hf_to_gguf.py` @ `7adf160c4`, sin modificaciones |
| Fecha de conversion | 2026-11-19 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder de tipo BERT en su variante MiniLM, con 22,5 millones de parametros, disenado especificamente para generar embeddings de frases. La salida es un vector de 384 dimensiones obtenido mediante mean pooling sobre las representaciones de los tokens y posterior normalizacion L2, de modo que la similitud coseno equivale al producto escalar de los vectores. La model card de esta conversion no detalla los datos de entrenamiento ni el proceso de destilacion del modelo original; esa informacion corresponde a la model card de `sentence-transformers/all-MiniLM-L6-v2`, que es la fuente de referencia.

La conversion a GGUF se realizo con el script oficial `convert_hf_to_gguf.py` de llama.cpp sin modificaciones, generando dos variantes: F16, que reproduce fielmente el modelo original, y Q8_0, que ocupa aproximadamente la mitad con una perdida minima. Los metadatos del GGUF incluyen la configuracion de mean pooling, por lo que el flag `--pooling mean` es opcional en versiones recientes de llama.cpp. La model card documenta dos diferencias tecnicas relevantes frente al original: la longitud de entrada (el GGUF admite los 512 tokens completos y `llama-server` rechaza entradas mayores que el tamano de batch en lugar de truncarlas) y el tokenizador WordPiece de versiones antiguas de llama.cpp, que segmenta incorrectamente silabas Hangul, elimina signos de espaciado en escrituras indicas y del sudeste asiatico, y no convierte palabras de mas de 100 caracteres en `[UNK]` como hace el tokenizador de Hugging Face. Existe una correccion propuesta en el PR ggml-org/llama.cpp#32693.

## Capacidades

- Generacion de embeddings de frases y parrafos en 384 dimensiones, con mean pooling y normalizacion L2.
- Busqueda semantica y recuperacion de informacion mediante similitud coseno (equivalente a producto escalar tras la normalizacion).
- Calculo de similitud entre pares de textos para deduplicacion, clustering y deteccion de parafrasis.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de NLP posteriores.
- Ejecucion en llama.cpp mediante `llama-server` con endpoint compatible `/v1/embeddings` y mediante la herramienta de linea de comandos `llama-embedding`.
- Procesamiento de texto en ingles y de texto latino con acentos; el soporte de Hangul e idiomas indicos presenta diferencias respecto al original en versiones antiguas de llama.cpp.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones web: indexar documentos en una base vectorial usando los embeddings de 384 dimensiones y recuperar los mas similares a una consulta mediante producto escalar; el tamano reducido (25-46 MB) permite desplegar el modelo junto al servicio de busqueda sin infraestructura GPU dedicada.
- Motor de busqueda del historial del navegador: el modelo se evaluo precisamente sobre el dataset `Mozilla/history-search-retrieval` (2.537 consultas sobre 88.905 documentos), lo que lo hace idoneo para recuperar paginas visitadas a partir de descripciones semanticas.
- Deduplicacion y clustering de contenido: calcular embeddings de articulos, tickets o registros y agrupar por similitud coseno para eliminar duplicados o categorizar automaticamente; la naturaleza determinista del encoder y la fidelidad del F16 frente al fp32 (coseno 0,999998) garantizan resultados estables.
- Sistemas de recomendacion basados en contenido: representar items y preferencias del usuario como vectores y ordenar candidatos por cercania semantica, con latencia baja al ejecutarse en CPU.
- Filtrado y moderacion de textos: comparar mensajes entrantes contra un conjunto de referencia de textos permitidos o problematicos mediante similitud de embeddings, integrado en un pipeline de preprocesamiento.
- Enriquecimiento de pipelines RAG ligeros: usar el modelo como recuperador en entornos sin GPU o embebidos, donde un modelo mayor no es viable, combinado con un LLM generador servido aparte.
- Procesamiento por lotes en CPU: gracias a las variantes F16 y Q8_0 y al soporte de llama.cpp, se pueden generar embeddings de grandes volumenes de documentos en servidores sin acelerador, con un coste de memoria de decenas de megabytes.

## Benchmarks y rendimiento

La model card incluye una evaluacion frente a la exportacion fp32 ONNX del modelo original (`Xenova/all-MiniLM-L6-v2`, `onnx/model.onnx`, mean pooling, L2-normalizado) sobre el split `base` del dataset `Mozilla/history-search-retrieval`: 2.537 consultas sobre 88.905 documentos, entradas truncadas a 100 tokens y con la correccion del tokenizador aplicada en llama.cpp.

| Archivo | Coseno vs fp32 (media / peor documento) | nDCG@15 (referencia fp32: 0,9340) | Solapamiento top-15 con fp32 |
|---|---|---|---|
| F16 | 0,999998 / 0,999993 | 0,9338 | 99,8% |
| Q8_0 | 0,999853 / 0,999649 | 0,9331 | 98,6% |

No se han publicado en la informacion disponible resultados de benchmarks estandar de embeddings (MTEB, BEIR u otros) para esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos formatos; F16 ocupa 46,2 MB de pesos y Q8_0 25,3 MB, por lo que la memoria necesaria es minima.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; el modelo no requiere A100, H100 ni RTX 4090, y funciona igualmente en CPU.
- Cabe en cualquier GPU de consumo, e incluso en entornos sin GPU; es un candidato natural para despliegue en CPU, contenedores ligeros y dispositivos con recursos limitados.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding --pooling mean -ub 512 -b 512`, o `llama-embedding` desde linea de comandos), y cualquier runtime compatible con GGUF. Tambien puede usarse el modelo original con sentence-transformers u ONNX Runtime si se prefiere el formato Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el tamano del modelo sugiere latencias muy bajas en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mozilla/all-MiniLM-L6-v2-GGUF | 22,5 M | 512 (GGUF) / 256 (original) | 384 | Apache-2.0 | GGUF | Conversion para llama.cpp; evaluado en history-search-retrieval |
| sentence-transformers/all-MiniLM-L6-v2 | 22,5 M | 256 | 384 | Apache-2.0 | safetensors, ONNX | Modelo original; requiere sentence-transformers o Transformers |
| Xenova/all-MiniLM-L6-v2 | 22,5 M | 256 | 384 | Apache-2.0 | ONNX | Exportacion ONNX usada como referencia fp32 en la evaluacion |

No se dispone en la informacion proporcionada de datos de rendimiento de otros modelos de embeddings comparables (por ejemplo, variantes de mayor tamano de la familia MiniLM o modelos multilingues); por tanto, la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: no esta entrenado para otros idiomas, y el tokenizador de versiones antiguas de llama.cpp degrada la tokenizacion de Hangul e idiomas indicos, por lo que los embeddings de esos textos diferiran de los del modelo original.
- Longitud de contexto limitada: 256 tokens en sentence-transformers y 512 en el GGUF; los textos mas largos deben truncarse o dividirse, y `llama-server` rechaza entradas que superan el batch size en lugar de truncarlas.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling o agentes.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la similitud semantica puede producir recuperaciones irrelevantes en dominios muy especializados o con vocabulario fuera de distribucion.
- La fidelidad frente al original depende de la version de llama.cpp: conversiones con revisiones distintas pueden diferir en metadatos y checksum aunque los pesos sean identicos, y la correccion del tokenizador debe estar presente en la build utilizada.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; debe conservarse el aviso de licencia y consultarse la model card del modelo original para los terminos completos.
- El modelo tiene un numero muy bajo de descargas (397) y likes (1), lo que sugiere poca validacion por parte de la comunidad; conviene verificar los checksums SHA-256 publicados antes de usarlo en produccion.
- Al ser una conversion de un modelo de 2021 aproximadamente, su calidad en benchmarks de embeddings modernos puede ser inferior a la de modelos mas recientes; no se aportan datos MTEB en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/all-MiniLM-L6-v2-GGUF
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Exportacion ONNX de referencia: https://huggingface.co/Xenova/all-MiniLM-L6-v2
- Dataset de evaluacion: https://huggingface.co/datasets/Mozilla/history-search-retrieval
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de correccion del tokenizador: https://github.com/ggml-org/llama.cpp/pull/32693
- Issue relacionada: https://github.com/ggml-org/llama.cpp/issues/32684
- Documentacion de sentence-transformers: https://www.sbert.net/
