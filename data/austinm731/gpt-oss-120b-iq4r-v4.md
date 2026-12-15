# AustinM731/gpt-oss-120b-iq4r-v4

## Resumen

AustinM731/gpt-oss-120b-iq4r-v4 es una cuantización en 4 bits del modelo openai/gpt-oss-120b, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance, orientado a GPU AMD RDNA4 (Radeon AI PRO R9700) y plataformas Strix Halo con ROCm. El autor mantiene el tronco de atención en int8 rotado (IQ8R) y comprime los expertos enrutados del MoE a 4 bits mediante trellis computado con GPTQ (IQR-V4), reduciendo el checkpoint a 64,31 GiB frente a los pesos originales en MXFP4/BF16.

El modelo hereda la arquitectura `gptoss` de OpenAI: 36 capas, 128 expertos con top-4 softmax, atención alternante de ventana deslizante de 128 tokens y atención completa con sinks aprendidos, y contexto de 131K tokens mediante YaRN. La relevancia de esta ficha radica en que permite ejecutar un MoE de 120B parámetros en hardware AMD de consumo profesional (una R9700 de 32 GiB con 64 GiB de RAM host, o 4× R9700 en TP=4) con un impacto de calidad medido (KL medio de 0,0714 frente a la referencia BF16 y 86,04 % de acuerdo top-1).

Es una release de nicho con 22 descargas y 1 like, publicada en noviembre de 2026, que requiere una build específica de radiance con el plugin de arquitectura `gptoss` y soporte del parser Harmony.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`gptoss`): 36 capas, 128 expertos, top-4 softmax, atención alternante ventana 128 / completa con sinks aprendidos, YaRN |
| Parámetros totales | 120B (modelo base openai/gpt-oss-120b) |
| Parámetros activos | no disponible (top-4 sobre 128 expertos por capa) |
| Longitud de contexto | 131K tokens (YaRN); configuración de servicio recomendada 32K |
| Tipos de cuantización | Tronco de atención IQ8R (int8 rotado, group=256), expertos IQR-V4 4-bit computed-trellis GPTQ (tcq=16, fwht128), cabeza de salida int8 sin rotar (group=128), normas y sesgos en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), 64,31 GiB (69.054.034.272 bytes), SHA-256 `6575cac5a4e7f31818fa38a2c7e178c8cc04c99a479dda2421a374120e017182` |

## Arquitectura y entrenamiento

El checkpoint es una conversión del modelo base openai/gpt-oss-120b, no un entrenamiento nuevo. La arquitectura `gptoss` combina 36 capas con 128 expertos enrutados por capa y selección top-4 con softmax, 64 cabezas de consulta y 8 de clave/valor de dimensión 64, y un patrón de atención que alterna ventana deslizante de 128 tokens con atención completa dotada de sinks aprendidos. El contexto se extiende a 131K mediante YaRN y el formato de chat y tool calling es OpenAI Harmony.

La conversión parte de los pesos MXFP4 originales, que se deconstruyen y des-interleavan en `[gate | up]`, y se rellenan con ceros de 2880 a 3072 para cumplir los requisitos de Radiance 2.x (`K % 256 == 0` para IQ8R, `K % 128 == 0` para IQR-V4), aplicando un reescalado exacto de RMSNorm (`w * sqrt(15/16)`, `eps * 15/16 = 9.375e-6`). Los expertos enrutados se ajustan con GPTQ contra Hessianos de 131K tokens (gate_up agrupado y down por experto y agrupado), con códigos trellis de 4 bits (`tcq=16`, `tcq_code=mad`, `tcq_rows=64`, `fwht128`, `tcq_order=1`). El tronco de atención usa int8 rotado con búsqueda de escala, y la cabeza de salida int8 sin rotar con `logits_gemm_i8`. No se dispone de información sobre datos de entrenamiento, RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en el pipeline `text-generation` con formato de chat OpenAI Harmony.
- Razonamiento y cadena de pensamiento mediante los canales Harmony (`analysis` / `final`).
- Tool calling y function calling nativos del formato Harmony.
- Razonamiento multi-paso y uso en agentes, heredado del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modalidades adicionales: no disponibles en la información proporcionada.
- Ejecución en GPU AMD RDNA4 y Strix Halo mediante ROCm, con soporte de tensor parallelism (TP=1/2/4) y colocación `expert_tiered` o `all_vram`.

