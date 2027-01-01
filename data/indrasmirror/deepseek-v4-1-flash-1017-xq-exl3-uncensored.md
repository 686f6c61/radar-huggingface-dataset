# IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored es una cuantizacion mixta del modelo MoE DeepSeek-V4.1-Flash-1017 (checkpoint del 17 de octubre de 2026) publicada por IndrasMirror. El autor reencodea 13.347 de los 15.360 expertos enrutados como tensores trellis EXL3 (tipo 254 de GGUF, con codebook por experto de profundidad K entre 1,5 y 3 bits y `mul1`) y deja el resto en precision nativa (expertos ternarios/2 bits/3 bits/FP4 nativo en la version XQ v4, densos en Q8_0). Ademas aplica una edicion "uncensored 1017" sobre el checkpoint base.

El resultado ocupa 136 GiB en disco (permanencia en el repo: 152,1 GB) frente a los 163 GB de la build XQ v4, con calidad equivalente segun las mediciones del autor. La relevancia practica esta en que el modelo cabe en configuraciones domesticas mixtas (GPU consumer + RAM del sistema + NVMe) y el engine Xolotl permite decodificar a ~30 tok/s en un RTX 4090 + RTX 3060, con contexto declarado de hasta 524.288 tokens y KV cache en FP4.

