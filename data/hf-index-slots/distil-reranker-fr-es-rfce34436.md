# hf-index-slots/distil-reranker-fr-es-rfce34436

## Resumen
`distil-reranker-fr-es-rfce34436` es un cross-encoder compacto para reordenamiento (reranking) de textos en frances y espanol, distribuido por el autor `hf-index-slots` bajo licencia Apache 2.0. Deriva por destilacion del modelo maestro `BAAI/bge-reranker-v2-m3` y esta pensado para puntuar pares consulta-documento en tareas de recuperacion de informacion, incluyendo pares entre idiomas (consulta en frances contra articulos en espanol y viceversa).

Con 14.138.881 parametros en formato safetensors, arquitectura tipo BERT de seis capas y un vocabulario WordPiece especifico frances/espanol, ocupa unos 0,1 GB en el repositorio, lo que lo hace desplegable en entornos con recursos muy limitados, incluso en CPU. Se integra con la libreria `sentence-transformers` mediante la clase `CrossEncoder` y es compatible con Text Embeddings Inference (TEI) y endpoints.

Su relevancia ahora es la de un reranker ligero y bilingue para pipelines de busqueda y RAG donde el coste por consulta y la latencia importan, validado inicialmente por acuerdo con el modelo maestro, con resultados publicados de destilacion sobre un conjunto reducido de 60 articulos y 120 consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder) de 6 capas transformer |
| Parametros totales | 14.138.881 |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | 384 tokens de entrada |
| Tipos de cuantizacion | No disponible (pesos en safetensors float; no se publican cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Frances (fr) y espanol (es), con soporte de pares cruzados entre ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Vocabulario | WordPiece frances/espanol de 8.192 tokens |
| Pipeline Hub | text-ranking |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento
El modelo es un cross-encoder de arquitectura BERT de seis capas transformer y 14.138.881 parametros, con un vocabulario WordPiece reducido a 8.192 tokens disenado para frances y espanol. Recibe un par consulta-documento concatenado (por ejemplo, consulta y titulo mas cuerpo del articulo) y devuelve una puntuacion de relevancia, en lugar de representaciones independientes como en un bi-encoder. La entrada esta limitada a 384 tokens, lo que acota el coste de atencion y favorece la latencia baja.

Se ha obtenido por destilacion del modelo maestro `BAAI/bge-reranker-v2-m3`, lo que implica que el modelo estudiante se entrena para reproducir el ordenamiento del maestro. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La model card no menciona innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el foco esta en la compactez y en la validacion por acuerdo con el maestro.

## Capacidades
- Reranking de pares consulta-documento con `CrossEncoder` de `sentence-transformers`.
- Romaneamiento bilingue frances-espanol, incluidos pares cruzados (consulta en un idioma, documento en el otro).
- Puntuacion y ordenamiento de candidatos en pipelines de busqueda y RAG.
- Integracion directa mediante `predict` con procesamiento por lotes (se ha medido con `batch_size=32`).
- Compatibilidad con Text Embeddings Inference (TEI) y despliegue mediante endpoints.
- No requiere codigo remoto personalizado para la carga de pesos.
- No dispone de generacion de texto, tool calling, vision ni modo de razonamiento explicito; su funcion es la puntuacion de relevancia.

## Casos de uso
- Reranking de resultados de un motor BM25: tras recuperar un top-k inicial de articulos o documentos, el modelo puntua cada par consulta-documento y reordena los candidatos. En la validacion publicada sobre 18 candidatos generados estilo BM25 obtuvo 0,8083 de acuerdo en top-1, lo que indica utilidad como segunda etapa en pipelines de recuperacion.
- Recuperacion de informacion bilingue en buscadores corporativos: permite que una consulta en frances encuentre articulos en espanol (o al reves) gracias a que el cross-encoder modela el par en conjunto; en la validacion se midio un acuerdo top-1 cruzado de 0,8214.
- Sistemas RAG con presupuesto de latencia ajustado: al ser un modelo de 14,1 millones de parametros y 384 tokens de contexto, se puede ejecutar en CPU (se midio 18,33 pares por segundo en dos hilos fijos) antes de pasar los documentos seleccionados a un modelo generativo.
- Ordenacion de catalogo y resultados de busqueda en aplicaciones moviles o edge: el tamano reducido (0,1 GB) permite despliegue local sin GPU y con baja huella de memoria.
- Segunda etapa de pipelines de busqueda en e-commerce o medios de habla francesa y espanola: filtrado y reordenacion de candidatos para mejorar la precision en el top-1 antes de mostrar resultados al usuario.
- Evaluacion comparativa de pipelines de recuperacion: como cross-encoder ligero y reproducible, permite medir la contribucion del reranking frente a un bi-encoder o a BM25 en conjuntos de validacion propios.
- Investigacion en destilacion y compresion de modelos de ranking: sirve como caso de estudio de compresion de un maestro de gran tamano a un estudiante de bajos recursos manteniendo el acuerdo de ordenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta una validacion local por acuerdo con el modelo maestro sobre una muestra de 60 articulos y 120 consultas:

| Metrica de validacion | Resultado |
|---|---|
| Acuerdo top-1 (todos los candidatos) | 0,8667 |
| nDCG@10 binario (todos los candidatos) | 0,9321 |
| Acuerdo top-1 (listas top-18 del maestro) | 0,8667 |
| nDCG@10 (listas top-18 del maestro) | 0,9340 |
| Acuerdo top-1 cruzado entre idiomas | 0,8214 |
| Acuerdo top-1 con 18 candidatos BM25 | 0,8083 |
| nDCG@10 con 18 candidatos BM25 | 0,9074 |
| Rendimiento en CPU (2 hilos, batch 32) | 18,33 pares/segundo |

Estas cifras miden acuerdo con el maestro y no rendimiento frente a etiquetas de relevancia de produccion, que no estan disponibles en la informacion proporcionada.

## Requisitos de hardware
- Parametros: 14,1 millones, lo que implica un peso aproximado de 56 MB en float32 y alrededor de 28 MB en float16, ademas de activaciones para lotes de 32 y secuencias de hasta 384 tokens.
- VRAM estimada: no disponible de forma oficial; por tamano de modelo, el requisito es inferior a 1 GB incluso en precision completa, y no necesita GPU para funcionar.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (por ejemplo, GTX 1650 o RTX 3050 en Adelante); tambien A100, H100 y RTX 4090 para maximizar el throughput en produccion.
- Cabe en cualquier GPU consumer, incluido hardware integrado con soporte SIMD y en CPU; no requiere GPU dedicada.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), Text Embeddings Inference (TEI), y endpoints compatibles por los tags del Hub.
- Latencia y throughput: en CPU con dos hilos fijos y `batch_size=32` se midieron 18,33 pares por segundo. No se publican mediciones en GPU.

