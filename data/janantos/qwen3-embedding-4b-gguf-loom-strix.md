# janantos/Qwen3-Embedding-4B-GGUF-loom-strix

## Resumen

Qwen3-Embedding-4B-GGUF-loom-strix es un paquete de despliegue, publicado por el usuario janantos, que permite ejecutar el modelo de embeddings Qwen3-Embedding-4B de Alibaba Qwen en formato GGUF Q8_0 de forma nativa sobre la GPU integrada AMD Strix Halo (arquitectura RDNA3.5, objetivo `gfx1151`), sirviéndolo a través del endpoint compatible con OpenAI `/v1/embeddings` del servidor `loom-serve`. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los originales de Qwen, cargados sin conversión y fijados por revisión y SHA-256. El valor del paquete reside en el runtime: kernels WMMA propios, atención flash y un pipeline de 18 etapas de recuento de tokens que lo hacen más rápido que llama.cpp ROCm en la mayoría de cargas de trabajo.

El modelo subyacente es un transformer de 4.000 millones de parámetros especializado en generación de representaciones vectoriales (feature extraction), con pooling del último token sobre un token de fin de texto añadido, normalización L2 y dimensiones Matryoshka de 1 a 2.560. El paquete expone hasta 16.384 tokens por petición (frente a los 40.960 nativos del modelo, que no se exponen) y lotes de hasta 64 secuencias.

