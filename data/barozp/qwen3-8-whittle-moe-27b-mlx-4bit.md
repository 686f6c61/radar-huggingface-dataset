# barozp/Qwen3.8-Whittle-MoE-27B-MLX-4bit

## Resumen

Qwen3.8-Whittle-MoE-27B-MLX-4bit es una conversión cuantizada a 4 bits para MLX del modelo logic65/Qwen3.8-Whittle-MoE-27B-A17.8B v2.1, un modelo de mezcla de expertos (MoE) derivado del denso Qwen/Qwen3.8-27B. La conversión la firma barozp y está pensada para ejecución en Apple Silicon mediante mlx-lm, aunque las pruebas documentadas se hicieron con el backend CUDA de MLX sobre una GPU RTX PRO 6000 Blackwell.

El modelo base parte de Qwen3.8-27B, un transformer denso de 27B parámetros con 64 capas y 262.144 tokens de contexto nativo. logic65 transformó cada FFN densa (anchura 17.408) en 64 expertos enrutados de anchura 192 más un experto compartido de anchura 5.120, con un router que selecciona 16 de los 64 expertos por token, resultando en 17.8B parámetros activos de 27B totales. Este checkpoint es solo texto: no incluye torre de visión ni cabeza MTP.

La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica de ejecutar un MoE de 27B en hardware de consumo con cuantización de 4 bits (15.16 GB de pesos); por otro, arrastra problemas de trazabilidad importantes, ya que el repositorio fuente dejó de estar disponible (HTTP 401 a 14 de diciembre de 2026) y el autor upstream ya publicó una versión posterior (v2.2.1) que no está reflejada aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE, derivado de Qwen3.8-27B denso) |
| Parametros totales | 27B (según model card del autor; recuento sin verificar) |
| Parametros activos | 17.8B (16 de 64 expertos enrutados por token) |
| Longitud de contexto | 262.144 tokens nativos (heredado de Qwen3.8-27B); no verificado tras la cuantización |
| Tipos de cuantizacion | 4-bit affine, group size 64 (4.504 bits por peso); routers mlp.gate y mlp.shared_expert_gate en 8-bit group 64 |
| Idiomas soportados | no disponible (solo se probó inglés en el smoke test) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 2.807 tensores, 15.16 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 64 capas. Cada capa sustituye la FFN densa original de Qwen3.8-27B (anchura 17.408) por 64 expertos enrutados de anchura 192 más un experto compartido de anchura 5.120. Un router selecciona 16 expertos por token, lo que da 17.8B parámetros activos sobre 27B totales. El checkpoint es solo texto: no incluye torre de visión ni cabeza MTP (`mtp_layers: 0`), por lo que no admite decodificación especulativa con MTPLX.

El post-entrenamiento lo realizó logic65 sobre el modelo base denso. Según reportan los autores, recién tallado el modelo puntuaba 4/39 en su batería de conocimiento; tras entrenar únicamente los 64 routers subió a 27/39. La versión v2.1 añadió entrenamiento anti-bucle (245 respuestas completas de profesor con top-32 logprobs) y una época de balanceo, con lo que la tasa de bucles en turno único bajó del 69% al 8%, los fallos de salida estructurada del ~75% al 22% y la batería de conocimiento quedó en 28/39. El método y el registro de fallos están en `WHITTLE_FINDINGS.md` del repositorio fuente, hoy inaccesible.

La conversión a MLX se hizo con `mlx_lm.convert --quantize --q-bits 4 --q-group-size 64` usando mlx 0.32.1 y mlx-lm 0.31.3, partiendo de los safetensors BF16 de la v2.1 (revisión `08741134dbc3`), no de un GGUF. No se midió divergencia KL ni perplejidad frente al original BF16.

## Capacidades

- Generación de texto conversacional y de un solo turno, con calidad no verificada más allá de dos pruebas de humo.
- Razonamiento aritmético básico: en el smoke test resolvió correctamente "17 * 23" (391) y listó los cinco primeros primos.
- Razonamiento multi-paso y agentes: no verificado; la model card indica explícitamente que no se probaron tool calling ni comportamiento de salida estructurada tras la cuantización.
- Soporte de tool calling / function calling: no disponible (no medido).
- Capacidades multilingües: no disponible; solo se probó inglés.
- Contexto largo: no verificado tras la cuantización, pese a los 262.144 tokens nativos del modelo base.
- Sin visión: el checkpoint es solo texto y no incluye torre de visión.
- Sin decodificación especulativa: al no haber cabeza MTP, no aplica MTPLX.

## Casos de uso

- Prototipado local en Apple Silicon: el tamaño de 15.16 GB permite cargar el modelo en Macs con memoria unificada de 24-32 GB o superior mediante mlx-lm, útil para experimentar con un MoE de 27B sin GPU dedicada (aunque el autor no lo probó en Mac).
- Servidor local compatible con OpenAI: `python -m mlx_lm.server` expone una API compatible con OpenAI para integrar el modelo en herramientas que ya hablan ese protocolo, con la salvedad de que el rendimiento en Mac no está medido.
- Experimentación académica con arquitecturas MoE talladas: sirve para estudiar el efecto de sustituir FFN densas por expertos enrutados y comparar con el Qwen3.8-27B denso original.
- Generación de texto de un solo turno en inglés: tareas de resumen, reescritura o respuesta a preguntas simples donde la tasa de bucles del 8% en turno único es tolerable.
- Evaluación de cuantización MLX 4-bit: como referencia práctica de qué cabe en 15 GB con group size 64 y routers en 8 bits, para comparar con otras cuantizaciones del mismo modelo base en GGUF.
- Pruebas de integración con mlx-lm: validar pipelines de conversión, carga de safetensors en 3 shards y ejecución del backend MLX (CUDA o Metal) en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que este archivo no tiene benchmark propio ni comparación de calidad (KL o perplejidad) frente al BF16 de origen. Los únicos datos medidos son:

