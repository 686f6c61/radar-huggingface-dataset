# EngineeringWithJay/Agent-Venus-35BA3B-RCO-alloc-GGUF

## Resumen

Agent-Venus-35BA3B-RCO-alloc-GGUF es una cuantización no uniforme en formato GGUF del modelo base inclusionAI/Agent-Venus-35BA3B, publicada por el usuario EngineeringWithJay. El modelo original emplea la arquitectura Qwen4MoeForConditionalGeneration: 40 capas, 256 expertos enrutados con top-8, un experto compartido de dimensión 512, atención dispersa híbrida GatedDeltaNet/QSA y una tabla PLE de n-gramas de 20.500 millones de parámetros.

La cuantización reutiliza sin modificar la asignación de tipos por tensor de ISTA-DASLab (RCO allocation, objetivo 3,50 bpw, medido 3,4985 bpw sobre 34,53B de pesos) y la aplica con `llama-quantize` usando una imatrix calculada sobre wikitext-2. El resultado es un único archivo de 57,58 GB, con la tabla de n-gramas embebida en F16 (40,96 GB) y el resto de tensores en una mezcla de tipos que incluye Q5_K, Q8_0, Q6_K, IQ4_XS, Q4_K e IQ3_XXS.

Su relevancia es práctica: permite ejecutar un modelo MoE de ~35B activos en GPUs de consumo o de gama media descargando la mayor parte del peso a CPU/SSD, ya que llama.cpp mantiene fuera de GPU el embedding de tokens y la tabla de n-gramas independientemente de `-ngl`. Incluye además un candidato experimental de casi 1 bit (L1) que no superó el umbral de calidad declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Qwen4MoeForConditionalGeneration): 40 capas, 256 expertos enrutados top-8, experto compartido de 512, GatedDeltaNet + QSA sparse attention, tabla PLE de n-gramas, cabeza MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 34,53B medidos en los pesos cuantizados de la asignación |
| Parametros activos | 3B (según el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servicio usa `-c 196608`) |
| Tipos de cuantizacion | Q3_K (archivo principal, 3,50 bpw objetivo, 3,4985 bpw medido); mezcla: Q5_K 131, Q8_0 135, Q6_K 85, IQ4_XS 52, Q4_K 24, IQ3_XXS 7, IQ2_XS 1, F32 335, BF16 22, F16 1; tabla n-gramas en F16. Candidato L1 alternativo: IQ1_S 117, Q8_0, Q5_K, Q6_K, IQ4_XS, Q4_K, IQ3_XXS, IQ1_M, IQ2_XS, F32, BF16, F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo de 57.575.669.792 bytes en el archivo principal; L1: 31.041.411.968 bytes) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, con arquitectura `Qwen4MoeForConditionalGeneration`: 40 capas, 256 expertos enrutados con top-8, un experto compartido de 512 y atención dispersa híbrida combinando GatedDeltaNet y QSA. Adicionalmente incorpora una tabla PLE de n-gramas (`per_layer_token_embd.weight`, 160.003.584 × 128, 20.480.458.752 elementos) y una cabeza MTP (`blk.40.nextn.*`) para decodificación especulativa. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

La cuantización se realizó con `llama-quantize` del repositorio ggml-org/llama.cpp (master `fd36a77cf9f29abaabf0ab43dbd0667110077e15` para la conversión; `fd36a77cf` para imatrix y cuantización), partiendo de un GGUF donante F16 de 112,8 GB con 912 tensores. Se aplicó la asignación RCO de ISTA-DASLab para Qwen4-35B-A3B (911/911 tensores presentes, sin remapeo de nombres, más un tensor extra: la tabla n-gramas) con `--allow-requantize` y `--tensor-type-file`. La imatrix se calculó con `llama-imatrix` sobre wikitext-2-raw (64 chunks, ctx 512, `-ngl 34`, CUDA sm_80). La verificación de tipos da 0 discrepancias en 889/911 tensores; los 22 tensores `indexer.{q,k}_proj.weight` (20 del tronco, 2 de la cabeza MTP) quedan en F16 en lugar de BF16 porque `llama-quantize` no permite cuantizarlos. El proceso de cuantización tardó 939 s.

El candidato L1 se construyó con la build 13849 (commit `43f93ee8f`), CUDA 12.8, sm_80, con imatrix de 1000 chunks × 4096 de contexto (4,94M tokens) y la tabla n-gramas fijada en Q8_0 (anteriormente F16 en el archivo principal).