Es relevante ahora porque permite montar pipelines de recuperación aumentada (RAG) e indexación semántica sobre hardware de consumo AMD sin GPU dedicada, con un rendimiento medido entre 1,09× y 1,93× superior a llama.cpp según la carga, y con verificación de equivalencia numérica frente a la implementación de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-Embedding-4B), empaquetado como programa Loom para GPU `gfx1151` |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens nativos en el modelo base; el paquete expone 16.384 tokens por petición |
| Tipos de cuantizacion | GGUF Q8_0 (única variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-Embedding-4B-Q8_0.gguf`) más `tokenizer.json`; paquete Loom con `model.json` y `model.json.lock` |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-4B es un transformer denso de 4.000 millones de parámetros entrenado por Alibaba Qwen para tareas de representación. El paquete no modifica los pesos: carga el GGUF Q8_0 original y el tokenizador de Qwen fijados por revisión y hash SHA-256, y aplica la semántica propia del modelo: pooling del último token sobre el `<|endoftext|>` añadido y normalización L2 de la salida. Soporta dimensiones Matryoshka de 1 a 2.560, de modo que el prefijo solicitado se renormaliza y puede usarse como vector de menor dimensionalidad sin reentrenar.

La innovación está en el runtime, no en el entrenamiento. El programa `embed_gpu.loom` implementa kernels WMMA para GEMM en Q8_0 y atención flash WMMA específicos para `gfx1151`, con 36 capas, pooling y normalización en el mismo programa de comandos. El controlador (`control.loom`) realiza validación de peticiones, tokenización, empaquetado de lotes y selección entre 18 etapas de recuento de tokens con omisión de relleno. El resultado es una implementación que reproduce la salida de llama.cpp con similitud coseno de 0,99956 a 0,99984 en entradas cortas y de 0,99757 a 0,99981 en entradas largas y lotes. No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, con pooling de último token y salida normalizada L2.
- Dimensiones de salida configurables vía parámetro `dimensions`, de 1 a 2.560, con renormalización exacta del prefijo Matryoshka (coseno 1,00000000 frente al vector completo renormalizado).
- Entradas largas: hasta 16.384 tokens por petición, en un solo documento o repartidos en un lote.
- Procesamiento por lotes de hasta 64 secuencias, cada una con atención solo sobre sí misma.
- Entrada de texto libre o de identificadores de token explícitos.
- Servicio mediante endpoint compatible con OpenAI `/v1/embeddings`, lo que permite sustituir proveedores externos sin cambiar el código cliente.
- Soporte de instrucción para consultas: el prefijo `Instruct: ...\nQuery: ...` diferencia consultas de documentos, tal como espera el modelo original.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Indexación de corpus para RAG: el paquete procesa lotes de hasta 64 fragmentos y documentos de hasta 16.384 tokens, con un rendimiento aproximadamente 2× superior a llama.cpp en lotes de fragmentos (1,93× en lotes de 32 × 49 tokens), lo que reduce el tiempo de indexación inicial de una base documental.
- Búsqueda semántica en producción: el endpoint `/v1/embeddings` es compatible con OpenAI, de modo que aplicaciones existentes pueden apuntar a `loom-serve` en local sin modificar el cliente; las consultas de 8 tokens se sirven a 57,5 peticiones por segundo con 4 clientes concurrentes.
- Recuperación sobre documentos largos: contratos, informes o artículos de hasta 16.000 tokens se embeben en una sola petición (unos 19 segundos), evitando la fragmentación agresiva que degrada la calidad de recuperación.
- Deduplicación y agrupación de textos: la salida normalizada L2 permite usar similitud coseno directamente para detectar duplicados o agrupar documentos por temática.
- Clasificación y filtrado por similitud: comparar embeddings de textos contra vectores de referencia (etiquetas, prototipos) para enrutar tickets de soporte o moderar contenido.
- Búsqueda multilingüe y transcultural: el modelo base Qwen3-Embedding está diseñado para representaciones multilingües; el paquete sirve estas representaciones en local, aunque la lista exacta de idiomas no está documentada en la información disponible.
- Despliegue en estación de trabajo con GPU integrada: al necesitar unos 4,3 GB de pesos y hasta 2,25 GB de memoria de trabajo para lotes de 16.384 tokens, cabe en un equipo Strix Halo sin GPU dedicada y puede convivir con un modelo de chat en el mismo `loom-serve` mediante pool elástico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB u otros) en la información disponible. Los datos publicados son de rendimiento y corrección del runtime frente a llama.cpp ROCm b1393 con el mismo GGUF y `--pooling last`:

| Carga de trabajo | llama.cpp | Loom | Loom vs llama.cpp |
|---|---:|---:|---:|
| 1 consulta, 8 tokens | 33,9 ms | 34,5 ms | 0,98× |
| 1 texto, 98 tokens | 68,9 ms | 54,6 ms | 1,26× |
| 1 documento, 386 tokens | 209,7 ms | 185,9 ms | 1,13× |
| 1 documento, 3.001 tokens | 1.725 ms | 1.517 ms | 1,14× |
| 1 documento, 8.000 tokens | 7,65 s | 5,64 s | 1,36× |
| 1 documento, 16.000 tokens | 20,9 s | 19,2 s | 1,09× |
| Lote de 16 × 49 tokens | 761,6 ms | 422,3 ms | 1,80× |
| Lote de 32 × 49 tokens | 1.515,5 ms | 785,6 ms | 1,93× |
| 4 clientes concurrentes, consultas de 8 tokens | 33,6 req/s | 57,5 req/s | 1,71× |

Verificación de corrección frente a llama.cpp:

| Comprobación | Resultado | Umbral |
|---|---|---|
| Similitud coseno, 5 entradas (3 a 2.500 palabras) | 0,99956–0,99984 | ≥ 0,995 |
| Similitud coseno, 6 entradas largas y lotes (4.750–15.429 tokens) | 0,99757–0,99981 | ≥ 0,995 |
| Error de norma L2 \|‖v‖₂ − 1\| | ≤ 1,3e-7 | ≤ 2e-6 |
| Prefijo Matryoshka (64/256/1.024/2.560) vs vector completo renormalizado | coseno 1,00000000 | exacto |
| Lote vs peticiones individuales | coseno ≥ 0,9999995 | ≥ 0,99999 |
| Peticiones inválidas y límite de 16.384 tokens | comportamiento esperado | HTTP 400 |

## Requisitos de hardware

- GPU: exclusivamente AMD Strix Halo (Ryzen AI Max, Radeon 8060S / 8050S, objetivo `gfx1151`). Otras GPU RDNA3 no están probadas y RDNA4 no está soportado.
- VRAM: aproximadamente 4,3 GB para los pesos Q8_0, más hasta 2,25 GB de memoria de trabajo para un lote completo de 16.384 tokens (unos 0,6 GB con 4.096 tokens).
- No requiere GPU dedicada: está pensado para la GPU integrada de un SoC Strix Halo, por lo que cabe en equipos de consumo de esa plataforma.
- Despliegue: `hrx-loom >= 0.3.0` con soporte de Hugging Face (`pip install "hrx-loom[hf]"`), descarga con `loom-fetch` y servicio con `loom-serve --preset=embedding --device=amdgpu --pool_backing=fixed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas de despliegue para este paquete.
- Latencia: 34,5 ms para una consulta de 8 tokens; 54,6 ms para 98 tokens; 1,517 s para 3.001 tokens; 19,2 s para 16.000 tokens.
- Throughput: 57,5 peticiones por segundo con 4 clientes concurrentes en consultas cortas.
- Conviene añadir el modelo a un `loom-serve` ya existente con pool elástico (`--memory_bytes=...`) en lugar de lanzar un segundo proceso: cada proceso abre 6 colas de cómputo GPU y dos procesos saturan el planificador del Strix Halo (GPU al 100 % reportado con 35–50 W en reposo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B-GGUF-loom-strix | 4.000 M | 16.384 tokens expuestos (40.960 nativos) | GGUF Q8_0 + paquete Loom | Apache 2.0 | Solo GPU AMD Strix Halo; 1,09–1,93× más rápido que llama.cpp |
| Qwen3-Embedding-4B (original) | 4.000 M | 40.960 tokens | safetensors / GGUF | Apache 2.0 | Pesos idénticos; requiere runtime propio (transformers, llama.cpp, vLLM) |
| Qwen3-Embedding-4B-GGUF (Qwen) | 4.000 M | 40.960 tokens | GGUF | Apache 2.0 | Mismo GGUF Q8_0 que consume este paquete; portable a otras GPU y CPU |

No se dispone en la información proporcionada de datos de benchmarks de calidad que permitan comparar el rendimiento de recuperación con otros modelos de embeddings de la misma categoría.

## Limitaciones y advertencias

- El paquete solo funciona en GPU AMD Strix Halo (`gfx1151`); no es portable a otras GPU RDNA3 (no probadas) ni a RDNA4 (no soportado). En otras plataformas debe usarse el GGUF original con llama.cpp u otro runtime.
- El contexto expuesto es de 16.384 tokens, menos de la mitad de los 40.960 nativos del modelo; las peticiones que lo superan se rechazan con HTTP 400.
- El límite de 64 secuencias por lote y de dimensiones de salida superior a 2.560 también provoca HTTP 400.
- La lista de idiomas soportados no está documentada en la información disponible.
- No se han publicado evaluaciones de sesgo ni de tasa de alucinación para este paquete; al ser un modelo de embeddings, el riesgo se traslada a la calidad de recuperación (falsos positivos o negativos en búsqueda) más que a la generación de texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Embedding-4B y del runtime `hrx-loom` por separado.
- Ejecutar varios procesos `loom-serve` en el mismo equipo satura el planificador de colas del Strix Halo; se recomienda un único proceso con pool elástico.
- El paquete fija revisiones y hashes SHA-256 de los pesos y el tokenizador; actualizar el modelo base exige regenerar el paquete y no está cubierto por el flujo documentado.
- El proyecto tiene 53 descargas y ningún "like" en el momento de la consulta, lo que indica una base de usuarios muy reducida y poca validación comunitaria fuera de las pruebas del autor.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/janantos/Qwen3-Embedding-4B-GGUF-loom-strix
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-Embedding-4B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Informe de corrección y rendimiento del autor: `REPORT.md` dentro del repositorio del paquete en Hugging Face
- Runtime de referencia para comparación: `lemonade-sdk/llamacpp-rocm` (build b1393)
