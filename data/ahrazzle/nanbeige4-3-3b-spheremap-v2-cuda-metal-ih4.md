# ahrazzle/Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4

## Resumen

Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4 es un checkpoint cuantizado a 4 bits del modelo Nanbeige4.3-3B, publicado por el usuario ahrazzle. Se trata de un empaquetado experimental que reduce los pesos a 2,539 GiB mediante una tecnica propia denominada SphereMap v2, que combina rotacion de bloques con transformada de Hadamard y un kernel Triton fusionado para decodificar en GPU sin materializar pesos BF16. El modelo base lo desarrolla Nanbeige y tiene aproximadamente 2.660 millones de parametros fisicos en el Hub, con 4.169.800.704 parametros logicos segun la model card.

El interes de este checkpoint es practico: permite ejecutar un modelo de 3B con contexto de hasta 524.288 posiciones en una GPU de portatil con 8 GiB de VRAM (RTX 3080 Laptop), logrando 14,42 tok/s frente a 6,29 tok/s del modelo en BF16 y reduciendo el pico de memoria de 7.355 MiB a 3.293 MiB. La cuantizacion es agresiva pero preserva calidad: la perplejidad en chat baja un 12,54% respecto a la referencia BF16 en la evaluacion publicada.

Es relevante ahora porque las tecnicas de cuantizacion rotacional (Hadamard + 4 bits) y los kernels fusionados en Triton estan desplazando el limite de que modelos caben en hardware consumer, y este checkpoint documenta de forma inusualmente detallada sus metricas de SQNR, perplejidad, throughput y consumo energetico. No obstante, es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, y su soporte para Metal (macOS) no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con doble bucle (22 capas ejecutadas dos veces por forward, 44 llamadas de capa), hidden size 3072, 48 cabezas de atencion, 8 cabezas KV, intermediate size 10752 |
| Parametros totales | 2.660.514.816 fisicos (metadatos del Hub); 4.169.800.704 logicos segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 posiciones (max_position_embeddings); RoPE theta 120.000.000 |
| Tipos de cuantizacion | W4 IH-4 en bloques de 64 elementos rotados con Hadamard (154 matrices lineales); RMSNorm en BF16 (45 pesos); tablas embed_tokens y lm_head en W8 (I8 + escalas F16) decodificadas a BF16 en runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2.725.863.928 bytes, 2,539 GiB), con codigo custom (`nanbeige_spheremap.py`) |
| Vocabulario | 166.144 tokens |
| Revision upstream | `1839e48bbb22c1991b1b7ff53122a26d981fc82d` |
| SQNR de matrices W4 | 22,34-22,37 dB, media 22,35 dB (154 matrices) |
| SHA-256 del checkpoint | `a1dcaa194296acf7e15a30cc1287ba21ede2c13d6ff33fa7eb51ab14f120217f` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder-only con una peculiaridad estructural: 22 capas de decoder que se ejecutan dos veces por cada forward pass (44 llamadas de capa, "dual-loop"), con hidden size 3072, 48 cabezas de atencion y 8 cabezas KV (atencion con GQA de ratio 6:1), intermediate size 10752 y un vocabulario de 166.144 tokens. El contexto maximo declarado es de 524.288 posiciones con RoPE theta de 120.000.000, lo que indica un entrenamiento orientado a contexto largo.

La cuantizacion SphereMap v2 aplica una transformada de Hadamard de 64 puntos a cada bloque de 64 pesos antes de cuantizar a 4 bits, de modo que ningun peso individual domine el error de cuantizacion. Las 154 matrices lineales W4 se empaquetan como codigos de 4 bits; los 45 pesos RMSNorm se guardan directamente en BF16 y las dos tablas no atadas (embed_tokens y lm_head) se almacenan como W8 con escalas F16. Para lotes de decodificacion CUDA pequenos (hasta 4 tokens, modo eval), un kernel Triton fusionado aplica la rotacion de Hadamard al vector de activacion y acumula el producto punto de 4 bits en registros FP32 sin materializar pesos BF16 densos en GPU. Los chunks de prefill mas largos, dispositivos no CUDA, dtypes no soportados y rutas con gradientes caen a una decodificacion BF16 por tiles (`decode_rows`).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO), ya que la model card del checkpoint cuantizado no la incluye.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat propia y soporte de modo directo (`enable_thinking=False`) y modo thinking con etiquetas think.
- Razonamiento y resolucion de problemas: la evaluacion publicada cubre aritmetica, algebra, codigo, logica y explicacion conceptual.
- Generacion de codigo, segun los prompts de evaluacion incluidos en la model card.
- Contexto largo de hasta 524.288 posiciones, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles (pipeline text-generation).

