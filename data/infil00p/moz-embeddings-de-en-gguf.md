# infil00p/moz-embeddings-de-en-GGUF

## Resumen

`infil00p/moz-embeddings-de-en-GGUF` es una conversion no oficial y experimental a formato GGUF del modelo de embeddings `Mozilla/moz-embeddings-de-en`, un encoder BERT orientado a extraccion de caracteristicas (feature extraction) para busqueda semantica y recuperacion de informacion en aleman e ingles. El modelo base fue desarrollado por Mozilla y esta pensado para tareas de embeddings de frases y documentos; esta conversion la publica el usuario `infil00p` con fines de pruebas de rendimiento en Firefox.

La relevancia de esta ficha es acotada: se trata de artefactos de prueba, no de un lanzamiento soportado. La propia model card advierte de que **no estan respaldados por Mozilla**, pueden desaparecer sin aviso y **no cargan en llama.cpp estandar**, ya que requieren dos parches no fusionados en upstream (conversor y runtime). Para uso en produccion, el autor recomienda el modelo oficial `Mozilla/moz-embeddings-de-en`.

El modelo tiene 30.806.272 parametros (aproximadamente 30,8 M), una arquitectura BERT de 12 capas con dimension oculta de 384, tokenizador Unigram de 24.000 piezas y una entrada maxima de 256 tokens. Se distribuye en tres cuantizaciones: F16, Q8_0 y Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), 12 capas, 384 dimensiones ocultas |
| Parametros totales | 30.806.272 (aprox. 30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada maxima) |
| Tipos de cuantizacion | F16, Q8_0, Q4_0 (en Q4_0 los token embeddings se mantienen en Q8_0) |
| Idiomas soportados | aleman e ingles (segun el nombre del modelo y los evals en de-DE y en-US) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Pooling y cabecera | Mean pooling + capa Dense (384 a 256 con bias) + normalizacion L2 |
| Prefijo de consulta | `"query: "` para consultas; los documentos no llevan prefijo |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura BERT clasica de 12 capas con 384 dimensiones ocultas y un tokenizador Unigram de 24.000 piezas. Sobre la salida del encoder se aplica mean pooling, seguido de una capa Dense que proyecta de 384 a 256 dimensiones con bias y una normalizacion L2 final. Las consultas deben ir precedidas del prefijo `"query: "`, mientras que los documentos se codifican sin prefijo. La entrada esta limitada a 256 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos no aparecen en la informacion proporcionada. La conversion a GGUF se realizo a partir de la revision `6fcc011271123ba4db6f3897821702145998799c` del modelo base. La model card indica que, frente al modelo en fp32, los embeddings GGUF son mas cercanos que la exportacion int8 a ONNX, y que cada texto de prueba tokeniza igual que el tokenizador de Hugging Face. La variante Q4_0 existe para probar los kernels de repack AVX2 de Q4_0 en x86.

## Capacidades

- Extraccion de caracteristicas (feature extraction) y generacion de embeddings de frases y documentos.
- Recuperacion semantica y busqueda por similitud coseno en aleman e ingles.
- Soporte de prefijo `"query: "` para distinguir consultas de documentos en pipelines de recuperacion.
- Normalizacion L2 integrada, lo que permite usar producto escalar o similitud coseno directamente.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas a aleman e ingles segun la informacion disponible.

## Casos de uso

- Busqueda semantica en Firefox (history search): el modelo se disena para indexar historial de navegacion y recuperar paginas por similitud semantica; la model card reporta nDCG@10 de 0,862 con Q8_0 en el conjunto History-search.
- Recuperacion de memorias o notas personales: la evaluacion "Memories" obtiene nDCG@10 de 0,858 en todas las variantes, adecuado para buscar en notas o recuerdos indexados.
- Busqueda bilingue aleman-ingles: al cubrir de-DE y en-US, permite consultas en un idioma contra documentos en el otro dentro de un mismo indice.
- Clasificacion y agrupacion de documentos: los embeddings normalizados de 256 dimensiones sirven para clustering, deduplicacion y etiquetado por similitud.
- Reranking ligero en pipelines RAG: con 30,8 M de parametros y 256 tokens de contexto, puede actuar como recuperador o reranker de bajo coste en entornos con recursos limitados.
- Pruebas de rendimiento en navegador o en x86 con AVX2: la variante Q4_0 se publica especificamente para evaluar kernels de repack AVX2, util para medir latencia de inferencia local.
- Filtrado de contenido y moderacion por similitud: comparar embeddings de textos contra prototipos para detectar duplicados o contenido cercano.

