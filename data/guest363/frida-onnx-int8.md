# guest363/frida-onnx-int8

## Resumen

FRIDA ONNX INT8 es una exportación cuantizada del modelo de embeddings `ai-forever/FRIDA`, publicada por el usuario `guest363`. Se trata de un `T5EncoderModel` de 24 capas con dimensión oculta de 1536 y feed-forward de 4096, convertido a un único fichero ONNX de precisión mixta INT8/FP16/FP32 para inferencia local rápida en CPU con ONNX Runtime estándar. El modelo base FRIDA fue desarrollado por el equipo de ai-forever (SberDevices) y está especializado en embeddings de frases para ruso e inglés.

El problema que resuelve esta exportación es el coste de despliegue del modelo original: reduce el peso de 3,29 GB en FP32 a 824,68 MiB (un 73,7 % menos) manteniendo una similitud coseno media de 0,9953 frente a la salida FP32 de PyTorch en textos rusos técnicos, y un 100 % de acuerdo en el Top-1 de recuperación. El grafo ONNX calcula directamente el `sentence_embedding` de forma `[batch_size, 1536]` aplicando el pooling CLS oficial de FRIDA (`last_hidden_state[:, 0, :]`) más normalización L2, por lo que no requiere postprocesado adicional.

Es relevante para equipos que necesitan búsqueda semántica o extracción de características en ruso sobre infraestructura sin GPU: el paquete es un único fichero sin `.data` externos ni dominios de operadores personalizados, con un pico de RSS de aproximadamente 1,72 GB en carga más inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5EncoderModel (transformer encoder), gated-gelu, 24 capas |
| Parámetros totales | no disponible (d_model=1536, d_ff=4096, vocab_size=93651) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación recomendada en el tokenizer) |
| Tipos de cuantización | INT8 dinámico per-channel en proyecciones lineales; INT8 simétrico por fila en la tabla de embeddings; FP16 en 6 proyecciones FFN `wo` con outliers; FP32 en el resto |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX único (`model_int8.onnx`, 864.738.478 bytes), opset 17, IR v8 |
| Dimensión del embedding | 1536, normalizado L2 |
| Tamaño del repo | 0,9 GB |
| Modelo base | ai-forever/FRIDA (revisión 850455b605544a944739b25f81ddf812b6e3d0d5) |

## Arquitectura y entrenamiento

La arquitectura es la del encoder T5 de FRIDA: 24 capas transformer con `d_model=1536`, `d_ff=4096`, activación gated-gelu y un vocabulario de 93.651 tokens. El modelo base FRIDA se entrenó específicamente para tareas de representación de frases en ruso (con soporte de inglés) y emplea pooling CLS en lugar de mean pooling. Esta exportación no reentrena el modelo, sino que transforma el grafo: las 162 proyecciones lineales (`MatMul`) se cuantizan dinámicamente a INT8 per-channel con `reduce_range=True` y `MatMulConstBOnly=True`, mientras que las 6 proyecciones FFN `DenseReluDense.wo` de los bloques 4, 10, 13, 18, 22 y 23 se mantienen en FP16 y se convierten a FP32 en tiempo de ejecución para evitar el colapso del rango dinámico de activaciones en secuencias largas o con padding.

La tabla de embeddings (93651 × 1536) se almacena en INT8 simétrico por fila con escalas FP32 por fila, aplicadas mediante `Gather` + `Cast` + `Mul`, lo que reduce esa tabla de 548,7 MiB a 137,5 MiB. El grafo integra el pooling CLS y la normalización L2, de modo que la salida ya es directamente utilizable para similitud coseno. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Extracción de características: genera embeddings de frase de 1536 dimensiones normalizados L2, listos para búsqueda semántica y similitud coseno.
- Recuperación de información: soporta los prefijos de tarea oficiales `search_query:` y `search_document:` para consultas y documentos.
- Paráfrasis y similitud textual (STS): prefijo `paraphrase:`.
- Categorización y NLI: prefijos `categorize:`, `categorize_topic:`, `categorize_entailment:` y `categorize_sentiment:`.
- Multilingüe: ruso e inglés.
- Inferencia en CPU: pensado para ONNX Runtime estándar (`CPUExecutionProvider`) sin GPU ni operadores personalizados.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en ruso sobre corpus técnicos: indexar documentos con el prefijo `search_document:` y consultas con `search_query:`, aprovechando el 100 % de acuerdo Top-1 frente a FP32 y los aproximadamente 8,7 chunks/s en batch=4.
- Búsqueda híbrida BM25 + vectores: el modelo encaja en arquitecturas de recuperación híbrida descritas en su propia documentación, combinando embeddings densos con búsqueda léxica en motores como Elasticsearch o Qdrant.
- Deduplicación de documentos y control de calidad de datasets: calcular similitud coseno entre pares de textos con el prefijo `paraphrase:` para detectar duplicados o casi-duplicados en pipelines de curación de datos.
- Clasificación por similitud con prototipos: usar los prefijos `categorize_topic:` o `categorize_sentiment:` para etiquetar tickets o reseñas sin entrenar un clasificador dedicado.
- Despliegue en entornos sin GPU: servicios de embeddings en contenedores CPU con un pico de memoria de aproximadamente 1,72 GB, adecuado para instancias modestas o edge.
- Búsqueda semántica en aplicaciones de escritorio o CLI: al ser un único fichero ONNX con ONNX Runtime estándar, se puede empaquetar en aplicaciones locales sin dependencias de PyTorch.
- Reranking ligero o filtrado previo: latencias de 36,9–43,5 ms para consultas cortas (seq=16) permiten usarlo como primera etapa de filtrado antes de un reranker más costoso.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre 20 textos técnicos y de recuperación en ruso (`max_length=512`, `ORT_ENABLE_ALL`, 6 hilos de CPU en x86_64):

