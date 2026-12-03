# litert-community/hs-embed-1

## Resumen

hs-embed-1 en formato LiteRT es una conversión del modelo de embeddings multilingüe hindsight-ai/hs-embed-1, publicada por la comunidad litert-community, que lo empaqueta como archivos TFLite optimizados para ejecutarse en teléfonos Android mediante el runtime LiteRT (antes TensorFlow Lite). El modelo resuelve la tarea de sentence-similarity: convierte textos en vectores de 384 dimensiones que permiten búsqueda semántica, recuperación de documentos y comparación de similitud por coseno. Su relevancia radica en que traslada un embedder multilingüe completo al dispositivo, sin conexión y con latencias de milisegundos.

La conversión ofrece ventanas de contexto fijas de 64, 128, 256 y 512 tokens (frente a los 8.192 del modelo original) y dos variantes por ventana: una cuantizada a FP16 con embeddings en INT8 para CPU y GPU, y otra en FP16 para NPU. El repositorio ocupa 2,4 GB e incluye también el tokenizador. En un Snapdragon Galaxy S26, un texto de hasta 64 tokens se procesa en 2,2 ms en NPU, 2,7 ms en GPU a FP16 y 3,5 ms en CPU, con una desviación máxima de 0,002 respecto al modelo float32 del editor en los conjuntos JSTS, STS17 y JSQuAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedder de frases); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64, 128, 256 o 512 tokens segun el archivo; el modelo base admite 8.192 |
| Tipos de cuantizacion | FP16 + embeddings INT8 (`_fp16_int8emb`); FP16 (`_fp16`); compilacion ahead-of-time para SM8850 (`_fp16_sm8850`) |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT); incluye tokenizer.json |
| Dimension del embedding | 384 |
| Tamano de los archivos | 128,3-131,7 MB (CPU/GPU); 223,6-224,4 MB (NPU) |
| Runtime | ai-edge-litert 2.3.0, tokenizers 0.23.3, numpy 2.5.4 |
| Plataforma objetivo | Android 8.0 o superior (arm64) |

## Arquitectura y entrenamiento

El modelo base es un embedder de frases multilingüe de hindsight-ai que produce representaciones densas de 384 dimensiones. La model card de esta conversión no detalla la arquitectura interna (número de capas, dimensión oculta, cabezas de atención) ni los datos de entrenamiento del modelo original; esa información no está disponible en la documentación proporcionada. Lo que sí se documenta es el proceso de conversión: cada archivo define una ventana de tokens fija (64, 128, 256 o 512, contando los tokens de inicio y fin que añade el tokenizador) y expone una firma `serving_default` con entradas `input_ids` y `attention_mask` y salida `embedding`.

La innovación técnica principal es la compilación para aceleradores heterogéneos en el dispositivo. Las variantes `_fp16_int8emb` mantienen los pesos en FP16 pero almacenan los embeddings en INT8, reduciendo el tamaño a unos 128 MB para CPU y GPU. Las variantes `_fp16` están pensadas para la NPU y, en el caso del Snapdragon Galaxy S26, existe una versión precompilada para el chip SM8850 que reduce la primera carga de 1,2-3,5 s a 0,19-0,25 s. Las diferencias de similitud frente al modelo float32 del editor se mantienen por debajo de 0,002 en JSTS, STS17 y JSQuAD.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y busqueda por coseno.
- Recuperacion de documentos multilingue en ocho idiomas: ingles, espanol, frances, aleman, portugues, japones, coreano y chino.
- Ejecucion totalmente offline en el dispositivo, sin llamadas a servidor.
- Aceleracion por hardware: NPU, GPU (FP16) y CPU, con latencias de 2,2-3,5 ms por texto de 64 tokens.
- Integracion en aplicaciones Android mediante el runtime LiteRT y un tokenizador Hugging Face (tokenizers) empaquetado.
- Uso en equipos de escritorio (probado en macOS arm64) como referencia de validacion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.
- No dispone de vision ni audio.

## Casos de uso

- Busqueda semantica local en aplicaciones Android: la app de ejemplo `hs_embed_search` indexa notas del usuario y documentos de viaje en japones y responde a preguntas en ingles ejecutando los archivos L64 y L128 en la CPU del telefono, sin conexion.
- Clasificacion y deduplicacion de textos en el dispositivo: calcular embeddings de entradas de un formulario o de mensajes y agrupar por similitud de coseno antes de sincronizar con el servidor, reduciendo trafico y preservando privacidad.
- Sistemas de recomendacion de contenido offline: comparar el embedding de un articulo o nota con un catalogo preindexado para sugerir lecturas relacionadas con latencias de pocos milisegundos.
- Deteccion de duplicados y near-duplicates en bases de datos locales: indexar registros con el archivo L512 y filtrar pares con coseno superior a un umbral, aprovechando la fidelidad de 0,002 respecto al modelo float32.
- Enrutamiento ligero de consultas en asistentes moviles: decidir a que modulo o FAQ corresponde una pregunta del usuario comparando su embedding con prototipos precalculados.
- Filtrado previo en pipelines RAG moviles: recuperar los fragmentos mas relevantes de un corpus pequeno en el telefono y enviar solo esos fragmentos a un LLM remoto, reduciendo coste y latencia de red.
- Moderacion o etiquetado semantico de textos cortos (hasta 64 tokens) en tiempo real dentro de apps de mensajeria, gracias a los 2,2 ms por inferencia en NPU.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas de benchmarks, sino la desviacion respecto al modelo float32 del editor en tres conjuntos de evaluacion:

