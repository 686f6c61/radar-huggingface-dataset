# mikewolfd/pplx-embed-v2-context-0.6b-coreml-ane

## Resumen

`pplx-embed-v2-context-0.6b-coreml-ane` es una redistribución cuantizada y empaquetada del modelo de embeddings `perplexity-ai/pplx-embed-v2-context-0.6b` de Perplexity AI, publicada por el usuario `mikewolfd`. Su propósito no es entrenar un modelo nuevo, sino ofrecer un paquete listo para ejecutar el modelo base sobre Apple Silicon aprovechando la Neural Engine (ANE) mediante Core ML, junto con pesos FP16 y un tokenizador. Está pensado para la librería `fast-pplx` del proyecto `fast-silicon`.

El modelo base es un encoder de embeddings de aproximadamente 0,6 mil millones de parámetros con soporte de contexto largo (la model card menciona ventanas de hasta 4096 tokens). El paquete incluye cuatro variantes de longitud de secuencia (`pplx_s64`, `pplx_s128`, `pplx_s256`, `pplx_s512`) en formato `W8A16` (pesos de 8 bits, activaciones de 16 bits) y un modo híbrido `hetero2` que reparte la carga entre GPU y ANE.

Es relevante porque demuestra una vía práctica de aceleración de embeddings en hardware de consumo Apple: según las mediciones del autor, el modo `hetero2` alcanza hasta 2,62× el rendimiento de una implementación MLX FP16 en GPU para documentos de 256 tokens, y reduce el tiempo de una suite de recuperación de 325 consultas de 601,5 s a 136,5 s en un M5 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de embeddings (modelo base `pplx-embed-v2-context-0.6b`); empaquetado como bundles Core ML multifunción de 4 etapas para ANE |
| Parametros totales | ~0,6B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 tokens en el modelo base; el paquete incluye variantes de 64, 128, 256 y 512 tokens, y enruta ventanas >512 a GPU |
| Tipos de cuantizacion | `W8A16` (pesos 8 bits, activaciones 16 bits) para ANE; pesos FP16 en `weights/` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` (Core ML compilado), `.npz` (FP16), `safetensors` (embed_tokens) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder de embeddings de ~0,6B parámetros orientado a recuperación de información y búsqueda semántica, con capacidad de manejar contextos de hasta 4096 tokens. Esta publicación no entrena el modelo: lo convierte a un formato ejecutable en Apple Neural Engine mediante Core ML, con cuantización `W8A16` y cuatro etapas multifunción que cubren distintas longitudes de secuencia (64, 128, 256 y 512 tokens).

La innovación técnica principal es el modo `hetero2` de `fast-pplx`, que combina GPU y ANE en paralelo para repartir el trabajo de inferencia. El paquete incluye pesos FP16 memory-mapped (`embed_tokens.safetensors`) y tokenizador. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación y búsqueda semántica.
- Soporte de contexto largo en el modelo base (hasta 4096 tokens), con enrutado a GPU para ventanas superiores a 512 tokens.
- Ejecución acelerada en Apple Neural Engine mediante Core ML (`W8A16`).
- Modo híbrido GPU+ANE (`hetero2`) para maximizar throughput.
- Procesamiento por lotes (`B=8`, `B=4`) y ventanas mixtas.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones locales de Apple Silicon: indexar y consultar documentos en un Mac sin depender de la nube, aprovechando la ANE para reducir consumo y latencia.
- Recuperación aumentada (RAG) en el dispositivo: generar embeddings de chunks de 128-512 tokens para un pipeline RAG local; el autor reporta 13,5k tok/s en S=128 en un M5 base.
- Búsqueda legal o documental de contexto largo: la suite de evaluación del autor incluye LegalBench-RAG 4K, lo que indica uso previsto en recuperación sobre documentos extensos.
- Clasificación y deduplicación de documentos: usar los embeddings para agrupar o filtrar grandes volúmenes de texto en pipelines de datos.
- Sistemas de recomendación basados en similitud de contenido: comparar embeddings de artículos, productos o consultas de usuario.
- Evaluación de recuperación a escala: procesar suites de cientos de consultas (el autor reporta 325 consultas en 136,5 s en M5) para benchmarking de sistemas de búsqueda.
- Procesamiento por lotes en servidores Mac: desplegar el paquete en Mac Studio o Mac mini para generar embeddings de forma continua con el modo `hetero2`.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparativa frente a `zainmerchan/pplx-embed-v2-context-0.6b-mlx`, FP16 GPU):

| Workload | Host | Stock MLX FP16 GPU | fast-pplx ANE (W8A16) | fast-pplx hetero2 (GPU+ANE) |
|---|---|---|---|---|
| S=128 docs | Base M5 | 11.707 tok/s | 13.542 tok/s (fast, 1,16×) | no disponible |
| S=128 docs | M4 Pro | 8.735 tok/s | 13.464 tok/s (fast, 1,54×) | no disponible |
| S=256 docs (B=8) | Base M5 | 10.384 tok/s | 13.407 tok/s (1,29×) | 27.234 tok/s (2,62×) |
| S=256 docs (B=8) | M4 Pro | 8.425 tok/s | 13.516 tok/s (1,60×) | 21.345 tok/s (2,53×) |
| B=1 query (S=15) | Base M5 | no disponible | 1.655 tok/s (9,06 ms) | 2.586 tok/s (5,80 ms) |
| B=1 query (S=15) | M4 Pro | 9,04 ms | 4,18 ms (baseline) | 2.309 tok/s (6,50 ms) |
| S=512 docs (B=8) | Base M5 | no disponible | 11.988 tok/s | 28.415 tok/s (1,46× GPU) |
| S=512 docs (B=8) | M4 Pro | no disponible | 12.175 tok/s | 19.060 tok/s (1,62× GPU) |
| mixed (24×~128 + 4×2048) | Base M5 | no disponible | no disponible | 22.273 tok/s (545,1 ms) |
| mixed (24×~128 + 4×2048) | M4 Pro | no disponible | no disponible | 15.212 tok/s (798,2 ms) |
| S=4096 windows (B=4) | M4 Pro / M5 | 1,26× más lento (M4 Pro) | no disponible | enruta >512 a GPU |

Suite de recuperación Tier-1 (NanoBEIR + LegalBench-RAG 4K, 325 consultas):

| Host | Stock MLX FP16 GPU | fast-pplx hetero2 | Mejora |
|---|---|---|---|
| Base M5 | 601,5 s (0,391 EOT) | 136,5 s (1,724 EOT, 0,7244, 2,34 GB) | 4,41× |
| M4 Pro | 723,1 s (0,325 EOT) | 167,3 s (1,407 EOT, 0,7241, 1,97 GB) | 4,33× |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon exclusivamente (Neural Engine + GPU). No es ejecutable en GPU NVIDIA ni en CPU x86.
- Memoria: el repo ocupa 1,3 GB; el autor reporta consumo de 2,34 GB (M5) y 1,97 GB (M4 Pro) durante la suite de recuperación.
- Hosts probados: Base M5 (24 GB) y M4 Pro (48 GB, con `--allow-contended`).
- Cabe en cualquier Mac con Apple Silicon y al menos ~4 GB de RAM libre; no requiere GPU dedicada.
- Despliegue: librería `fast-pplx` del proyecto `fast-silicon` (`hetero2`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: hasta 28.415 tok/s en S=512 (B=8) con `hetero2` en M5; latencia de consulta individual de 5,80 ms en M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pplx-embed-v2-context-0.6b-coreml-ane` (este) | ~0,6B | 4096 (base); 64-512 en ANE | Core ML + ANE, Apple Silicon | MIT | Hugging Face, 0 descargas |
| `zainmerchan/pplx-embed-v2-context-0.6b-mlx` | ~0,6B | 4096 (base) | MLX FP16 GPU, Apple Silicon | no disponible | Hugging Face |
| `perplexity-ai/pplx-embed-v2-context-0.6b` (base) | ~0,6B | 4096 | Pesos originales | no disponible | Hugging Face |