## Casos de uso

- Asistente conversacional local en portatil: el checkpoint ocupa 2,539 GiB y pico 3.293 MiB de VRAM en una RTX 3080 Laptop de 8 GiB, lo que permite mantener un asistente de chat con contexto largo (hasta 524.288 posiciones) en hardware consumer sin depender de la nube.
- Razonamiento sobre documentos extensos: la ventana de 524.288 tokens con RoPE theta de 120M permite procesar libros, expedientes o bases de codigo completas en una sola pasada, algo inusual en modelos de 3B.
- Evaluacion de tecnicas de cuantizacion: el checkpoint documenta SQNR por matriz (22,34-22,37 dB), perplejidad frente a BF16 y KL por token (0,2777 nats/token), lo que lo convierte en una referencia reproducible para investigar cuantizacion rotacional de 4 bits.
- Prototipado de kernels Triton: el kernel fusionado que decodifica W4 sin materializar BF16 en GPU es un caso de estudio para desarrolladores que quieran implementar decodificacion de bajo nivel en CUDA.
- Generacion de codigo en entornos con VRAM limitada: con 14,42 tok/s en una GPU de portatil y soporte de plantilla de chat, es viable como autocompletado o asistente de codigo local en equipos sin GPU de datacenter.
- Educacion e investigacion en eficiencia energetica: las mediciones de energia por token (5,17 J/tok frente a 8,27 J/tok del BF16, -37,4%) sirven para estudiar el impacto de la cuantizacion en el consumo, aunque el propio autor advierte que son lecturas no controladas de portatil.
- Despliegue en macOS con Metal: el tag incluye Metal, pero el autor indica que la ejecucion en Metal no esta verificada, por lo que solo es un caso de uso potencial pendiente de validacion.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (289 predicciones next-token sobre un dialogo de cuatro turnos):

| Metrica | Este checkpoint | Referencia BF16 |
|---|---:|---:|
| Perplejidad de chat (chunks de 8 tokens) | 119,68 | 136,84 (-12,54%) |
| Perplejidad de chat (chunks de 1 token) | 120,38 | 139,36 |
| Top-1 exact token match (8 tokens) | 79,24% (229/289) | referencia |
| Top-1 exact token match (1 token) | 78,89% (228/289) | referencia |
| KL desde BF16 (nats/token, 8 tokens) | 0,2777 | referencia |
| Logit RMSE (8 tokens) | 1,196 | referencia |
| Logits NaN o Inf | 0 | 0 |

Throughput y memoria en NVIDIA GeForce RTX 3080 Laptop GPU (8 GiB VRAM), decodificacion autoregresiva de 128 tokens, batch=1, calentado:

| Metrica | Referencia BF16 | Este checkpoint |
|---|---:|---:|
| Throughput de decodificacion (tok/s) | 6,29 | 14,42 (2,29x) |
| Pico de memoria de placa (MiB, ventana NVML) | 7.355 | 3.293 (-55,2%) |

Chat directo completo de 5 prompts (prefill y EOS incluidos):

| Metrica | Referencia BF16 | Este checkpoint |
|---|---:|---:|
| Throughput (tok/s) | 6,45 | 13,41 |
| Pico de memoria de placa (MiB, nivel de ejecucion) | 7.365 | 3.329 |

Eficiencia energetica (telemetria provisional no controlada de portatil, 128 tokens):

| Cantidad | Este checkpoint | Referencia BF16 |
|---|---:|---:|
| Potencia media de placa (W) | 74,56 | 51,98 |
| Energia por token generado (J/tok) | 5,17 | 8,27 (-37,4%) |
| Tokens generados por julio (tok/J) | 0,193 | 0,121 |
| Energia de ejecucion (Wh) | 0,184 | 0,294 |

Chat directo de 5 prompts:

| Cantidad | Este checkpoint | Referencia BF16 |
|---|---:|---:|
| Potencia media de placa (W) | 76,53 | 53,02 |
| Energia por token generado (J/tok) | 5,71 | 8,23 |
| Energia de ejecucion (Wh) | 1,143 | 1,629 |

La evaluacion de chat con 5 prompts (aritmetica, algebra, codigo, logica y explicacion conceptual) en modo directo (384 tokens max) y thinking (512 tokens max) aparece en la model card, pero la tabla esta truncada en la informacion proporcionada, por lo que no se pueden reproducir los resultados por prompt.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,539 GiB de pesos en disco; pico medido de 3.293 MiB durante decodificacion de 128 tokens y 3.329 MiB en chat directo de 5 prompts en una RTX 3080 Laptop de 8 GiB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GiB de VRAM para aprovechar el kernel Triton fusionado; el modelo fue medido en una NVIDIA GeForce RTX 3080 Laptop GPU (8 GiB). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en RTX 3080 Laptop (8 GiB) con margen amplio; no hay mediciones en otras consumer GPU.
- Opciones de despliegue: libreria `transformers` con codigo custom (`nanbeige_spheremap.py`); el kernel Triton fusionado solo se activa en CUDA con lotes de decodificacion de hasta 4 tokens en modo eval. En dispositivos no CUDA, dtypes no soportados o rutas con gradientes se usa la ruta BF16 por tiles. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 14,42 tok/s en decodificacion de 128 tokens (batch=1) y 13,41 tok/s en chat directo de 5 prompts, ambos medidos en RTX 3080 Laptop con CUDA. La ejecucion en Metal no esta verificada.
- Consumo energetico: 74,56 W de media en decodificacion de 128 tokens y 5,17 J/tok, segun telemetria NVML no controlada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4 (este) | 2.660.514.816 fisicos / 4.169.800.704 logicos | 524.288 | 14,42 tok/s y 3.293 MiB en RTX 3080 Laptop; perplejidad de chat 119,68 | Apache-2.0 | Hugging Face, 0 descargas |
| Nanbeige/Nanbeige4.3-3B (referencia BF16) | 4.169.800.704 logicos | 524.288 | 6,29 tok/s y 7.355 MiB en RTX 3080 Laptop; perplejidad de chat 136,84 | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de 3B cuantizados a 4 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos reales es frente al modelo base en BF16: el checkpoint cuantizado es 2,29x mas rapido en decodificacion, usa un 55,2% menos de memoria de placa y reduce la perplejidad de chat un 12,54% en la evaluacion publicada. No se dispone de comparativas con modelos equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- La cuantizacion a 4 bits introduce error: SQNR medio de 22,35 dB y KL de 0,2777 nats/token frente a BF16, con un 20,76% de tokens en los que el top-1 no coincide con la referencia.
- El kernel Triton fusionado solo se activa en CUDA con lotes de decodificacion de hasta 4 tokens en modo eval; el resto de rutas cae a decodificacion BF16 por tiles, con el coste de rendimiento correspondiente.
- El tag incluye Metal, pero el autor indica explicitamente que la ejecucion en Metal, su potencia y su throughput no estan verificados.
- Las mediciones de energia son lecturas no controladas de portatil (estado termico, temperatura ambiente, curva de ventilador y limites dinamicos de potencia variables); el propio autor advierte que no son una afirmacion de eficiencia controlada.
- La evaluacion de chat con 5 prompts esta truncada en la informacion disponible, por lo que no se pueden verificar los resultados por prompt.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados, tool calling ni capacidades de agente.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint depende de codigo custom (`nanbeige_spheremap.py`) y de un kernel Triton que deben auditarse antes de desplegar en produccion.
- El modelo base tiene una arquitectura inusual (22 capas ejecutadas dos veces por forward), lo que puede complicar la integracion con herramientas que asumen un numero de capas estandar.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el despliegue depende de `transformers` con codigo custom.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Licencia: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4/blob/main/LICENSE
- Aviso de licencia upstream: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4/blob/main/NOTICE_UPSTREAM_LICENSE.txt
- Recibo de evaluacion: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4/blob/main/eval_r4_fused_receipt.json
- Manifiesto de cuantizacion: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-SphereMap-v2-CUDA-Metal-IH4/blob/main/quant_manifest.json
