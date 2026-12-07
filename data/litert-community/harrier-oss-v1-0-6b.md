# litert-community/harrier-oss-v1-0.6b

## Resumen

Harrier-oss-v1-0.6b (LiteRT) es la conversion a formato `.tflite` del modelo de embeddings de texto `microsoft/harrier-oss-v1-0.6b`, un encoder multilingue de 0,6 mil millones de parametros derivado de la familia Qwen3 y especializado en recuperacion de informacion, RAG, clustering y similitud semantica. La version que nos ocupa, publicada por la comunidad `litert-community`, empaqueta los pesos en un grafo LiteRT estatico pensado para inferencia totalmente offline sobre CPU, sin dependencia de GPU ni de servicios en la nube.

El interes practico del artefacto esta en que el pooling de ultimo token valido y la normalizacion L2 estan embebidos dentro del grafo: una llamada de entrada devuelve un vector de 1024 dimensiones ya listo para comparar por producto escalar. Se ofrecen dos variantes, una con cuantizacion int8 de rango dinamico (626 MB, recomendada) y otra con pesos fp16 y computo en coma flotante (1199 MB, solo para escritorio), con firmas estaticas de 64, 128, 256 y 512 tokens.

La relevancia actual es doble: por un lado permite desplegar busqueda semantica y RAG en dispositivos de borde sin conexion; por otro, la model card documenta que los embeddings int8 son compatibles con un indice construido en servidor con el modelo PyTorch original, lo que habilita arquitecturas hibridas donde el indice se genera en la nube y las consultas se resuelven en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Qwen3, con pooling de ultimo token valido y normalizacion L2 integrados en el grafo LiteRT |
| Parametros totales | 0,6 mil millones (modelo base `microsoft/harrier-oss-v1-0.6b`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en las firmas estaticas del artefacto (el modelo base acepta hasta 32768) |
| Tipos de cuantizacion | int8 de rango dinamico (`wi8fc`, 626 MB) y fp16 con computo float (`fp16`, 1199 MB) |
| Idiomas soportados | mas de 100 idiomas segun la model card; verificacion puntual en en, ko, es y ar |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT); el modelo base esta en safetensors |
| Dimension del embedding | 1024, normalizado L2 |
| Firmas de entrada | `embed_64`, `embed_128`, `embed_256`, `embed_512`; `input_ids` int32 `[1, S]`, `attention_mask` int32 `[1, S]` |
| Salida | `output_0` float32 `[1, 1024]` |
| Tamano del repositorio | 1,8 GB |
| Libreria | `ai-edge-litert` (interprete LiteRT) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de la familia Qwen3 con 0,6 mil millones de parametros, reutilizado como modelo de embeddings mediante sentence-transformers. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la ficha del modelo original de Microsoft y no se reproducen en el artefacto LiteRT.

La innovacion tecnica del artefacto es la conversion a un grafo estatico con formas fijas por firma. El pooling no se calcula en Python: la posicion agrupada se deriva de la mascara dentro del grafo mediante `sum(mask) - 1`, de modo que el resultado es independiente de la firma utilizada y los identificadores de los tokens de relleno no pueden influir en la salida. La model card afirma que el mismo texto a traves de `embed_64`, `embed_128`, `embed_256` y `embed_512` devuelve vectores identicos bit a bit.

Otro detalle contractual relevante es el tokenizador: el incluido en el repositorio anade el token de fin de texto como post-procesador, y ese token anadido es el que se agrupa. Un tokenizador BPE propio sin ese post-procesador altera silenciosamente el embedding. Ademas, las consultas deben llevar una instruccion de tarea en una frase con el formato `Instruct: {descripcion}\nQuery: {consulta}`, mientras que los documentos se codifican en crudo. En tareas simetricas (similitud, clustering) la instruccion se aplica a ambos lados.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones normalizados L2, listos para similitud por producto escalar.
- Recuperacion de informacion y busqueda semantica multilingue en mas de 100 idiomas.
- Soporte nativo de RAG: codificacion de documentos y de consultas con espacios vectoriales compatibles entre la version PyTorch y la cuantizada int8.
- Similitud semantica de pares de frases, incluida la modalidad simetrica con instruccion en ambos lados.
- Clustering y deduplicacion semantica de textos.
- Inferencia completamente offline sobre CPU mediante el interprete LiteRT, sin GPU ni red.
- Compatibilidad con tokenizadores de Hugging Face (`AutoTokenizer`) para el preprocesado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio: el artefacto int8 de 626 MB permite indexar y consultar documentacion local sin conexion, usando `embed_128` para consultas cortas y `embed_512` para pasajes mas largos.
- RAG hibrido con indice en servidor y consulta en dispositivo: los documentos se codifican con el modelo PyTorch en la nube y las consultas se resuelven con el artefacto int8 en el cliente; la model card reporta nDCG@10 de 0,9389 frente al control totalmente PyTorch de 0,9363.
- Clasificacion y enrutado de tickets de soporte: se comparan embeddings de tickets entrantes contra centroides de categorias precalculados, con coste de inferencia de 169 ms por consulta en `embed_128` sobre un M4 Max.
- Deduplicacion de articulos y registros: la similitud por producto escalar sobre vectores normalizados permite detectar duplicados cercanos en lotes sin infraestructura GPU.
- Asistente de busqueda multilingue en aplicaciones moviles: la cobertura de mas de 100 idiomas y la verificacion en es-en (Spearman 0,838) y en-ar (0,848) lo hacen apto para consultas cruzadas de idioma.
- Filtrado previo en pipelines de moderacion o recomendacion: se generan embeddings de candidatos y se recuperan los mas proximos a un vector de referencia antes de aplicar un modelo mas costoso.
- Agrupacion de feedback de usuarios en herramientas de analitica: el clustering sobre embeddings de comentarios permite descubrir temas recurrentes sin enviar datos a un servicio externo.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados contra la referencia PyTorch fp32 del modelo base.

