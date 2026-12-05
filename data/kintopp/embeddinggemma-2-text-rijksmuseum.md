# kintopp/embeddinggemma-2-text-rijksmuseum

## Resumen

embeddinggemma-2-text-rijksmuseum es una adaptacion del modelo de embeddings google/embeddinggemma-2, publicada por el usuario kintopp, que reduce el vocabulario del tokenizador BPE original (262.144 tokens) a 175.524, eliminando filas de la tabla de embeddings y las entradas correspondientes del tokenizador. Todos los demas pesos permanecen intactos. El objetivo es servir como codificador de consultas de texto del servidor MCP+ del Rijksmuseum, un caso de uso muy concreto de recuperacion de informacion sobre un corpus de obras de arte.

El modelo se distribuye en formato ONNX cuantizado a q8 dentro de la libreria transformers.js, con un tamano de repositorio de 0,3 GB, lo que permite ejecutarlo en entornos JavaScript del lado del cliente o en Node.js sin depender de infraestructura GPU. La reduccion de vocabulario rebaja la memoria residente del tokenizador de aproximadamente 441 a 261 MB y la tabla de embeddings de 155 a 104 MB, una optimizacion relevante cuando el despliegue ocurre en navegador o en dispositivos con memoria limitada.

La relevancia del modelo es acotada: no es un modelo de proposito general, sino un artefacto derivado para un servidor concreto. Su utilidad principal es la compatibilidad garantizada con el modelo base para el texto que utiliza solo tokens conservados, lo que permite sustituir el codificador original sin recalcular los vectores del corpus ya indexado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding_gemma2), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (ONNX) |
| Idiomas soportados | Ingles, neerlandes, aleman, frances, espanol, italiano y polaco (30.000 palabras mas frecuentes); 19 idiomas adicionales con 3.000 palabras mas frecuentes (ruso, griego, arabe, hebreo, japones, chino, coreano, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado q8) |

## Arquitectura y entrenamiento

El modelo base google/embeddinggemma-2 es un encoder transformer orientado a la generacion de embeddings de frases, con cabecera de sentence embedding. Esta adaptacion no reentrena ni modifica los pesos del transformer: unicamente recorta la tabla de embeddings de tokens y el vocabulario del tokenizador BPE. El vocabulario pasa de 262.144 a 175.524 tokens (merges de 514.906 a 379.618).

Los criterios de conservacion de tokens son explicitos: se mantienen todos los tokens usados por el corpus del servidor (titulos de obras, descripciones, narrativas curatoriales, inscripciones, nombres de creadores y etiquetas de vocabulario), todos los tokens de un solo caracter y los 256 tokens de fallback de bytes, de modo que ninguna entrada se mapea a `<unk>`. Tambien se conservan los tokens de las 30.000 palabras mas frecuentes en siete idiomas y los de las 3.000 mas frecuentes en 19 idiomas adicionales, ademas de todos los tokens que consumen las merges de los tokens conservados. Una merge solo se mantiene si su resultado se conserva, garantizando que el texto tokenizado solo con tokens retenidos produce exactamente la misma tokenizacion y el mismo embedding que el modelo base.

