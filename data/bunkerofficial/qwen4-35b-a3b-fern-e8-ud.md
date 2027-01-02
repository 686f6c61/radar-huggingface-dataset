# BunkerOfficial/Qwen4-35B-A3B-Fern-E8-UD

## Resumen

Qwen4-35B-A3B-Fern-E8-UD (v3) es una cuantizacion hibrida publicada por BunkerOfficial sobre el modelo base Qwen/Qwen4-35B-A3B, de arquitectura MoE con 55,52 B de parametros totales y 3 B activos. El paquete combina dos esquemas de cuantizacion: Hadamard bilateral de bloque 512 + LDLQ con Hessian de rango completo y NF4 (4,125 bpw) para los bancos de expertos enrutados mas sensibles, y Hadamard de bloque 512 + LDLQ con retícula de Gosset E8 de 19 bits (2,44 bpw) para el resto, con las proyecciones criticas del tronco (GatedDeltaNet, atencion completa, hiperconexiones y expertos compartidos) protegidas en Q8_0.

El resultado es un paquete autocontenido de aproximadamente 26,85 GB que reduce los 113,65 GB en BF16 a 15,08 GB de pesos packed no-Engram mas 11,52 GB de tabla Engram Q4_0 mapeada por SSD sin consumo de VRAM. El repositorio incluye ademas el runtime completo de inferencia en Triton 3.2 con CUDAGraph para las 40 capas y un cache KV por fases en 16-APSK de dos anillos con compresion de 7,76x sobre las 10 capas de atencion completa.

