# Grawnch/Qwen4-35B-A3B-2.88bpw-Weave

## Resumen

Qwen4-35B-A3B-2.88bpw-Weave es una cuantización vectorial de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave (WV-v6.5). El objetivo declarado es conseguir que un modelo MoE de gran tamano (56,82B parametros totales, de los cuales 20,5B corresponden a una tabla de embeddings n-grama por capa) quepa de forma 100% residente en una GPU de consumo con 16 GB de VRAM (14,04 GiB de pesos), manteniendo una fidelidad de distribucion cercana al modelo BF16 original.

La cuantizacion combina varios codecs: VQ4096/VQ8 con geometria ortogonal exacta (FWHT-2048/512), SWZ8_G32 a 8,5 bpw para componentes densos y de vision, y una tabla PLE (Per-Layer Embedding) de 20,50B parametros cuantizada a 4,5 bpw que se mantiene fuera de la VRAM (en SSD o RAM del host via mmap). El checkpoint incluye torre de vision de 27 bloques ViT y una capa MTP nativa para decodificacion especulativa.

Es relevante porque demuestra que tecnicas de cuantizacion vectorial con destilacion end-to-end pueden llevar modelos multimodales MoE de decenas de miles de millones de parametros a GPUs consumer, con un KLD combinado de 0,10353 frente al profesor BF16 y un 88,67% de acuerdo Top-1 en una evaluacion ciega de 49.120 tokens. La model card advierte de que este checkpoint ha sido superado por una version WV-v6.6 (2.87bpw) y se conserva por reproducibilidad de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas GDN (Gated DeltaNet) y QSA, torre de vision ViT de 27 bloques, 1 capa MTP nativa |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE n-grama, 32,21B de MoE enrutado y ~0,51B de embed_tokens) |
| Parametros activos | 35B (denominacion del modelo base A3B; activos por token segun nombre del modelo, no disponible el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v6.5: VQ4096/VQ8 (GU), VQ4096 (DN), WV6_4B38 (4,375 bpw), SWZ8_G32 (8,5 bpw), PLE q4_0 (4,5 bpw) y q8_0; media MoE 2,883 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo GGUF-tagged, pero los pesos descritos son safetensors repackeados) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de mezcla dispersa (40L x 256E, 32,21B parametros enrutados) y un nucleo denso compuesto por 30 capas GDN, 10 capas QSA, SharedExp y lm_head. La cuantizacion Weave aplica un esquema de precision mixta: las capas L00-L11 y L12-L23 usan GU a 64h con VQ4096/VQ8 y DN 100% VQ4096; las capas L24-L31 y L32-L39 escalan a 80h y 128h GU respectivamente con DN 4B38/VQ4096, mas una SVD Rank-8 sobre Top-32. El nucleo denso usa WV6_4B38 en in_proj_qkv/z de GDN y SWZ8_G32 sin perdida en out_proj, QSA, SharedExp y lm_head, con mHC, routers, norms e indexers en BF16.

El proceso de cuantizacion es un PTQ multi-etapa en bucle cerrado que incluye reweighting de kernel estacionario de Mercer, cirugia de router Kimi en held-out, asignacion Knapsack de tiers por ganancia marginal, GPTQ de Mahalanobis, BM-SDP, WhH 8x5 sub-2-bit, MBCD2 sin sincronizacion y SVD Rank-8 FP16 en dominio rotado sobre down_proj. Posteriormente se aplica una co-destilacion global E2E de una sola etapa (Arm B3 v3-STE) sobre las 40 capas, con LoRA Rank-32 en todas las proyecciones QSA/GDN y Rank-64 en lm_head, entrenada durante 1,00 epoca (524K tokens sin fuga) contra logits Top-128 del profesor BF16 puro, con mHC, RMSNorm y PLE congelados. La verificacion de repack en disco reporta una brecha de 1,80e-06 KLD frente al calculo en memoria.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento matematico: 28/30 en AIME 2025 segun la model card del checkpoint sucesor WV-v6.6, referencia valida para este esquema.
- Generacion y comprension de codigo (evaluado en HumanEval/MBPP-Test con KLD de 0,0339 en la variante Ultra).
- Vision multimodal: torre ViT de 27 bloques con cos E2E de 0,99965 frente al original, verificada con smoke test de VQA (100 tokens visuales, logits finitos, respuestas coherentes).
- Decodificacion especulativa mediante capa MTP nativa de 1 capa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo xhigh mencionado en benchmarks sugiere modos de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local de un MoE multimodal en GPU consumer de 16 GB: el checkpoint esta disenado para caber al 100% en VRAM (14,04 GiB de pesos) con margen para KV-cache, permitiendo inferencia de un modelo de 56,82B totales en una RTX 4080/4090 o similar.
- Asistente de codigo en estacion de trabajo: con KLD de 0,0339 en dominio Code y soporte de contexto largo, es adecuado para autocompletado, refactorizacion y generacion de tests en un IDE local sin depender de la nube.
- Razonamiento matematico asistido: los 28/30 en AIME 2025 (variante sucesora) lo hacen viable para tutoria de matematicas, verificacion de demostraciones y resolucion de problemas de competicion en modo de razonamiento extendido.
- Procesamiento de documentos con vision: la torre ViT permite extraer informacion de facturas, formularios e imagenes escaneadas en pipelines on-premise, manteniendo los datos en la maquina local.
- Servicio de atencion al cliente autoalojado: el caracter conversacional y la licencia Apache 2.0 permiten integrarlo en productos comerciales sin restricciones de uso, con la tabla PLE en SSD para no consumir RAM del host.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de la tecnica Weave WV-v6.5, con metricas KLD, Top-1 y PPL documentadas frente al profesor BF16, util para comparar nuevos esquemas de compresion.
- Experimentacion con decodificacion especulativa: la capa MTP nativa permite medir aceleraciones de throughput en entornos controlados con `wv-serve` v1.5.11 o superior.