## Benchmarks y rendimiento

Datos de paridad y recuperacion publicados en la model card, medidos sobre `Mozilla/multilingual-embedding-evals` (en-US y de-DE):

| Variante | Tamano | Coseno medio vs fp32 | History-search nDCG@10 | Memories nDCG@10 | Mismo top result que fp32 |
|---|---|---|---|---|---|
| ONNX fp32 | 123,4 MB | 1 | 0,860 | 0,858 | 100% |
| ONNX int8 | 31,6 MB | 0,9947 | 0,859 | 0,858 | 92,9% |
| GGUF Q8_0 | 34,3 MB | 0,9998 | 0,862 | 0,858 | 99,4% |
| GGUF Q4_0 | 23,6 MB | 0,9857 | 0,856 | 0,858 | 92,4% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 MB en Q4_0, 34 MB en Q8_0 y 62 MB en F16 (el repo completo ocupa 0,1 GB).
- GPU recomendadas: no requiere GPU; el modelo cabe en CPU y en cualquier GPU consumer. La variante Q4_0 esta orientada a probar kernels AVX2 en x86.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU con llama.cpp parcheado.
- Opciones de despliegue: llama.cpp con los dos parches indicados (conversor y runtime `bert.cpp` para cargar y aplicar `dense_2`); no funciona en llama.cpp estandar ni, por extension, en herramientas que dependan de el sin esos parches (Ollama, vLLM, TGI no estan confirmados como compatibles).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infil00p/moz-embeddings-de-en-GGUF | 30,8 M | 256 tokens | GGUF (F16, Q8_0, Q4_0) | MIT | No oficial, experimental, requiere parches |
| Mozilla/moz-embeddings-de-en | 30,8 M | 256 tokens | safetensors / ONNX (segun model card base) | MIT | Oficial, soportado por Mozilla |
| ONNX int8 de moz-embeddings-de-en | 30,8 M | 256 tokens | ONNX int8 (31,6 MB) | MIT | Exportacion de referencia para comparar paridad |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial y experimental: no esta respaldada por Mozilla y puede cambiar o desaparecer sin aviso.
- No carga en llama.cpp estandar: requiere dos parches no fusionados en upstream (conversor con `BertModel` y tokenizador Unigram, y runtime `bert.cpp` que aplique `dense_2`); sin ellos falla con "wrong number of tensors".
- Contexto muy limitado: 256 tokens de entrada, insuficiente para documentos largos sin troceado previo.
- Idiomas limitados a aleman e ingles; no hay soporte declarado para castellano.
- Q4_0 es menos preciso que Q8_0 (coseno medio 0,9857 frente a 0,9998) y solo coincide con el top result de fp32 en el 92,4% de los casos.
- Riesgo de sesgos y alucinacion: no hay informacion sobre sesgos del modelo base en la informacion proporcionada; al ser un modelo de embeddings no genera texto, pero la recuperacion puede heredar sesgos del corpus de entrenamiento.
- Licencia MIT: permite uso comercial, pero al ser una conversion no soportada, el riesgo operativo recae en quien la despliega.
- Para produccion se recomienda usar el modelo oficial `Mozilla/moz-embeddings-de-en`.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/infil00p/moz-embeddings-de-en-GGUF
- Modelo base oficial: https://huggingface.co/Mozilla/moz-embeddings-de-en
- Dataset de evaluacion: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Bug de Mozilla con el seguimiento de los parches: https://bugzilla.mozilla.org/show_bug.cgi?id=2106499