| Prueba | Referencia PyTorch | int8 (`wi8fc`) | fp16 |
|---|---|---|---|
| JSTS, similitud semantica en japones (Spearman, 300 pares, instruccion `sts_query` en ambos lados) | 0,8553 | 0,8559 | 0,8553 |
| JSQuAD, recuperacion japones (nDCG@10, 150 preguntas sobre 800 parrafos) | 0,9363 | 0,9360 | identico a PyTorch |
| JSQuAD, hit@1 | 0,880 | 0,880 | identico a PyTorch |
| Recuperacion cruzada, documentos PyTorch y consultas int8 (nDCG@10) | 0,9363 (control todo PyTorch) | 0,9389 | no aplica |
| JSTS con consulta sin instruccion (Spearman) | no disponible | 0,837 | no disponible |
| JSQuAD con consulta sin instruccion (nDCG@10) | no disponible | 0,908 | no disponible |
| STS17 en-en (Spearman, 100 pares) | no disponible | 0,890 | no disponible |
| STS17 ko-ko (Spearman, 100 pares) | no disponible | 0,890 | no disponible |
| STS17 es-en (Spearman, 100 pares) | no disponible | 0,838 | no disponible |
| STS17 en-ar (Spearman, 100 pares) | no disponible | 0,848 | no disponible |

Latencia medida en CPU con XNNPACK, mediana de 10 ejecuciones, firmas al 75 por ciento de ocupacion:

| Variante | Maquina | `embed_128` | `embed_512` |
|---|---|---|---|
| int8 `wi8fc` | M4 Max Mac, 16 hilos | 169 ms | 552 ms |
| fp16 | M4 Max Mac, 16 hilos | 185 ms | 613 ms |

La model card advierte que el corpus de JSQuAD esta submuestreado y que con 150 consultas la prueba no resuelve diferencias por debajo de un par de puntos porcentuales.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es sobre CPU. El consumo de memoria lo determina el tamano del grafo (626 MB para int8, 1199 MB para fp16) mas los buffers de activaciones.
- GPU recomendadas: ninguna; el artefacto esta orientado a CPU con XNNPACK. La variante fp16 se marca como solo para escritorio por su mayor huella de memoria.
- GPU de consumo: irrelevante para este artefacto, que no usa aceleracion grafica en la configuracion documentada.
- Despliegue: interprete LiteRT mediante `ai_edge_litert.interpreter.Interpreter`, con `num_threads` configurable (la medicion usa 16 hilos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings en `.tflite`.
- Latencia: 169 ms por consulta en `embed_128` y 552 ms en `embed_512` sobre M4 Max con 16 hilos; 185 ms y 613 ms respectivamente para fp16.
- Throughput: no disponible. Las firmas son de lote 1, por lo que el procesado por lotes requiere iterar llamada a llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| litert-community/harrier-oss-v1-0.6b | 0,6 B | 512 en el artefacto (32768 en el base) | 1024 | MIT | `.tflite`, LiteRT en CPU |
| microsoft/harrier-oss-v1-0.6b | 0,6 B | 32768 | 1024 | MIT | safetensors, PyTorch |
| Alternativas de embeddings multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparaciones con otros modelos de embeddings, por lo que no se dispone de datos de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El contexto util del artefacto es de 512 tokens; los textos mas largos deben trocearse en fragmentos, aunque el modelo base admita 32768.
- Omitir la instruccion de consulta degrada la calidad de forma medible: la similitud JSTS cae de 0,855 a 0,837 y el nDCG@10 de recuperacion de 0,936 a 0,908.
- El tokenizador debe ser el incluido en el repositorio, que anade el token de fin de texto como post-procesador; un BPE propio sin ese paso cambia el embedding sin aviso.
- El relleno debe ser contiguo a la derecha en `input_ids` y coherente con `attention_mask`; el identificador de relleno usado en los ejemplos es 151643.
- La variante fp16 esta marcada como solo para escritorio por su mayor consumo de memoria.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones por idioma mas alla de la cobertura declarada de mas de 100 idiomas.
- La licencia MIT permite uso comercial, pero el artefacto hereda las caracteristicas del modelo base de Microsoft; conviene revisar la ficha original para cualquier restriccion adicional.
- Las cifras de JSQuAD proceden de un corpus submuestreado y no son comparables con benchmarks publicados.
- El numero de descargas (56) y de likes (0) es bajo, lo que sugiere poca validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/litert-community/harrier-oss-v1-0.6b
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