| Conjunto | Desviacion maxima frente a float32 | Backends medidos |
|---|---|---|
| JSTS | <= 0,002 | NPU, GPU FP16, CPU (Galaxy S26 y Pixel 11 Pro) |
| STS17 | <= 0,002 | NPU, GPU FP16, CPU (Galaxy S26 y Pixel 11 Pro) |
| JSQuAD | <= 0,002 | NPU (subconjunto indicado en la model card) |

Latencias por texto de hasta 64 tokens en Snapdragon Galaxy S26:

| Backend | Latencia |
|---|---|
| NPU | 2,2 ms |
| GPU (FP16) | 2,7 ms |
| CPU | 3,5 ms |

Ejemplo de similitud del codigo de referencia (query "Where did Maya move last spring?"):

| Documento | Float32 del editor | L64 fp16_int8emb | L64 fp16 |
|---|---|---|---|
| "Maya moved to Lisbon in April." | 0,680318 | 0,680422 | 0,680330 |
| "Maya's brother lives in Porto." | 0,478295 | 0,478124 | 0,478252 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM: los archivos ocupan entre 128 MB (CPU/GPU) y 224 MB (NPU); la memoria de trabajo adicional para tensores de entrada y salida es minima (ventanas de hasta 512 tokens).
- GPU recomendadas: no aplica en servidor; en movil, GPU integradas de Snapdragon con soporte FP16. En escritorio se ha probado en un Mac arm64 en CPU.
- Consumer GPU: el modelo esta disenado para telefonos, no para GPU de escritorio; puede ejecutarse en CPU de cualquier equipo mediante ai-edge-litert.
- Despliegue: ai-edge-litert 2.3.0 (Python) y el runtime LiteRT en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato TFLite.
- Latencia: 2,2-3,5 ms por texto de 64 tokens en Snapdragon Galaxy S26; primera carga en NPU de 1,2-3,5 s (0,19-0,25 s con el archivo precompilado SM8850).
- Almacenamiento: 2,4 GB para el repositorio completo; basta con descargar los archivos de la ventana necesaria (unos 128-224 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| litert-community/hs-embed-1 | no disponible | 64-512 tokens (base: 8.192) | 8 | TFLite | MIT |
| hindsight-ai/hs-embed-1 (original) | no disponible | 8.192 tokens | 8 | safetensors (presumiblemente) | MIT |
| Otros embedders multilingues (p. ej. familia multilingual-e5, paraphrase-multilingual) | no disponible en esta busqueda | tipicamente 512 tokens | variable | safetensors, ONNX, GGUF | variable |

No se dispone de datos de rendimiento comparativo frente a otros embedders en la informacion proporcionada; la comparativa se limita a formato, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto truncada: los archivos LiteRT llegan como maximo a 512 tokens, frente a los 8.192 del modelo original; los textos mas largos deben dividirse en fragmentos.
- Una entrada que supera la ventana lanza una excepcion en el codigo de ejemplo; no hay truncamiento silencioso.
- La NPU solo se ha medido en el Snapdragon Galaxy S26 (y con archivo precompilado SM8850); en otros dispositivos puede no cargarse el acelerador NPU y recurrirse a CPU.
- La primera carga de los archivos `_fp16` en NPU compila el grafo en el telefono (1,2-3,5 s), lo que afecta al arranque en frio de la aplicacion.
- Solo se han validado dos telefonos (Galaxy S26 y Pixel 11 Pro) y un Mac arm64; el soporte en el resto de dispositivos no esta documentado.
- Al ser un modelo de embeddings, puede heredar sesgos del corpus de entrenamiento del modelo base, pero no se documentan sesgos concretos en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir similitudes erroneas en dominios alejados de los datos de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar el aviso de copyright; no se documentan restricciones adicionales.
- El repositorio tiene pocas descargas (251) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/hs-embed-1
- Modelo base: https://huggingface.co/hindsight-ai/hs-embed-1
- Revision concreta del modelo base citada en la model card: https://huggingface.co/hindsight-ai/hs-embed-1/tree/cfb6c7d6bfd0ed423be7ebde16d035084ff06fe7
- App de ejemplo para Android (hs_embed_search): https://github.com/john-rocky/LiteRT-Models/tree/main/hs_embed_search
- Runtime LiteRT para Python (ai-edge-litert): no se proporciona URL en la informacion disponible
