# jdendres93/SphereLUT-Qwen2.5-Instruct

## Resumen

SphereLUT-Qwen2.5-Instruct es un paquete de checkpoints pre-cuantizados en formato propietario `.slm` v1 para el runtime SphereLUT v2.1.0, un motor de inferencia en C++20 sin dependencias de Python que implementa decodificacion nativa sobre reticulos mediante tablas de busqueda algebraicas Kerdock K(4), sin multiplicaciones. El modelo subyacente es Qwen/Qwen2.5-7B-Instruct (Apache-2.0), acompanado de un draft destilado de Qwen2.5-0.5B-Instruct para decodificacion especulativa. Lo publica Jordan D. Endres (jdendres93).

El objetivo es reducir el coste de memoria y acelerar la inferencia en GPUs consumer NVIDIA sm_89 y CPU Zen 5 AVX-512 sin pasar por cuantizacion GGUF tradicional. Los dos ficheros suman 4.75 GiB: el modelo principal a 2.5625 bits por dimension (5 capas de K(4), 0.0 de deriva en el codebook) y el draft a 4.0625 bpd. En la model card se reportan 384.71 tok/s en tool-calling B=1 aislado y 100% de cumplimiento de esquema de herramientas en una RTX 4070 Ti SUPER.

La relevancia inmediata es que propone una alternativa de codificacion y un runtime alternativos frente a llama.cpp, con integracion de tool calling compatible con OpenAI, cache de prefijo sin VRAM y decodificacion restringida por JSON-Schema. El proyecto aun tiene 0 descargas y 0 likes, por lo que debe tratarse como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5, cuantizado sobre reticulos Kerdock K(4) con LUT; runtime SphereLUT v2.1.0 (SpecGrammarLUT) |
| Parametros totales | No disponible en la ficha (base Qwen2.5-7B-Instruct, ~7.6B segun el modelo base; el checkpoint ocupa 4.05 GiB a 2.5625 bpd) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el benchmark de `--prefix-cache` reutiliza 2,771 tokens y cita `c=2048` en WT2 Half |
| Tipos de cuantizacion | `.slm` v1 con `5x K(4)` (2.5625 bpd) para el 7B y `8x K(4)` (4.0625 bpd) para el draft 0.5B; verificacion SHA-256 embebida |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache-2.0 (modelo base Qwen2.5) |
| Formato de pesos | `.slm` v1 (formato propietario SphereLUT), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura del Qwen2.5-7B-Instruct original y sustituye la representacion de pesos por cuantizacion vectorial sobre el reticulado algebraico Kerdock K(4) con tablas de busqueda. La decodificacion en GPU sm_89 usa operaciones sin multiplicacion y combina un kernel de prefill fusionado con WMMA; en Zen 5 AVX-512 hay ruta vectorizada con fallback escalar C++20 portable. Los codebooks estan congelados (0.0 de deriva) y se verifica la paridad entre la capa 0 densa y empaquetada. El `lm_head` usa indices MIPS `OptLR32 1.0b`.

