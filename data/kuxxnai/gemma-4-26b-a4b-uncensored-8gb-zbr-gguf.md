# kuxxnai/Gemma-4-26B-A4B-Uncensored-8GB-ZBR-GGUF

## Resumen

Gemma-4-26B-A4B-Uncensored-8GB-ZBR-GGUF es una cuantización GGUF de tipo Q2_0 realizada por el usuario kuxxnai sobre el modelo base google/gemma-4-26B-A4B-it de Google. Se trata de un modelo de mezcla de expertos (MoE) con 25.233.142.046 parámetros totales (~25,2B) y aproximadamente 3,8B de parámetros activos por token (Top-8 sobre 128 expertos), empaquetado en un único fichero de 6,4435 GiB para caber en GPUs de 8 GB de VRAM con llama.cpp, Ollama o LM Studio sin kernels propietarios.

La relevancia técnica reside en el método de cuantización: los GGUF de 2 bits convencionales de este modelo quedaban en 7,72–9,24 GiB porque la dimensión `ne[0] = 704` de `ffn_down_exps` no es divisible por `QK_K = 256`, lo que forzaba el fallback a Q4_0/IQ4_NL (4,5 bpw). Al usar `Q2_0` (QK2_0 = 64, 2,25 bpw), `704 % 64 == 0` encaja de forma exacta y se evita el sobrecoste. El autor reporta una reducción del 37–38 % del KLD medio en WikiText-2 frente a `master`, protección de capas siempre activas (`ThinkA-6600M`) y una variante Uncensored obtenida mediante abliteración oblicua regularizada con Tikhonov.

