# jdendres93/SphereLUT-Qwen2.5

## Resumen
SphereLUT-Qwen2.5 es un conjunto de checkpoints pre-cuantizados en formato `.slm` v1 derivados de los modelos base Qwen2.5-7B, Qwen2.5-3B y Qwen2.5-0.5B, publicados por Jordan D. Endres (usuario jdendres93) y acompañados del runtime C++20 SphereLUT v2.1.0 (`SpecGrammarLUT`). La propuesta no es un modelo entrenado desde cero, sino una cuantización de retícula (lattice quantization) con decodificación sin multiplicaciones mediante tablas Kerdock K(4) y códigos `8D-MS-128`, pensada para inferencia sin dequantización en CUDA `sm_89` y en CPU Zen 5 con AVX-512 (con respaldo escalar C++20 portable).

El repositorio ocupa 18.5 GB e incluye seis binarios `.slm` con cabeceras SHA-256 embebidas, tokenizador BPE de Qwen2.5 y metadatos de KV (`kvhist20`). Los cinco checkpoints de 7B y 3B se entrenaron con QAT (LDLQ-Anchored Direct E2E Group STE QAT) sobre 4.19 M de tokens sin fugas, y el borrador de 0.5B se destiló del 7B para emparejamiento especulativo. Es relevante porque propone una alternativa a llama.cpp con un runtime sin dependencias de Python y con soporte nativo de JSON Schema y tool calling en el runtime asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5 base) con pesos cuantizados por retícula: `3x/4x/5x K(4)` (0-mult) o `8D-MS-128` |
| Parametros totales | 7B (cuatro checkpoints), 3B (uno), 0.5B (borrador especulativo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las pruebas citan `S=4096`) |
| Tipos de cuantizacion | `bpd` 1.5625, 2.0625, 2.5625 y 4.0625 bits por dimension segun checkpoint; formato `.slm` v1 con LUT Kerdock y MS-128 |
| Idiomas soportados | Ingles (`language: en` en la model card) |
| Licencia | Apache-2.0 (derivada de Qwen2.5; runtime bajo MIT OR Apache-2.0) |
| Formato de pesos | `.slm` v1 (binario propio con SHA-256 embebido); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento
Los checkpoints conservan la arquitectura del transformer Qwen2.5 base y sustituyen la representación de pesos por cuantización vectorial sobre retículas: codebooks Kerdock K(4) de decodificación algebraica sin multiplicaciones (`3x`, `4x`, `5x`) o el codebook `8D-MS-128`. El runtime realiza la decodificación mediante tablas (*lookup table*) en CUDA `sm_89` con prefill WMMA fusionado, decodificación especulativa exacta y modo CPU con AVX-512 `VPERMI2W`. El `lm_head` utiliza índices MIPS `OptLR32 1.0b` y el modo de cabeza `mips10`/`fp16` es seleccionable.

El ajuste se hizo con QAT anclado en LDLQ (Direct E2E Group STE) sobre 4.19 M de tokens sin solapamiento con la validación (0 coincidencias de 32 tokens frente a WikiText-2 test, C4 val y `S=4096`), con verificación de identidad greedy exacta 128/128 frente a PyTorch FP32 y coseno 1.00000000. El borrador de 0.5B (`8x K(4)`) se destiló del 7B con paridad de capas 0.00e+00 y recall top-512 de 1.000 en `mips10`. El proyecto acompaña la parte formal con 26 pruebas en Lean 4.36.0 (y 8,904 en el Space asociado).

## Capacidades
- Generacion de texto autoregresiva en ingles sobre los modelos base Qwen2.5 (7B, 3B y 0.5B).
- Decodificacion restringida por JSON Schema mediante Canonical-BPE Byte-DFA (modo CRANE) con EOS natural.
- Tool calling y `parallel_tool_calls` compatibles con la API OpenAI, disponibles en el runtime v2.1.0 y en los checkpoints Instruct.
- Decodificacion especulativa exacta emparejando el 7B con el borrador de 0.5B (`--draft-k 2`).
- Cache de prefijo opcional sin VRAM (`--prefix-cache`).
- Servidor HTTP OpenAI en loopback y REPL ChatML integrados en el binario.
- Ejecucion sin Python ni dependencias externas (C++20), en Windows y Linux x64.
- Verificacion SHA-256 por archivo en la propia cabecera del peso.