## Casos de uso

- Inferencia local de un MoE de 120B en una sola GPU de 32 GiB: con `placement: expert_tiered` y 64 GiB de RAM host, una R9700 sirve el modelo a 36,4 tok/s en decodificación monoflujo y ~1.520 tok/s de prefill, adecuado para asistentes personales o entornos de desarrollo sin clúster.
- Servicio multi-usuario en 4× R9700 con TP=4: 145,2 tok/s por flujo y 405,4 tok/s en batch de 4, con prefill de ~12.200 tok/s, suficiente para una API interna de chat y generación de código con baja latencia.
- Agentes de código con tool calling: el formato Harmony y el contexto de 131K permiten mantener historiales largos de repositorio y llamadas a herramientas en pipelines de CI/CD o asistentes de IDE.
- Procesamiento de documentos largos: la ventana de 131K con YaRN y la atención con sinks permite resumir o extraer información de contratos, informes o bases de código completas en una sola pasada.
- Evaluación de cuantizaciones en hardware AMD: el checkpoint incluye métricas KL frente a BF16 (WikiText-2 y Evol-Instruct-Code) que sirven como referencia reproducible para comparar configuraciones de radiance en RDNA4.
- Despliegue en Strix Halo con 128 GiB de memoria unificada: la configuración `all_vram` permite ejecutar el modelo completo en una APU sin GPU discreta, útil para prototipado y estaciones de trabajo compactas.
- Investigación sobre cuantización trellis GPTQ: los códigos IQR-V4 con `fwht128` y Hessianos de 131K son un caso de estudio para medir el impacto de la compresión 4-bit en expertos MoE.

## Benchmarks y rendimiento

Calidad medida con el modo KL de radiance (`kld-top: 512`) sobre 28 documentos retenidos (20.888 posiciones: WikiText-2 test disjunto y Evol-Instruct-Code con formato Harmony):

| Split | Posiciones | KL medio | KL mediana | KL P99 | Acuerdo top-1 | PPL (cand / ref) |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 20.888 | 0,0714 | 0,0131 | 1,0794 | 86,04 % | 79,09 / 72,58 (1,090x) |
| `wikitext2_test` | 10.427 | 0,0395 | 0,0124 | 0,4920 | 84,19 % | 124,17 / 114,22 (1,087x) |
| `evol_code_heldout` | 10.461 | 0,1033 | 0,0147 | 1,7528 | 87,88 % | 50,45 / 46,19 (1,092x) |

El autor advierte que el corpus `evol_code_heldout` omite `<|channel|>analysis` antes de `<|channel|>final`, lo que saca al modelo base de distribución y eleva tanto la PPL de referencia como la cola de KL; la mediana se mantiene en 0,0147.

Rendimiento con `libr4d`, KV en bf16 y 0 operaciones en host:

| Hardware | Colocación / TP | Contexto | Memoria | Decodificación monoflujo | Batch de 4 | Prefill (~2,8K) |
|---|---|---:|---|---:|---:|---:|
| 4× Radeon AI PRO R9700 (`gfx1201`, P2P) | `all_vram`, TP=4 | 32K | 18,20 GiB VRAM/tarjeta | 145,2 tok/s | 405,4 tok/s | 12.191 tok/s |
| 4× Radeon AI PRO R9700 (`gfx1201`, P2P) | `all_vram`, TP=4 | 131K | 24,95 GiB VRAM/tarjeta | 145,2 tok/s | 404,3 tok/s | 12.233 tok/s |
| 2× Radeon AI PRO R9700 (`gfx1201`, P2P) | `expert_tiered`, TP=2 | 32K | 31,20 GiB VRAM + 5,93 GiB RAM/tarjeta | 122,8 tok/s | 298,5 tok/s | 8.991 tok/s |
| 1× Radeon AI PRO R9700 (`gfx1201`) | `expert_tiered`, TP=1 | 16K | 28,05 GiB VRAM + 35,67 GiB RAM | 36,4 tok/s | no disponible | ~1.520 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,20 GiB por tarjeta en 4× R9700 a 32K, 24,95 GiB por tarjeta a 131K; 28,05 GiB VRAM más 35,67 GiB RAM host en una sola R9700 a 16K; 31,20 GiB VRAM más 5,93 GiB RAM por tarjeta en 2× R9700.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB, `gfx1201`, RDNA4) en configuraciones de 1, 2 o 4 unidades; plataformas Strix Halo con 128 GiB de memoria unificada.
- GPU de consumo: el modelo no cabe en GPUs de consumo de 24 GiB o menos; requiere al menos una R9700 de 32 GiB o memoria unificada de 128 GiB.
- Despliegue: exclusivamente mediante el motor radiance (build con plugin `gptoss` y parser Harmony), con opciones `expert_tiered` (offload de expertos a RAM) o `all_vram` (TP=2/4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 145,2 tok/s monoflujo y 405,4 tok/s en batch de 4 con 4× R9700; 36,4 tok/s monoflujo con 1× R9700; prefill de 12.191–12.233 tok/s en TP=4 y ~1.520 tok/s en TP=1.
- Configuración de servicio recomendada: `kv-cache-dtype: bf16`, `max-model-len: 32768`, `max-num-seqs: 4`, `max-num-batched-tokens: 2048`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AustinM731/gpt-oss-120b-iq4r-v4 | 120B MoE (top-4/128 expertos) | 131K (YaRN) | `.rad` / radiance (AMD RDNA4) | Apache 2.0 | 22 descargas, 1 like |
| openai/gpt-oss-120b | 120B MoE | 131K (YaRN) | MXFP4 / BF16, ecosistema estándar | Apache 2.0 | Modelo base público en Hugging Face |
| Otras cuantizaciones de gpt-oss-120b (GGUF, AWQ, GPTQ) | 120B MoE | 131K | GGUF / safetensors, llama.cpp, vLLM | Apache 2.0 | no disponible en la información proporcionada |

La ventaja diferencial de esta release es el soporte nativo para ROCm/RDNA4 con colocación `expert_tiered`, que permite ejecutar el modelo en una sola GPU de 32 GiB; su desventaja es la dependencia exclusiva de radiance y la ausencia de formatos portables como GGUF.

## Limitaciones y advertencias

- Requiere una build de radiance con el plugin de arquitectura `gptoss` y soporte del parser Harmony; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- El checkpoint está pensado para AMD RDNA4 y ROCm; no se documenta funcionamiento en GPU NVIDIA.
- La cuantización introduce pérdida de calidad medible: KL medio de 0,0714 y PPL 1,090x frente a BF16, con cola P99 de 1,0794.
- El proceso de conversión rellena de 2880 a 3072 con ceros y reescala RMSNorm; cualquier discrepancia en la implementación del motor puede degradar la salida.
- La cabeza de salida y las normas permanecen en BF16/F32, por lo que el consumo de memoria no es homogéneo en 4 bits.
- El modelo base puede alucinar y presentar sesgos; no se han publicado evaluaciones de sesgo o seguridad en la información disponible.
- Idiomas soportados no documentados; el formato Harmony está orientado a inglés y código.
- El rendimiento con 1× R9700 cae a 36,4 tok/s y exige 35,67 GiB de RAM host, lo que limita su uso interactivo.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base openai/gpt-oss-120b deben verificarse en su propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/AustinM731/gpt-oss-120b-iq4r-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
