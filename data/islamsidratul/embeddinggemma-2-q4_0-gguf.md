# islamsidratul/embeddinggemma-2-Q4_0-GGUF

## Resumen

EmbeddingGemma 2 Q4_0 GGUF es una cuantizacion de 4 bits del modelo de embeddings de texto EmbeddingGemma 2 de Google, publicada por el usuario islamsidratul. El modelo original es un encoder de texto disenado para generar representaciones vectoriales (embeddings) de frases, parrafos y documentos, orientado a tareas de recuperacion, similitud semantica y busqueda. Esta version concreta empaqueta los pesos en formato GGUF para inferencia en CPU mediante llama.cpp, lo que permite desplegar un modelo de embeddings en hardware sin GPU.

El modelo base cuenta con 271.002.648 parametros y produce vectores de 768 dimensiones. La cuantizacion Q4_0 reduce el fichero a 169 MiB (177.639.712 bytes) frente a los 296 MiB de la version Q8_0 de la que deriva, manteniendo una calidad de recuperacion practicamente identica segun las mediciones del autor. Es relevante porque abarata el coste de servir embeddings en produccion sobre CPU, con latencias de decenas de milisegundos por consulta y un consumo de memoria en torno a 419 MB de RSS.

La arquitectura interna es la del modelo original (identificador `gemma-embedding2`), un transformer bidireccional de tipo encoder. Esta publicacion no introduce cambios de arquitectura ni de tokenizer: solo modifica la cuantizacion de los pesos. La licencia es Apache 2.0, heredada del modelo de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (`gemma-embedding2`) |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuracion de ejemplo del autor |
| Tipos de cuantizacion | Q4_0 (esta publicacion); Q8_0 disponible en el repo de origen |
| Idiomas soportados | no disponible en la model card; el autor prueba con bengali, banglish e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimension del embedding | 768 |
| Tamano del fichero | 169 MiB (177.639.712 bytes) |
| Pooling | mean (configurado en el ejemplo de uso) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional que atiende en ambas direcciones, lo que obliga a que cada entrada completa quepa en un unico micro-batch durante la inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de esta cuantizacion no los detalla y remite al modelo original de Google.

La innovacion tecnica de esta publicacion es exclusivamente el proceso de cuantizacion: se parte del fichero Q8_0 de unsloth/embeddinggemma-2-GGUF y se re-cuantiza a Q4_0 con `llama-quantize --allow-requantize`. Esto implica que el fichero arrastra el redondeo de Q8_0 ademas del de Q4_0, un detalle relevante para quien evalue la fidelidad numerica frente a los pesos originales. No se incluye proyector de vision ni de audio.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para frases, parrafos y documentos.
- Recuperacion de informacion y busqueda semantica mediante similitud coseno.
- Soporte de prompts especificos para consultas (`task: search result | query: {text}`) y documentos (`title: {title or "none"} | text: {text}`).
- Procesamiento multilingue segun el modelo base; el autor valida con bengali, banglish e ingles.
- Inferencia en CPU con llama.cpp mediante `llama-server --embedding`.
- Soporte de multiples slots concurrentes (4 en las pruebas del autor).
- No soporta tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica sobre documentacion interna: indexar documentos con el prompt de documento y consultar con el prompt de query, sirviendo el modelo en CPU con llama.cpp para evitar costes de GPU en un motor de busqueda de baja concurrencia.
- Retrieval aumentado (RAG) en entornos sin GPU: generar embeddings de fragmentos de texto en pipelines de ingestion y de consulta, con latencias de 14 ms p50 por consulta y 95 consultas por segundo con 4 clientes concurrentes en un Ryzen 7 7700.
- Deduplicacion y clustering de textos: calcular similitud coseno entre vectores de 768 dimensiones para agrupar articulos, tickets o registros duplicados en un proceso batch.
- Clasificacion zero-shot por similitud: comparar embeddings de entradas contra embeddings de etiquetas o prototipos textuales, util para enrutado de tickets o moderacion ligera.
- Busqueda multilingue en entornos con idiomas de bajos recursos: el autor valida recuperacion en bengali y banglish, lo que sugiere utilidad en colecciones multilingues donde no hay modelos especializados desplegados.
- Servicio de embeddings en dispositivos modestos: con 419 MB de RSS y 169 MiB de fichero, cabe en contenedores pequenos o en equipos de desarrollo sin GPU dedicada.
- Prototipado rapido de sistemas de recomendacion por contenido: generar vectores de items y usuarios y calcular vecinos mas cercanos sin infraestructura de aceleracion.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente al Q8_0 de origen en un AMD Ryzen 7 7700 con llama.cpp en CPU, 4 hilos y 4 slots paralelos, usando consultas cortas en bengali:

| Metrica | Q8_0 | Q4_0 |
|---|---|---|
| Tamano del fichero | 296 MiB | 169 MiB |
| Una consulta, p50 | 20 ms | 14 ms |
| 4 clientes concurrentes | 66 /s | 95 /s |
| Tiempo de CPU por consulta | 62-84 ms | 43-56 ms |
| Documento de ~300 caracteres | 119 ms | 89 ms |
| Memoria (RSS) | 475 MB | 419 MB |
| Cosine mediana frente a Q8_0 | referencia | 0.986 |
| Cosine minima frente a Q8_0 | referencia | 0.954 |
| nDCG@5 (coleccion 1) | 0.776 | 0.765 |
| nDCG@5 (coleccion 2) | 0.737 | 0.747 |

Las diferencias de nDCG@5 se situan dentro del ruido segun el bootstrap pareado al 95 % reportado por el autor. No se han publicado resultados de benchmarks estandar (MMLU, MTEB u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para esta publicacion, disenada para CPU; el consumo de memoria es de aproximadamente 419 MB de RSS en las pruebas del autor.
- GPU: no se documenta soporte ni rendimiento en GPU para este fichero; el modelo base podria ejecutarse en GPU con otras herramientas, pero no se aportan datos.
- Consumer GPU: no evaluado; el caso de uso declarado es CPU.
- Despliegue: llama.cpp con una build que reconozca la arquitectura `gemma-embedding2`; ejemplo con `llama-server -m embeddinggemma-2-Q4_0.gguf --embedding --pooling mean -c 2048 -b 2048 -ub 512 -np 4 -t 4`.
- Nota de configuracion: al ser un encoder bidireccional, cada entrada debe caber en un micro-batch; `-ub` debe ser al menos el numero de tokens de la entrada mas larga y cada slot (`-c` / `-np`) debe albergarla.
- Latencia y throughput: 14 ms p50 por consulta y 95 consultas por segundo con 4 clientes concurrentes en un Ryzen 7 7700, 4 hilos.
- Otros motores (vLLM, TGI, Ollama): no documentados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Q4_0 (esta publicacion) | 271 M | 2048 tokens (config. de ejemplo) | GGUF Q4_0 | Apache 2.0 | 169 MiB, CPU, 768 dimensiones |
| EmbeddingGemma 2 Q8_0 (unsloth) | 271 M | no disponible | GGUF Q8_0 | Apache 2.0 | 296 MiB, mayor fidelidad numerica |
| google/embeddinggemma-2 (original) | 271 M | no disponible | safetensors | Apache 2.0 | Pesos sin cuantizar, referencia de calidad |

No se dispone de datos de benchmarks comparativos frente a otros modelos de embeddings de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion parte de Q8_0 y no de los pesos originales, por lo que acumula el error de redondeo de ambas etapas; la fidelidad frente al modelo de Google no esta medida directamente.
- El autor reporta cosine minimo de 0.954 frente a Q8_0, lo que implica que algunas representaciones pueden diferir de forma apreciable.
- Las evaluaciones de recuperacion se limitan a dos colecciones y a consultas en bengali, banglish e ingles; no hay validacion en castellano ni en otros idiomas.
- No incluye vision ni audio, y no se probaron con este fichero.
- Requiere una build de llama.cpp que soporte la arquitectura `gemma-embedding2`; versiones antiguas fallaran al cargar el modelo.
- La atencion bidireccional impide trocear entradas largas: si una entrada excede el micro-batch configurado, la inferencia falla o se trunca.
- Riesgo de alusiones y sesgos del modelo base: no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo original de Google y citar la autoria correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/islamsidratul/embeddinggemma-2-Q4_0-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repo de origen Q8_0: https://huggingface.co/unsloth/embeddinggemma-2-GGUF
- llama.cpp: no disponible en la model card (referencia generica al proyecto llama.cpp)