## Capacidades

- Generación de texto en un modelo MoE de ~35B activos (3B parámetros activos por token).
- Decodificación especulativa mediante la cabeza MTP incluida (`--spec-type draft-mtp --spec-draft-n-max 2` en el ejemplo de servicio).
- Capacidad de agente y uso de herramientas, según la denominación del modelo base y las recomendaciones de la model card (esfuerzo de razonamiento `xhigh`/`high` y definiciones de herramientas propias).
- Aprovechamiento de la tabla PLE de n-gramas mediante la opción `--ple` de llama.cpp.
- Servidor compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Capacidades de visión: no disponibles; la model card indica explícitamente que el archivo no incluye proyector visual y que el `mmproj-Qwen4-35B-A3B-BF16.gguf` de ISTA no fue probado con este archivo.
- Evaluación de calidad declarada: solo perplexidad; no se ejecutaron sondas funcionales ni benchmarks (AIME/GPQA/LiveCodeBench) sobre esta build.

## Casos de uso

- Agentes con herramientas en local: el modelo base está etiquetado como `agent-venus` y la model card recomienda esfuerzos de razonamiento altos y definiciones de herramientas propias; con llama.cpp expuesto como `llama-server` puede conectarse a clientes compatibles con la API de endpoints.
- Despliegue en una sola GPU de gama media o consumidor: al mantener la tabla n-gramas y el embedding de tokens en CPU/SSD, el archivo de 57,58 GB se puede servir con `-ngl 99` en GPU con 16-24 GB de VRAM para el resto de tensores.
- Decodificación especulativa en producción: la cabeza MTP permite usar `--spec-type draft-mtp --spec-draft-n-max 2` en `llama-cli`/`llama-server` para reducir la latencia por token de un MoE disperso.
- Generación de texto de alta calidad con presupuesto de memoria ajustado: la asignación RCO de 3,50 bpw documentada por ISTA-DASLab ofrece una referencia reproducible de calidad frente a cuantizaciones uniformes de Q3_K.
- Servicio HTTP compatible con clientes de endpoints: el tag `endpoints_compatible` indica que el GGUF puede servirse detrás de `llama-server` para consumo desde aplicaciones con API de chat completions.
- Experimentación con cuantización extrema: el archivo L1 (4,4033 bpw total con cuerpo ~2,06 bpw y n-gramas en Q8_0) sirve como referencia publicada de un intento fallido de cuantización agresiva, útil para estudios de degradación de calidad en MoE.
- Reproducción y auditoría de cuantizaciones: el repositorio incluye `imatrix.dat`, el fichero de calibración de 19.763.396 bytes, `build_calib_venus.py`, `PROVENANCE.md`, `tensor-types-L1.txt`, `quantize.log` y los logs de conversión, imatrix y perplexidad, lo que permite repetir exactamente el proceso.

## Benchmarks y rendimiento

Solo se han publicado resultados de perplexidad en wikitext-2-raw (`wiki.test.raw`, 5 chunks, ctx 512, `llama-perplexity`):

| Modelo | PPL | Incremento relativo |
|---|---:|---:|
| GGUF donante F16 | 8,4257 ± 0,71582 | referencia |
| Agent-Venus-35BA3B-GSQ-RCO-Q3_K.gguf | 8,7563 ± 0,74095 | +3,92% (+0,3306 PPL) |
| Candidato L1 (cuerpo ~2,06 bpw, engram Q8_0) | 14,6186 ± 0,26936 | 1,517× frente al donante Q8_0 (PPL 9,6361) |
| Donante Q8_0 (referencia del L1) | 9,6361 | referencia |