| Prueba | Resultado |
|---|---|
| Aritmética "17 * 23" | 391 (correcto) |
| "List the first five prime numbers" | 2, 3, 5, 7, 11 (correcto) |
| Memoria pico en inferencia (MLX CUDA, RTX PRO 6000) | 16.77 GB |
| Throughput en generación (MLX CUDA, RTX PRO 6000) | ~43 tok/s |

Del modelo fuente, los autores reportan sobre su propia batería: 28/39 en conocimiento, 8% de tasa de bucle en turno único (desde 69%) y 22% de fallos de salida estructurada (desde ~75%). No son benchmarks estándar y no se han replicado sobre esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 16.77 GB de pico medidos con MLX en CUDA para esta cuantización de 4 bits; en Apple Silicon la memoria unificada necesaria sería similar o algo superior por los buffers de Metal (no medido).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la única verificada; por tamaño, cabría en GPUs con 24 GB o más (RTX 4090, RTX 3090, A10G, L4 con holgura justa) siempre que el backend MLX CUDA esté disponible.
- GPU de consumo: sí, en principio cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB quedaría muy ajustado y no está probado. En Apple Silicon, Macs con 24 GB o más de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server`). LM Studio y oMLX no están probados. MTPLX no es compatible por ausencia de cabeza MTP. Para GGUF equivalentes existen builds de logic65, mradermacher y scima.
- Latencia y throughput: ~43 tok/s en generación sobre RTX PRO 6000 con backend MLX CUDA. Sin datos en Mac ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| barozp/Qwen3.8-Whittle-MoE-27B-MLX-4bit (este) | 27B | 17.8B | 262.144 (no verificado) | MLX safetensors 4-bit | Apache 2.0 | Hub; fuente original caída (HTTP 401) |
| logic65/Qwen3.8-Whittle-MoE-27B-A17.8B-GGUF (v2.2.1) | 27B | 17.8B | 262.144 | GGUF | Apache 2.0 | Hub; versión más reciente que la aquí cuantizada |
| mradermacher/Qwen3.8-Whittle-MoE-27B-A17.8B-GGUF | 27B | 17.8B | 262.144 | GGUF | Apache 2.0 | Hub |
| Qwen/Qwen3.8-27B (denso, base) | 27B | 27B (denso) | 262.144 | safetensors BF16 | Apache 2.0 | Hub oficial |

No se encontró otra build MLX del mismo modelo en el Hub a 14 de diciembre de 2026. Las builds GGUF citadas no se compararon con esta conversión.

## Limitaciones y advertencias

- Repositorio fuente inaccesible: logic65/Qwen3.8-Whittle-MoE-27B-A17.8B devuelve HTTP 401 desde el 14 de diciembre de 2026, por lo que no se puede verificar qué pesos contiene exactamente la revisión `08741134dbc3` usada para la conversión.
- Desfase de versión: el autor upstream ya publicó la v2.2.1 (con `shared_expert_gate` reentrenado); este repo es v2.1 y no se actualizó. Además, la revisión usada (`08741134dbc3`) difiere de la que la model card GGUF de los autores asocia a v2.1 (`3ae1efa7`).
- Calidad no medida: no hay comparación con el BF16 de origen (KL, perplejidad) ni benchmark propio. Solo dos pruebas de humo.
- Tool calling, salida estructurada, contexto largo y multilingüismo no verificados tras la cuantización.
- Tasa de bucles del 8% en turno único reportada por los autores del modelo fuente, no medida sobre esta cuantización; puede degradarse con la cuantización a 4 bits.
- Sin cabeza MTP: no admite decodificación especulativa ni MTPLX.
- Solo texto: no hay torre de visión; el `mmproj` experimental del repo GGUF de los autores no forma parte de este repo.
- Sin probar en Apple Silicon: pese a ser una build MLX orientada a Mac, todas las pruebas documentadas se hicieron con backend CUDA.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.8-27B y la del derivado original antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen3.8-Whittle-MoE-27B-MLX-4bit
- Modelo fuente (caído, HTTP 401): https://huggingface.co/logic65/Qwen3.8-Whittle-MoE-27B-A17.8B
- GGUF del autor upstream: https://huggingface.co/logic65/Qwen3.8-Whittle-MoE-27B-A17.8B-GGUF
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Whittle-MoE-27B-A17.8B-GGUF
- GGUF de scima: https://huggingface.co/scima/Qwen3.8-Whittle-MoE-27B-A17.8B-GGUF-all-quants
- Modelo base denso: https://huggingface.co/Qwen/Qwen3.8-27B
- Log de conversión: `conversion_log.txt` dentro del repositorio de barozp
- Documento de método y fallos: `WHITTLE_FINDINGS.md` en el repositorio fuente (actualmente inaccesible)
