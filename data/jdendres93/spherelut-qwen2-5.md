# jdendres93/SphereLUT-Qwen2.5

## Resumen

SphereLUT-Qwen2.5 es una coleccion de checkpoints base pre-cuantizados en formato `.slm` v1 derivados de los modelos base `Qwen/Qwen2.5-7B`, `Qwen/Qwen2.5-3B` y `Qwen/Qwen2.5-0.5B`, publicados por el autor Jordan D. Endres (usuario `jdendres93`). No es un modelo entrenado desde cero, sino una cuantizacion por reticulos (lattice quantization) mediante codigos Kerdock `K(4)` y `8D-MS-128` que requieren un runtime especifico, SphereLUT v2.1.0 (`SpecGrammarLUT`), un motor C++20 sin dependencias de Python que realiza decodificacion sin dequantizacion explicita sobre CUDA `sm_89` y AVX-512.

La propuesta tecnica es reducir el peso de Qwen2.5-7B desde los ~15 GB en FP16 hasta 3,29-4,05 GiB segun la variante (1,5625 a 2,5625 bits por dimension), manteniendo coherencia frente al modelo FP32 de referencia (identidad greedy 128/128 tokens y coseno 1,00000000 en CUDA `sm_89`). Incluye ademas un draft de Qwen2.5-0.5B destilado del 7B de 0,70 GiB para decodificacion especulativa, y soporta decodificacion restringida por JSON Schema (CRANE) y tool calling estilo OpenAI.