## Benchmarks y rendimiento

Evaluacion ciega de 49.120 tokens en 4 dominios (WikiText-2 Test, C4-Val, GSM8K-Test/MATH-500, HumanEval/MBPP-Test) frente a logits BF16 puros:

| Modelo / cuantizacion | VRAM | KLD combinado | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,4% | — | — | — | — |

Validacion ciega All_Val_32768 (16 x 2048 tokens disjuntos):

| Etapa | KLD | PPL estudiante | PPL profesor BF16 | Delta PPL | Top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (BEFORE_ARM_B3) | 0,11848 | 8,3803 | 8,2908 | +0,0895 | 86,09% |
| Post Full-40L Arm B3 v3-STE | 0,10781 | 8,0243 | 8,2908 | -0,2665 | 86,61% |

Brecha de verificacion de repack: 1,80e-06 KLD. Checkpoint sucesor WV-v6.6 (2,87 bpw): KLD 0,09248 (PLE-Q4_0) / 0,09123 (PLE-Q8_0), Top-1 89,44%, 28/30 en AIME 2025.

## Requisitos de hardware

- VRAM de pesos: 14,04 GiB (100% GPU-resident de pesos activos), disenado para caber en 16 GB con margen para KV-cache de contexto largo.
- Tabla PLE: 10,73 GiB adicionales que NO ocupan VRAM; se sirven desde SSD/NVMe con O_DIRECT o desde RAM del host via UVA.
- GPU consumer: cabe en RTX 4080, RTX 4090, RTX 5080/5090 y cualquier GPU con 16 GB o mas. El tag `sm120` sugiere soporte especifico para arquitectura Blackwell.
- GPU profesional: A100, H100, H200 sin problema, aunque el diseno esta optimizado para el caso consumer.
- RAM del host: con PLE en disco basta con menos de 1 GiB de cache LRU caliente; con PLE en RAM se recomiendan 24 GiB (q4_0) o 36 GiB (q8_0). En hosts con HDD se recomienda precargar PLE en RAM para evitar stalls de 40-80 ms/token.
- Despliegue: runtime propietario `wv-serve` v1.5.11+, con soporte de `--embed-in-ram`. Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no disponible en la informacion proporcionada.
- Throughput: la carga de PLE desde SSD introduce una sobrecarga declarada de menos del 1-3% en TPS. Latencia absoluta: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD combinado | Top-1 | Licencia |
|---|---|---|---:|---:|---|
| WV-v6.5-16GB (este) | 56,82B totales | no disponible | 0,10353 | 88,67% | Apache 2.0 |
| WV-v6.5-Ultra | 56,82B totales | no disponible | 0,05069 | 91,95% | Apache 2.0 |
| UD-Q3_K_XL | 56,82B totales | no disponible | 0,05116 | 91,54% | Apache 2.0 |
| UD-IQ2_S | 56,82B totales | no disponible | 0,11390 | 87,94% | Apache 2.0 |
| RadixArk NVFP4 | 56,82B totales | no disponible | 0,07762 | 90,24% | Apache 2.0 |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen/Qwen4-35B-A3B, por lo que la comparacion se centra en fidelidad frente al profesor BF16 y en el coste de VRAM. WV-v6.5-16GB ocupa 13,96 GiB frente a los 18,87 GiB de UD-Q3_K_XL o los 25,32 GiB de RadixArk NVFP4, con una fidelidad intermedia entre UD-IQ2_S y UD-Q3_K_XL.

## Limitaciones y advertencias

- Checkpoint marcado como superado (superseded) por WV-v6.6; se conserva solo por reproducibilidad historica de benchmarks. Para uso nuevo se recomienda el sucesor.
- Requiere el runtime propietario `wv-serve` v1.5.11+; no hay evidencia de compatibilidad con llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad.
- La tabla PLE (10,73 GiB) depende de almacenamiento SSD/NVMe o de RAM del host; en discos HDD o hosts con poca RAM aparecen stalls de 40-80 ms/token.
- Riesgo de alucinacion: no cuantificado en la model card; aplican los sesgos del modelo base Qwen4-35B-A3B.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del ingles y chino sin validacion propia.
- Longitud de contexto maxima: no disponible; el margen de KV-cache depende del resto de la VRAM libre tras los 14,04 GiB de pesos.
- La licencia Apache 2.0 permite uso comercial, pero el esquema de cuantizacion Weave y el runtime `wv-serve` son desarrollos del autor; conviene revisar terminos de uso del runtime antes de produccion.
- Verificar en produccion el comportamiento multimodal con imagenes de alta resolucion, ya que el smoke test documentado usa solo 100 tokens visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.88bpw-Weave
- Checkpoint sucesor WV-v6.6: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.87bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
