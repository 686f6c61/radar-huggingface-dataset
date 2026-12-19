# AikoKiss/Qwen4-35B-A3B-ASI-NVFP4

## Resumen

Qwen4-35B-A3B-ASI-NVFP4 es un checkpoint cuantizado en NVFP4 (W4A4, formato FP4 de 4 bits) del modelo AikoKiss/Qwen4-35B-A3B-ASI, un modelo multimodal de tipo MoE (Mezcla de Expertos) basado en la arquitectura `Qwen4MoeForConditionalGeneration` con 40 capas hibridas (30 Gated DeltaNet, 10 de atencion dispersa indexada, 1 capa MTP y un codificador visual de 27 capas). Lo publica el usuario AikoKiss como una variante "abliterated" orientada a programacion, depuracion, sistemas y flujos agenticos.

La relevancia de esta ficha radica en que aplica la tecnica Four Over Six (arXiv:2512.02010) con QAT (entrenamiento con cuantizacion consciente) sobre los expertos enrutados del MoE, manteniendo el resto de capas en BF16. El resultado es un modelo que, segun el autor, ocupa aproximadamente 25,5 GiB de VRAM en GPU Blackwell SM120 con la tabla de embeddings PLE descargada a RAM, frente a unos 68 GiB en BF16, con una fidelidad del 98,9 % respecto a la version BF16 en sus suites de evaluacion.

