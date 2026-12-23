# AikoKiss/Qwen4-35B-A3B-ASI-NVFP4

## Resumen

Qwen4-35B-A3B-ASI-NVFP4 es una versión cuantizada en NVFP4 (W4A4, group size 16) del modelo AikoKiss/Qwen4-35B-A3B-ASI, un transformer MoE multimodal de tipo `Qwen4MoeForConditionalGeneration` con arquitectura híbrida de 40 capas (30 Gated DeltaNet y 10 de atención dispersa indexada, más una capa MTP y un codificador visual de 27 capas). El modelo base es una variante afinada por AikoKiss sobre Qwen4-35B-A3B con enfoque en código, depuración, sistemas, flujos agénticos y generación web/SVG; la versión NVFP4 aplica cuantización Four Over Six con QAT y escalas estáticas calibradas para ejecución nativa en Blackwell SM120.

La relevancia de este checkpoint es doble: reduce el peso en disco de 113,65 GB (BF16) a 68,04 GB y la VRAM de GPU de aproximadamente 68 GiB a unos 25,5 GiB gracias a la tabla PLE en BF16 con offload a RAM, manteniendo el 98,9% del rendimiento de la versión BF16 en la suite de evaluación del autor. Además incluye un drafter especulativo DFlash 2 alineado (790,3 MB en BF16) que eleva la longitud media de aceptación de 2,692 a 3,352 tokens por paso sin alterar la distribución de salida.

