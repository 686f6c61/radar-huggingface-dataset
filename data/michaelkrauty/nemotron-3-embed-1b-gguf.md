# michaelkrauty/Nemotron-3-Embed-1B-GGUF

## Resumen

Nemotron-3-Embed-1B-GGUF es una conversión a formato GGUF del checkpoint `nvidia/Nemotron-3-Embed-1B-BF16` de NVIDIA, un codificador de texto bidireccional multilingüe diseñado para recuperación de información y búsqueda semántica. La conversión la mantiene el usuario michaelkrauty y no implica entrenamiento adicional: se trata de una redistribución cuantizada del modelo original, con variantes desde F32 hasta Q4_K_M pensadas para su uso con llama.cpp.

El modelo resuelve el problema de generar embeddings densos de alta calidad en entornos donde no se dispone de GPU de datacenter o de frameworks de inferencia pesados. Con 1.140.918.272 parámetros y vectores de salida de 2.048 dimensiones normalizados en L2, está orientado a pipelines de RAG, búsqueda semántica y clustering de documentos en más de 30 idiomas, incluidos español, inglés, árabe, hindi, chino y japonés.

Su relevancia actual radica en que permite ejecutar un codificador de retrieval de tamaño 1B en hardware de consumo (una RTX 4090 es suficiente para las variantes cuantizadas) manteniendo una fidelidad vectorial muy alta frente al checkpoint original en FP32, con cosenos medios superiores a 0,99 incluso en Q4_K_M y de 0,9997 en Q8_0, según las mediciones del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (no causal), familia Mistral 3 / Nemotron, encoder de texto |
| Parámetros totales | 1.140.918.272 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens verificados; el autor recomienda configurar `-c`, `-b` y `-ub` al máximo de tokens prefijados |
| Tipos de cuantización | F32, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | multilingüe: en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | NVIDIA OpenMDW 1.1 (incorpora material de Ministral-3-3B-Instruct-2512 bajo Apache 2.0) |
| Formato de pesos | GGUF (también disponible el checkpoint original en safetensors/BF16) |
| Dimensión de embedding | 2.048, normalizado en L2 |
| Pooling | mean pooling con inclusión del prefijo |
| Prefijos requeridos | `query: ` para consultas, `passage: ` para documentos indexados |
| Tamaño del repo | 10,6 GB |

## Arquitectura y entrenamiento

El modelo es un codificador de texto bidireccional (noncausal) basado en la arquitectura Mistral 3, según la etiqueta `mistral3` que emplea llama.cpp para cargarlo. Al ser bidireccional, la atención se calcula sobre toda la secuencia de entrada, lo que obliga a que la entrada completa con prefijo quepa en un único microbatch físico (`-ub`) durante la inferencia. La salida se obtiene mediante mean pooling enmascarado sobre las representaciones del último estado oculto, incluyendo los tokens del prefijo, y se normaliza en L2 para producir vectores de 2.048 dimensiones.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card de esta conversión no los detalla y remite al checkpoint original de NVIDIA. La innovación técnica relevante en esta distribución es la conversión fiel: el autor auditó tensor a tensor los formatos F32 y BF16 contra el `model.safetensors` original (146/146 tensores bit-exactos tras el interleaving de filas de RoPE), y generó las variantes cuantizadas desde F32 con `llama-quantize` sin importance matrix. Además, se publican parches opcionales de llama.cpp y un harness de validación de embeddings en el repositorio de GitHub asociado.

## Capacidades

- Generación de embeddings de texto densos de 2.048 dimensiones, normalizados en L2, para similitud coseno.
- Recuperación de información y búsqueda semántica mediante el esquema de prefijos `query: ` / `passage: `.
- Soporte multilingüe en más de 30 idiomas, con cobertura destacada de lenguas europeas, asiáticas y de Oriente Medio.
- Manejo de contextos largos de hasta 32.768 tokens verificados con Flash Attention activada.
- Compatibilidad con la API `/v1/embeddings` de `llama-server`, lo que facilita su integración como servicio HTTP compatible con clientes OpenAI.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no dispone de modo thinking, visión ni audio.
- Capacidad de clustering, deduplicación y clasificación semántica mediante las representaciones vectoriales.

