# junafinity/Gala-598M-MLX

## Resumen

Gala-598M es un modelo de lenguaje de pesos abiertos entrenado desde cero por junafinity (VeriSafe.Live) y publicado en formato MLX para Apple Silicon. No es un transformer convencional: combina un mixer Gated DeltaNet con estado recurrente de tamano fijo, un MLP disperso con enrutado por product-key memory y una ventana de atencion deslizante de 256 tokens. El resultado es un modelo de 598M parametros totales con unos 78M activos por token, disenado explicitamente para el perfil de hardware de un Mac (mucha memoria unificada, pocos FLOPs disponibles).

Su relevancia esta en dos frentes. Primero, demuestra que se puede entrenar y evaluar un LM no-transformer completo en una sola maquina (M3 Max, 40 nucleos de GPU, 128 GB) con MLX estandar, sin CUDA ni kernels personalizados. Segundo, su estado recurrente constante de 3,07 MB permite procesar flujos de hasta 10,5M de tokens con throughput plano (382-388 tok/s) y RAM pico de 5,3 GB, algo inalcanzable para un transformer de KV cache equivalente.

El modelo se publica con licencia Apache 2.0, solo en ingles, y con un checkpoint principal de 300M tokens de FineWeb-Edu mas un finetune curricular a 32k de secuencia. Es un artefacto de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer: 4 celdas desacopladas con Gated DeltaNet (estado fp32 de tamano fijo) + MLP disperso product-key-routed + atencion deslizante de 256 tokens |
| Parametros totales | 598M |
| Parametros activos | ~78M por token |
| Longitud de contexto | Entrenado a 1024 tokens; finetune curricular a 32k; demostrado en streaming hasta 10.485.760 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precision de entrenamiento; el autor ofrece servicios de cuantizacion MLX/GGUF pero no publica builds) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tokenizer GPT-2 BPE via tiktoken |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro celdas identicas y con pesos no compartidos. Cada celda aplica, en orden: un mixer Gated DeltaNet con estado de fast-weights fp32 de tamano fijo, un MLP "hoard" con enrutado por product-key memory (1.024 bloques de 64 neuronas, top-32 por token, implementado con `mx.gather_mm`, de modo que cada token toca el 3% de un pool de 537M parametros), una atencion de ventana deslizante de 256 tokens y un segundo MLP hoard. Las embeddings estan atadas. La motivacion declarada es acumular parametros y estado (barato en un Mac) y racionar FLOPs por token (el recurso escaso).

El entrenamiento usa Muon (lr 0.02, normalizacion de filas estilo NorMuon) en matrices ocultas y AdamW (3e-3) en el resto, con pesos maestros y estado del optimizador en fp32, computo en bf16, mixer GDN completamente en fp32, `mx.compile` (+7,5% de rendimiento), secuencia 1024, batch de 32.768 tokens, warmup de 100 pasos y cooldown lineal al 30%, grad clip 1.0. El throughput de entrenamiento medido es de ~11,3k tok/s en el M3 Max. Los datos son FineWeb-Edu: 120M tokens para los estudios de ablacion con tres semillas y 300M tokens para el checkpoint principal (val loss 3,581). No se menciona RLHF ni DPO; es un modelo solo preentrenado. El autor documenta una nota numerica relevante: calcular la inversa triangular del chunk mediante la identidad nilpotente exacta (I−A)(I+A²)(I+A⁴)… desborda en fp32 cuando las claves se correlacionan durante el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con GPT-2 BPE.
- Razonamiento y modelado de lenguaje general adquirido por preentrenamiento en FineWeb-Edu (contenido educativo y de referencia).
- Procesamiento de flujos muy largos en streaming: hasta 10,5M tokens con estado recurrente constante.
- Memoria de "esencia" o gist medible a lo largo del documento: la loss a profundidades de 2-4k tokens dentro de un documento es 0,36 mejor que a profundidad 0-256.
- Recuperacion verbatim limitada a la ventana de atencion de 256 tokens (100% en passkey retrieval dentro de la ventana; azar fuera de ella).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- No tiene vision, audio ni modo thinking.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion en arquitecturas lineales y recurrentes: el repositorio incluye codigo completo de entrenamiento, evaluacion y orquestacion en MLX puro, util para reproducir los experimentos de escalado de contexto y comparar contra transformers de FLOPs activos equivalentes.
- Procesamiento de documentos largos en local: con 5,3 GB de RAM pico y estado de 3,07 MB, se puede pasar un corpus de millones de tokens por un MacBook para obtener representaciones o perplejidad por documento sin gestionar KV cache.
- Clasificacion y filtrado de calidad de corpus: usar la loss por token del modelo como senal de rareza o de calidad en pipelines de curación de datos, aprovechando su entrenamiento sobre FineWeb-Edu.
- Prototipado de asistentes de texto en Apple Silicon: generacion de texto basica en ingles con `sample.py`, sin dependencias de CUDA, adecuada para demos y entornos de desarrollo en macOS.
- Estudio de memorizacion y retrieval: el checkpoint y los scripts de passkey retrieval permiten analizar empiricamente la frontera entre memoria recurrente (gist) y atencion exacta (verbatim) en modelos lineales.
- Base para finetuning ligero: al ser Apache 2.0 y 598M parametros, sirve como punto de partida para adaptaciones de dominio o de tono en ingles sobre hardware consumer, aunque el ecosistema de herramientas (LoRA, PEFT) no cubre esta arquitectura de forma nativa.
- Benchmarking de hardware: el script `bench_1m.py` mide throughput a distintas profundidades de contexto en un Mac concreto, util para caracterizar maquinas Apple Silicon.