El modelo mantiene una ventana de contexto de 1.048.576 tokens con `indexer_budget=4096`, licencia Apache 2.0 y formato safetensors compatible con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`qwen4_moe`): 40 capas híbridas (30 Gated DeltaNet + 10 atención dispersa indexada + 1 capa MTP) y codificador visual de 27 capas |
| Parametros totales | 35B nominales segun el nombre del modelo; el recuento no esta verificado |
| Parametros activos | 3B nominales segun el nombre; 288 expertos enrutados, 8 activos por token (256 activos + 32 slots dormidos) |
| Longitud de contexto | 1.048.576 tokens (`indexer_budget=4096`) |
| Tipos de cuantizacion | NVFP4 W4A4 (`group_size=16`) en las 40 capas de expertos MoE con QAT Four Over Six; BF16 en capas no expertas, tabla PLE y drafter DFlash 2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (53 shards, 68,04 GB en disco); configuracion `modelopt` `MIXED_PRECISION` (`config.json` + `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida con 40 capas que combinan 30 capas Gated DeltaNet (atención lineal) y 10 capas de atención dispersa indexada, más una capa MTP y un codificador visual de 27 capas para entrada image-text-to-text. La configuración MoE tiene 288 expertos enrutados con 8 activos por token, `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`. La cuantización NVFP4 se aplica solo a las 40 capas de expertos MoE con Four Over Six (`arXiv:2512.02010`), usando 34.560 escalas estáticas de proyección de expertos (`input_activations.dynamic: false`); el resto de capas (embedding, lm_head, gates, shared experts, atención lineal, atención, PLE y visión) permanecen en BF16 con 520 tensores de compensación ajustados mediante QAT por autodestilación on-policy. La tabla PLE en BF16 ocupa 11 shards (~41 GB) y está pensada para offload a RAM del host.

El drafter DFlash 2 (`dflash2/`) se inicializó desde RadixArk/Qwen4-35B-A3B-Dflash2 y se afinó durante 3.000 pasos (`target_passes=1`, 12 anclas por paso) sobre las distribuciones del checkpoint ASI, logrando una precisión Top-1 de bloque del 45,06% frente al 36,18% del drafter original. La decodificación especulativa es sin pérdida porque los bloques propuestos se verifican contra el modelo objetivo NVFP4. El modelo base proviene de la línea `v1` (Unbound v1.4 + Round 14 SFT) y la cuantización corresponde a Four Over Six NVFP4 QAT v2 con BF16 PLE.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con entrada de imágenes y texto.
- Razonamiento y resolución de problemas con modo de pensamiento extendido (`xhigh`), con una mediana de 971 tokens de salida en la suite de examen del autor.
- Generación y depuración de código, con especial foco en terminal, sistemas y flujos agénticos.
- Matemáticas y cálculo, incluyendo verificación de sólidos CAD con CadQuery.
- Generación web: HTML, SVG y escenas Three.js 3D.
- Soporte de tool calling y function calling implícito en los flujos agénticos evaluados (72/72 en la categoría Agentic de la suite Gate).
- Razonamiento multi-paso y agentes en sandboxes Docker bash.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa con drafter DFlash 2 alineado.
- Variante "abliterated" (sin rechazos en la pantalla de seguridad y RAG: 0 refused).

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para generar y revisar parches, con soporte de tool calling y una ventana de 1.048.576 tokens que permite incluir repositorios completos en el contexto.
- Depuración automática de fallos: en la suite del autor obtiene 140/144 en Debugging, por lo que es adecuado para analizar trazas, logs y errores en entornos de terminal.
- Agentes autónomos en sandboxes: con 72/72 en la categoría Agentic de la suite Gate, puede ejecutar tareas multi-paso en contenedores Docker con bash.
- Asistencia CAD y verificación geométrica: obtiene 70/72 en CadQuery CAD, útil para generar y validar sólidos paramétricos en flujos de diseño.
- Generación de interfaces web y SVG: produce HTML (mediana de 7.220 caracteres, 48/48 fuentes) y SVG evaluados a ciegas, adecuado para prototipado rápido de front-end.
- Atención al cliente multimodal: al aceptar image-text-to-text y disponer de contexto de 1M tokens, puede gestionar conversaciones multi-turno con capturas o documentos adjuntos.
- Servicio en GPU Blackwell con VRAM limitada: con 25,5 GiB de VRAM y PLE en RAM, cabe en una única GPU de gama alta para despliegues de inferencia con vLLM y decodificación especulativa DFlash 2.
- Evaluación de seguridad y RAG: la pantalla de rechazos del autor registra 0 rechazos, lo que permite usarlo en tareas de recuperación aumentada sin bloqueos por filtros de contenido.

## Benchmarks y rendimiento

Resultados publicados por el autor en Windows nativo con vLLM SM120 (celdas de evaluación propias, no benchmarks estándar):

| Benchmark | Unbound v1.4 (BF16) | Swift Base v1.4 (BF16) | ASI (BF16) | ASI-NVFP4 (QAT) |
|---|---:|---:|---:|---:|
| Exam Part A (816 celdas, 6 semillas) | 714 | 700 | 724 | 716 (98,9% de BF16) |
| Coding (192) | 141 | 136 | 145 | 139 |
| Debugging (144) | 143 | 140 | 143 | 140 |
| Terminal (96) | 70 | 73 | 77 | 73 |
| Agentic (192) | 189 | 184 | 188 | 187 |
| Math (120) | 105 | 103 | 104 | 107 |
| CadQuery CAD (72) | 66 | 64 | 67 | 70 |
| Gate (720 celdas, 3 semillas) | 622 | 621 | 629 | 633 |
| Systems (36) | 36 | 35 | 36 | 35/36 |
| FPGA / PCIe (60) | 54 | 56 | 57 | 59/60 |
| Agentic (72) | 72 | 72 | 72 | 72/72 |
| Web HTML mediana (caracteres) | 7.838 | 6.780 | 7.694 | 7.220 |
| Refusals (Security & RAG) | 0 | 0 | 0 | 0 |
| Tokens de salida medianos (`xhigh`) | 1.239 | 1.008 | 1.074 | 971 |

Alineación del drafter DFlash 2:

| Metrica | DFlash 2 original | DFlash 2 alineado ASI | Delta |
|---|---:|---:|---:|
| Top-1 Block Accuracy | 36,18% | 45,06% | +8,88% |
| Mean Acceptance Length | 2,692 tok/paso | 3,352 tok/paso | +0,660 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~25,5 GiB en GPU con PLE BF16 en RAM del host (`--engram-config '{"cpu_offload": true}'`); ~68 GiB si el PLE se mantiene en GPU.
- GPU recomendadas: Blackwell SM120 (serie RTX 50) para ejecución nativa W4A4 con `VLLM_CUTLASS`; el checkpoint está calibrado para `sm_120`.
- Encaje en GPU de consumo: sí, en GPUs Blackwell con al menos 32 GB de VRAM (por ejemplo RTX 5090), dado el footprint de 25,5 GiB.
- Opciones de despliegue: vLLM en Windows nativo con SM120 (`VLLM_CUTLASS`); también existe una variante GGUF (`AikoKiss/Qwen4-35B-A3B-ASI-GGUF`) para llama.cpp/Ollama, aunque es de la línea `v2` y no de este checkpoint NVFP4.
- Latencia y throughput: no disponibles de forma directa; la decodificación especulativa DFlash 2 con `mean_AL 3,352` tokens por paso implica una mejora de aceptación de +0,660 tokens por paso respecto al drafter original.

## Comparativa con modelos similares

| Modelo | Formato | Peso / VRAM | Contexto | Rendimiento (suite del autor) | Licencia |
|---|---|---|---:|---|---|
| AikoKiss/Qwen4-35B-A3B-ASI-NVFP4 (este) | NVFP4 QAT | 68,04 GB disco / 25,5 GiB VRAM | 1.048.576 | Exam A 716/816, Gate 633/720 | Apache 2.0 |
| AikoKiss/Qwen4-35B-A3B-ASI | BF16 | 113,65 GB disco / ~68 GiB VRAM | 1.048.576 | Exam A 724/816, Gate 629/720 | Apache 2.0 |
| AikoKiss/Qwen4-35B-A3B-ASI-GGUF | Imatrix GGUF (Q8_0/Q6_K/Q4_K_M) | no disponible | no disponible | LCBv6 Hard 8/12 pass@2 (línea v2) | Apache 2.0 |
| nvidia/Qwen4-35B-A3B-NVFP4 | NVFP4 ModelOpt | no disponible | no disponible | no disponible | no disponible |

El checkpoint NVFP4 sacrifica 8 celdas en Exam Part A y gana 4 en Gate respecto a la versión BF16 del mismo autor, con una reducción de VRAM de aproximadamente 42 GiB. Frente a la variante GGUF, esta pertenece a la línea `v1` y no incorpora la ablación más limpia ni el SFT `corpus_v19` de la línea `v2`.

## Limitaciones y advertencias

- El nombre "ASI" (Aiko Super Intelligence) es una broma declarada por el autor; no implica capacidades superiores verificadas.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La cuantización NVFP4 está calibrada específicamente para Blackwell SM120 (`VLLM_CUTLASS`); en otras arquitecturas de GPU el soporte W4A4 puede no estar disponible o requerir fallback.
- El PLE en BF16 (~41 GB) exige offload a RAM del host para alcanzar los 25,5 GiB de VRAM; sin offload la VRAM sube a ~68 GiB.
- El modelo es "abliterated" (sin rechazos en la pantalla de seguridad y RAG del autor), lo que reduce las salvaguardas de contenido y puede ser inadecuado para despliegues con requisitos de moderación.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad; los benchmarks del autor son suites propias no auditadas externamente.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá del inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de cuantización (ModelOpt, Four Over Six) deben revisarse para cumplimiento en producción.
- El drafter DFlash 2 está alineado a este checkpoint concreto; usar otro modelo objetivo invalida las métricas de aceptación publicadas.
- Los datos de benchmarks provienen de evaluación del propio autor en Windows nativo con vLLM SM120 y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Modelo base BF16: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Variante GGUF: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Drafter DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Referencia de cuantización NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Paper Four Over Six: arXiv:2512.02010