## Casos de uso

- Búsqueda semántica en bases de conocimiento internas: indexar documentos con el prefijo `passage: ` y consultar con `query: `, almacenando los vectores de 2.048 dimensiones en un motor vectorial como Qdrant, Milvus o pgvector. La ventana de 32K permite indexar pasajes largos sin truncar.
- RAG (retrieval-augmented generation) en producción: usar el modelo como recuperador en pipelines que alimentan a un LLM generativo, desplegándolo con `llama-server --embedding` en una GPU de consumo para reducir costes frente a APIs de embeddings de terceros.
- Atención al cliente multilingüe: enrutar consultas de usuarios en español, inglés, árabe o hindi hacia la base de FAQ correcta mediante similitud vectorial, aprovechando la cobertura de más de 30 idiomas del modelo.
- Deduplicación y clustering de corpus: agrupar noticias, tickets o publicaciones científicas por proximidad coseno, con la variante Q8_0 como equilibrio entre fidelidad (coseno medio 0,99977) y consumo de VRAM (1.640 MiB en el conjunto corto).
- Búsqueda sobre literatura científica: el autor validó el modelo con pasajes de SciFact a 4.096 y 32.768 tokens, lo que lo hace adecuado para indexar artículos completos o secciones extensas.
- Clasificación y moderación de contenido: entrenar clasificadores ligeros sobre los embeddings congelados para detectar categorías temáticas o contenido sensible, evitando el coste de un LLM generativo.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y calcular afinidad por similitud coseno en tiempo real, con latencias de decenas de milisegundos por lote corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de retrieval (MTEB, BEIR u otros) en la información disponible. El autor sí publica mediciones de fidelidad vectorial y rendimiento de inferencia frente a la referencia FP32 de Hugging Face, ejecutadas en una RTX 4090 con llama.cpp `e0f142d5d` (0.8.0-dev build 12005), `-np 1 -ngl 99 -t 4 -nkvo` y KV en F16.

Conjunto corto (28 entradas multilingües y de casos límite, `-c 256`, Flash Attention activada):

| Formato | Tamaño (GB) | Coseno medio | Coseno mínimo | Tiempo medio (s) | VRAM pico muestreada (MiB) |
|---|---:|---:|---:|---:|---:|
| F32 | 4,572 | 0,999999822 | 0,999999125 | 0,016 | 4.830 |
| BF16 | 2,290 | 0,999988525 | 0,999859964 | 0,017 | 2.656 |
| Q8_0 | 1,220 | 0,999766266 | 0,998883402 | 0,011 | 1.640 |
| Q6_K | 0,944 | 0,998946525 | 0,992899218 | 0,012 | 1.376 |
| Q5_K_M | 0,844 | 0,996991001 | 0,989784743 | 0,013 | 1.282 |
| Q4_K_M | 0,749 | 0,990772550 | 0,966718115 | 0,012 | 1.192 |

Contexto largo (pasajes naturales de SciFact):

| Formato | Tokens HF | Flash Attention | Coseno | Tiempo (s) | VRAM pico (MiB) |
|---|---:|---|---:|---:|---:|
| BF16 | 4.096 | on | 0,999994466 | 0,269 | 3.028 |
| BF16 | 4.096 | off | 0,999998422 | 20,922 | 3.090 |
| BF16 | 32.768 | on | 0,997968206 | 4,390 | 8.386 |
| BF16 | 32.768 | off | abortado (RAM del host) | — | — |
| Q8_0 | 4.096 | on | 0,999776324 | 0,259 | 2.116 |
| Q8_0 | 4.096 | off | 0,999769643 | 26,680 | 2.068 |
| Q8_0 | 32.768 | on | 0,997886717 | 3,601 | 7.186 |
| Q8_0 | 32.768 | off | abortado (RAM del host) | — | — |

Los seis formatos coincidieron exactamente con las secuencias de token IDs de Hugging Face en las 28 entradas cortas, y las normas L2 de los vectores quedaron entre 0,999999940 y 1,000000040.

## Requisitos de hardware