Su relevancia practica es que ejecuta un modelo MoE de 55,52 B en una RTX 4090 con unos 15,47 GB de VRAM viva y 56-62 tok/s sostenidos, y ofrece un modo de bajo consumo (`--vram-mode low`) que transmite expertos frios desde RAM de CPU fijada para operar en GPUs de 6-8 GB. Los benchmarks publicados por el autor comparan directamente contra `unsloth/Qwen4-35B-A3B-GGUF UD-IQ2_M` en 604 preguntas oficiales, con un empate estadistico (83,44 % frente a 83,77 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con GatedDeltaNet, atencion completa, hiperconexiones y tabla Engram (modelo base Qwen4-35B-A3B) |
| Parametros totales | 55,52 B (32,21 B enrutados; 20,48 B en tabla Engram) |
| Parametros activos | 3 B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1 M de tokens citado en el analisis del cache KV (2,77 GB con APSK-16 en ese punto); no se detalla el maximo nativo del modelo base |
| Tipos de cuantizacion | NF4 con LDLQ (4,125 bpw), retícula E8 de Gosset de 19 bits (2,44 bpw), Q8_0, Q5_0, Q4_0, cache KV APSK 16 de dos anillos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ficheros .pt pre-empaquetados (core_q8.pt, q5_lm_head.pt, q8_embed.pt, 80 bancos MoE, 11,52 GB de Engram Q4_0); libreria `fern-e8-quant` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 40 bancos de expertos enrutados, combinando capas GatedDeltaNet (atencion de estado lineal) con 10 capas de atencion completa, proyecciones de hiperconexion y expertos compartidos. La cuantizacion es puramente post-entrenamiento (PTQ, sin healing) y aplica una asignacion por sensibilidad: los 24/40 `down_proj` y 11/40 `gate_up_proj` mas sensibles (38,3 % de los 32,21 B de parametros enrutados) se cuantizan con Hadamard bilateral de bloque 512, LDLQ con Hessian de bloque 8 de rango completo y NF4 con grupo g=128, lo que rinde 20,57 dB de SQNR. El resto de bancos usa Hadamard de bloque 512 y LDLQ con E8 de 19 bits y escalas por subbloque de g=256 a 2,44 bpw.

Los 424 tensores criticos del tronco (GatedDeltaNet, atencion completa, hiperconexiones y expertos compartidos) permanecen en Q8_0 pre-empaquetado, el `lm_head` en Q5_0 sin perdida, los embeddings residen en CPU sin ocupar VRAM y la tabla Engram de 20,48 B se almacena en Q4_0 con mmap sobre SSD. El runtime incluido usa kernels Triton 3.2 fusionados: prologo FWHT-512 en registro para el MoE y SwiGLU (6,38x mas rapido que una multiplicacion densa por H_512), GEMV Q8 con Split-K, decodificacion GatedDeltaNet fusionada con precision de 5,96e-8 y atencion Flash-Decode con `triton_gqa_decode_attn` sin copias. Un grafo CUDA cubre las 40 capas. El cache KV opcional `--kv-quant apsk16_2ring` comprime las 10 capas de atencion completa de 83,9 MB a 10,81 MB en 4K, con verificacion del 100 % (15/15) en tareas de recuperacion tipo needle de 512 a 3500 tokens.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B; el sufijo A3B indica 3 B de parametros activos por token.
- Razonamiento de multiples pasos y cadena de pensamiento (usado en los benchmarks con 4-shot CoT en GSM8K y 3-shot CoT en MMLU-Pro).
- Generacion de codigo: evaluado en HumanEval con 129/164 aciertos pass@1 (78,66 %).
- Matematicas: GSM8K con 93/100 a 4-shot CoT.
- Conocimiento general y multidisciplinar: MMLU-Pro con 94/140 (67,14 %) y ARC-Challenge con 188/200 (94,00 %) a 5-shot.
- Cache KV comprimido con APSK-16 de dos anillos para contextos largos, con recuperacion needle y 2-hop verificada entre 512 y 3500 tokens.
- Modo de bajo consumo de VRAM que sirve los expertos frios desde RAM de CPU fijada mediante `hot_expert_ids.pt`.
- Aceleracion de decodificacion con CUDAGraph completo de 40 capas y kernels Triton personalizados.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. Los idiomas soportados no estan disponibles.

## Casos de uso

- Servicio de generacion de texto en una unica RTX 4090: con 15,47 GB de VRAM viva y 56-62 tok/s sostenidos, es adecuado para servir un MoE de 55,52 B en una estacion de trabajo sin GPU profesional.
- Despliegue en portatiles o GPUs de 6-8 GB: el modo `--vram-mode low` transmite cada experto frio desde RAM fijada (unos 0,95 MB por experto), lo que permite ejecutar el modelo completo en hardware de consumo con menor throughput.
- Recuperacion sobre documentos largos y preguntas needle: el cache APSK-16 de dos anillos reduce el KV de 83,9 MB a 10,81 MB en 4K y mantiene recuperacion precisa verificada entre 512 y 3500 tokens, lo que lo hace util en RAG con documentos extensos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye el runtime Triton y los pesos en formato propio (`fern-e8-quant`), util para reproducir el resultado frente a `UD-IQ2_M` en 604 tareas oficiales.
- Investigacion sobre asignacion por sensibilidad en MoE: la separacion entre NF4-LDLQ y E8-LDLQ por sensibilidad de proyeccion permite medir el impacto de cada esquema por tipo de capa sin reentrenamiento.
- Generacion de codigo asistida en entornos con un solo acelerador: con HumanEval al 78,66 % pass@1, sirve para autocompletado y generacion de fragmentos en flujos internos donde el coste de GPU es limitado.
- Experimentacion con cuantizacion de cache KV: el modo APSK-16 permite evaluar contexto muy largo (hasta 2,77 GB de KV a 1 M de tokens) sin ampliar el presupuesto de VRAM.

## Benchmarks y rendimiento

El autor publica una comparativa en 604 preguntas de benchmarks oficiales, con temperatura 0,0, prompts identicos y sin fine-tuning, frente a `unsloth/Qwen4-35B-A3B-GGUF UD-IQ2_M` sobre `llama.cpp b13893` en RTX 4090. Los datos son autoconsorciados por el autor y no se ha verificado de forma independiente.

| Benchmark | Fern-E8-UD v3 (15,08 GB) | Unsloth UD-IQ2_M (15,09 GB) |
|---|---|---|
| WikiText-2 Stride-256 PPL | 7,7669 | 6,9620 |
| HumanEval pass@1 (164) | 129/164 (78,66 %) | 134/164 (81,71 %) |
| GSM8K 4-shot CoT (100) | 93/100 (93,00 %) | 89/100 (89,00 %) |
| ARC-Challenge 5-shot (200) | 188/200 (94,00 %) | 188/200 (94,00 %) |
| MMLU-Pro 3-shot CoT (140) | 94/140 (67,14 %) | 95/140 (67,86 %) |
| Total combinado (604) | 504/604 (83,44 %) | 506/604 (83,77 %) |
| VRAM viva a 4K (nvidia-smi) | 15,47 GB | 15,49 GB |
| Decodificacion sostenida (RTX 4090) | 56,4-61,7 tok/s | 129,9-133,8 tok/s |

Ademas, el autor reporta precision de 5,96e-8 en la decodificacion GatedDeltaNet fusionada y SQNR de 20,57 dB para los bancos NF4-LDLQ. No se han publicado resultados independientes ni evaluaciones sobre el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: 15,47 GB viva en RTX 4090 (nvidia-smi) para pesos packed de 15,08 GB no-Engram; el total descargado es de unos 26,85 GB incluyendo la tabla Engram Q4_0 de 11,52 GB almacenada en SSD.
- GPU recomendadas: NVIDIA RTX 4090 (referencia del autor, 56-62 tok/s); cualquier GPU con mas de 16 GB de VRAM y soporte CUDA para el runtime Triton 3.2.
- Modo de bajo consumo: `--vram-mode low` apunta a GPUs de 6-8 GB, con streaming de expertos desde RAM de CPU fijada; el throughput en ese modo no esta documentado.
- El runtime requiere Triton y CUDAGraph; no se menciona soporte para llama.cpp, vLLM, Ollama ni TGI, ya que el formato `fern-e8-quant` es propio.
- Latencia y throughput: 56,4-61,7 tok/s de decodificacion sostenida en RTX 4090 con grafo CUDA de 40 capas. No hay datos de latencia de prefill ni de throughput por lotes.
- La tabla Engram y los embeddings no consumen VRAM, lo que reduce el presupuesto frente a pesos convencionales del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano packed | Licencia | Rendimiento (604 tareas) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fern-E8-UD v3 | 55,52 B totales / 3 B activos | fern-e8-quant (safetensors y .pt) | 15,08 GB + 11,52 GB Engram | Apache 2.0 | 83,44 % (504/604) |
| unsloth/Qwen4-35B-A3B-GGUF UD-IQ2_M | Mismo modelo base | GGUF | 15,09 GB | Apache 2.0 | 83,77 % (506/604) |
| Qwen/Qwen4-35B-A3B (BF16) | 55,52 B totales / 3 B activos | safetensors | 113,65 GB | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada. La ventaja diferencial del paquete Fern-E8 es el cache KV APSK-16 y el modo de bajo consumo de VRAM; la desventaja es el throughput, aproximadamente la mitad que `UD-IQ2_M` con `llama.cpp`.

## Limitaciones y advertencias

- Los benchmarks son autoconsorciados por el autor y no hay verificacion independiente; ademas, la evaluacion comparativa usa un runtime distinto (`llama.cpp`) para el modelo de referencia, lo que introduce diferencias de backend.
- WikiText-2 PPL y HumanEval son peores que `UD-IQ2_M` (7,77 frente a 6,96; 78,66 % frente a 81,71 %), por lo que en tareas de codigo y modelado de lenguaje puro puede no ser la mejor opcion.
- El formato `fern-e8-quant` es propietario y no es compatible con llama.cpp, vLLM, Ollama ni TGI; su adopcion en produccion exige integrar el runtime Triton incluido y un entorno CUDA con CUDAGraph.
- El modelo base tiene 3 B de parametros activos y es susceptible de alucinacion en tareas factuales, como cualquier LLM de esa categoria; no se han publicado evaluaciones de sesgo ni de toxicidad.
- Los idiomas soportados no estan disponibles; no se puede asumir un rendimiento multilingue equivalente al del modelo base sin validarlo.
- La cuantizacion es PTQ sin healing, por lo que la perdida de calidad depende de la sensibilidad de cada capa; el autor declara una asignacion manual de 24+11 bancos a NF4 y el resto a E8.
- La modalidad de bajo consumo de VRAM depende de la latencia y el ancho de banda del enlace con la RAM de CPU fijada; no se reportan tasas de transferencia ni throughput en ese modo.
- El cache KV APSK-16 solo se ha verificado en tareas needle y de recuperacion de 2 saltos entre 512 y 3500 tokens; su efecto en tareas generativas largas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de redistribucion del runtime incluido no se detallan en la informacion disponible.
- La ficha del repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin comunidades de soporte ni incidencias conocidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BunkerOfficial/Qwen4-35B-A3B-Fern-E8-UD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia comparativa citada por el autor: `unsloth/Qwen4-35B-A3B-GGUF` (UD-IQ2_M) sobre llama.cpp b13893 (no se proporcionan enlaces directos en la informacion disponible)
- Papers, blogs, repositorios de codigo externos y demos: no disponible