El modelo es texto únicamente (pesos del decodificador, sin encoder de visión ni audio), soporta inglés y japonés según los metadatos, y hereda la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con MoE en las capas FFN (128 expertos, Top-8 activos); 704 -> 768 zero-padding ausente en este release |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | 16.384 tokens (verificado en Linux hasta 14.001 tokens de prompt); el contexto nativo del base no se detalla |
| Tipos de cuantizacion | Q2_0 (2,25 bpw) con imatrix; capas siempre activas en Q4_K e IQ4_NL; KV cache q8_0 o q4_0 |
| Idiomas soportados | en, ja |
| Licencia | gemma |
| Formato de pesos | GGUF (tensores GGML estándar, compatibles con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es Gemma-4-26B-A4B-it, una arquitectura MoE con 25,2B parámetros totales y ~3,8B activos, con 128 expertos y selección Top-8. La cuantización se ha realizado con PTQ y matriz de importancia (imatrix): el autor reporta haber codificado `Q2_0` con un encoder consciente de imatrix y firma de `d`, reduciendo el KLD medio en WikiText-2 un 37,4–38,2 % (1,8416 -> 1,1386–1,1529) frente a la línea master sin sobrecoste de formato (0 bytes). Además, la configuración `ThinkA-6600M` fija `attn_(q|k|v|output)` en Q4_K y `ffn_(gate|up|down)` compartido en IQ4_NL, lo que el autor cifra en una reducción del 46,4 % del mean_kld (0,9494 -> 0,5092) respecto a una v1 sin fijar capas, y recupera la coherencia del modo thinking (10/10 frente a 2/10).

La variante Uncensored aplica una abliteración oblicua post-RMSNorm en un solo paso, con proyección por similitud regularizada con Tikhonov, excluyendo los expertos enrutados, los routers y el `token_embd.weight` atado. El autor mide un incremento de 0,1114 de KLD medio (Top-1 83,02 %) frente a los 1,1490–1,1527 que ya introduce la cuantización a 2 bits. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO en el base, aunque por el sufijo `-it` se trata de un modelo instruido.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento en modo thinking (etiquetas think) coherente según las pruebas del autor (10/10 de cierre).
- Soporte de tool calling/function calling con sintaxis `<|tool_call>`: 8/8 en una comprobación de 8 prompts en estado nativo.
- Generación de código: HumanEval FULL 74,4 % según el autor.
- Aritmética y problemas matemáticos: GSM8K 87 % / 89 % reportados.
- Razonamiento multi-paso y agentes dentro de la ventana de contexto de 16K.
- Atención a instrucciones extendidas; el autor advierte de un error reproducible de aritmética mental (704 ÷ 256 con resto 188 frente a 192) que recomienda cubrir con una herramienta de cálculo.
- Sin visión ni audio: los pesos GGUF son únicamente del decodificador de texto.

## Casos de uso

- Asistente personal en portátil con GPU de 8 GB: con `-ub 64` y KV cache q8_0 en 16K, el modelo ocupa 6,44 GiB de pesos y deja margen para el contexto, ejecutándose a 94,1 tok/s en tg128 (RTX 4060 Laptop) según el autor; sirve para chat multi-turno y resúmenes locales sin depender de la nube.
- Automatización de agentes con tool calling: la sintaxis nativa `<|tool_call>` verificada en 8/8 permite enganchar funciones de búsqueda, ejecución de scripts o consultas a APIs en flujos de multi-step reasoning.
- Generación de código asistida en editor local: con HumanEval 74,4 % es apto para autocompletado y refactorizaciones de complejidad media, aunque el autor recomienda 12B-QAT cuando la precisión de código es prioritaria.
- Clasificación y resumen de documentos largos hasta 14K tokens de entrada en un flujo offline: el autor midió 1.158,37 tok/s de prefill en relleno de 14.001 tokens.
- Evaluación de modelos alineados frente a no alineados: disponer de las variantes Clean y Uncensored con el mismo pipeline permite comparar respuestas y medir deriva de alineación en condiciones controladas.
- Procesamiento de textos en japonés e inglés en entornos sin conexión, como transcripciones o correos, aprovechando que el modelo cabe en una GPU de consumo.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card y el repositorio asociado:

| Metrica | Valor | Contexto |
|---|---|---|
| HumanEval FULL | 74,4 % | Frente a 89,6 % de 26B Q4_K_M (-15,2 pp) y 79,3 % de 12B-QAT (-4,9 pp) |
| GSM8K | 87 % / 89 % | Dos mediciones reportadas; Clean y Uncensored equivalentes |
| Tool-call syntax | 8/8 | 8 prompts en sintaxis nativa `<|tool_call>` |
| tg128 (llama-bench) | 94,1 tok/s | RTX 4060 Laptop, perfil performance |
| Streaming real | ~88 tok/s | 365 tokens en 4,16 s, TTFT 0,05 s |
| Prefill 14K | 1.158,37 tok/s | Relleno de 14.001 tokens con Gemma turn tags |
| Generación tras prefill 14K | 73,87 tok/s | Pico GPU-wide 7.508 MiB, Offload=0 |
| KLD medio WikiText-2 | 1,1386–1,1529 | Frente a 1,8416 de master stock; -37,4 a -38,2 % |
| Abliteración (Stage 1) | +0,1114 KLD, Top-1 83,02 % | Respecto a la variante Clean |

## Requisitos de hardware

- VRAM para pesos: 6,4435 GiB (6.918.628.800 bytes) para el archivo Q2_0 ThinkA-6600M.
- VRAM total verificada: 7.549–7.589 MiB GPU-wide en Linux con `-c 16384`, KV cache q8_0 y `-ub 64`; en Ollama, `num_ctx 16384` con pico de 6.853 MiB.
- GPU verificada: Dell G15 con RTX 4060 Laptop (8.188 MiB), Bazzite Linux. Windows 11 no ha sido probado y el autor advierte de que el baseline WDDM (1,0–1,5 GiB) puede forzar spill a RAM compartida; sugiere `8K q8_0` o `8K–16K q4_0`.
- GPUs de gama superior (RTX 4070/4080, RTX 4090, A100, H100) pueden ejecutar el modelo con contextos mucho mayores y otros formatos de KV cache; no hay mediciones publicadas para esas tarjetas en la información disponible.
- Opciones de despliegue: llama.cpp (probado en stock b13559), Ollama y LM Studio; los tensores son GGML estándar, sin kernels propios.
- Obligatorio pasar `-ub 64` en GPUs de 8 GB: con `-ub 512` (por defecto) se asigna un buffer de cómputo de ~533 MiB que provoca OOM o spill.
- Throughput: 94,1 tok/s en decodificación y ~1.158 tok/s en prefill con la RTX 4060 Laptop; el autor no publica latencias para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Uncensored-8GB (Q2_0, este) | 25,2B totales, ~3,8B activos | 16.384 (probado 14K) | HumanEval 74,4 %, GSM8K 87–89 %, 94,1 tok/s RTX 4060 | gemma | GGUF en Hub |
| Gemma-4-26B-A4B Q4_K_M | 25,2B, ~3,8B activos | no disponible | HumanEval 89,6 % | gemma | ~15,64 GiB, requiere GPU > 16 GB |
| Gemma-4-12B-QAT | ~12B | no disponible | HumanEval 79,3 % | gemma | ~6,47 GiB, apto para 8 GB |
| GGUF 2-bit K/IQ convencionales de 26B-A4B | 25,2B | no disponible | no disponible | gemma | 7,72–9,24 GiB, no caben en 8 GB |

## Limitaciones y advertencias

- Pérdida de calidad por cuantización: el autor cuantifica -15,2 pp en HumanEval frente a Q4_K_M y -4,9 pp frente a 12B-QAT; para código se recomienda un modelo mayor de bits.
- Error aritmético reproducible en aritmética mental (704 ÷ 256 con resto 188 frente a 192) en varias semillas; conviene usar una calculadora o herramienta de Python.
- Riesgo de alucinación propio de un modelo de 2 bits y de un tamaño de ~3,8B activos; no se publican tasas medidas de alucinación.
- La variante Uncensored elimina la alineación oficial de Google, por lo que puede producir contenido sensible sin filtro; el usuario debe asumir la responsabilidad de uso.
- Licencia Gemma: existen restricciones y obligaciones de uso comercial; no es una licencia permisiva tipo MIT y conviene revisar los términos antes de desplegarlo en producción.
- El contexto verificado es de 16.384 tokens únicamente en una prueba de relleno hasta 14.001; no hay garantía de estabilidad en sesiones largas ni en los 16.384 completos.
- Windows 11 no ha sido probado; el modelo puede desbordar a RAM compartida en GPUs de 8 GB con escritorio activo.
- Sin capacidades de visión, audio ni per-layer embeddings, que solo aplican a Gemma-4-E2B y E4B.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad más allá de las pruebas del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/kuxxnai/Gemma-4-26B-A4B-Uncensored-8GB-ZBR-GGUF
- Repositorio del pipeline y benchmarks: https://github.com/KURENAI-beat/gemma4-8gb-zbr
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Referencias citadas por el autor: PR ggml-org/llama.cpp #33935 e Issue #34834 (no se proporcionan URLs directas en la información disponible)
