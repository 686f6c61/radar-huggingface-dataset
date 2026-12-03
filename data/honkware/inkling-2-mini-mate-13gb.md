# Honkware/Inkling-2-Mini-MATE-13GB

## Resumen

Inkling-2-Mini-MATE-13GB es una cuantizacion mixta de precision del modelo base thinkingmachines/Inkling-2-Mini, publicada por Honkware bajo el formato propietario MATE (Mixed-bit Adaptive Trellis Encoding) y el metodo CPTC-TQIR. El modelo base es un transformer de tipo MoE con bucle (looped MoE) de 26.600 millones de parametros totales y 3.300 millones de parametros activos por token, con 128 expertos y top-8 en el enrutamiento. La cuantizacion reduce el checkpoint a 13,09 GB con un promedio de 3,50 bits por peso, lo que permite ejecutarlo en GPUs de consumo con 16-24 GB de VRAM a 32K de contexto.

La propuesta de valor es clara: mantener una fidelidad alta respecto al modelo original (perplejidad de 5,473 frente a 5,431 de referencia en wikitext-2, con un incremento de solo 0,042) mientras se reduce el peso a la mitad o menos de lo que ocuparia el modelo en BF16. Para ello emplea una distribucion de precision selectiva que mantiene las capas 6-17 en NVFP4/MXFP8 nativo, empaqueta los expertos enrutados en 3 y 4 bits y conserva embeddings y el drafter MTP en BF16/FP16.

El modelo incorpora un drafter especulativo nativo (DSpark/DFlare MTP) empaquetado en el mismo repositorio, junto con compresion de cache KV (4 bits para K, 2 bits para V en la parte global) y buffers de bucle companion. Todo el stack se distribuye bajo licencia Apache 2.0, aunque el runtime MATE es necesario para cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE), 24 capas fisicas / 48 visitas logicas, 128 expertos top-8 |
| Parametros totales | 26,6 mil millones |
| Parametros activos | 3,3 mil millones |
| Longitud de contexto | 32.768 tokens (configuracion de referencia del checkpoint) |
| Tipos de cuantizacion | MATE mixta CPTC-TQIR, 3,50 bpw promedio; expertos enrutados en 3/4 bits; capas 6-17 en NVFP4/MXFP8 nativo; embeddings y drafter MTP en BF16/FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MATE (`model.mate.safetensors`, `inkling_buffers.safetensors`, `mtp_drafter.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural relevante: el nucleo tiene 24 capas fisicas que se visitan 48 veces (24->48 looped visits), lo que duplica la profundidad efectiva sin duplicar el coste de memoria de pesos. El enrutamiento usa 128 expertos con top-8 por token, lo que explica la relacion entre 26,6B totales y 3,3B activos. La cuantizacion preserva esta topologia: los buffers de bucle se guardan aparte en `inkling_buffers.safetensors` y se aplica un esquema LoopQuant/LoopVQ con fijacion de capas L2, un `inkling_ctrl` fusionado en split-grid y buffers de anillo `dyn_conv4` por visita.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO) en la documentacion proporcionada. La cuantizacion MATE, por su parte, emplea una representacion trellis de 4 bits con asignacion mixta de bits por capa y una verificacion de calidad sobre wikitext-2-raw-v1:test con seq_len de 2048. El checkpoint incluye un drafter especulativo MTP nativo (DSpark/DFlare) que permite decodificacion especulativa con paridad exacta en modo greedy y verificacion por bloques conjunta (Joint Block Verification). La cache KV se comprime en runtime con el esquema `r4k_r2v` (4 bits para K, 2 bits para V en la parte global) mas cache deslizante en FP8/BF16.

## Capacidades

- Generacion de texto conversacional y de codigo, con temperatura recomendada de 0,6 y top-p 0,95 para chat y programacion.
- Razonamiento multi-paso mediante el bucle de 48 visitas logicas sobre 24 capas fisicas.
- Generacion de codigo en lenguajes de sistemas: el ejemplo de la model card solicita un ring buffer lock-free en C++20.
- Decodificacion especulativa integrada mediante drafter MTP, con modo greedy exacto token a token.
- Compresion de cache KV en runtime para sostener contextos largos en VRAM limitada.
- Servido compatible con APIs OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`) a traves de `mate run --serve`.
- Soporte de backend nativo CUDA para Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86), ademas de CPU x86-64 y ARM64 via Mojo/MAX.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en estaciones de trabajo con GPU de 16-24 GB: el checkpoint de 13,09 GB mas la cache KV comprimida permite mantener 32K de contexto en una RTX 4090 o similar, generando codigo C++20 y otros lenguajes de sistemas con el drafter especulativo activado para reducir latencia.
- Servicio de chat autohospedado con API compatible OpenAI: `mate run --serve` expone `/v1/chat/completions`, lo que permite sustituir llamadas a APIs propietarias en aplicaciones existentes sin cambiar el codigo cliente.
- Procesamiento de documentos largos en ingles: con 32K de contexto y compresion KV `r4k_r2v`, el modelo puede resumir o extraer informacion de contratos, informes tecnicos o articulos extensos en una sola pasada.
- Despliegue en flotas heterogeneas de GPU: el soporte nativo para Ampere, Ada, Hopper y Blackwell permite usar el mismo checkpoint en servidores con A100, L40S, H100 o RTX 4090, ajustando la ruta de computo automaticamente.
- Prototipado e investigacion en entornos con recursos limitados: la variante de 8,3 GB (2,50 bpw) permite ejecutar el modelo en GPUs de 12-16 GB, util para experimentar con arquitecturas MoE con bucle sin acceso a hardware de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse dos variantes (13 GB y 8,3 GB) con metricas de PPL, KLD y top-1 sobre wikitext-2, el repositorio sirve como referencia reproducible para estudiar el compromiso entre tamano y fidelidad.
- Inferencia en CPU para entornos sin GPU: el backend Mojo/MAX con AVX-512 VNNI, AVX2 y NEON permite ejecutar el modelo en x86-64 y ARM64, adecuado para pruebas o despliegues de baja concurrencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de calidad de la cuantizacion sobre wikitext-2-raw-v1:test (seq_len 2048, PPL de referencia 5,431). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 13GB (este repo) | 3,50 | 13,09 GB | 5,473 (+0,042) | 0,0139 | 95,21% |
| 8.3GB | 2,50 | 7,82 GB | 5,813 (+0,382) | 0,1201 | 86,78% |

