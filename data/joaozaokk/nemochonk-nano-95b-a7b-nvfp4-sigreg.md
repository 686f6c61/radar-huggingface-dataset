# JoaoZaokk/NemoChonk-Nano-95B-A7B-NVFP4-SIGReg

## Resumen

NemoChonk-Nano-95B-A7B-NVFP4-SIGReg es una version comprimida en precision mixta del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario JoaoZaokk. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 54.530.042.879 parametros totales en disco y 95B nominales, segun la nomenclatura del modelo base. La compresion aplica un esquema NVFP4 con granularidad de grupo 16 sobre el tronco no-experto, transformada de Walsh-Hadamard H128 y un proceso de Quantization-Aware Training (QAT) denominado LeJEPA SIGReg-QAT con LSQ+ en 40 bloques.

El objetivo del modelo es reducir el peso en disco de 63,284 GB a 54,614 GB (un -13,7% del total y un -63,48% del presupuesto BF16 del tronco) manteniendo una paridad funcional respecto al modelo oficial en evaluaciones generativas pareadas. Los expertos MoE enrutados en MXFP4 oficiales (49,627 GB, 59.392 tensores) se mantienen intactos, de modo que la compresion se concentra en el tronco BF16/F32, el codificador de vision Pixtral, el `lm_head` sin atar y los embeddings.

La relevancia actual radica en que demuestra que es posible aplicar QAT con cuantizacion de 4 bits (NVFP4) sobre un MoE de gran tamano con perdida minima de calidad medida por KLD y PPL, y sin recurrir a 3 bits ni ternario. La ficha se centra en los datos publicados en la model card; los campos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con codificador de vision Pixtral y MTP |
| Parametros totales | 54.530.042.879 (metadatos del Hub); 95B nominales segun el modelo base |
| Parametros activos | A7B segun la nomenclatura del modelo base (no se detalla el numero exacto en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (g=16, H128), FP8_E4M3, INT8 per-row, MXFP4 oficial en expertos |
| Idiomas soportados | no disponible (la evaluacion incluye EN, Code, Math/Reasoning y PT-BR) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards: `model-nvfp4-00001-of-00004` a `00004-of-00004`) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con expertos enrutados cuantizados en MXFP4 oficiales (49,627 GB, 59.392 tensores) que no se modifican ni recuantizan. Sobre el tronco BF16/F32 (13,657 GB), el codificador de vision Pixtral (3,339 GB), el `lm_head` sin atar y los embeddings se aplica un esquema de compresion en tres niveles: transformada de Walsh-Hadamard H128 seguida de NVFP4 con grupo de 16, FP8_E4M3 para capas sensibles (113 capas de texto y 12 de MTP) e INT8 per-row para `tok_embeddings` y `lm_head`. La asignacion por capa en `quantization_config.json` es: 412 capas NVFP4 (199 de texto y 213 de vision Pixtral), 125 FP8_E4M3, 2 INT8 per-row, 59.392 expertos MXFP4 intactos y 818 capas de normas, convoluciones y routers.

El entrenamiento de cuantizacion consiste en un QAT progresivo de 40 bloques con LeJEPA SIGReg-QAT y LSQ+, ejecutado en 13,4 minutos sobre una A100-SXM4-80GB. No se emplearon puertas de entrenamiento Cassandra en esta ejecucion. La comprobacion de recarga bit-exacta sobre `layers.0.attention.wk` da `max_abs_err = 0.00000000`. El codificador de vision Pixtral pasa de 3,339 GB a 0,956 GB, con curtosis de exceso de pesos de 3,9376 a 0,1161 (-97,1%) y SNR medio de pesos de 17,90 dB. La similitud coseno de residuo de 3 flujos en el bloque 39 frente al BF16 oficial es 0,994905, y el error de activacion lineal se reduce de 0,05508 a 0,04307 (-21,8%). No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles, codigo, matematicas y razonamiento, segun las evaluaciones publicadas (GSM8K, HumanEval, MMLU, GPQA-Diamond).
- Soporte multilingue parcial documentado en portugues de Brasil (PT-BR) en la evaluacion pareada; no se detalla la lista completa de idiomas.
- Capacidad de vision mediante el codificador Pixtral comprimido a 0,956 GB.
- Razonamiento con `reasoning_effort` configurable (la evaluacion usa `reasoning_effort="low"`).
- Soporte de MTP (Multi-Token Prediction) con 12 capas FP8_E4M3.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking extendido: no disponible; la evaluacion con thinking largo sin tope queda como trabajo futuro.