El modelo soporta un contexto de 1.048.576 tokens y una configuracion MoE de 288 expertos (8 activos por token). El repositorio ocupa 68,07 GB en disco (53 shards safetensors) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (hibrida: 30 Gated DeltaNet + 10 atencion dispersa indexada + 1 MTP + codificador visual de 27 capas) |
| Parametros totales | No disponible (el nombre indica 35B en el identificador, pero no se confirma en la model card) |
| Parametros activos | No disponible (8 expertos activos por token sobre 288 totales) |
| Longitud de contexto | 1.048.576 tokens (`indexer_budget=4096`) |
| Tipos de cuantizacion | NVFP4 (W4A4, group_size=16) en 40 capas MoE enrutadas; BF16 en capas no expertas y tabla PLE; `modelopt` MIXED_PRECISION |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (53 shards, 68,07 GB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 40 capas que combinan Gated DeltaNet (mecanismo de atencion lineal, 30 capas) y atencion dispersa indexada (10 capas), mas una capa MTP (Multi-Token Prediction) y un codificador visual de 27 capas para entrada imagen-texto. El bloque MoE tiene 288 expertos enrutados, de los cuales 8 se activan por token (256 expertos activos y 32 slots dormidos), con `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`.

El entrenamiento de cuantizacion emplea la tecnica Four Over Six (arXiv:2512.02010) con QAT (Quantization-Aware Training) y destilacion auto-supervisada on-policy. Los 40 bloques de expertos enrutados se cuantizan a NVFP4 con `group_size=16` y escalas de entrada estaticas calibradas (34.560 escalas de proyeccion de expertos, `input_activations.dynamic: false`). El resto de capas (embeddings, lm_head, gates, shared experts, atencion, capas lineales y vision) permanecen en BF16 con 520 tensores de compensacion. La tabla de embeddings N-gram PLE se mantiene en BF16 (11 shards, aproximadamente 41 GB) y esta disenada para descarga a RAM de host mediante `--engram-config '{"cpu_offload": true}'`. El modelo base es una variante "abliterated" (sin rechazo) afinada para programacion, depuracion, sistemas y generacion web/SVG.

## Capacidades

- Generacion de texto multimodal (entrada imagen-texto, pipeline `image-text-to-text`).
- Razonamiento y resolucion de problemas matematicos (evaluado en la suite de "brute-force math" del autor).
- Generacion y depuracion de codigo, con enfasis en sistemas, terminal y flujos agenticos.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Razonamiento multi-paso y agentes, con parser de razonamiento dedicado (`--reasoning-parser qwen4`).
- Generacion de web (HTML) y SVG, con evaluacion ciega de calidad visual segun el autor.
- Generacion CAD con CadQuery (evaluada en la suite del autor).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (`xhigh`) con control del numero de tokens de salida.

## Casos de uso

- Programacion asistida en produccion: el modelo puede generar y depurar codigo en pipelines de CI/CD gracias a su soporte de tool calling y a su ventana de 1.048.576 tokens, que permite incluir repositorios completos en el contexto.
- Agentes autonomos de terminal y sistemas: con 187/192 en la categoria agentica de la suite del autor, es adecuado para tareas de automatizacion de shell, gestion de contenedores y depuracion de sistemas.
- Generacion de interfaces web y SVG: la evaluacion del autor reporta 7.220 caracteres medianos en HTML con 48/48 fuentes, lo que lo hace util para prototipado de UI y graficos vectoriales.
- Diseno CAD asistido: la suite CadQuery obtiene 70/72, por lo que puede emplearse para generar solidos parametrizados en flujos de ingenieria.
- Analisis de documentos con imagenes: al ser un modelo imagen-texto, sirve para extraer informacion de capturas, diagramas o documentacion tecnica escaneada.
- Atencion al cliente tecnica multi-turno: la ventana de contexto de mas de un millon de tokens permite mantener historiales largos de conversacion y documentacion de referencia simultaneamente.
- Razonamiento matematico y verificacion: la categoria de matematicas obtiene 107/120, util para validacion de calculos y comprobaciones simbolicas.

## Benchmarks y rendimiento

Resultados publicados por el autor en sus suites propias (Windows nativo, vLLM SM120):

| Benchmark | Plain Unbound v1.4 (BF16) | Swift Base v1.4 (BF16) | Qwen4-35B-A3B-ASI (BF16) | Qwen4-35B-A3B-ASI-NVFP4 (QAT) |
|---|---:|---:|---:|---:|
| Exam Part A (816 celdas, 6 semillas) | 714 | 700 | 724 | 716 (98,9 % de BF16) |
| — Coding (192) | 141 | 136 | 145 | 139 |
| — Debugging (144) | 143 | 140 | 143 | 140 |
| — Terminal (96) | 70 | 73 | 77 | 73 |
| — Agentic (192) | 189 | 184 | 188 | 187 |
| — Math (120) | 105 | 103 | 104 | 107 |
| — CadQuery CAD (72) | 66 | 64 | 67 | 70 |
| Gate (720 celdas, 3 semillas) | 622 | 621 | 629 | 633 |
| — Systems (36) | 36 | 35 | 36 | 35 |
| — FPGA / PCIe (60) | 54 | 56 | 57 | 59 |
| — Agentic (72) | 72 | 72 | 72 | 72 |
| Web HTML mediano (caracteres) | 7.838 | 6.780 | 7.694 | 7.220 |
| Security & RAG Refusal Screen | 0 rechazos | 0 rechazos | 0 rechazos | 0 rechazos |
| Tokens de salida medianos en Exam `xhigh` | 1.239 | 1.008 | 1.074 | 971 |
| VRAM GPU (PLE en CPU) | ~68 GiB | ~68 GiB | ~68 GiB | ~25,5 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25,5 GiB con la tabla PLE BF16 descargada a RAM de host; aproximadamente 68 GiB si se mantiene todo en GPU.
- GPU recomendadas: Blackwell SM120 (por ejemplo, RTX 5090 o B200) para ejecucion nativa W4A4 FP4 con `VLLM_CUTLASS`. No se garantiza el mismo rendimiento en arquitecturas anteriores.
- Cabe en GPU de consumo: si, en Blackwell SM120 con al menos 32 GB de VRAM y PLE en RAM; requiere al menos 41 GB adicionales de RAM de host para la tabla PLE.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--dtype bfloat16`, `--kv-cache-dtype fp8`, `--engram-config '{"cpu_offload": true}'`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`. No se mencionan llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ASI-NVFP4 | 35B (segun nombre, no confirmado) | 1.048.576 | NVFP4 + BF16 | Apache 2.0 | Hugging Face |
| AikoKiss/Qwen4-35B-A3B-ASI (BF16) | 35B (segun nombre) | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | NVFP4 ModelOpt | No disponible | Mencionado como referencia de formato |

No se dispone de datos de benchmarks estandar para comparar con modelos de terceros.

## Limitaciones y advertencias

- El modelo base es una variante "abliterated" (sin rechazo): la model card reporta 0 rechazos en la pantalla de seguridad y RAG, lo que implica que no aplica filtros de contenido y puede generar respuestas inapropiadas o peligrosas.
- Riesgo de alucinacion no cuantificado; los benchmarks del autor son suites internas, no estandarizadas, y con semillas limitadas (3 a 6).
- Los resultados de benchmarks provienen del propio autor y no han sido replicados de forma independiente.
- La ejecucion nativa W4A4 FP4 depende de GPU Blackwell SM120 y de vLLM con `VLLM_CUTLASS`; en otras arquitecturas el rendimiento y la correccion pueden degradarse.
- Requiere aproximadamente 41 GB de RAM de host adicionales para la tabla PLE si se usa `cpu_offload`.
- Idiomas soportados no disponibles; no se confirma cobertura multilingue.
- El identificador sugiere 35B de parametros, pero el recuento no esta verificado y no debe usarse para inferir VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "abliterated" traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Modelo base: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Paper Four Over Six: https://arxiv.org/abs/2512.02010
- Referencia de formato: nvidia/Qwen4-35B-A3B-NVFP4 (mencionado en la model card, sin URL directa)
