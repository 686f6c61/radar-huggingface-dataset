# EncodexLabs/Mistral-5-Nano-95B-ZeroLattice-2.18bpw

## Resumen

Mistral-5-Nano-95B-ZeroLattice-2.18bpw es una cuantizacion sub-2.2 bits del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (una variante hybrid MoE de 95,2B parametros totales con 6,7B activos), publicada por EncodexLabs bajo el metodo ZeroLattice. El objetivo es permitir inferencia completa de un modelo de ese tamano, con 128k de contexto, dentro de una unica GPU de consumo RTX 5090 (26,79 GiB) sin offload al host, algo que las cuantizaciones convencionales de 2 bits no consiguen.

Es relevante porque demuestra que una combinacion de codificacion lattice de doble cuantizacion, preservacion selectiva de activaciones y precisiones mixtas (FP8/MXFP4 en capas criticas) reduce un MoE de 95B a 2,18 bits por peso con perdida de calidad medible y contenida: KLD de 0,1809 frente a MXFP4 nativo en WikiText-2, y resultados de razonamiento/codigo en rangos altos (MATH-500 99,5%, HumanEval+ 92,1%). Todo el repo son ficheros `.safetensors` (7 shards, 28,76 GB), sin pickles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (mistral5_nano_hybrid_moe), derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95,2B (18.004.353.168 en metadatos del Hub para los pesos publicados) |
| Parametros activos | 6,7B (~A7B) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | 2,18 bpw: gaussvq8z_256 (LUT de 2 KB), Block-LDLQ en w1, RTN de 3 ganancias en w2, FP8/MXFP4 selectivos (B14 + Top-16 VIPs), log-space H4; tag 2-bit; esquema U4_plus8vip16 |
| Idiomas soportados | no disponibles |
| Licencia | mitnc-1.0 (MIT No-Claude); Apache-2.0/comercial bajo peticion |
| Formato de pesos | safetensors (7 shards, 28.761.820.696 B, 0 ficheros .pt/.bin) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre el entrenamiento del modelo base en la informacion proporcionada. La model card describe el proceso de cuantizacion, no el entrenamiento: se realizo en menos de 0,45 GPU-hora sobre una RTX 5090 usando `gaussvq8z_256` (LUT de 2 KB), Block-LDLQ solo en `w1`, RTN de 3 ganancias en `w2` (fix "Trap #31"), FP8/MXFP4 quirurgico en la capa B14 y Top-16 VIPs, y cuantizacion log-space H4. El bitrate MoE resultante es 2,1773 bpw (U4_plus8vip16), con paridad de exportacion exacta (0 diferencias) y carga en GPU en 12,7 s.

La arquitectura subyacente es un MoE hibrido con 95,2B totales y 6,7B activos. La cuantizacion omite el tower de vision (Pixtral) y el drafter MTP-3, por lo que el modelo publico es solo texto. En ablaciones, sustituir solo el slot 0 (0^8 -> 1^8) dio ΔlastKL = -0,02251, lo que indica que la geometria y el escalado, y no el detalle puntual, explican la ganancia principal. El runtime ZeroLattice es Python/Triton sobre Blackwell, con tags mxfp4 y nvfp4.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico y resolución de problemas formales (AIME 2025, MATH-500, GPQA).
- Generacion de codigo y resolucion de tareas de programacion competitiva (LiveCodeBench v6, HumanEval+).
- Tool calling / function calling (BFCL v3) y salida estructurada JSON.
- Recuperacion en contexto largo (OpenAI-MRCR, NIAH hasta ~128k tokens).
- Capacidades multilingues: no disponibles.
- Vision y audio: no disponibles (tower de vision omitido).

## Casos de uso

- Servicio de razonamiento en una unica RTX 5090: el modelo cabe en 26,79 GiB sin offload al host y decodifica a 120,51 tok/s, por lo que sirve como endpoint de chat o razonamiento en una estacion de trabajo unica.
- Analisis de documentos largos: con 128k de contexto y NIAH 15/15 hasta ~127.977 tokens, admite resumen y QA sobre informes extensos o bases de codigo medianas.
- Agentes con tool calling: BFCL v3 con 94,0% greedy pass@1 y 0 fallos de tool call permite construir agentes multi-paso que invocan APIs y herramientas.
- Asistente de matematicas y ciencias: MATH-500 99,5% y AIME 2025 96,7% pass@1 lo hacen apto para tutorizacion o generacion de soluciones verificables con SymPy.
- Generacion de codigo en pipelines: HumanEval+ 92,1% y LiveCodeBench v6 93,1% (public test cases) permiten integrarlo en revision de PRs o generacion de tests, siempre con validacion automatica.
- Prototipado y evaluacion de cuantizacion sub-2.2 bits: el repo incluye harness de verificacion y benchmark dataset, util para investigadores que comparan metodos de compresion en hardware Blackwell.

## Benchmarks y rendimiento