## Casos de uso

- Despliegue en produccion con restricciones de memoria: el modelo reduce el peso en disco de 63,284 GB a 54,614 GB, lo que permite cargarlo en configuraciones de GPU con menos VRAM que el modelo oficial sin perder paridad funcional medida.
- Razonamiento matematico y resolucion de problemas: la evaluacion GSM8K mantiene 96,88% (31/32) en ambos brazos, por lo que es adecuado para pipelines de resolucion de problemas aritmeticos donde el ahorro de memoria es critico.
- Generacion de codigo con pruebas unitarias: HumanEval mantiene 95,83% (23/24) en ambos brazos, lo que lo hace apto para asistencia de codigo en entornos con presupuesto de memoria limitado.
- Evaluacion de conocimiento general: MMLU mantiene 97,50% (39/40), util para tareas de QA sobre conocimiento general en ingles.
- Procesamiento de documentos con vision: el codificador Pixtral comprimido (0,956 GB) permite tareas de comprension de imagenes y documentos dentro del mismo modelo de texto.
- Localizacion en portugues de Brasil: la evaluacion PT-BR obtiene 95,00% (19/20) frente al 100% del oficial, con una caida de 5 puntos porcentuales, aceptable para tareas de matematicas, BRL, hechos y JSON en PT-BR.
- Razonamiento cientifico de alto nivel: GPQA-Diamond obtiene 83,33% (20/24) en el brazo comprimido frente a 66,67% (16/24) del oficial, aunque con la advertencia de que la diferencia no es estadisticamente significativa (McNemar exact p = 0,375).

## Benchmarks y rendimiento

Evaluacion generativa pareada (N = 140, greedy `temp=0.0`, `reasoning_effort="low"`):

| Benchmark | N | Arm 1 oficial (63,28 GB) | Arm 2 comprimido (54,61 GB) | Delta |
|---|---:|---:|---:|---:|
| GSM8K | 32 | 96,88% (31/32) | 96,88% (31/32) | 0,00 pp |
| HumanEval (pruebas unitarias) | 24 | 95,83% (23/24) | 95,83% (23/24) | 0,00 pp |
| MMLU (40 asignaturas) | 40 | 97,50% (39/40) | 97,50% (39/40) | 0,00 pp |
| PT-BR (matematicas/BRL/hechos/JSON) | 20 | 100,00% (20/20) | 95,00% (19/20) | -5,00 pp |
| GPQA-Diamond (tope 640 tokens) | 24 | 66,67% (16/24) | 83,33% (20/24) | +16,66 pp |
| Micro global | 140 | 92,14% (129/140) | 94,29% (132/140) | +2,15 pp |
| Macro global | 140 | 91,38% | 93,71% | +2,33 pp |

Escalera KLD y PPL con vocabulario exacto de 262.144 (N = 12.240 tokens, sin solapamiento de 12-gramas con la calibracion):