El paquete de este repositorio es una variante de despliegue del mismo modelo base que las otras dos entradas; la diferencia está en el backend (ANE/Core ML frente a MLX GPU) y en el rendimiento medido por el autor.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Exclusivo de Apple Silicon; no hay soporte para CUDA, ROCm ni CPU genérica.
- Los benchmarks publicados son del autor y se centran en throughput y una suite de recuperación concreta; no hay evaluación independiente ni resultados en benchmarks estándar como MTEB.
- El modelo base tiene 0,6B parámetros: su calidad de recuperación será inferior a la de modelos de embeddings mucho más grandes.
- No se documentan idiomas soportados; el uso multilingüe no está verificado.
- La licencia MIT del paquete no aclara necesariamente los términos del modelo base de Perplexity AI; conviene revisar la licencia del modelo original antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente y sin validación comunitaria.
- El rendimiento depende del modo (`bal` frente a `fast`) y de la contención del sistema; las cifras de M4 Pro se obtuvieron con `--allow-contended`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikewolfd/pplx-embed-v2-context-0.6b-coreml-ane
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b
- Implementación MLX de referencia: https://huggingface.co/zainmerchan/pplx-embed-v2-context-0.6b-mlx
- Proyecto `fast-silicon`: https://github.com/mikewolfd/fast-silicon
