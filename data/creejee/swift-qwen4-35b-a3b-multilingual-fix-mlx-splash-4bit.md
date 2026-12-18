# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit (v2.0) es un modelo derivado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. Se trata de un merge quirurgico de cuatro modelos base: el esqueleto cuantizado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, los pesos de razonamiento en BF16 de `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de correccion multilingue (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`). El objetivo es eliminar la fuga de caracteres CJK y los bucles infinitos de razonamiento que aparecian en builds 4-bit anteriores, manteniendo compatibilidad con el runtime MLX y con el pipeline image-text-to-text.

La arquitectura subyacente es un transformer MoE con mecanismos hifenos: capas de atencion lineal Gated DeltaNet, hyper-connections, un expert compartido, un indice disperso (sparse indexer) y un cabezal MTP (multi-token prediction) nativo, ademas de vision. El modelo tiene 35B parametros totales con 3B activos por token, y se distribuye en formato MLX safetensors con cuantizacion mixta: expertos MoE enrutados a 4 bits y tronco/embeddings/lm_head a 8 bits (group_size=64, affine). El repo ocupa unos 70,1 GB, con un peso en disco estimado de ~33 GiB y ~20,9 GiB residentes con offload a SSD activado.

Su relevancia actual radica en que demuestra una receta reproducible de merge en precision mixta (BF16 -> LoRA en float32 -> cuantizacion 8-bit unica) que preserva la estructura de las LoRA con alta fidelidad (coseno medio de 0,999946 en los 190 modulos del tronco) y corrige problemas de deriva de cuantizacion en el estado recurrente de Gated DeltaNet. Esta pensado para ejecutarse en Apple Silicon (verificado en M5 Max de 64 GB) con los runtimes oMLX y Splash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (atencion lineal), hyper-connections, shared expert, sparse indexer y MTP nativo; soporte de vision |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (MoE, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos MoE enrutados a 4-bit; tronco, hyper-connections, shared expert, sparse indexer, embeddings, MTP y lm_head a 8-bit (group_size=64, affine, escalas/sesgos en bfloat16). Variantes oQ6e-mtp (6-bit) y oQ8e-mtp (8-bit) publicadas por el mismo autor |
| Idiomas soportados | no disponible (etiquetas: korean, multilingual-fix) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, ~3.260 tensores; sin tensores float16 (BF16: 2381, U32: 876, I64: 3) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge de cuatro componentes. El esqueleto `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` aporta la arquitectura cuantizada de forma mixta (expertos MoE enrutados a 4 bits; hyper-connections, shared expert, sparse indexer, embeddings y draft MTP nativo a 8 bits). Sobre ese esqueleto se transplantan en BF16 puro los 190 modulos del tronco (proyecciones de atencion y de Gated DeltaNet: `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`, `q_proj`, `k_proj`, `v_proj`, `o_proj`) y el `lm_head` de `ukisai/Swift-Qwen4-35B-A3B`. A continuacion se fusionan dos LoRA en float32 directamente sobre los pesos BF16: `Baguvics` (r=16, alpha=16, trunk_scale=1.0) sobre el tronco, y `LPFchan v3.2` (r=37, alpha=37, head_scale=0.80) sobre `lm_head`. Finalmente todo se cuantiza a 8-bit en una sola pasada con group_size=64.

La innovacion tecnica clave es evitar la doble cuantizacion: en builds anteriores se cuantizaba a 4-bit antes de fusionar LoRA en float16, lo que provocaba deriva en el estado recurrente $S_t$ de Gated DeltaNet, ruido en el enmascarado de `lm_head` y bloqueos de logit-mask (bucles infinitos de etiquetas think y fugas ocasionales de caracteres CJK). La receta v2.0 preserva la estructura LoRA con una similitud coseno media de 0,999946 (minimo 0,999883) entre el peso fusionado en fp32 y el cuantizado a 8-bit; el ratio de proyeccion direccional medio es 0,993436 (minimo 0,951279) y la similitud coseno del subespacio LoRA de 16 dimensiones es 0,982399 de media (minimo 0,917876). En `lm_head` se detectaron 223.789 filas de vocabulario activas, con una similitud coseno media por fila de 0,998790.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el autor solo documenta el proceso de merge y cuantizacion.

## Capacidades

- Generacion de texto y razonamiento conciso (hereda el comportamiento de razonamiento de UkisAI Swift).
- Razonamiento matematico (pruebas formales en coreano verificadas en los benchmarks del autor).
- Generacion de codigo y sistemas (casos de prueba con asyncio, ring buffers SPSC, concurrencia 2PL vs OCC).
- Capacidad multimodal image-text-to-text (pipeline declarado `image-text-to-text`, con vision nativa en el esqueleto `oQ4e-mtp`).
- Multi-token prediction (MTP) nativo para aceleracion de decodificacion.
- Correccion multilingue: eliminacion de fugas de caracteres CJK en respuestas en coreano (0 caracteres Han en los tests verificados de v2.0).
- Compatibilidad con Splash y oMLX (runtime assets, tokenizer-compat y chat_template.jinja incluidos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; los tests de codigo y matematicas sugieren capacidad de razonamiento extendido mediante etiquetas think, pero no se documenta soporte de agentes.
- Capacidad de thinking mode: si, mediante etiquetas think, con comportamiento anti-bucle verificado.

## Casos de uso

- Pruebas formales de matematicas en coreano y otros idiomas: el modelo fue validado con una prueba matematica en coreano (seed=42, 3.304 tokens, 290,11 tok/s, 0 caracteres Han), lo que lo hace adecuado para asistencia en demostraciones formales donde se requiere razonamiento extendido y consistencia linguistica.
- Generacion de codigo concurrente y sistemas: los tests de asyncio SPSC ring buffer y de comparativa 2PL vs OCC demuestran capacidad para razonar sobre estructuras de concurrencia; util en pipelines de generacion de codigo de sistemas donde el modelo debe mantener coherencia logica durante miles de tokens.
- Asistencia multilingue con foco en coreano: las dos LoRA de correccion multilingue eliminan la fuga de caracteres CJK en respuestas en coreano, lo que lo hace apto para atencion al cliente o documentacion tecnica en ese idioma sin contaminacion de caracteres.
- Despliegue local en Apple Silicon: con ~20,9 GiB residentes (offload a SSD activado) y ~33 GiB en disco, cabe en un Mac con 64 GB de memoria unificada (verificado en M5 Max), ideal para desarrollo local sin GPU dedicada.
- Razonamiento multimodal image-text-to-text: el pipeline declarado permite tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos escaneados, aunque el autor no documenta benchmarks especificos de vision.
- Razonamiento conciso con thinking mode controlado: la correccion de bucles de etiquetas think lo hace adecuado para entornos de produccion donde el razonamiento extendido debe terminar de forma fiable (los tests muestran reduccion de 2,4x en longitud de pensamiento en el caso 2PL vs OCC).
- Evaluacion comparativa de tecnicas de merge y cuantizacion: el repo documenta fidelidad de merge y benchmarks head-to-head, por lo que sirve como referencia reproducible para investigadores que estudian cuantizacion mixta en MoE.

## Benchmarks y rendimiento

El autor publica una comparativa head-to-head frente al baseline 4-bit de tronco con lm_head 8-bit (Track A), bajo muestreo anti-bucle identico (temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7), en Apple M5 Max 64GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2:

| Caso de prueba | Track A (4-bit tronco + 8-bit lm_head) | Track B v2.0 oQ4e (este repo) |
|---|---|---|
| Prueba matematica en coreano (seed=42, max_tokens=4096) | stop, 1.899 tok, 308,94 tok/s, 0 Han | stop, 3.304 tok, 290,11 tok/s, 0 Han |
| 2PL distribuido vs OCC (seed=43) | stop, 5.262 tok, 129,61 tok/s, 4 Han (fuga de "대기行列 길이") | stop, 2.998 tok (2,4x mas corto en etiquetas think), 129,07 tok/s, 0 Han |
| Asyncio SPSC ring buffer (seed=44, max_tokens=8192) | length, 8.192 tok, think=32.464 chars, content=0 (stall rep=3) | length, 8.192 tok, think=28.007 chars, content=0 |

Nota: la informacion proporcionada se corta en la ultima fila de la tabla; no se dispone del resultado completo del tercer caso para Track B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~20,9 GiB residentes con offload a SSD activado; ~33,0 GiB en disco para los pesos. En GPUs discretas, la memoria requerida seria equivalente a la residente mas el overhead del runtime MLX.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (verificado en Apple M5 Max de 64 GB). No se documentan pruebas en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, orientado a Apple Silicon.
- Cabe en GPU consumer: en Apple Silicon, si (Mac con 32 GB o mas, con offload a SSD para 32 GB; 64 GB para ejecucion comoda). En RTX 4090 (24 GB) no se documenta soporte MLX; requeriria conversion a otro formato.
- Opciones de despliegue: oMLX 0.8.6rc1 y Splash 1.7.6 (verificados por el autor); el repo incluye tokenizer-compat y chat_template.jinja para compatibilidad. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es directamente compatible).
- Latencia y throughput estimados: en M5 Max 64GB, 290,11 tok/s en el test de matematica en coreano (3.304 tokens generados) y 129,07 tok/s en el test 2PL vs OCC (2.998 tokens). El baseline Track A alcanzo 308,94 y 129,61 tok/s respectivamente, por lo que el rendimiento es practicamente equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (oQ4e-mtp, 4-bit) | 35B totales / 3B activos | no disponible | 290,11 tok/s (mat. coreano), 0 fugas Han | apache-2.0 | MLX safetensors, ~33 GiB disco |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B / 3B | no disponible | no disponible | apache-2.0 | MLX, ~45,4 GiB disco, ~28,7 GiB residentes |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B / 3B | no disponible | no disponible | apache-2.0 | MLX, ~57,8 GiB disco, ~36,3 GiB residentes |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit (baseline Track A) | 35B / 3B | no disponible | 308,94 tok/s (mat. coreano), 4 fugas Han en 2PL | no disponible | MLX 4-bit |

La comparativa se limita a las variantes del mismo autor y al baseline, ya que no se dispone de datos de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta evaluacion especifica; el modelo hereda el comportamiento de Qwen4-35B-A3B y de los merges LoRA, sin datos de calibracion.
- Limitacion de contexto: la longitud de contexto no esta disponible; los tests usan max_tokens de hasta 8.192, pero no se especifica la ventana maxima del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; sin embargo, los modelos base y LoRA fusionados pueden tener sus propias condiciones (no verificadas en la informacion disponible).
- Caveat de produccion: el modelo solo esta verificado en Apple Silicon con oMLX y Splash; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita su despliegue en infraestructura GPU tradicional.
- Caveat de cuantizacion: aunque la fidelidad del merge es alta (coseno medio 0,999946), los expertos MoE enrutados estan a 4-bit, lo que puede introducir degradacion en tareas sensibles a precision numerica no evaluadas.
- Caveat de benchmark: el tercer caso de prueba (Asyncio SPSC ring buffer) muestra content=0 en ambas pistas (stall por repeticion), lo que indica que el modelo aun puede fallar en tareas de generacion larga sin salida de contenido; la informacion del resultado de Track B esta truncada.
- Caveat de parametros: el recuento de parametros no esta verificado por el autor; las cifras de 35B/3B provienen de la nomenclatura del modelo.
- Caveat de idiomas: la lista de idiomas soportados no esta disponible; solo se confirma correccion de fugas CJK en coreano.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Modelo base esqueleto: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de correccion de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de correccion de lm_head: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