## Comparativa con modelos similares
No hay un conjunto oficial de modelos comparables publicado en la informacion disponible. Se indica como referencia el modelo maestro declarado y una alternativa de categoria general:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Union a este modelo |
|---|---|---|---|---|---|---|
| distil-reranker-fr-es-rfce34436 | 14,1 M | 384 tokens | fr, es | Apache 2.0 | Hub, safetensors | Modelo analizado |
| BAAI/bge-reranker-v2-m3 (maestro declarado) | No disponible | No disponible | Multilingue | No disponible | Hub | Maestro de la destilacion; mayor tamano y mayor coste |
| Alternativas de reranking multilingue de la misma categoria | No disponible | No disponible | Varias | No disponible | Hub | No evaluadas en la informacion proporcionada |

La comparacion cuantitativa con alternativas no esta disponible; las unicas cifras publicadas son las mediciones de acuerdo con el maestro y la latencia en CPU.

## Limitaciones y advertencias
- Longitud de entrada limitada a 384 tokens: los documentos largos deben truncarse o dividirse en fragmentos, con riesgo de perder evidencia relevante.
- Vocabulario reducido (8.192 tokens) y entrenamiento orientado a frances y espanol: no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion: al ser un reranker no genera texto, pero puede producir ordenamientos erroneos por similitud superficial; los scores deben interpretarse como probabilidades relativas y no como etiquetas calibradas.
- Sesgos: no se documentan sesgos especificos; como modelo destilado del maestro, hereda los sesgos de este en la distribucion de datos.
- Validacion limitada: solo se aportan mediciones sobre 60 articulos y 120 consultas sin etiquetas de relevancia reales, por lo que se recomienda validar en el dominio propio antes de produccion.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia.
- Advertencia de produccion: el repositorio parece recien creado (descargas y likes en cero en el momento de la consulta); conviene revisar actualizaciones futuras y fijar la revision de pesos en despliegues.
- No se publican cuantizaciones GGUF u ONNX, por lo que el despliegue en entornos sin PyTorch puede requerir conversion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/hf-index-slots/distil-reranker-fr-es-rfce34436
- Modelo maestro declarado (no incluido en los resultados; referencia de la model card): `BAAI/bge-reranker-v2-m3`
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