El candidato L1 no supera el umbral de calidad declarado de 1,40× y la model card indica que no se ejecutaron sondas funcionales ni benchmarks sobre él. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 57,58 GB en disco; de ellos 40,96 GB corresponden a `per_layer_token_embd.weight` en F16 y 16,61 GB a los 911 tensores formateados de la asignación. La model card indica que llama.cpp mantiene en CPU/SSD el embedding de tokens y la tabla n-gramas independientemente de `-ngl`, por lo que la GPU solo necesita alojar el tronco cuantizado (del orden de 16,6 GB en el archivo principal, más la cabeza MTP).
- GPU recomendadas: la cuantización se validó con builds CUDA para sm_80 (A100); no hay datos de latencia o throughput publicados para A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: sí para el tronco cuantizado (~16,6 GB) en tarjetas de 24 GB como la RTX 4090; con tarjetas de 16 GB sería necesario el modelo L1 (cuerpo ~2,06 bpw) o descargar más capas a CPU. No se han publicado pruebas en estas configuraciones.
- Opciones de despliegue: `llama-cli` y `llama-server` de llama.cpp (requiere soporte de Qwen4, ver ggml-org/llama.cpp#33626; solo se ha probado en master `fd36a77cf`). Para el archivo L1 se documenta `--ple --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU -fa on --spec-type draft-mtp --spec-draft-n-max 2 -ngl 99 -c 196608`.
- Latencia y throughput: no disponibles; no se han publicado medidas ni para el archivo Q3_K ni para el L1.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-RCO-alloc-GGUF (Q3_K) | 56.376.690.560 | no disponible (ejemplo `-c 196608`) | PPL wikitext-2 8,7563 vs 8,4257 del donante F16 (+3,92%) | Apache-2.0 | Hugging Face, GGUF único de 57,58 GB |
| Agent-Venus-35BA3B-RCO-alloc-L1 | 56.376.690.560 (mismo modelo) | no disponible | PPL 14,6186 vs 9,6361 del donante Q8_0 (1,517×, no supera el umbral de 1,40×) | Apache-2.0 | Hugging Face, GGUF único de 31,04 GB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | mismo modelo base Qwen4-35B-A3B | no disponible | Referencia de asignación RCO (3,4985 bpw); no se comparan PPL en la información proporcionada | no disponible | Hugging Face; reparte la tabla n-gramas como archivo separado (BF16 o Q8_0) |
| inclusionAI/Agent-Venus-35BA3B (modelo base) | 56.376.690.560 según metadatos del Hub | no disponible | no disponible | Apache-2.0 (según el GGUF derivado) | Hugging Face |

No hay otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la información proporcionada no detalla sesgos; el modelo deriva de un modelo base de terceros cuyo comportamiento en sesgos no está documentado aquí.
- Alucinación y calidad: la única evaluación es de perplexidad. La imatrix se calculó sobre wikitext-2-raw (no datos generados por el modelo ni texto agentivo/de herramienta), y la propia model card recomienda evaluar antes de desplegar en cargas de trabajo de agentes.
- Candidato L1 rechazado para producción: el archivo L1 tiene PPL 1,517× frente a su donante Q8_0, supera el umbral de 1,40× y no tiene sondas funcionales ni benchmarks ejecutados.
- Restricciones de licencia: Apache-2.0 en este GGUF derivado, pero no se documenta la licencia del modelo base en la información disponible; verificarla antes de uso comercial.
- Soporte limitado de llama.cpp: requiere una build reciente con soporte de Qwen4 (ver ggml-org/llama.cpp#33626); probado solo en master `fd36a77cf` y, para el L1, en la build 13849 (commit `43f93ee8f`). Es probable que versiones antiguas de llama.cpp, Ollama o interfaces gráficas no carguen el archivo.
- Sin capacidades visuales: el archivo no incluye el proyector visual y el `mmproj-Qwen4-35B-A3B-BF16.gguf` de ISTA no ha sido probado con este archivo.
- Idiomas soportados no documentados; el rendimiento en español no está evaluado.
- Diferencias de tipos frente a la asignación de referencia: 22 tensores `indexer.{q,k}_proj.weight` quedan en F16 en lugar de BF16 por una restricción de `llama-quantize`; aunque F16 tiene mayor mantisa, conviene tenerlo en cuenta al comparar contra el archivo de ISTA.
- Uso de memoria en CPU/SSD: la tabla de n-gramas de 40,96 GB se mantiene fuera de la GPU, por lo que el rendimiento depende del ancho de banda de memoria del host y del almacenamiento (mmap).
- El modelo base recomienda esfuerzos de razonamiento `xhigh`/`high`; con cuantización de 3,50 bpw no se ha verificado que esos modos mantengan calidad.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/EngineeringWithJay/Agent-Venus-35BA3B-RCO-alloc-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Asignación RCO de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Hilo de llama.cpp sobre soporte Qwen4: https://github.com/ggml-org/llama.cpp/issues/33626
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Reddit r/AI_Agents (resultado de búsqueda, contexto general de agentes): https://www.reddit.com/r/AI_Agents/
