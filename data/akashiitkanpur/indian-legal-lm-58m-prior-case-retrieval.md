# akashiitkanpur/indian-legal-lm-58m-prior-case-retrieval

## Resumen

Indian Legal LM 58M: Prior Case Retrieval es un modelo bi-encoder de 58,8 millones de parametros especializado en recuperacion de jurisprudencia previa (prior case retrieval) dentro del dominio del derecho indio. Lo desarrolla el equipo akashiitkanpur en el marco del capitulo CS781 del IIT Kanpur, y consiste en un ajuste fino del backbone `indian-legal-lm-58m` mediante LoRMA+ y entrenamiento contrastivo. Su proposito es, dado un fallo judicial indio como consulta, recuperar de un conjunto de candidatos los casos anteriores en los que se apoya.

El modelo convierte cada caso en un conjunto de vectores de fragmento (hasta 8 chunks de 512 tokens) y un vector de caso agregado, y ordena los candidatos por similitud. Su relevancia practica radica en que combina recuperacion densa con fusion BM25 para obtener un Micro-F1@7 de 0,3036 en el conjunto de test oficial, frente a 0,171 de BM25 en solitario, lo que lo situa como una linea base reproducible y ligera (entrenada en una unica Tesla T4 en unos 84 minutos) para tareas de recuperacion legal en contextos con recursos limitados.

El modelo se publica con licencia "other" (no estandar), solo en ingles y con la etiqueta `custom_code`, lo que exige `trust_remote_code=True` para su carga. No es un modelo generativo: su salida son puntuaciones de similitud entre consultas y candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder de 10 capas con atencion bidireccional (RMSNorm, RoPE, SwiGLU, multi-head attention, 576 hidden) mas proyeccion 576 -> 256 |
| Parametros totales | 58.847.040 (58,8M); incluye 2,05M de parametros LoRMA+ fusionados en los pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento, hasta 8 fragmentos por caso (maximo 4.096 tokens efectivos por caso); recorte previo a 32.000 caracteres |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en fp16/fp32; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso construido sobre el backbone `indian-legal-lm-58m`, un transformer de 10 capas y dimension oculta 576 con RMSNorm, RoPE, SwiGLU y atencion multi-cabeza. La particularidad es que la atencion es bidireccional: cada token ve el fragmento completo, algo que los modelos estilo Llama estandar no permiten. El pipeline de inferencia consta de cuatro pasos: (1) acortado de casos largos a 32.000 caracteres conservando 8 bloques de frases equiespaciados; (2) troceado en fragmentos de 512 tokens, reteniendo hasta 8 fragmentos distribuidos uniformemente incluidos el primero y el ultimo; (3) codificacion de cada fragmento con atencion bidireccional, mean-pooling, proyeccion a 256 dimensiones y normalizacion a norma unitaria; (4) calculo del vector de caso como media normalizada de los vectores de fragmento.

El entrenamiento se realizo sobre el conjunto de la fase 7 (PCR) de la competicion CS781: 827 casos de consulta y un pool de 4.320 candidatos, con el split oficial de desarrollo (118 consultas, 1.023 candidatos) usado para seleccion de modelo. Se aplico LoRMA+ (adaptacion low-rank multiplicativa, `W = (I + s·B·A)·W0`) con rango 16 y alpha 32 sobre las capas de atencion y feed-forward, manteniendo el backbone congelado y entrenando la proyeccion en su totalidad. La funcion de perdida fue InfoNCE con temperatura 0,05, donde el caso oro de cada consulta debia superar 3 negativos duros extraidos del top 30 de BM25 y al resto de casos del batch. Se uso AdamW (lr 5e-4 en adaptadores, 1e-3 en proyeccion), weight decay 0,01, warmup del 6 %, gradient clipping 1,0, batch de 4 consultas y 2.400 pares por epoca durante 6 epocas; el checkpoint publicado es el de la epoca 5 (mejor F1@7 en desarrollo). El entrenamiento completo se ejecuto en una Tesla T4 con precision mixta en unos 84 minutos.

## Capacidades

