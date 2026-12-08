# ai-babai/giga-embeddings-0826-3b-lite-gguf

## Resumen

Giga Embeddings 3B Lite es una cuantización independiente del modelo de embeddings `ai-sage/Giga-Embeddings-instruct-3B-0826`, publicada por el usuario ai-babai. Se trata de un modelo de recuperación de información (retrieval) orientado a búsqueda semántica en ruso e inglés, comprimido a un único fichero GGUF de 696 MB mediante una técnica experimental de cuantización ternaria (PTQ1_0) sobre pesos GPTQ. El objetivo es claro: permitir búsqueda semántica en ruso sobre hardware modesto, incluido CPU en Windows, sin necesidad de GPU.

El modelo base tiene 3.150.605.312 parámetros y produce embeddings de 2.048 dimensiones, con pooling de media y normalización L2. La versión Lite exige el fork Prism de llama.cpp para cargar el tipo de tensor experimental 143; el llama.cpp estándar rechaza el fichero. Es, por tanto, una pieza de infraestructura para pipelines de RAG y motores de búsqueda, no un modelo generativo.

Su relevancia actual radica en la relación calidad/tamaño: con 696 MB conserva un nDCG@10 de 0,80254 en un subconjunto de RuBQ, frente a 0,90699 del BF16 de 6,3 GB, y supera claramente a otras cuantizaciones de 1 bit del mismo modelo (IQ1_S e IQ1_M, en torno a 0,68). Es una opción práctica cuando el presupuesto de memoria o disco es la restricción principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, base Giga-Embeddings-instruct-3B-0826); pesos empaquetados con GPTQ ternario y codificación PTQ1_0 de Prism |
| Parametros totales | 3.150.605.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens recomendados por entrada, incluidos tokens especiales y prefijo de consulta |
| Tipos de cuantizacion | PTQ1_0 (ternaria experimental, fichero de 695.937.824 bytes); el modelo base dispone de BF16, Q4_K_M, IQ2_XS + Q4_K, IQ1_S e IQ1_M |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `giga-embeddings-0826-3b-lite-ptq1_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de 3B parámetros especializado en embeddings de texto, con instrucciones de tarea en el prompt (formato `Instruct: ...\nQuery: ...` para consultas y texto plano para documentos). La salida son vectores de 2.048 dimensiones con mean pooling y normalización L2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La aportación de esta ficha es el proceso de compresión: cuantización post-entrenamiento con GPTQ ternario adaptado de OpenBonsai, calibración con SberQuAD y la codificación PTQ1_0 de Prism. El resultado empaqueta los pesos en un fichero de 696 MB. La evaluación reportada compara inferencia empaquetada y densa: la similitud coseno media entre embeddings empaquetados y densos fue de 0,99964 sobre ocho entradas y de 0,99969 sobre 64 consultas, con idéntico nDCG@10 y Recall@10 en una prueba reducida de CPU. La evaluación completa de 192 consultas usó paso denso con pesos desquantizados y tokenizador de Hugging Face.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de pasajes (feature extraction / sentence similarity).
- Recuperación bilingüe ruso-inglés con instrucciones de tarea específicas para consulta y documento.
- Vectores de 2.048 dimensiones, mean-pooled y normalizados L2, listos para índices vectoriales.
- Servicio compatible con el endpoint `/v1/embeddings` de llama-server (API estilo OpenAI).
- Ejecución en CPU sin GPU (`-ngl 0`), con soporte verificado en Windows x64 y macOS CPU.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en ruso sobre corpus documentales: indexar pasajes con el modelo y consultar con el prefijo `Instruct:` y `Query:`; los 512 tokens por entrada cubren párrafos habituales de Wikipedia o documentación.
- RAG (retrieval-augmented generation) en entornos sin GPU: el fichero de 696 MB cabe en un servidor modesto o en un portátil, y el endpoint `/v1/embeddings` se integra con orquestadores que hablan la API de OpenAI.
- Deduplicación y clustering de textos rusos: los embeddings normalizados permiten similitud coseno directa para agrupar noticias, tickets o registros duplicados.
- Motor de búsqueda interno para empresas con documentación en ruso e inglés: la naturaleza bilingüe del modelo base permite un único índice para ambos idiomas.
- Clasificación y enrutado por similitud: comparar la consulta del usuario con un conjunto de intenciones predefinidas mediante vecinos más cercanos, sin entrenar un clasificador.
- Despliegue en escritorio o edge: la guía del autor documenta ejecución en CPU de Windows con llama-server, útil para demos, prototipos y entornos air-gapped.
- Evaluación de pipelines de recuperación: al ser una cuantización del mismo modelo base, sirve para comparar el impacto de la compresión en la calidad del índice antes de decidir el tamaño de despliegue.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto de RuBQ con 192 consultas, 4.096 documentos y 299 pares relevantes conocidos. Cada variante re-codificó consultas y documentos desde cero. La fila Lite usa paso denso con pesos desquantizados y tokenizador de Hugging Face; el resto usa llama.cpp CUDA en una RTX 4090.

| Variante | Tamano de fichero | nDCG@10 | Recall@10 |
|---|---:|---:|---:|
| BF16 GGUF | 6,308 GB | 0,90699 | 0,99523 |
| Q4_K_M | 1,961 GB | 0,90553 | 0,99523 |
| IQ2_XS + Q4_K | 989 MB | 0,87527 | 0,98524 |
| Giga Embeddings 3B Lite | 696 MB | 0,80254 | 0,93924 |
| Mixed IQ1_S | 698 MB | 0,68842 | 0,82943 |
| IQ1_M | 696 MB | 0,68004 | 0,83811 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la información disponible, lo cual es esperable al tratarse de un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero pesa 695.937.824 bytes (696 MB) y la descarga completa con el archivo de Prism para CPU Windows suma 715,5 MB.
- GPU recomendadas: no aplica para la variante Lite; el autor solo verificó CPU. Los paquetes GPU están disponibles desde PrismML, pero Metal, CUDA, Ollama y LM Studio figuran como no verificados para este fichero.
- Cabe en cualquier GPU de consumo, pero su uso previsto es CPU; el modelo base en BF16 (6,3 GB) sí requiere GPU con al menos 8 GB para un rendimiento cómodo.
- Opciones de despliegue: Prism llama.cpp (obligatorio; el llama.cpp estándar rechaza el tipo de tensor 143). Comando documentado: `llama-server.exe -m .\giga-embeddings-0826-3b-lite-ptq1_0.gguf --embeddings --host 127.0.0.1 --port 18742 -c 1024 -ngl 0 --fit off`.
- Latencia y throughput: no disponibles. La evaluación de calidad se hizo con paso denso, no con el paso empaquetado, por lo que no hay cifras de rendimiento del camino de inferencia ternario a escala.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10 RuBQ) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Giga Embeddings 3B Lite (esta ficha) | 3,15B | 512 tokens/entrada | 0,80254 | MIT | GGUF, requiere Prism llama.cpp |
| Giga Embeddings 3B Q4_K_M | 3,15B | 512 tokens/entrada | 0,90553 | MIT | GGUF, llama.cpp estándar |
| Giga Embeddings 3B BF16 | 3,15B | 512 tokens/entrada | 0,90699 | MIT | safetensors / GGUF |
| Giga Embeddings 3B IQ2_XS + Q4_K | 3,15B | 512 tokens/entrada | 0,87527 | MIT | GGUF, llama.cpp estándar |

La comparación se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos de embeddings alternativos. La conclusión práctica: Lite sacrifica unos 0,10 puntos de nDCG@10 frente a BF16 a cambio de reducir el fichero de 6,3 GB a 696 MB, y mejora en más de 0,12 puntos a las cuantizaciones IQ1 del mismo tamaño.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (Prism, revisión `prism-b10826-c9c34bc`); el llama.cpp estándar rechaza el fichero con el error de tipo de tensor 143.
- Solo se han verificado Windows x64 CPU y macOS CPU compilado desde fuente; Metal, CUDA, Ollama y LM Studio no están verificados para este fichero.
- Limitación de tokenización: la versión de Prism puede dividir texto cirílico con acento agudo combinante de forma distinta al tokenizador de referencia (25 frente a 24 tokens en un pasaje con «Ки́жи»). Si se requiere tokenización exacta, hay que codificar con el tokenizador fijado de Hugging Face, incluyendo BOS y EOS, y enviar los IDs como array anidado.
- Pérdida de calidad medible frente al modelo completo: 0,80254 frente a 0,90699 de nDCG@10 y 0,93924 frente a 0,99523 de Recall@10.
- Al cambiar de codificador hay que re-codificar todo el corpus, ya que mezclar vectores de versiones distintas invalida el índice.
- Mantener cada entrada en 512 tokens o menos, incluidos tokens especiales y prefijo de consulta, para respetar las condiciones de evaluación.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada; al ser un modelo de recuperación, el riesgo se traslada al corpus indexado y no a la generación.
- Licencia MIT, que permite uso comercial, pero conviene revisar `THIRD_PARTY_NOTICES.md` del repositorio por las dependencias de la cadena de cuantización.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-lite-gguf
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-3B-0826/tree/ed7db5c91b900b39381b27b6e9c0a3d31137cd29
- Fichero GGUF: `giga-embeddings-0826-3b-lite-ptq1_0.gguf` (en el repositorio)
- Instrucciones en ruso: README.ru.md (en el repositorio)
- Sumas de verificación: SHA256SUMS (en el repositorio)
- Manifiesto de cuantización: manifest.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Avisos de terceros: THIRD_PARTY_NOTICES.md (en el repositorio)
- Release de Prism llama.cpp: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b10826-c9c34bc
- OpenBonsai (GPTQ ternario): https://github.com/esokullu/openbonsai/tree/13dd7f32850921960de89a2268c9ac37717b81b3