La validacion reportada por el autor sobre el conjunto de prueba del servidor (54 consultas de benchmark, 15 consultas multilingues y 2.000 titulos del corpus) indica que todas las secuencias de tokens fueron identicas y que todos los vectores de consulta presentaron coseno 1.0000 respecto al modelo base. No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (feature-extraction, sentence-similarity).
- Codificacion de consultas de busqueda mediante prompts de tarea, por ejemplo `task: search result | query: `, heredados del modelo base.
- Compatibilidad vectorial con el modelo base para texto que solo emplea tokens conservados: los vectores son identicos (coseno 1.0000 en el conjunto de prueba del autor).
- Cobertura multilingue parcial: siete idiomas con vocabulario ampliado y diecinueve adicionales con cobertura reducida.
- Sin mapeo a `<unk>`: los 256 tokens de fallback de bytes y los tokens de un solo caracter estan conservados.
- Capacidad multimodal declarada en el grafo (imagen, audio y video) pero no funcional en la practica, ya que los identificadores de tokens multimedia quedan por encima del vocabulario recortado y nunca se activan.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica sobre el catalogo del Rijksmuseum: el modelo actua como codificador de consultas del servidor MCP+, generando embeddings que se comparan contra los vectores del corpus de obras de arte ya indexados, con compatibilidad garantizada respecto al modelo base.
- Despliegue en navegador o Node.js: al estar en ONNX q8 y ocupar 0,3 GB, puede ejecutarse con transformers.js del lado del cliente, reduciendo la memoria del tokenizador de 441 a 261 MB y la tabla de embeddings de 155 a 104 MB.
- Recuperacion multilingue de patrimonio cultural: las consultas en neerlandes, ingles, aleman, frances, espanol, italiano o polaco disponen de cobertura de vocabulario ampliada, adecuada para un publico internacional que consulta descripciones de obras.
- Deduplicacion y agrupacion de titulos y descripciones: la similitud coseno entre embeddings permite detectar registros duplicados o casi duplicados en catalogos con transcripciones e inscripciones heterogeneas.
- Sistemas de recomendacion de obras relacionadas: los embeddings de descripciones y narrativas curatoriales permiten calcular vecinos semanticos para sugerir piezas similares por tematica o periodo.
- Prototipado de bajo coste en entornos con recursos limitados: la cuantizacion q8 y el vocabulario reducido permiten iterar en maquinas sin GPU, manteniendo la fidelidad vectorial para el subconjunto de texto cubierto.
- Sustitucion directa del codificador base en pipelines existentes: si el texto de entrada solo usa tokens conservados, los vectores son identicos y no es necesario reindexar el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta una validacion de equivalencia sobre el conjunto de prueba del servidor: 54 consultas de benchmark, 15 consultas multilingues y 2.000 titulos del corpus, con secuencias de tokens identicas y coseno 1.0000 frente al modelo base en todos los vectores de consulta. No se proporcionan metricas de recuperacion como recall, MRR o nDCG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,3 GB en formato ONNX q8, por lo que la huella en memoria es reducida.
- Memoria del tokenizador en transformers.js: aproximadamente 261 MB (frente a 441 MB del modelo base); tabla de embeddings de aproximadamente 104 MB (frente a 155 MB).
- GPU recomendadas: no disponibles; el formato ONNX y la libreria transformers.js apuntan a ejecucion en CPU, navegador o entornos Node.js.
- Cabe en GPU consumer: si, dado el tamano reducido del artefacto, aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: transformers.js (libreria declarada), con carga mediante `AutoModel.from_pretrained(..., { dtype: "q8" })` y lectura de `sentence_embedding`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kintopp/embeddinggemma-2-text-rijksmuseum | no disponible | no disponible | ONNX q8 | Apache 2.0 | Vocabulario recortado a 175.524 tokens; compatible con el base para texto cubierto |
| google/embeddinggemma-2 | no disponible | no disponible | no disponible | no disponible | Modelo base; vocabulario de 262.144 tokens |
| onnx-community/embeddinggemma-2-ONNX | no disponible | no disponible | ONNX | no disponible | Exportacion ONNX del modelo base (revision daa72c5) |

No se dispone de datos de rendimiento comparado (benchmarks de recuperacion) para establecer diferencias cuantitativas entre estas variantes mas alla de la equivalencia vectorial reportada por el autor.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: disenado como codificador de consultas del servidor MCP+ del Rijksmuseum, no como modelo de embeddings generalista.
- Fidelidad vectorial condicionada: el texto que utiliza tokens descartados se divide en tokens conservados mas pequenos y produce un vector cercano pero no identico al del modelo base.
- Cobertura lexica limitada fuera del corpus y de los idiomas contemplados: palabras poco frecuentes en idiomas no incluidos pueden tokenizarse de forma distinta al modelo base.
- Capacidades multimedia no operativas: el grafo declara entradas de imagen, audio y video, pero los identificadores de tokens multimedia superan el vocabulario recortado y nunca se activan; debe cargarse en modo solo texto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la recuperacion puede devolver resultados poco relevantes si la consulta cae fuera de la distribucion cubierta.
- Sesgos: no documentados en la informacion disponible; heredables del modelo base y del corpus del Rijksmuseum.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2, cuya licencia no se detalla en la informacion proporcionada.
- Sin descargas ni likes registrados y creado en diciembre de 2026: artefacto muy reciente y sin validacion externa por parte de la comunidad.
- No se documentan requisitos de contexto maximo ni limites de longitud de secuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kintopp/embeddinggemma-2-text-rijksmuseum
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Exportacion ONNX de referencia: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Script de recorte de vocabulario: https://github.com/kintopp/rijksmuseum-mcp-plus/blob/main/scripts/trim-gemma-vocab.py
- Repositorio del servidor MCP+: https://github.com/kintopp/rijksmuseum-mcp-plus
- Libreria wordfreq: https://github.com/rspeer/wordfreq