El proceso de cuantizacion incluye QAT (quantization-aware training) en el 7B y destilacion del 0.5B draft a partir del 7B (69.33% de acuerdo top-1 con `Qwen2.5-7B-Instruct`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales sobre el modelo base Qwen2.5. El runtime anade decodificacion especulativa emparejada (`--draft-k 2`), cache de prefijo sin VRAM (`--prefix-cache`) y decodificacion restringida con Byte-DFA canonico sobre BPE y CRANE (Natural-EOS).

## Capacidades

- Generacion de texto en ingles y razonamiento general, heredados de Qwen2.5-7B-Instruct.
- Tool calling compatible con la API de OpenAI (`tools`, `tool_choice`, `parallel_tool_calls`).
- Decodificacion restringida por JSON-Schema (Canonical-BPE Byte-DFA) y gramatica CRANE.
- Decodificacion especulativa emparejada con el draft 0.5B (`--draft-k 2`).
- Cache de prefijo sin VRAM para reducir TTFT en conversaciones multi-turno.
- Servidor HTTP agentico compatible con OpenAI.
- Soporte de multiples esquemas JSON simultaneos (50 esquemas evaluados).
- No se documentan capacidades de vision, audio ni thinking mode.

## Casos de uso

- Atencion al cliente multi-turno: la cache de prefijo reutiliza 2,771 tokens y reduce la TTFT de 1,907.8 ms a 66.3 ms (28.78x), adecuado para sesiones largas con system prompt estable.
- Agentes con tool calling en produccion: el cumplimiento de esquema es del 100.0% y la precision exacta de herramientas del 93.75% en el benchmark de 64 tareas, superior al BF16 de referencia (92.19%).
- Generacion de JSON estricto: la decodificacion Byte-DFA sobre BPE garantiza salida valida para integraciones con APIs que exigen esquema fijo (50 esquemas evaluados al 100%).
- Despliegue en estaciones de trabajo consumer: el par 7B + draft ocupa menos de 4.50 GiB combinados en una RTX 4070 Ti SUPER, con 384.71 tok/s en tool-calling B=1 aislado.
- Inferencia en CPU Zen 5: la ruta AVX-512 con fallback escalar permite ejecutar el modelo sin GPU en servidores x64 sin dependencias de Python.
- Evaluacion de cuantizacion de reticulado: los checkpoints sirven como base para reproducir los experimentos de la preprint y comparar contra llama.cpp IQ2_XS, Q2_K y Q4_K_M.

## Benchmarks y rendimiento

Resultados reportados en la model card (RTX 4070 Ti SUPER, B=1 en reposo, 5 repeticiones, 0 discrepancias greedy):

| Motor | GSM8K (1,319) | IFEval Strict (541) | Tools Schema (64) | Tools Exact (64) | CRANE (64) | 50-Schema JSON | Tool-Calling B=1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Qwen2.5-7B-Instruct (ref) | 91.13% | 72.64% | 96.88% | 92.19% | 6.2% -> 100.0% | 78.00% | — |
| SphereLUT v2.1 (5x K(4) + draft 0.5B) | 83.93% | 65.06% | 100.00% | 93.75% | 0.0% -> 96.9% | 100.00% | 384.71 tok/s |
| llama.cpp i1-IQ2_XS (2.30 GiB) | 76.57% | 63.96% | 92.19% | 81.25% | 3.1% -> 71.9% | 100.00% | 187.51 tok/s |
| llama.cpp i1-Q2_K (2.81 GiB) | 86.50% | 70.24% | 92.19% | 90.62% | 1.6% -> 100.0% | 100.00% | 176.24 tok/s |
| llama.cpp i1-Q4_K_M (4.36 GiB) | 90.75% | 73.20% | 90.62% | 84.38% | 14.1% -> 100.0% | 100.00% | 123.00 tok/s |

Otras metricas de la model card: 213.22 tok/s en Free ChatML (1.484x sobre plano 143.65), 248.98 tok/s en JSON+CRANE (1.605x sobre 155.15) y 70.93% de media ZS para el 7B cuantizado frente a 73.14% de BF16.

## Requisitos de hardware

- VRAM: el 7B cuantizado ocupa 4.05 GiB y el draft 0.5B 0.70 GiB; el par completo cabe en menos de 4.50 GiB.
- GPU recomendadas: NVIDIA sm_89 (RTX 40 series; la model card usa RTX 4070 Ti SUPER como referencia). No se confirma soporte en A100, H100 ni sm_80/sm_90.
- GPU consumer: cabe en cualquier tarjeta con >= 6 GiB efectivos, incluida la RTX 4070 Ti SUPER citada; no se detalla compatibilidad con 8 GB o menos.
- CPU: Zen 5 con AVX-512 y fallback escalar C++20 portable.
- Despliegue: binarios prebuilt Windows/Linux x64 del runtime SphereLUT v2.1.0 (descarga desde GitHub Releases), servidor HTTP compatible con OpenAI; no hay soporte para vLLM, llama.cpp, Ollama ni TGI (el `.slm` es un formato propio).
- Latencia: TTFT de 66.3 ms con `--prefix-cache` (4 turnos, 2,771 tokens reutilizados) frente a 1,907.8 ms sin cache.
- Throughput: 384.71 tok/s en tool-calling B=1 con draft emparejado; 213.22 tok/s en chat libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad referenciada | Licencia | Formato |
|---|---|---|---|---|---|
| SphereLUT-Qwen2.5-Instruct (5x K(4) + draft) | 7B base (2.5625 bpd) | c=2048 en WT2; contexto max no disponible | GSM8K 83.93%, IFEval 65.06%, Tools Exact 93.75% | Apache-2.0 | `.slm` v1 |
| Qwen/Qwen2.5-7B-Instruct BF16 | ~7.6B | 32,768 (heredado del base, no confirmado en la ficha) | GSM8K 91.13%, IFEval 72.64%, Tools Exact 92.19% | Apache-2.0 | safetensors |
| llama.cpp i1-Q4_K_M (Qwen2.5-7B) | 7B (4.36 GiB) | 32,768 (heredado) | GSM8K 90.75%, IFEval 73.20%, Tools Exact 84.38% | Apache-2.0 | GGUF |
| llama.cpp i1-IQ2_XS (Qwen2.5-7B) | 7B (2.30 GiB) | 32,768 (heredado) | GSM8K 76.57%, IFEval 63.96%, Tools Exact 81.25% | Apache-2.0 | GGUF |

Nota: los resultados de calidad de llama.cpp provienen de la propia model card de SphereLUT, que declara `llama.cpp b12987` sin `--model-draft`.

## Limitaciones y advertencias

- Solo admite ingles segun la etiqueta `language: en`; el multilingue de Qwen2.5 no se garantiza tras la cuantizacion.
- Penalizacion de calidad en GSM8K (-7.2 puntos frente a BF16) e IFEval (-7.6 puntos), mayor que la de Q4_K_M en llama.cpp.
- El runtime y el formato `.slm` son propietarios: no hay integracion con vLLM, llama.cpp, Ollama ni TGI, lo que ata el despliegue al proyecto SphereLUT.
- Hardware objetivo restringido: CUDA sm_89 y AVX-512 Zen 5; no se confirma soporte en sm_80/sm_90/nuevas generaciones.
- Repositorio sin descargas ni likes en el momento de la ficha, con autor individual: alto riesgo de mantenimiento y de reproducibilidad a medio plazo.
- Las metricas de calidad y rendimiento proceden de la propia model card; no hay evaluacion independiente.
- Riesgo de alucinacion propio de Qwen2.5-7B-Instruct, no medida en la informacion disponible.
- La licencia Apache-2.0 cubre los pesos derivados de Qwen2.5, pero el runtime SphereLUT v2.1.0 tiene licencia `MIT OR Apache-2.0`; los binarios prebuilt se distribuyen fuera de Hugging Face.
- El contexto maximo efectivo no se documenta de forma explicita; los benchmarks usan c=2048.

## Enlaces

- [Hugging Face: jdendres93/SphereLUT-Qwen2.5-Instruct](https://huggingface.co/jdendres93/SphereLUT-Qwen2.5-Instruct)
- [Repositorio SphereLUT (GitHub)](https://github.com/inSeas0n/SphereLUT)
- [Releases v2.1.0 (binarios Windows/Linux)](https://github.com/inSeas0n/SphereLUT/releases/tag/v2.1.0)
- [Preprint tecnico (PDF)](https://jordanendres.com/papers/spherelut.pdf)
- [Explorador y benchmarks](https://jordanendres.com/spherelut)
- [DOI Zenodo v2.1.0](https://doi.org/10.5281/zenodo.25315005)
- [DOI Zenodo concepto](https://doi.org/10.5281/zenodo.25168960)
- [Checkpoints base SphereLUT](https://huggingface.co/jdendres93/SphereLUT-Qwen2.5)
- [Space interactivo constellation-lab](https://huggingface.co/spaces/jdendres93/constellation-lab)
- [Dataset constellation-lean4-certificates](https://huggingface.co/datasets/jdendres93/constellation-lean4-certificates)
- [Dataset certified-geometric-packings](https://huggingface.co/datasets/jdendres93/certified-geometric-packings)
- [Dataset real-code-bug-injection-bench](https://huggingface.co/datasets/jdendres93/real-code-bug-injection-bench)
- [Dataset constellation-proof-hypergraph](https://huggingface.co/datasets/jdendres93/constellation-proof-hypergraph)
- [ORCID del autor](https://orcid.org/0009-0007-1081-324X)
- [Paper de referencia Qwen2.5 (arXiv:2412.15115)](https://arxiv.org/abs/2412.15115)
