# EncodexLabs/NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw es una cuantizacion de 2,18 bits por peso (bpw) del modelo Mistral 5 Nano, un Mixture of Experts hibrido de 95,2B de parametros totales y 6,7B activos desarrollado originalmente por Mistral AI. La cuantizacion la publica EncodexLabs, que la distribuye integramente en ficheros SafeTensors puros (7 shards, 28,76 GB en disco) y sin ficheros pickle. El objetivo es comprimir el modelo lo suficiente para que quepa, con su contexto completo de 128k tokens, en una unica GPU de consumo RTX 5090 de 32 GB.

Lo relevante de este checkpoint es que la model card reporta un cruce de inferencia en 12,7 s en GPU, `0%` de offload a host y 120,51 tok/s en decodificacion tras recargar, lo que permite desplegar un MoE de 95B en un escritorio sin recurrir a RAM del sistema. El proceso de cuantizacion se realizo en menos de 0,45 GPU-hora en una sola RTX 5090 mediante `gaussvq8z_256`, Block-LDLQ aplicado solo a `w1`, RTN de 3 ganancias en `w2`, FP8/MXFP4 selectivo y un paso log-space `H4`.

La ficha se basa en la informacion publicada en el Hub y en la model card; los datos no disponibles se marcan explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (`mistral5_nano_hybrid_moe`) derivado de Mistral 5 Nano |
| Parametros totales | 95,2B (repo SafeTensors: 18.004.353.168 parametros en los tensores exportados tras cuantizacion) |
| Parametros activos | 6,7B (o A7B segun nomenclatura del checkpoint) |
| Longitud de contexto | 128k tokens (verificado con NIAH hasta 127.977 tokens) |
| Tipos de cuantizacion | 2,18 bpw (bitrate MoE 2,1773 bpw, esquema `U4_plus8vip16`); mezcla de cuantizacion de red (gaussvq8z_256, Block-LDLQ en w1, RTN 3-gain en w2, FP8/MXFP4 selectivo, log-space H4) |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT No-Claude License); Apache-2.0/comercial bajo peticion |
| Formato de pesos | SafeTensors (7 shards, `model-00001-of-00007.safetensors` .. `model-00007-of-00007.safetensors`; 28.761.820.696 B / 26,79 GiB; sin ficheros `.pt` ni `.bin`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE hibrida de Mistral (etiqueta `mistral5_nano_hybrid_moe`) con 95,2B de parametros totales y 6,7B activos por token. En la model card se indica que el checkpoint fuente original incluye un tower de vision Pixtral y un drafter MTP-3, ambos omitidos en esta exportacion, que es solo texto. Los detalles de composicion del dataset de entrenamiento, tokens vistos y fases de alineamiento (RLHF/DPO) no aparecen en la informacion disponible.

Sobre el proceso de cuantizacion, la model card describe un pipeline con cuatro componentes: `gaussvq8z_256` (LUT de 2 KB), Block-LDLQ aplicado solo a `w1`, RTN de 3 ganancias en `w2` (parche "Trap #31"), cuantizacion quirurgica FP8/MXFP4 para `B14` completo y los 16 "VIPs" top, y un paso final `H4` en espacio logaritmico. El bitrate efectivo en las capas MoE es de 2,1773 bpw. La exportacion se valido con paridad exacta (`EXACT`, 0 diffs) y una carga en GPU de 12,7 s con `zero_offload_ok: true`. El articulo asociado figura con identificador arXiv provisional (`26XX.XXXXX`) y DOI Zenodo `10.5281/zenodo.25685996`.

## Capacidades

- Generacion de texto y conversacion multi-turno con 128k de contexto.
- Razonamiento matematico verificado con `MATH-500` (99,5%) y `AIME 2025` (96,7%).
- Generacion de codigo, con `HumanEval+` (92,1%) y `LiveCodeBench v6` (93,1% en public tests).
- Function calling y tool calling, con `BFCL v3` (94,0%) y soporte de modo `fc`.
- Recuperacion de contexto largo (`OpenAI-MRCR` 95,0% y NIAH 100% hasta 128k).
- Conocimiento academico de nivel graduado evaluado en `GPQA Diamond` (88,4%).
- Servidor compatible con la API de OpenAI (streaming SSE, formato `messages`, integrable con Open WebUI, Cline, Roo Code).
- Capacidad multilingue: no disponible.
- Vision, audio y modo thinking explicito: no disponible en esta exportacion (el tower Pixtral no se incluye).

## Casos de uso

- Asistente de codigo en un unico equipo: al caber en una RTX 5090 con 128k de contexto y soportar function calling, se puede lanzar via `zerolattice serve` o integrando el shard en pipelines internos de revisión de codigo.
- Razonamiento matematico asistido en investigacion: los resultados de `MATH-500` y `AIME 2025` lo sitúan como candidato para prototipos de resolucion simbolica con validacion SymPy.
- Analisis de documentos largos en local (contratos, informes de hasta ~100k tokens): la ventana de 128k y los resultados NIAH permiten resumir y consultar sin trocear.
- Agentes con herramientas en escritorio: `BFCL v3` al 94% y API compatible con OpenAI permiten conectar a Cline o Roo Code en un entorno de desarrollo personal.
- Evaluacion academica de tecnicas de cuantizacion sub-2,2 bpw: el repo incluye harness de repro (Apache-2.0) y dataset de benchmarks (`ZeroLattice-Benchmarks`) para replicar curvas KLD/top-1 frente a MXFP4 nativo.
- Despliegue educativo en un laboratorio con una unica GPU de consumo: el modelo cabe con `0%` de offload a host y 12,7 s de carga, adecuado para talleres o demos sin infraestructura HPC.
- Benchmarking de MoE en contexto largo sobre hardware Blackwell: el modelo explota kernels Triton y FP8/MXFP4 para medir throughput de decodificacion a 128k en una unica tarjeta.

## Benchmarks y rendimiento

Resultados publicados en la model card (IC 95% de Wilson cuando se indica):

| Benchmark | Protocolo | Resultado | IC 95% | Rival publicado |
|---|---|---:|---|---|
| WikiText-2 KLD / Top-1 | Vocab completo 262.144 vs. MXFP4 nativo (16.384 t) | 0,1809 / 83,81% | -- | Unsloth Dynamic v3.1: 0,2286 / 81,84%; Top-5 97,81%, PPL 6,45 vs 5,52 |
| AIME 2025 (n=30) | pass@1 oficial | 96,7% (29/30) | [83,3; 99,4]% | ISTA IQ2_XXS: 93,3% |
| GPQA Diamond (n=198) | pass@1 oficial | 88,4% (175/198) | [83,2; 92,1]% | ISTA IQ2_XXS: 88,9% |
| MATH-500 (n=200) | Hendrycks/SymPy oficial | 99,5% (199/200) | [97,2; 99,9]% | Regex naive: 76,0% |
| LiveCodeBench v6 (n=175) | pass@1 public tests | 93,1% (163/175) | [88,4; 96,0]% | ISTA IQ2_XXS: 89,7% |
| HumanEval+ (n=164) | pass@1, effort=low | 92,1% (151/164) | [86,9; 95,3]% | -- |
| BFCL v3 (n=300) | greedy pass@1, effort=low | 94,0% (282/300) | [90,7; 96,2]% | -- |
| OpenAI-MRCR (n=20) | greedy pass@1, effort=low, max 58.830t | 95,0% (19/20) | [76,4; 99,1]% | -- |
| NIAH 4k-128k | greedy pass@1 (max 127.977t) | 15/15 (100%) | [79,6; 100,0]% | -- |

Metricas de ingenieria reportadas: carga en GPU 12,7 s, decodificacion 120,51 tok/s (28.741/32.607 MiB segun NVSMI), pico en prefill por chunks 30.701-30.743 MiB, y decodificacion sostenida a 128k en 29.599 MiB con `0%` de offload a host.

## Requisitos de hardware

- VRAM estimada: ~26,8 GiB para pesos (28,76 GB en disco); consumo medido 28.741 MiB en decodificacion y pico 30.743 MiB en prefill fragmentado a 128k.
- Cabe en una RTX 5090 (32 GB fisicos, 30.945 MiB utilizables en WDDM).
- No cabe en GPUs consumer con menos de 32 GB sin offload a RAM; la model card no reporta configuracion para 24 GB o 16 GB.
- GPUs recomendadas: RTX 5090 (validada); en Blackwell de datacenter no se reportan datos, aunque el modelo usa kernels Triton y FP8/MXFP4 compatibles con esa familia.
- Opciones de despliegue: runtime propio `zerolattice serve` (servidor OpenAI SSE), y comparativa indica que `llama.cpp` (UD-IQ2_XXS) alcanza 193,1 tok/s tg128 y 5.134 tok/s pp512 con 432 MiB CPU mapped; `Strata Compact` offloadeado a RAM reporta 242/3.840 tok/s.
- Throughput: 120,51 tok/s en decodificacion local sin offload en la RTX 5090; latencias de prefill no publicadas de forma desglosada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Bitrate | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw | 95,2B / 6,7B | 128k | 2,18 bpw | MITNC-1.0 (comercial bajo peticion) | Publicado (Hub, dic 2026) |
| NemoChonk-Nano-95B-A7B-Preview (base Mistral) | 95,2B / 6,7B | 128k | ~4 bpw MXFP4 nativo | Segun base Mistral | Publicado |
| Unsloth Dynamic v3.1 (2-bit) | 95,2B / 6,7B | 128k | ~2 bpw | Segun base | Publicado; WikiText-2 KLD 0,2286 / Top-1 81,84% |
| ISTA IQ2_XXS | 95,2B / 6,7B | 128k | ~2 bpw | Segun base | Publicado; AIME 93,3%, GPQA 88,9%, LCB 89,7% |
| llama.cpp UD-IQ2_XXS | 95,2B / 6,7B | 128k | ~2 bpw | Segun base | Publicado; 193,1 tok/s tg128 / 5.134 pp512 |

La ventaja del checkpoint ZeroLattice es la combinacion de bitrate 2,18 bpw con 0% de offload a host en una sola RTX 5090 y una ventana real de 128k; la desventaja es velocidad bruta inferior a `llama.cpp` en C++.

## Limitaciones y advertencias

- Solo texto: el tower de vision Pixtral y el drafter MTP-3 del checkpoint base se omiten en esta exportacion.
- Sesgos conocidos y distribucion de idiomas: no disponibles; los benchmarks publicados son en ingles.
- Riesgo de alucinacion no cuantificado en la model card; el modelo declara `json_parse_fail=0,33%` en BFCL v3, no un estudio general.
- Restricciones de licencia: MITNC-1.0 (MIT No-Claude License), que excluye usos contra la clausula "No-Claude"; para uso comercial tradicional se requiere solicitud a `chafik.moucharaf@encodex.ai` y acuerdo Apache-2.0.
- Velocidad inferior a `llama.cpp` en C++ y `Strata Compact`: 120,51 tok/s frente a 193,1 tok/s tg128 con `llama.cpp` UD-IQ2_XXS.
- El articulo asociado esta aun sin publicar (arXiv `26XX.XXXXX` provisional); los resultados dependen del harness propio del autor y del dataset `ZeroLattice-Benchmarks`.
- Consumo en prefill cercano al limite de la RTX 5090 (30.743 MiB frente a 30.945 MiB utilizables), con margen estrecho ante cambios de driver o del sistema operativo.
- Evaluacion de ruido de cuantizacion limitada a `n=30` en AIME 2025 y `n=20` en OpenAI-MRCR, con intervalos de confianza amplios.
- `0%` de offload asume GPU con al menos 32 GB y libreria `zerolattice`; en otros entornos el comportamiento no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EncodexLabs/NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Codigo: https://github.com/EncodexLabs/ZeroLattice
- Dataset de benchmarks: https://huggingface.co/datasets/EncodexLabs/ZeroLattice-Benchmarks
- Proyecto: https://encodex.ai/zerolattice
- DOI Zenodo (articulo): https://doi.org/10.5281/zenodo.25685996
- DOI Zenodo (concepto): https://doi.org/10.5281/zenodo.25685994
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Contacto comercial: chafik.moucharaf@encodex.ai