Su relevancia actual es acotada pero clara: es un experimento de cuantizacion extrema agresiva (sub-3 bits) con verificacion criptografica SHA-256 embebida y un runtime propio, orientado a escenarios donde la huella de memoria y el throughput en GPUs consumer son criticos. No obstante, el ecosistema es propietario del autor (libreria `spherelut`, binarios precompilados), con 0 descargas y 0 likes en el momento de la consulta, por lo que su madurez y adopcion son muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5 base), cuantizado con reticulos Kerdock `K(4)` y `8D-MS-128` |
| Parametros totales | 7B / 3B / 0.5B segun checkpoint de origen (Qwen2.5-7B, Qwen2.5-3B, Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; los benchmarks usan `S=4096` |
| Tipos de cuantizacion | Lattice / vector quantization: `3x K(4)`, `4x K(4)`, `5x K(4)`, `8x K(4)` y `8D-MS-128`, con 1.5625 a 4.0625 bits por dimension (bpd) |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.slm` v1 (binario propio con cabecera SHA-256 embebida), mas `tokenizer.json` |

## Arquitectura y entrenamiento

Los checkpoints derivan de los modelos base Qwen2.5 (transformer decoder-only con atencion causal estandar, GQA y RoPE). La innovacion no esta en la arquitectura del modelo sino en el esquema de cuantizacion: en lugar de escalas por grupo o cuantizacion entera clasica, se emplean codigos de reticulo Kerdock `K(4)` de multiplicacion nula (zero-multiply) y un codebook `8D-MS-128`, lo que permite decodificar directamente con tablas de busqueda (LUT) sin dequantizacion explicita. El runtime aplica ademas indices `OptLR32 1.0b` MIPS para `lm_head` y metadatos KV `kvhist20` (histograma de codebook) en los checkpoints 7B/3B de la etapa 5.2.

El entrenamiento de los cinco checkpoints 7B/3B se realizo mediante QAT (quantization-aware training) end-to-end con STE agrupado y anclaje LDLQ, sobre 4,19 millones de tokens sin fuga de datos (0 solapamientos de 32 tokens con el holdout de WikiText-2 test, C4 val y `S=4096`). La verificacion reportada es identidad greedy exacta 128/128 tokens frente a PyTorch FP32 en CUDA `sm_89`. El draft de 0.5B (`8x K(4)`) se destilo desde el 7B con paridad de capas 0.00e+00 y recall top-512 de 1.000 en `mips10`. El runtime incorpora decodificacion especulativa con emparejamiento exacto, prefijo cache opcional sin VRAM y decodificacion restringida por JSON Schema (CRANE) con BPE canonico y DFA de bytes.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen2.5.
- Razonamiento y conocimiento general segun el checkpoint base (Qwen2.5-7B/3B/0.5B).
- Generacion de codigo y matematicas en la medida en que lo soporte el modelo base.
- Decodificacion restringida por JSON Schema (CRANE) con gramatica BPE canonica y DFA de bytes.
- Tool calling con esquema OpenAI (`tools`, `tool_choice`, `parallel_tool_calls`) en el runtime; los checkpoints de esta ficha son base, no instruct (el tool calling agentico se documenta para `SphereLUT-Qwen2.5-Instruct`).
- Decodificacion especulativa exacta emparejando el draft 0.5B con el 7B.
- Prefijo cache opcional sin VRAM (`--prefix-cache`) para reducir TTFT.
- Ejecucion en CUDA `sm_89` (zero-multiply LUT + WMMA prefill fusionado) y en CPU Zen 5 AVX-512 (`VPERMI2W`), con fallback escalar C++20 portable.
- Tokenizador Qwen2.5 BPE integrado en el runtime y REPL ChatML.
- Servidor HTTP OpenAI-compatible en loopback.

## Casos de uso

- Inferencia de bajo consumo de VRAM en GPU consumer: los checkpoints 7B ocupan 3,29-4,05 GiB, lo que permite cargar Qwen2.5-7B cuantizado en tarjetas de 8 GB (por ejemplo RTX 4070 Ti SUPER, donde el autor reporta 215-305 tok/s) sin recurrir a offloading.
- Decodificacion especulativa de alta velocidad: emparejando `qwen25_7b_k4_5st_2.56b_qat.slm` con el draft `qwen25_0p5b_k4_8st_distill7b.slm` se alcanzan 236,82 tok/s en texto libre y 260,83 tok/s en JSON estructurado con 3,85 GiB de VRAM pico combinada.
- Generacion de JSON estricto en pipelines: la decodificacion restringida CRANE garantiza salida conforme a un JSON Schema, util para extraccion de entidades, respuestas de API y validacion de formularios sin post-procesado.
- Servicio local compatible con OpenAI: el runtime expone un servidor HTTP en loopback con `tools`/`tool_choice`, adecuado para prototipos de agentes en estaciones de trabajo sin GPU de datacenter.
- Despliegue en CPU AVX-512: con 8 hilos en Ryzen 7 9800X3D el 7B `3x K(4)` alcanza 39,72 tok/s en `S=0` y 29,50 tok/s en `S=4K`, viable para entornos sin GPU.
- Evaluacion de tecnicas de cuantizacion extrema: los checkpoints sirven como referencia reproducible (SHA-256 embebido, identidad greedy 128/128 frente a FP32) para investigar cuantizacion por reticulo sub-3 bits.
- Clasificacion y resumen de documentos en ingles: con 4K de contexto y ~3-4 GiB de VRAM, se pueden procesar lotes de textos cortos en una sola GPU consumer.

## Benchmarks y rendimiento

Los datos disponibles en la model card son de perplejidad (WikiText-2 half, `c=2048`), zero-shot average (ZS Avg) y throughput. No se publican resultados de MMLU, HumanEval, GSM8K ni similares.

| Checkpoint | Base | Codebook | bpd | Tamano | WT2 Half | ZS Avg | GPU `sm_89` (S=0 / 4K) | CPU 8T (S=0 / 4K) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `qwen25_7b_k4_3st_1.56b_qat.slm` | Qwen2.5-7B | `3x K(4)` | 1.5625 | 3.29 GiB | 11.0937 | 60.91% | 304.87 / 232.61 tok/s | 39.72 / 29.50 tok/s |
| `qwen25_7b_k4_4st_2.06b_qat.slm` | Qwen2.5-7B | `4x K(4)` | 2.0625 | 3.67 GiB | 8.2628 | 71.79% | 249.24 / 201.16 tok/s | 31.35 / 24.83 tok/s |
| `qwen25_7b_ms8d_2.06b_qat.slm` | Qwen2.5-7B | `8D-MS-128` | 2.0625 | 3.67 GiB | 8.1449 | 71.71% | 238.77 / 193.32 tok/s | 32.25 / 25.35 tok/s |
| `qwen25_7b_k4_5st_2.56b_qat.slm` | Qwen2.5-7B | `5x K(4)` | 2.5625 | 4.05 GiB | 7.2325 | 74.54% | 215.21 / 178.02 tok/s | 25.94 / 21.34 tok/s |
| `qwen25_3b_ms8d_2.06b_qat.slm` | Qwen2.5-3B | `8D-MS-128` | 2.0625 | 1.87 GiB | 10.6559 | 63.43% | 374.49 / 260.55 tok/s | 72.59 / 50.31 tok/s |
| `qwen25_0p5b_k4_8st_distill7b.slm` | Qwen2.5-0.5B | `8x K(4)` draft | 4.0625 | 0.70 GiB | 13.0232 | no disponible | 260.83 tok/s (par JSON con 7B) | no disponible |

Notas de medicion: los datos de GPU se tomaron en RTX 4070 Ti SUPER (504 GB/s) y los de CPU en Ryzen 7 9800X3D con 8 hilos AVX-512, usando `--kv-mode fp16 --head-mode mips10`; el par especulativo usa `--head-mode fp16 --draft-head-mode mips10 --draft-k 2` (236,82 tok/s texto libre, 256,20 tok/s JSON+CRANE, 260,83 tok/s solo JSON). El autor reporta que el par 7B+draft alcanza 3,12x-3,64x frente a `llama.cpp --json-schema`.

## Requisitos de hardware

- VRAM estimada: 3,29-4,05 GiB para los checkpoints 7B; 1,87 GiB para el 3B; 0,70 GiB para el draft 0.5B. El par especulativo completo (7B `5x K(4)` + draft 0.5B) reporta 3,85 GiB pico combinada.
- GPU recomendadas: el runtime apunta especificamente a NVIDIA `sm_89` (RTX 40xx). El autor midio en RTX 4070 Ti SUPER. No se documentan datos para A100, H100 ni RTX 4090, aunque al ser `sm_89` la RTX 4090 es compatible en arquitectura.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores para el 7B; el 3B y el draft caben en GPUs de 4 GB.
- Despliegue: exclusivamente mediante el binario SphereLUT v2.1.0 (Windows/Linux x64, descarga desde GitHub Releases o compilacion con CMake). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el formato `.slm` es propietario.
- CPU: Ryzen 7 9800X3D con AVX-512 (`VPERMI2W`), 8 hilos; existe fallback escalar C++20 portable.
- Latencia y throughput: 178-305 tok/s en GPU `sm_89` para el 7B segun variante y contexto; 21-72 tok/s en CPU 8T; 374,49 tok/s para el 3B en `S=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits/peso | Licencia | Runtime | Rendimiento publicado |
|---|---|---|---|---|---|---|
| SphereLUT-Qwen2.5 (7B, `5x K(4)`) | 7B | 4K (benchmarks) | 2,5625 | Apache-2.0 | SphereLUT v2.1.0 | WT2 7,2325; ZS 74,54%; 215 tok/s GPU |
| Qwen2.5-7B (FP16/BF16) | 7B | 128K en el modelo base | 16 | Apache-2.0 | transformers, vLLM, llama.cpp | No disponible en esta ficha |
| GGUF Q4_K_M de Qwen2.5-7B | 7B | 128K en el modelo base | ~4,5 | Apache-2.0 | llama.cpp, Ollama, LM Studio | No disponible en esta ficha |
| SphereLUT-Qwen2.5 (3B, `8D-MS-128`) | 3B | 4K (benchmarks) | 2,0625 | Apache-2.0 | SphereLUT v2.1.0 | WT2 10,6559; ZS 63,43%; 374,49 tok/s GPU |

La comparativa con alternativas cuantizadas en GGUF no puede ser cuantitativa porque no se han publicado resultados de benchmarks comparables en la informacion disponible. La ventaja diferencial de SphereLUT es el tamano (2,06-2,56 bits por dimension frente a ~4,5 de Q4_K_M) y el throughput en GPU `sm_89`; la desventaja es la dependencia de un runtime propietario y la ausencia de soporte en herramientas estandar.

## Limitaciones y advertencias

- Solo ingles declarado: no hay evidencia de capacidades multilingues en estos checkpoints.
- Son checkpoints base, no instruct: no estan alineados para instrucciones ni conversacion; para uso agentico el autor remite a `SphereLUT-Qwen2.5-Instruct`.
- Riesgo de alucinacion y degradacion de calidad propia de la cuantizacion sub-3 bits: la variante `3x K(4)` con 1,5625 bpd cae a 60,91% de ZS Avg frente a 74,54% de la variante `5x K(4)`.
- Dependencia total del runtime SphereLUT: no hay pesos en safetensors ni GGUF, no funciona en transformers, vLLM, llama.cpp ni Ollama. El formato `.slm` v1 y la libreria `spherelut` son propietarios del autor.
- Contexto efectivo no documentado: los benchmarks usan `S=4096`; no se confirma si se conserva la ventana de 128K del Qwen2.5 base tras la cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.
- El runtime se distribuye como binarios precompilados; auditar su seguridad y reproducibilidad requiere compilar desde fuente (MIT OR Apache-2.0) y revisar las pruebas Lean 4 y el preprint.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero el runtime y los binarios tienen su propia licencia (`MIT OR Apache-2.0`), a verificar por separado.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que la calidad en tareas especificas no esta verificada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5
- Checkpoints Instruct y tool calling: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5-Instruct
- Repositorio del runtime: https://github.com/inSeas0n/SphereLUT
- Releases v2.1.0: https://github.com/inSeas0n/SphereLUT/releases/tag/v2.1.0
- Preprint tecnico (PDF): https://jordanendres.com/papers/spherelut.pdf
- Pagina de cita del preprint: https://jordanendres.com/papers/spherelut
- DOI Zenodo v2.1.0: https://doi.org/10.5281/zenodo.25315005
- DOI Zenodo concepto: https://doi.org/10.5281/zenodo.25168960
- Space interactivo: https://huggingface.co/spaces/jdendres93/constellation-lab
- Dataset Lean 4: https://huggingface.co/datasets/jdendres93/constellation-lean4-certificates
- Dataset geometric packings: https://huggingface.co/datasets/jdendres93/certified-geometric-packings
- Benchmarks y explorador: https://jordanendres.com/spherelut
- ORCID del autor: https://orcid.org/0009-0007-1081-324X
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