- VRAM estimada para inferencia (medida por el autor, sin warmup): 1.192 MiB en Q4_K_M, 1.640 MiB en Q8_0, 2.656 MiB en BF16 y 4.830 MiB en F32 para entradas cortas (`-c 256`).
- Contexto largo: 2.116 MiB en Q8_0 y 3.028 MiB en BF16 a 4.096 tokens; 7.186 MiB en Q8_0 y 8.386 MiB en BF16 a 32.768 tokens, siempre con Flash Attention activada.
- GPU recomendadas: RTX 4090 (hardware usado en las mediciones), A100, H100 o cualquier GPU con al menos 8 GB de VRAM para contexto largo en Q8_0. Para 32K en BF16 conviene disponer de 10 GB o más.
- Cabe en GPU de consumo: sí, desde tarjetas con 2 GB para Q4_K_M en entradas cortas hasta 8 GB para 32K en Q8_0. Una RTX 3060 de 12 GB cubre todos los escenarios medidos.
- Opciones de despliegue: `llama-server` con `--embedding` (recomendado por el autor), `llama.cpp` en general, y cualquier runtime compatible con GGUF. Se requiere una build de llama.cpp con soporte de Nemotron-3-Embed (mistral3 noncausal), fusionado en el PR #30877.
- Latencia y throughput: 11–17 ms por entrada corta en todos los formatos; 259–269 ms a 4.096 tokens con Flash Attention; 3,6–4,4 s a 32.768 tokens. Sin Flash Attention, el coste a 4.096 tokens sube a 20,9–26,7 s, y a 32.768 tokens la ejecución se aborta por consumo de RAM del host.
- Ajuste crítico: al ser atención bidireccional, `-c`, `-b` y `-ub` deben fijarse al menos al número máximo de tokens prefijados, y conviene empezar con `-np 1`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos frente a otros modelos de embeddings en la información proporcionada. La siguiente tabla recoge únicamente características estructurales verificables del modelo frente a alternativas de la misma categoría, marcando como no disponible cualquier dato que no pueda confirmarse.

| Modelo | Parámetros | Contexto | Dimensión de embedding | Licencia | Formato GGUF |
|---|---:|---|---:|---|---|
| Nemotron-3-Embed-1B (esta conversión) | 1.140.918.272 | 32.768 | 2.048 | OpenMDW 1.1 | Sí (F32 a Q4_K_M) |
| BGE-M3 | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |
| E5-Mistral-7B-Instruct | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |
| Multilingual E5-Large | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Flash Attention debe permanecer activada a 32.768 tokens: desactivarla materializa buffers de atención no causal enormes (BF16 superó los 105 GiB de RAM del host y la ejecución se abortó).
- Casos límite del pre-tokenizador: los GGUF usan el pre-tokenizador `pixtral`/`tekken` de llama.cpp, cuya aproximación regex puede diferir del `tokenizer.json` exacto de NVIDIA en algunos límites de contracciones y marcas combinantes (por ejemplo, ciertas secuencias en hindi o árabe).
- Alcance de las pruebas: las mediciones cubren paridad vectorial con un solo slot (`-np 1`) frente a HF FP32, no batching multi-slot irregular ni benchmarks completos de retrieval. Hay que validar la calidad de recuperación sobre el corpus propio antes de migrar un índice.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso; cualquier expectativa en ese sentido es incorrecta.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de recuperaciones irrelevantes si se omite el esquema de prefijos `query: ` / `passage: ` o si se truncan entradas largas.
- Licencia OpenMDW 1.1 con material de terceros bajo Apache 2.0: conviene revisar `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de un uso comercial, especialmente por las obligaciones de atribución.
- La conversión la mantiene un tercero, no NVIDIA: la integridad debe verificarse con `sha256sum -c SHA256SUMS` tras la descarga.
- Rendimiento medido en una única GPU (RTX 4090) con una build concreta de llama.cpp; otras configuraciones pueden variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/michaelkrauty/Nemotron-3-Embed-1B-GGUF
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Repositorio de conversión y herramientas: https://github.com/michaelkrauty/nemotron-3-embed-gguf
- PR de llama.cpp con soporte Nemotron-3-Embed (mistral3 noncausal): https://github.com/ggml-org/llama.cpp/pull/30877
- Modelo base de terceros citado en la licencia: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