## Casos de uso
- Generacion de JSON estricto en produccion: el runtime aplica gramaticas de byte-DFA sobre el tokenizador BPE canonico, adecuado para APIs que exigen respuestas conformes a esquema sin post-procesado.
- Agentes con tool calling: el soporte OpenAI `tools`/`tool_choice`/`parallel_tool_calls` permite sustituir llamadas a APIs en la nube por inferencia local en GPUs `sm_89` o CPU AVX-512.
- Despliegue en equipos sin Python ni contenedores: el binario C++20 standalone simplifica la distribucion en entornos industriales o air-gapped.
- Servicio de baja latencia con cache de prefijo: el `--prefix-cache` declarado con reduccion de TTFT de 28.78x encaja en escenarios de prompts largos repetidos (system prompts extensos).
- Inferencia en CPU de escritorio: el 3B a 72.59 tok/s (`S=0`) y 50.31 tok/s (`S=4K`) en Ryzen 7 9800X3D con 8 hilos AVX-512 permite prototipado local sin GPU.
- Aceleracion por decodificacion especulativa: emparejar el 7B de 2.56 `bpd` con el borrador de 0.5B alcanza 260.83 tok/s en JSON con 3.85 GiB de VRAM pico combinada.
- Investigacion en cuantizacion por retículas: los binarios con SHA-256 y los codebooks documentados sirven para reproducir experimentos de QAT y mediciones de `bpd`.

## Benchmarks y rendimiento

| Checkpoint | WT2 Half (`c=2048`) | ZS Avg | GPU `sm_89` (`S=0` / `4K`) | CPU 8T (`S=0` / `4K`) |
|---|---:|---:|---:|---:|
| `qwen25_7b_k4_3st_1.56b_qat.slm` | 11.0937 | 60.91% | 304.87 / 232.61 tok/s | 39.72 / 29.50 tok/s |
| `qwen25_7b_k4_4st_2.06b_qat.slm` | 8.2628 | 71.79% | 249.24 / 201.16 tok/s | 31.35 / 24.83 tok/s |
| `qwen25_7b_ms8d_2.06b_qat.slm` | 8.1449 | 71.71% | 238.77 / 193.32 tok/s | 32.25 / 25.35 tok/s |
| `qwen25_7b_k4_5st_2.56b_qat.slm` | 7.2325 | 74.54% | 215.21 / 178.02 tok/s | 25.94 / 21.34 tok/s |
| `qwen25_3b_ms8d_2.06b_qat.slm` | 10.6559 | 63.43% | 374.49 / 260.55 tok/s | 72.59 / 50.31 tok/s |
| `qwen25_0p5b_k4_8st_distill7b.slm` | 13.0232 | — | 260.83 tok/s (par JSON con 7B `5x`) | — |

