# existentialbirds/Inkling-2-Mini-mlx-vlm-4bit

## Resumen

Inkling-2-Mini-mlx-vlm-4bit es una cuantización de 4 bits del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, convertida al formato mlx-vlm para su ejecución nativa en Apple Silicon. El checkpoint mantiene la arquitectura original del modelo base: un transformer con mezcla de expertos (MoE) y capas recurrentes en bucle ("inkling2_loop"), con 26.388.641.280 parámetros totales y 48 visitas de capa en bucle por token. El resultado pesa 17,27 GB (16,08 GiB, 5,24 bits por peso) y está pensado para inferencia local en Macs con chip M-series.

El modelo resuelve el problema de ejecutar un VLM de 26B parámetros en hardware de consumo sin renunciar a visión, tool calling ni contexto largo: soporta hasta 131K tokens de contexto y mantiene los expertos MoE enrutados en sus formatos originales (nvfp4 en las capas 0-19, mxfp8 en las 20-23) mientras cuantiza a 4 bits afines las capas densas de texto. La conversión la firma existentialbirds, un autor independiente, no Thinking Machines Lab, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra que un VLM MoE de 26B puede servirse en un M4 Max de 48 GB con 46,5 tok/s en decodificación single-stream y 93,3 tok/s agregados en c4, con memoria pico de 23,9 GiB en contextos de hasta 33K. Incluye además un drafter companion para decodificación especulativa y un runtime alternativo en Rust + Metal (Merlin) que alcanza 98-103 tok/s en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (inkling2_loop), vision tower inkling2_vision |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K tokens (validado a 132,8K) |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en capas densas; expertos MoE en nvfp4 (group_size=16) y mxfp8 (group_size=32); vision tower y router/loop state en BF16/FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout mlx-vlm: language_model.*, vision_tower.*) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que combina capas densas de atención con un mecanismo de bucle: cada token pasa por 48 visitas de capa en bucle, lo que multiplica la profundidad efectiva sin aumentar el número de parámetros. Incluye una torre de visión (inkling2_vision) que lo habilita como VLM image-text-to-text, y un router de MoE que decide qué expertos activar. La cuantización de existentialbirds respeta los formatos de origen de los expertos enrutados (nvfp4 en capas 0-19, mxfp8 en 20-23) para que el kernel `inkling2_grouped_expert_qmv` funcione sin recuantizar, y aplica 4-bit affine con group_size=64 a las capas densas de texto, embed_tokens y lm_head, reduciendo la lectura de decodificación de 6,30 a 3,03 GB por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card del checkpoint cuantizado no detalla el proceso de entrenamiento del modelo base; solo remite a la documentación de datos de entrenamiento de Thinking Machines Lab. La innovación técnica destacable de esta conversión es la preservación de precisión en los expertos (validada con coseno de logits de primer token de 0,9986-0,9996 y KL de 0,00000 nats frente al NVFP4 base) y el soporte de decodificación especulativa mediante un drafter DSpark.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131K tokens.
- Razonamiento con niveles de esfuerzo configurables vía `reasoning_effort` ("none", "low", "medium", "high"; por defecto 0,9).
- Visión: entrada image-text-to-text a través de la torre inkling2_vision (validado con `image_url`).
- Tool calling: soporta llamadas de herramientas en formato `inkling` (validado en las pruebas de soak).
- Generación de código con decodificación especulativa opcional (54,3 tok/s a T=0,6 con el drafter DSpark).
- Capacidades multimodales combinadas: chat, razonamiento, tool calls y visión en el mismo checkpoint.
- Recuperación de información en contexto largo (needle retrieval exacto 3/3 a 33,2K y 132,8K).
- Inferencia concurrente multi-stream (validado con 2 streams de 67,3K tokens).
- Idioma: únicamente inglés según la model card.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo genera código con decodificación especulativa activada (54,3 tok/s a T=0,6) y puede integrarse en editores o CLI sin depender de la nube, gracias a los 26B parámetros y al soporte de tool calling.
- Análisis de documentos largos con imágenes: con 131K tokens de contexto y torre de visión, permite procesar informes, contratos o papers que combinen texto extenso y figuras en una sola pasada, validado con recuperación exacta a 132,8K.
- Agentes multi-paso en local: el soporte de tool calling en formato `inkling` y los niveles de `reasoning_effort` permiten construir agentes que alternan razonamiento y llamadas a herramientas sin salir del Mac.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 131K) y despliegue vía servidor mlx-vlm en el puerto 8080, adecuado para prototipos y demos privadas.
- Procesamiento de imágenes en pipelines de datos: la modalidad image-text-to-text permite extraer descripciones, responder preguntas sobre capturas o clasificar contenido visual dentro de flujos batch en c4 (93,3 tok/s agregados).
- Inferencia de texto de alto rendimiento sin Python: el runtime Merlin (Rust + Metal) alcanza 98-103 tok/s en M4 Max para cargas single-stream text-only, útil en servicios ligeros o entornos embebidos donde no se quiere arrastrar el stack de Python.
- Investigación y evaluación de VLMs: al ser una cuantización fiel (KL 0,00000 nats frente al base NVFP4), sirve para reproducir experimentos del modelo original en hardware de consumo.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 Max 40c GPU, 48 GB, macOS 26.6.1, con mlx 0.32.5 y la rama `perf/inkling2-serving`, T=0,6 y `reasoning_effort="none"`:

| Metrica | Base NVFP4 | mlx-vlm stock + 4-bit | perf/inkling2-serving + flags |
|---|---:|---:|---:|
| Decodificacion c1 (mediana de 6) | 33,1 tok/s | 44,1 tok/s | 46,5 tok/s |
| Decodificacion agregada c4 | 16,2-34,7 tok/s (swap) | 79,4 tok/s | 93,3 tok/s |
| Prefill en frio (3,3K / 25,6K) | 333 / 307 tok/s | 551 / 524 tok/s | 591 / 547 tok/s |
| TTFT corto / arranque | 245 ms / 9,2 s | 198 ms / 7,3 s | 196 ms / 5,3 s |
| Memoria pico (<= 33K ctx) | 34,3 GiB | 29,9 GiB | 23,9 GiB |

Validación a T=0: coseno de logits de primer token 0,9986-0,9996 y KL de softmax 0,00000 nats frente al base NVFP4. Needle retrieval 3/3 exacto a 33,2K (23,9 GiB) y 3/3 exacto a 132,8K (22,7 tok/s de decodificación, 30,1 GiB). Soak concurrente 6/6 exacto en 2 streams de 67,3K (25,2 GiB). En Merlin (text-only, Rust + Metal): 98-103 tok/s en M4 Max, ~2,1x sobre mlx-vlm pipelined; con `--kv-f32` se obtiene paridad greedy 128/128 frente a MLX FP32 (100,5-101,0 tok/s, KL 7,21e-9 nats).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 16,08 GiB de pesos; memoria pico medida de 23,9 GiB con contexto <= 33K y 30,1 GiB a 132,8K.
- Hardware de referencia: Apple M4 Max 40c GPU con 48 GB de memoria unificada; el modelo requiere Apple Silicon con macOS y Metal.
- No cabe en GPUs consumer NVIDIA de 24 GB por el peso de los pesos (16,08 GiB) más KV cache y activaciones; no hay datos de despliegue en CUDA para este checkpoint.
- Despliegue vía mlx-vlm (servidor con `--prefill-step-size 512 --cache-limit 4294967296 --max-num-seqs 4`) o vía Merlin (Rust + Metal, requiere Rust 1.92+ y Xcode / Metal Toolchain).
- Decodificación especulativa opcional con el drafter `existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit` (`--draft-kind dflash --draft-block-size 5`), recomendada para código y no para prosa muestreada o batches c4.
- Throughput: 46,5 tok/s c1 y 93,3 tok/s c4 en M4 Max; 98-103 tok/s text-only en Merlin; TTFT de 196 ms y arranque de 5,3 s.
- Recomendación práctica: `--prefill-step-size 512` limita las asignaciones de máscara de atención a 6,1 GiB (frente a 24,3 GiB con 2048) para contexto de 131K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio checkpoint se compara contra el modelo base en formato NVFP4 (33,1 tok/s c1, 34,3 GiB pico) y contra mlx-vlm stock con 4-bit (44,1 tok/s c1, 29,9 GiB pico), siendo esta conversión la que ofrece mejor throughput y menor memoria (46,5 tok/s c1, 23,9 GiB pico). Para alternativas de la misma categoría (VLMs MoE de ~26B en Apple Silicon) no hay datos en la información disponible.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos específicos en la información disponible; el modelo base remite a la política de uso aceptable de Thinking Machines Lab.
- Alucinación: no hay datos publicados sobre tasas de alucinación; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en contextos largos.
- Licencia: Apache 2.0 para el checkpoint, pero sujeto a la Model Acceptable Use Policy de Thinking Machines Lab; revisar ambas antes de uso comercial.
- Autoría: la conversión la firma existentialbirds (autor independiente), no Thinking Machines Lab; los tensores y la configuración han sido modificados respecto al modelo base.
- Hardware: requiere Apple Silicon con macOS; no es desplegable en CUDA ni en GPUs consumer NVIDIA de 24 GB con este formato.
- Memoria: a contexto completo (131K) la memoria pico sube a 30,1 GiB; planificar el hardware en consecuencia.
- Decodificación especulativa: el drafter DSpark está pensado para código; en prosa muestreada o batches c4 puede degradar el rendimiento, según la model card.
- `reasoning_effort` sustituye a `enable_thinking` en la plantilla de chat; usar la etiqueta antigua puede no tener efecto.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/existentialbirds/Inkling-2-Mini-mlx-vlm-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter companion: https://huggingface.co/existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit
- Repositorio Peregrine (benchmarks): https://github.com/existential-birds/peregrine
- Repositorio Merlin (Rust + Metal): https://github.com/existential-birds/merlin
- Fork mlx-vlm con soporte Inkling2: https://github.com/existential-birds/mlx-vlm/tree/perf/inkling2-serving
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