| Benchmark | Protocolo | ZeroLattice | IC 95% (Wilson) | Rival publicado |
|---|---|---:|---:|---|
| WikiText-2 KLD / Top-1 | 262.144 vocab vs. MXFP4 nativo, 16.384t | 0,1809 / 83,81% | -- | Unsloth Dynamic v3.1: 0,2286 / 81,84% |
| WikiText-2 PPL | idem | 6,45 | -- | 5,52 (MXFP4 nativo) |
| AIME 2025 (n=30) | pass@1 oficial, 24576/20480 | 96,7% (29/30) | [83,3; 99,4] | ISTA IQ2_XXS: 93,3% |
| GPQA Diamond (n=198) | pass@1 oficial | 88,4% (175/198) | [83,2; 92,1] | ISTA IQ2_XXS: 88,9% |
| MATH-500 (n=200) | Hendrycks/SymPy | 99,5% (199/200) | [97,2; 99,9] | regex naive: 76,0% |
| LiveCodeBench v6 (n=175) | pass@1 public_test_cases | 93,1% (163/175) | [88,4; 96,0] | ISTA IQ2_XXS: 89,7% (hidden) |
| HumanEval+ (n=164) | pass@1, effort=low | 92,1% (151/164) | [86,9; 95,3] | -- |
| BFCL v3 (n=300) | greedy pass@1 | 94,0% (282/300) | [90,7; 96,2] | -- |
| OpenAI-MRCR (n=20) | greedy pass@1 | 95,0% (19/20) | [76,4; 99,1] | -- |
| NIAH 4k–128k | greedy pass@1, max 127.977t | 15/15 (100%) | [79,6; 100,0] | -- |

Ademas, el runtime reporta 120,51 tok/s de decode tras recarga (119,68 tok/s en sanity en vivo), con 0% de offload al host. Como referencia, llama.cpp con UD-IQ2_XXS alcanza 193,1 tok/s (tg128) y 5.134 tok/s (pp512) con 432 MiB mapeados en CPU.

## Requisitos de hardware

- VRAM: 26,79 GiB en disco; carga en GPU con 29.599 MiB en decode sostenido de 128k y pico de 30.701–30.743 MiB durante prefill troceado.
- GPU objetivo: 1x RTX 5090 (26,79 GiB; 30.945 MiB usables en WDDM, 32.607 MiB fisicos). No funciona en GPU de menos VRAM sin offload.
- No cabe en RTX 4090 ni en consumer GPU de 24 GiB.
- Despliegue: libreria `zerolattice` (Python/Triton, kernels Blackwell, tags mxfp4/nvfp4); comandos `zerolattice doctor` y `zerolattice serve --host 0.0.0.0 --port 8000`. vLLM, llama.cpp y Ollama no estan soportados segun la informacion disponible.
- Latencia/throughput: 12,7 s de carga en GPU; 120,51 tok/s de decode; prefill y throughput de prompt no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroLattice 2.18 bpw (este) | 95,2B totales / 6,7B activos | 128k | KLD 0,1809; MATH-500 99,5%; BFCL 94,0% | MITNC-1.0; comercial bajo peticion | safetensors, runtime ZeroLattice |
| Unsloth Dynamic v3.1 | 95B (mismo base) | no disponible | KLD 0,2286 / Top-1 81,84% | no disponible | no disponible |
| ISTA IQ2_XXS | 95B (mismo base) | no disponible | AIME 93,3%; GPQA 88,9%; LCB 89,7% | no disponible | llama.cpp, UD-IQ2_XXS |
| llama.cpp 3eb48dc7e UD-IQ2_XXS | 95B | 128k | 193,1 tok/s tg128; 432 MiB CPU mapeados | no disponible | llama.cpp |

Comparativa limitada: unicamente hay datos de variantes del mismo base; no se dispone de benchmark de otros MoE hibridos de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el tower de vision Pixtral y el drafter MTP-3 se omiten; no hay capacidades multimodales.
- Idioma: no se declaran idiomas soportados; no se garantiza calidad fuera de ingles.
- Mas lento que llama.cpp en C++: 120,51 tok/s frente a 193,1 tok/s (tg128); se prioriza 0% de offload y extensibilidad Python/Triton.
- Restricciones de licencia: MITNC-1.0 (MIT No-Claude); uso comercial con Apache-2.0 bajo peticion a EncodexLabs.
- Riesgo de alucinacion: no cuantificado en la model card; los benchmarks usan pass@1 con verificador (SymPy, test cases) en varios casos.
- Pico de VRAM de prefill (30,743 MiB) muy cerca del limite usable en WDDM de la RTX 5090; margen estrecho.
- La degradacion frente a MXFP4 nativo es real aunque acotada: KLD 0,1809 frente a 0 (referencia nativa) y PPL 6,45 frente a 5,52.
- Artículo arXiv con identificador placeholder (26XX.XXXXX) y DOI de Zenodo pendiente; parte del material es provisional.

## Enlaces

- Hugging Face: https://huggingface.co/EncodexLabs/Mistral-5-Nano-95B-ZeroLattice-2.18bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Codigo: https://github.com/EncodexLabs/ZeroLattice
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Dataset de benchmarks: https://huggingface.co/datasets/EncodexLabs/ZeroLattice-Benchmarks
- Proyecto: https://encodex.ai/zerolattice
- Articulo: arxiv:26XX.XXXXX (placeholder)