Mediciones realizadas en RTX 4070 Ti SUPER (504 GB/s) y Ryzen 7 9800X3D (8 hilos AVX-512). El par especulativo reporta 236.82 tok/s en texto libre, 256.20 tok/s en JSON+CRANE y 260.83 tok/s en JSON puro, equivalentes a 3.12x–3.64x frente a `llama.cpp --json-schema`. Verificacion de identidad: 128/128 tokens greedy frente a FP32 PyTorch. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM del 7B: 3.29 GiB (`1.56b`), 3.67 GiB (`2.06b`), 4.05 GiB (`2.56b`).
- VRAM del 3B: 1.87 GiB; del borrador 0.5B: 0.70 GiB. Par especulativo combinado: 3.85 GiB pico.
- GPU objetivo: NVIDIA `sm_89` (RTX 4070 Ti SUPER medida). No se documentan otras arquitecturas CUDA en los datos disponibles.
- Cabe en GPUs de consumo con 8 GB o mas por los tamanos en disco indicados; el perfil medido es una RTX 4070 Ti SUPER.
- En CPU funciona en Ryzen 7 9800X3D con AVX-512; existe respaldo escalar C++20 portable.
- Despliegue: runtime SphereLUT v2.1.0 (binarios Windows/Linux x64). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: hasta 374.49 tok/s (`S=0`) con el 3B en GPU y 72.59 tok/s en CPU 8 hilos; el 7B de 2.56 `bpd` rinde 215.21 tok/s en GPU y 25.94 tok/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| SphereLUT-Qwen2.5 7B (`2.56b`) | 7B | no disponible | `.slm` | Apache-2.0 | 215.21 tok/s GPU, 74.54% ZS Avg |
| Qwen2.5-7B (base en BF16) | 7B | 128K segun documentacion de Qwen (no verificada aqui) | safetensors | Apache-2.0 | no disponible en la informacion proporcionada |
| `llama.cpp --json-schema` (referencia del autor) | variable | no disponible | GGUF | MIT | 3.12x–3.64x inferior al par especulativo SphereLUT en JSON (dato del autor) |
| SphereLUT-Qwen2.5-Instruct (version instructiva) | 7B/3B | no disponible | `.slm` | Apache-2.0 | 384.71 tok/s con tool calling; 28.78x de reduccion de TTFT con `--prefix-cache` |

## Limitaciones y advertencias
- El formato `.slm` v1 solo es utilizable con el runtime SphereLUT v2.1.0; no hay conversion documentada a GGUF ni safetensors.
- Los checkpoints son modelos base, no Instruct; para conversacion o agentes hay que usar `SphereLUT-Qwen2.5-Instruct`.
- El unico idioma declarado es ingles.
- No se publican evaluaciones estandar (MMLU, HumanEval, GSM8K) ni detalles de sesgos; el ZS Avg y el WT2 Half son las unicas metricas objetivas.
- Repositorio reciente (creado 2026-12-13) con 0 descargas y 0 likes: ecosistema pequeno y soporte limitado.
- La GPU validada es unicamente `sm_89`; otras generaciones CUDA, ROCm o Apple Silicon no estan cubiertas en la informacion disponible.
- La verificacion se limita a identidad greedy (128/128 frente a FP32); no se documenta evaluacion de muestreo estocastico ni de alucinacion.
- Aunque la licencia Apache-2.0 permite uso comercial, las pruebas comparativas con llama.cpp son autorreportadas por el desarrollador.

## Enlaces
- Hugging Face: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5
- Checkpoints Instruct: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5-Instruct
- Repositorio runtime: https://github.com/inSeas0n/SphereLUT
- Releases v2.1.0: https://github.com/inSeas0n/SphereLUT/releases/tag/v2.1.0
- Preprint: https://jordanendres.com/papers/spherelut.pdf
- Pagina de citacion: https://jordanendres.com/papers/spherelut
- Benchmarks interactivos: https://jordanendres.com/spherelut
- Zenodo DOI: https://doi.org/10.5281/zenodo.25315005 (concepto: https://doi.org/10.5281/zenodo.25168960)
- Space demostrativo: https://huggingface.co/spaces/jdendres93/constellation-lab
- Datasets: https://huggingface.co/datasets/jdendres93/constellation-lean4-certificates · https://huggingface.co/datasets/jdendres93/certified-geometric-packings · https://huggingface.co/datasets/jdendres93/real-code-bug-injection-bench · https://huggingface.co/datasets/jdendres93/constellation-proof-hypergraph
- Paper de referencia Qwen2.5 (arXiv 2412.15115): https://arxiv.org/abs/2412.15115
- ORCID del autor: https://orcid.org/0009-0007-1081-324X