| Métrica | Valor |
|---|---|
| Coseno texto individual vs PyTorch FP32 (mín. / media) | 0,9909 / 0,9953 |
| Coseno batch=8 ordenado por longitud vs PyTorch FP32 (mín. / media) | 0,9876 / 0,9922 |
| Coseno documento largo de 512 tokens vs PyTorch FP32 | 0,9916 |
| Acuerdo Top-1 en recuperación vs PyTorch FP32 | 100 % |
| Latencia consulta corta (seq=16, batch=1, 6 hilos) | 36,9–43,5 ms (mediana) |
| Latencia chunk medio (seq=128, batch=1, 6 hilos) | 119–138 ms (mediana) |
| Latencia contexto máximo (seq=512, batch=1, 6 hilos) | 573–695 ms (mediana) |
| Throughput batch (seq=128, batch=4, 6 hilos) | 459 ms (mediana), ~8,7 chunks/s |
| Pico de RSS del proceso (carga + inferencia) | ~1,72 GB |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de embeddings y no de generación.

## Requisitos de hardware

- VRAM: no requiere GPU; el consumo es de RAM del sistema, con un pico de aproximadamente 1,72 GB.
- GPU recomendadas: no aplica para el caso de uso principal; puede ejecutarse con `CPUExecutionProvider` en cualquier CPU x86_64 moderna.
- Cabe en cualquier equipo consumer: el fichero pesa 824,68 MiB y el proceso completo ronda 1,72 GB de RSS.
- Opciones de despliegue: ONNX Runtime estándar (Python, C++, C#, Java, etc.) con el fichero único `model_int8.onnx` y un `tokenizer.json`; no requiere vLLM, llama.cpp ni TGI, que no soportan este formato de encoder.
- Latencia y throughput: 36,9–43,5 ms para consultas de 16 tokens, 119–138 ms para 128 tokens y 573–695 ms para 512 tokens en batch=1 con 6 hilos; aproximadamente 8,7 chunks/s en batch=4 con seq=128.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|---|
| FRIDA ONNX INT8 (esta ficha) | T5 encoder cuantizado | 1536 | 512 | ru, en | MIT | ONNX INT8 único, CPU |
| ai-forever/FRIDA (original) | T5 encoder FP32 | 1536 | 512 | ru, en | MIT | PyTorch safetensors, GPU/CPU |
| Multilingual E5 (base/large) | XLM-R encoder | 768 / 1024 | 512 | multilingüe | MIT | PyTorch, ONNX, GGUF |
| LaBSE | BERT dual encoder | 768 | 256 | multilingüe | Apache 2.0 | PyTorch, TF |

La ventaja principal frente al FRIDA original es el tamaño (73,7 % menor) y la ausencia de dependencia de PyTorch, a costa de una pérdida mínima de fidelidad numérica (coseno medio 0,9953). Frente a E5 o LaBSE, el modelo base FRIDA está optimizado específicamente para ruso, lo que suele traducirse en mejor calidad en ese idioma, aunque la información disponible no incluye comparativas directas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- Contexto limitado a 512 tokens; documentos más largos deben trocearse, y el chunking afecta a la calidad de recuperación.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización INT8 introduce una pérdida de fidelidad numérica respecto a FP32 (coseno mínimo de 0,9876 en batch), aceptable para recuperación pero a considerar en tareas sensibles a pequeños cambios de similitud.
- Los benchmarks de calidad se hicieron sobre solo 20 textos rusos técnicos; la generalización a otros dominios no está validada.
- Riesgo de sesgos heredados del corpus de entrenamiento original de FRIDA, no documentados en esta exportación.
- Aunque la licencia es MIT, conviene verificar los términos del modelo base `ai-forever/FRIDA` para uso comercial, ya que esta exportación declara MIT pero deriva de él.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guest363/frida-onnx-int8
- Modelo base FRIDA: https://huggingface.co/ai-forever/FRIDA
- Revisión del modelo base: 850455b605544a944739b25f81ddf812b6e3d0d5
- ONNX Runtime: https://onnxruntime.ai/
- Repositorio de tokenizers de Hugging Face: https://github.com/huggingface/tokenizers