## Benchmarks y rendimiento

Los unicos datos publicados son de loss de validacion y de caracterizacion de contexto, no de benchmarks estandar (MMLU, HumanEval, GSM8K no disponibles).

| Metrica | Gala-598M | Transformer-77M (FLOPs activos equivalentes) |
|---|---|---|
| Val loss, 120M tokens FineWeb-Edu (3 semillas) | 3,816 ± 0,008 | 3,887 ± 0,003 |
| Val loss, 300M tokens | 3,581 | 3,684 |
| Variante con embeddings atados | no disponible | 3,860 |
| Throughput de decodificacion a 32k | 382-388 tok/s (plano) | 134 tok/s (cae desde 643) |
| Estado/KV a 1M tokens | 3,07 MB constante | ~33 GB de KV estimados |
| Passkey retrieval en ventana (8k y 32k) | 100% (30/30) | no disponible |
| Passkey retrieval fuera de ventana | azar (20%) | no disponible |

La diferencia de calidad frente al transformer de FLOPs equivalentes es de aproximadamente 10 veces el ruido entre semillas, y se amplia al escalar datos. El throughput de ingesta del demo de 10,5M tokens es de unos 6 minutos con batch 1.

## Requisitos de hardware

- VRAM/RAM estimada: 5,3 GB de pico medido para el demo de 10,5M tokens en MLX con memoria unificada; el repo ocupa 2,3 GB.
- Hardware de referencia: MacBook con M3 Max, GPU de 40 nucleos, 128 GB de memoria unificada.
- Cabe en GPU consumer Apple Silicon con al menos ~8 GB de memoria unificada disponible; no hay soporte CUDA ni build para GPU NVIDIA.
- Despliegue: exclusivamente MLX (`mlx>=0.32`) con los scripts del repositorio (`sample.py`, `bench_1m.py`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: 382-388 tok/s de decodificacion sostenidos a cualquier profundidad de contexto en el M3 Max de referencia; ~11,3k tok/s en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gala-598M | 598M totales, ~78M activos | 32k entrenado, 10,5M demostrado | Gated DeltaNet + product-key MLP + ventana 256 | Apache 2.0 | MLX, Hugging Face |
| Transformer-77M (baseline del autor) | 77M | 1024 (hasta 32k en pruebas) | Transformer denso | no disponible | solo resultados en el paper |
| Modelos lineales/recurrentes de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con modelos de terceros en la informacion proporcionada; el unico contraste publicado es el baseline interno de 77M parametros con FLOPs activos equivalentes.

## Limitaciones y advertencias

- Recuperacion verbatim practicamente nula fuera de la ventana de 256 tokens: el estado recurrente transporta gist, no hechos exactos. Inadecuado para tareas de needle-in-a-haystack sobre documentos largos.
- Solo ingles; no hay capacidades multilingues.
- Modelo unicamente preentrenado: no ha pasado por RLHF ni DPO, por lo que no tiene alineamiento de instrucciones ni filtros de rechazo. Generara texto crudo de continuacion.
- Riesgo alto de alucinacion si se usa como asistente conversacional sin finetuning.
- Contexto de entrenamiento base de solo 1024 tokens; el uso a 32k requiere el checkpoint `gala_u_32k_ft.safetensors`.
- Ecosistema limitado: sin soporte en vLLM, llama.cpp, Ollama ni herramientas tipo PEFT/LoRA; la integracion requiere el codigo MLX del autor.
- Dependencia de hardware Apple Silicon; no hay ruta CUDA.
- Cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos de FineWeb-Edu y de los datos subyacentes antes de un uso comercial.
- El autor promociona servicios comerciales (fine-tuning, modelos sin censura, API hospedada) en la model card; no afecta a la licencia de los pesos, pero conviene separar el material tecnico de la promocion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junafinity/Gala-598M-MLX
- Sitio del autor: https://verisafe.live
- Dataset de assets del articulo: https://huggingface.co/datasets/junafinity/gala-article-assets
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper referenciado en los tags (arXiv:2605.21325): https://arxiv.org/abs/2605.21325
- Documentacion interna del repo: `PAPER.md`, `CHRONICLE.md`, `NOVELTY.md` y `results/` en el propio repositorio de Hugging Face
- Contacto del autor: info@verisafe.live