| Escalon | Metodo | GB total (GB texto) | KLD exacta 262K | PPL held-out | Top-1 agree |
|---|---|---:|---:|---:|---:|
| Rung 0 (Arm 1) | Tronco BF16 oficial + expertos MXFP4 | 63,284 (58,067) | 0,000000 | 4,9282 | 100,00% |
| Rung 1 | PTQ FP8_E4M3 + INT8 embed/lm_head | 56,466 (52,967) | 0,012307 | 4,9377 | 96,11% |
| Rung 2 | PTQ NVFP4 (g=16) sin H128 ni QAT | 54,284 (51,513) | 0,058366 | 5,0955 | 91,44% |
| Rung 3 | PTQ H128 + NVFP4 (g=16) sin QAT | 54,284 (51,513) | 0,063903 | 5,0829 | 91,25% |
| Rung 4 (Arm 2) | H128 + NVFP4 (g=16) + 40-Block LeJEPA SIGReg-QAT + LSQ+ | 54,614 (51,845) | 0,021793 (-65,9%) | 4,9694 | 94,41% |

Advertencia sobre GPQA-Diamond: de los 4 aciertos extra del Arm 2, 3 (`gpqa_03`, `gpqa_05`, `gpqa_06`) se deben a que el Arm 1 agoto el tope de 640 tokens mientras el Arm 2 cerro antes (279 y 549 tokens en `03` y `05`; `gpqa_21` cerro en ambos). La contingencia pareada es 128 ambos aciertan / 1 solo Arm 1 / 4 solo Arm 2 / 7 ambos fallan, con McNemar exact p = 0,375, lo que indica paridad estadistica y no una mayor capacidad maxima.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra explicita; el peso en disco es 54,614 GB (51,845 GB en modo solo texto), por lo que la carga completa en BF16 de activaciones requiere al menos ~55-60 GB de VRAM en funcion de la longitud de contexto.
- GPU recomendadas: A100-SXM4-80GB para el proceso de QAT (13,4 min); para inferencia se requiere una GPU con al menos 60-80 GB de VRAM, como A100 80GB o H100.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de 24-48 GB sin un esquema de descarga adicional no documentado.
- Opciones de despliegue: el repositorio incluye `nemochonk_sm80.py`, un loader de referencia en PyTorch + Triton para `sm_80` con dequantizacion MXFP4 a BF16 fusionada y MoE con `bmm` por lotes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que las pruebas de throughput end-to-end en kernels NVFP4 nativos de Blackwell (`sm_120`) y las evaluaciones de thinking largo sin tope son trabajos futuros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-NVFP4-SIGReg (este) | 54.530.042.879 (95B nominales, A7B activos) | no disponible | Micro 94,29% / Macro 93,71% (N=140) | apache-2.0 | Hugging Face, 4 shards safetensors |
| NemoChonk-Nano-95B-A7B-Preview (oficial) | 95B nominales, A7B activos | no disponible | Micro 92,14% / Macro 91,38% (N=140) | no disponible en la informacion | Hugging Face |
| Rung 3 (PTQ H128 + NVFP4 sin QAT) | misma base | no disponible | KLD 0,063903; PPL 5,0829; Top-1 91,25% | apache-2.0 | variante de compresion del mismo autor |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se cuantifica; la evaluacion se limita a benchmarks cerrados y no incluye pruebas de factualidad abierta.
- Limitaciones de contexto: la longitud de contexto no se especifica; las evaluaciones usan topes de generacion de 640 tokens en GPQA-Diamond y `reasoning_effort="low"`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` tiene su propia licencia no detallada en la informacion disponible, por lo que conviene verificarla antes de produccion.
- Caveats de produccion: no se han publicado benchmarks de throughput en kernels NVFP4 nativos de Blackwell (`sm_120`); el loader de referencia esta orientado a `sm_80` (A100) y no se documentan integraciones con frameworks de servicio estandar como vLLM, TGI o llama.cpp.
- La evaluacion GPQA-Diamond con tope de 640 tokens no debe interpretarse como una mejora de capacidad del modelo comprimido, sino como paridad estadistica (McNemar exact p = 0,375).
- El modelo no emplea puertas de entrenamiento Cassandra en esta ejecucion de QAT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no un laboratorio establecido; conviene validar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/NemoChonk-Nano-95B-A7B-NVFP4-SIGReg
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