## Requisitos de hardware

- VRAM minima para 32K de contexto: 16-24 GB con la variante de 13 GB; 12-16 GB con la variante de 8,3 GB.
- Desglose de memoria a 32K: 13,39 GB de pesos cuantizados mas drafter MTP, mas la cache KV comprimida (4 bits K / 2 bits V global con sliding en FP8/BF16).
- GPUs recomendadas: NVIDIA Blackwell (sm_120a) con ruta CUDA nativa completa (DP4A, PDL, Stream-K, R4KV de 128 splits); Ada/Hopper (sm_89/sm_90) con decodificacion MoE con bucle via CUDA-Graph; Ampere (sm_80/sm_86) con GEMV DP4A y KV comprimida.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos con 16 GB para la variante de 13 GB; la variante de 8,3 GB baja el umbral a 12 GB.
- Opciones de despliegue: `mate run` (Python, `pip install mate-llm[hf]`), servidor `mate-serve` en C++20 compilado con CMake, y backend CPU via Mojo 1.2 / MAX 26.7 sin dependencia de `libmax.so` en runtime.
- Throughput y latencia: no disponibles en la informacion proporcionada; el uso del drafter MTP con `--speculative auto` esta pensado para reducir la latencia de decodificacion manteniendo paridad con la distribucion objetivo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-MATE-13GB | 26,6B | 3,3B | 32K | Apache 2.0 | MATE safetensors |
| Inkling-2-Mini (base) | 26,6B | 3,3B | no disponible | Apache 2.0 | safetensors BF16/FP16 |
| Inkling-2-Mini-MATE-8.3GB | 26,6B | 3,3B | 32K | Apache 2.0 | MATE safetensors |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Requiere el runtime MATE (`mate-llm` o `mate-serve`) para cargar los pesos; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion introduce una degradacion medible: +0,042 de perplejidad y 95,21% de top-1 frente al modelo de referencia, aceptable pero no nula.
- La variante de 8,3 GB degrada mucho mas la calidad (+0,382 de PPL, 86,78% de top-1); no es equivalente a la de 13 GB.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad ni de sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion ni sobre la paridad exacta con el modelo base fuera de las metricas publicadas.
- El contexto maximo documentado es de 32K; no se indica soporte para ventanas mayores.
- La cache KV comprimida a 4/2 bits puede afectar a la fidelidad en tareas que dependen de recuperacion precisa de informacion en contextos largos, aunque no se publican metricas especificas de long-context.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Inkling-2-Mini-MATE-13GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de 8,3 GB: https://huggingface.co/Honkware/Inkling-2-Mini-MATE-8.3GB
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