No es un GGUF compatible con llama.cpp, Ollama ni LM Studio: requires Xolotl (reescritura de Strata-DSV4.1) y un directorio sidecar `.exl3` con los expertos trellis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (expertos enrutados reencodeados parcialmente en trellis EXL3; se mencionan MTP y sidecar de vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (flag de ejemplo `--ctx 524288`; el author reporta mediciones de prefill hasta 131K) |
| Tipos de cuantizacion | Mixta: densos Q8_0, expertos nativos ternario/2-bit/3-bit/FP4, 13.347 expertos EXL3 trellis K 1,5-3 bits con codebook `mul1`; KV cache en FP4 (`--kv-fp4`) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF en 4 partes (37,4 GiB) + blob sidecar `experts.exl3` en 10 partes (99 GiB) + `SHA256SUMS`, `reassemble.sh`, tokenizer, `rank-1017-v4.bin` y sidecar MTP/vision |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un MoE de DeepSeek con 15.360 expertos enrutados por el recuento citado en la model card. La build XQ v4 del autor combinaba expertos ternarios, de 2 bits, 3 bits y FP4 nativos, densos en Q8_0, y una edicion "uncensored 1017". Esta variante XQ-EXL3 reencodea 13.347 expertos al formato trellis de exllamav3 (tipo 254, codebook por experto de profundidad K 1,5-3 y `mul1`), dejando el resto en precision nativa; el GGUF contiene stubs tipo 254 para los expertos migrados al sidecar.

No se dispone de datos del entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Como innovaciones operativas destacan: el uso de exllamav3 trellis como formato de almacenamiento de expertos, los kernels fusionados de decode MoE de exllamav3 (`STRATA_EXL3_COOP`), la ejecucion de misses de expertos por PCIe hacia una segunda GPU (`S4c`, `--remote-device 1`), DMA en su propio stream (`STRATA_D3_DMA_STREAM`), prefill acelerado con `GGML_CUDA_FA512_NCOLS2=32`, indexador en tensor cores (`STRATA_INDEXER_NVIS=1`, `GGML_CUDA_MXFP4_WMMA=1`, bit-equal) y un drafter MTP con correccion de eviccion (14 dic 2026). El autor reporta tambien una evaluacion `--ppl` en 9.001 tokens con NLL 2,1875 y top-1 0,541 frente a 2,1904 y 0,543 de la linea base.

## Capacidades

- Generacion de texto autoregresiva con decode especulativo (MTP) y ventana declarada de hasta 524.288 tokens.
- Razonamiento, matematicas y programacion: el autor reporta throughput de decode de 41-55 tok/s en matematicas, 37-43 en codigo, 52-56 en edicion y 22-29 en prosa.
- Capacidades agentes y de servidor: el ejemplo de ejecucion usa `--serve`, `--prompt-batch 32768` y soporte de tool calling segun el pipeline de DeepSeek (no confirmado en la model card).
- Vision: existe un sidecar de vision (`--vision`) dentro de los ficheros del adaptador.
- Multilingue: no se documentan los idiomas soportados.
- Modo "uncensored": edicion del autor orientada a reducir refusals frente al checkpoint DeepSeek-V4.1-Flash-1017.
- Despliegue en topologias heterogeneas: reparto de expertos en overflow entre dos GPUs con `--remote-device`.

## Casos de uso

- Asistente de codigo en local: con 524K de contexto y prefill de ~1.100 tok/s a 131K en la configuracion documentada, permite cargar repositorios grandes y mantener historicos de parcheo. Adecuado para desarrolladores con dos GPUs (por ejemplo, 4090 + 3060) y RAM > 64 GB.
- Edicion de codigo en pipelines de CI/CD: el throughput de 52-56 tok/s en tareas de edicion lo hace viable para tareas con prompts largos y salidas cortas, aunque el engine Xolotl no ofrece API HTTP estandar compatible con OpenAI (usa `--serve`).
- Razonamiento matematico asistido por lotes: la velocidad de 41-55 tok/s en matematicas permite generacion de soluciones paso a paso; el contexto largo permite concatenar enunciados.
- Investigacion sobre cuantizacion de MoE: el paquete incluye `experts.exl3`, `exl3_experts.txt`, `SHA256SUMS` y `reassemble.sh`, ademas de metricas NLL/KL frente a v4, lo que sirve como caso de estudio reproducible para evaluar trellis frente a 2/3 bits nativos.
- Evaluacion de "uncensored" en seguridad de modelos: ficha valida para probar el efecto de la edicion 1017 en tasas de refusal y calidad, con la advertencia de que es una modificacion no auditada por el autor base.
- Inferencia totalmente offline en equipos con almacenamiento NVMe rapido: el autor reporta que el techo de prefill es la lectura de expertos desde NVMe (~5 GB/s), por lo que el modelo consume un disco NVMe dedicado de >=152 GB.

## Benchmarks y rendimiento

Datos del autor sobre el conjunto "1017 API set" (238 casos, 20.376 posiciones):

| Metrica | XQ-EXL3 | XQ v4 |
|---|---:|---:|
| NLL | 0,7123 | 0,7182 |
| Top-1 | 81,93 % | 82,17 % |
| dNLL emparejado (media +- se) | -0,0059 +- 0,0042 | - |
| KL frente a v4 | 0,085 | - |
| Acuerdo top-1 con v4 | 91,8 % | - |

PPL sobre 9.001 tokens: NLL 2,1875, top-1 0,541 (linea base: 2,1904 / 0,543)

Throughput de decode (RTX 4090 + RTX 3060, Ryzen 7 5700X, 90 GB DDR4):

| Configuracion | tok/s | ms/pass |
|---|---:|---:|
| Inicial (antes de optimizaciones) | 13-16 | 100-150 |
| S4c | 26,0-26,3 | 56-58 |
| + `STRATA_D3_DMA_STREAM` | 27,7-28,3 | 51-53 |
| + `STRATA_EXL3_COOP` | 29,7 | 48,6 |

Prefill por tamano de prompt (9K / 36K / 70K / 131K):
- Base: 372 / 517 / ~573 tok/s
- Wide prompts: 435 / 788 / 836 (131K: 866)
- + `STRATA_KV_GATHER=1`: 463 / 807 / 931
- + `GGML_CUDA_FA512_NCOLS2=32`: 498 / 907 / 1.014
- + indexer tensor cores y fix de eviccion: 605 / 953 / 1.134 (131K: 1.158)

No hay resultados MMLU, HumanEval, GSM8K ni comparativas independientes en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible adicionales a los anteriores.

## Requisitos de hardware

- VRAM: no calculable con precision porque no hay parametros totales y activos; el repo arranca en 136 GiB de pesos (37,4 GiB GGUF + 99 GiB sidecar EXL3) que pueden repartirse entre GPU(s), RAM del sistema y NVMe.
- Configuracion probada por el autor: RTX 4090 + RTX 3060, 90 GB DDR4, Ryzen 7 5700X, NVMe (~5 GB/s) y `--remote-device 1` para overflow de expertos.
- GPUs: no se documenta funcionamiento en A100/H100 en la informacion disponible; el rango consumer probado es 4090 + 3060.
- Cabe en consumer GPU? No en una sola GPU de gama consumer, dado que el paquete pesa ~136 GiB. Si es viable como pipeline con dos GPUs y RAM amplia.
- Despliegue: exclusivamente engine Xolotl (>=14 dic 2026) con banderas `STRATA_WIDE_PROMPT=1`, `STRATA_KV_GATHER=1`, `GGML_CUDA_FA512_NCOLS2=32`, `STRATA_INDEXER_NVIS=1`, `GGML_CUDA_MXFP4_WMMA=1`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: ~30 tok/s de decode, 48,6 ms/pasada; prefill hasta ~1.158 tok/s a 131K. El cuello de botella reportado es la copia por PCIe (~1,3 misses por capa) y el barrido de expertos desde NVMe.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento clave | Licencia | Formato / engine |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-XQ-EXL3 (este) | MoE, expertos EXL3 trellis + nativos, densos Q8_0 | 524.288 tokens (declarado) | NLL 0,7123 / top-1 81,93 % en 1017 API set; ~30 tok/s en 4090+3060 | MIT | GGUF no estandar + sidecar `.exl3` / Xolotl |
| DeepSeek-V4.1-Flash-1017-XQ v4 | MoE, expertos nativos ternario/2/3-bit/FP4, densos Q8_0 | igual al base | NLL 0,7182 / top-1 82,17 % | MIT | GGUF / Xolotl |
| DeepSeek-V4.1-Flash-1017 (base) | MoE DeepSeek | no disponible | no disponible | MIT | disponible en Hugging Face |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3 | misma receta sobre el checkpoint de diciembre | no disponible | anunciado, no publicado | MIT | GGUF + sidecar `.exl3` / Xolotl |

No se identifican en la informacion disponible alternativas de la misma categoria fuera de la familia DeepSeek-V4.1-Flash.

## Limitaciones y advertencias

- Incompatibilidad con el ecosistema GGUF habitual: los expertos en rutas tipo 254 solo se ejecutan con Xolotl; llama.cpp, Ollama, LM Studio y servidores genericos no interpretan estos pesos.
- Es necesario descargar ~152 GB, verificar `SHA256SUMS` y ejecutar `reassemble.sh`; el directorio `.exl3` debe quedar junto al GGUF con el nombre `<stem>.exl3`.
- Version minima del engine: Xolotl posterior al 14 dic 2026; no aplican los parches de eviccion del drafter ni las banderas de FA512.
- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se reportan tasas de alucinacion ni evaluaciones de factualidad; el ajuste "uncensored" puede reducir refusals tambien en contenidos sensibles.
- Idiomas: la fichas no enumeran idiomas soportados; hay que verificar cobertura multilingue con pruebas propias.
- Licencia MIT publicada por el autor del adaptador sobre el modelo base; deben cumplirse tambien los terminos de DeepSeek para el modelo base.
- Rendimiento dependiente de hardware: el cuello de botella por NVMe y PCIe hace que el throughput se degrade en maquinas con menos RAM o sin segunda GPU.
- MTP/vision son sidecars opcionales: el `rank-1017-v4.bin` y el sidecar de vision deben estar presentes y activarse con banderas, de modo que las capacidades de speculation y vision no son automaticas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored)
- [Modelo base DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Proximo lanzamiento: DeepSeek-V4.1-Flash-1214-XQ-EXL3](https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored)
- [Engine Xolotl (Indras-Mirror)](https://github.com/Indras-Mirror/Xolotl)
- [Documentacion DEEPSEEK_V41.md](https://github.com/Indras-Mirror/Xolotl/blob/main/docs/DEEPSEEK_V41.md)
- [Strata (Niko1221)](https://github.com/Niko1221/Strata)
- [exllamav3 (turboderp)](https://github.com/turboderp-org/exllamav3)