- Recuperacion de jurisprudencia previa: dado un fallo judicial indio, devuelve los casos anteriores mas similares de un pool de candidatos.
- Representacion de texto legal: genera embeddings de 256 dimensiones por fragmento y por caso, normalizados a norma unitaria.
- Puntuacion por similitud en dos modos: `maxsim` (recomendado; cada fragmento de consulta toma su mejor fragmento candidato y se promedian) y `doc` (coseno de vectores de caso, mas rapido pero menos preciso).
- Fusion con BM25: metodo `fuse` integrado que combina la puntuacion densa con BM25 estandarizado por consulta con peso alpha = 0,9.
- Manejo de documentos largos: acortado automatico de casos por encima de 32.000 caracteres y muestreo de hasta 8 fragmentos de 512 tokens.
- Entrada flexible: acepta cada caso como cadena (frases separadas por saltos de linea) o como lista de frases.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Busqueda de precedentes en despachos y juzgados: el modelo permite, dada una sentencia nueva, recuperar los casos previos citados o relacionados a partir de un pool indexado, gracias a la combinacion de similitud densa y BM25 que eleva el F1@7 a 0,3036 en test.
- Sistemas de investigacion juridica asistida: integrar el encoder en un buscador de jurisprudencia para sugerir un top-7 de casos candidatos que un abogado revisa manualmente, reduciendo el tiempo de busqueda en bases de sentencias indias.
- Construccion de bases vectoriales de sentencias: precomputar los vectores de caso de un corpus (el pool se codifica una vez y se reutiliza) para servir consultas en tiempo real con un indice de similitud.
- Filtrado previo en pipelines de analisis de litigios: clasificar y priorizar expedientes por similitud con un caso de referencia antes de pasar a etapas mas costosas de analisis o revision humana.
- Prototipado academico y benchmarks de recuperacion legal: servir como linea base ligera y reproducible (58,8M de parametros, entrenamiento en una T4) para comparar tecnicas de retrieval en el dominio juridico indio.
- Deteccion de citas implicitas: al recuperar los casos mas similares a una sentencia, el sistema puede señalar precedentes que el texto no cita explicitamente pero que comparten vocabulario y estructura argumental.
- Indexacion de archivos historicos: procesar colecciones de sentencias antiguas en ingles para crear un indice de recuperacion con requisitos de hardware modestos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test oficial Micro-F1@7 (con fusion BM25) | 0,3036 (P@7 0,3098, R@7 0,2976); posicion 71 de 96 |
| Test oficial Micro-F1@7 (solo denso) | 0,2747 |
| Dev Micro-F1@7 (maxsim + BM25) | 0,3191 |
| Dev Micro-F1@7 (maxsim) | 0,2879 |
| Dev Micro-F1@7 (coseno de vector de caso) | 0,2746 |
| Dev Micro-F1@7 (BM25 en solitario) | 0,171 |

F1@7 se calcula comparando el top-7 de candidatos de cada consulta con sus casos oro, agregado sobre todas las consultas. La verificacion del repo frente al entrenamiento original confirma que los tokens de los 1.141 casos de desarrollo coinciden con la cache de entrenamiento, que las puntuaciones de similitud coinciden con las matrices guardadas con un margen de 0,0005 (las guardadas estan en fp16) y que el F1@7 de desarrollo es identico al informe del entrenamiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 58,8M de parametros; en fp32 ocupa aproximadamente 235 MB y en fp16 unos 118 MB, mas el overhead de activaciones y del pool indexado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el propio entrenamiento se realizo en una Tesla T4. Para indexar pools de miles de casos se recomienda GPU (el autor indica que la codificacion en CPU tarda 1-2 segundos por caso).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para pools pequeños.
- Opciones de despliegue: transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y requiere codigo personalizado).
- Latencia y throughput: 1-2 segundos por caso en CPU; no se proporcionan cifras de latencia o throughput en GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna del propio benchmark, el sistema BM25 en solitario obtiene un F1@7 de 0,171 en desarrollo frente a 0,3191 del modelo con fusion, y el modelo denso sin fusion obtiene 0,2879. No hay comparativas publicadas frente a otros encoders legales (por ejemplo, modelos tipo Legal-BERT o embeddings juridicos generales) en la informacion disponible.

## Limitaciones y advertencias

- La mayoria de casos oro no se recuperan: con un F1@7 de aproximadamente 0,30, de cada 7 sugerencias solo unas 2 son casos oro. La salida debe tratarse como una lista inicial para revision humana.
- Solo soporta ingles; no cubre otros idiomas oficiales de la India ni textos en hindi u otras lenguas.
- El modelo es un encoder de recuperacion, no un generador: no produce respuestas, resumenes ni razonamiento textual.
- Requiere `trust_remote_code=True` por la atencion bidireccional personalizada, lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de usarlo en produccion.
- Licencia "other": no se especifican los terminos exactos de uso comercial; es necesario consultar el repositorio antes de desplegarlo en productos.
- El recorte a 32.000 caracteres y el muestreo de hasta 8 fragmentos de 512 tokens pueden perder informacion relevante en sentencias muy largas.
- El modelo se entreno con un conjunto pequeño (827 consultas y 4.320 candidatos) y su rendimiento en distribuciones distintas de las del benchmark CS781 no esta validado.
- Riesgo de sesgo derivado de los datos de entrenamiento y de la cobertura limitada del corpus legal indio utilizado.
- Si una consulta puede aparecer en su propio pool, debe asignarsele una puntuacion de `-inf` antes de ordenar para evitar autocoincidencias.

## Enlaces

- Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m-prior-case-retrieval
- Modelo base: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
