# idemcore-dev/Qwen4-35B-A3B-Idemcore-QAT

## Resumen

Qwen4-35B-A3B-Idemcore-QAT es una version comprimida y verificable de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con atencion hibrida lineal y dispersa. Lo publica idemcore-dev (MATEIAM COMPANY LIMITED) a partir de los pesos abiertos de Qwen, bajo licencia Apache 2.0. El modelo base tiene 56,82B de parametros totales, de los cuales aproximadamente 3B estan activos por token, con 40 capas y 256 expertos (top-8 mas un experto compartido).

Su relevancia estriba en dos ejes: la compresion del footprint de inferencia en GPU y la reproducibilidad bit a bit. El LM residente en GPU se reduce de 70,03 GB en BF16 a 17,53 GB (4,00x menor), una reduccion que lo aproxima a GPU de consumo con cuantizacion adicional, y la model card reporta inferencia determinista con 0 ULP (resultados identicos bit a bit) verificada en NVIDIA H100 mediante sumas SHA-256 y recibos criptograficos. Ademas, incluye capacidades de vision (image-text-to-text) y decodificacion especulativa mediante un modulo MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal mas dispersa (Qwen4MoeForConditionalGeneration), 40 capas, 256 expertos, top-8 activos mas 1 experto compartido |
| Parametros totales | 56,82B (35,02B LM en GPU + 20,50B embeddings N-gram PLE offloaded a CPU + 0,86B MTP + 0,45B vision) |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | QAT (quantization-aware training) con recuperacion; exportado en BF16 safetensors; compatible con vLLM y SGLang |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (estandar Hugging Face BF16, 33 shards, 1.466 tensores) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`). La arquitectura combina atencion lineal con atencion dispersa en un esquema MoE de 40 capas, con 256 expertos por capa, 8 activos por token y un experto compartido. Ademas, integra embeddings N-gram PLE de gran tamano (20,50B) que se ejecutan en CPU, un modulo MTP (multi-token prediction) de 0,86B para decodificacion especulativa y un tower de vision de 0,45B.

El proceso de entrenamiento especifico del modelo Idemcore es un ajuste de cuantizacion (QAT) para recuperar rendimiento tras la compresion, calibrado en un corpus mixto de WikiText-2 `train` y GSM8K `train`, disjunto del conjunto de evaluacion WikiText-2 `test`. Idemcore reporta inferencia determinista con 0 ULP (resultados identicos bit a bit) verificada tres veces sobre AWS NVIDIA H100 80GB, con digest SHA-256 de logits de prefill publicados y un preprint titulado *Idemcore Proof-of-Training: Bit-Identical LLM Training across GPU Vendors, with Live Cross-Vendor Mid-Training Checkpoint Handoff* (DOI 10.5281/zenodo.25773216). La verificacion cruzada AMD MI300X frente a NVIDIA H100 esta pendiente segun la propia model card.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE esparsa (~3B parametros activos por token).
- Razonamiento y generacion de codigo, con prompts deterministas de referencia para matematicas, codigo, sistemas y factuales.
- Capacidades image-text-to-text mediante tower de vision (0,45B).
- Decodificacion especulativa incorporada a traves del modulo MTP (0,86B).
- Soporte multilingue (ingles, chino y multilingue generico).
- Inferencia determinista con 0 ULP verificada en H100, orientada a pipelines con requisitos de reproducibilidad y auditoria.
- Integracion con `transformers` (v5.26+), vLLM y SGLang.

## Casos de uso

- Auditoria de resultados en produccion: el modelo permite reproducir bit a bit cada prefill y decodificacion greedy, de modo que en entornos regulados se puedan firmar y verificar respuestas sin depender de la variabilidad numerica de la GPU.
- Pipeline de evaluacion de modelos con integridad criptografica: los 33 shards se verifican con `sha256sum -c SHA256SUMS.txt` y los recibos de Zenodo con el verificador publico, lo que encaja en revisiones de cadena de custodia de pesos.
- Asistentes de documentacion tecnica multilingue: el soporte de ingles, chino y otros idiomas permite mantener documentacion paralela con un unico modelo y un footprint de GPU reducido respecto al BF16 nativo.
- Analisis de imagenes combinado con texto: las capacidades image-text-to-text sirven para descripcion de capturas de pantalla, diagramas tecnicos o informes con imagenes en aplicaciones de escritorio o web.
- Servicio de codigo y generacion en produccion con vLLM o SGLang: el footprint de 17,53 GB en GPU (frente a 70,03 GB) hace viable servir el modelo en una sola H100 80GB con margen amplio para KV cache y procesamiento por lotes.
- Investigacion reproducible sobre cuantizacion: la comparativa WikiText-2 (12,7139 PPL en BF16 frente a 13,1514 PPL en Idemcore QAT) ofrece una referencia publica para medir el impacto de la compresion sobre un modelo MoE grande.
- Ejecucion parcial en CPU para entornos con VRAM limitada: aunque no hay una guia oficial de despliegue mixto, los 20,50B N-gram PLE ya se offloadan a CPU en la arquitectura, lo que en escenarios controlados permite separar memoria de CPU y GPU.

## Benchmarks y rendimiento

Evaluacion en WikiText-2 test (`Salesforce/wikitext`, `wikitext-2-raw-v1`, 32 secuencias × 256 tokens = 8.160 tokens evaluados) en AWS EC2 p5.4xlarge:

| Variante | Footprint GPU LM | VRAM asignada | PPL WikiText-2 test | Delta vs BF16 |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16 nativo) | 70,03 GB | 65,26 GiB | 12,7139 | — |
| Idemcore QAT | 17,53 GB | 16,32 GiB | 13,1514 | +0,4375 (+3,44%) |

El resto de benchmarks tipicos (MMLU, HumanEval, GSM8K) no estan publicados en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada para el modelo base BF16: 65,26 GiB asignados en H100 80GB (70,03 GB de GPU LM). Con 20,50B de embeddings N-gram PLE en CPU.
- VRAM aproximada para la variante Idemcore QAT en BF16 safetensors: 16,32 GiB asignados (17,53 GB de GPU LM), segun la model card.
- GPU recomendadas: NVIDIA H100 80GB para el estado verificado (ejecucion real reportada); para el modelo base BF16 nativo se requiere ~70 GB, por lo que no cabe en GPU de consumo de 24 GB sin cuantizacion adicional.
- Cabe en GPU de consumo? Con 17,53 GB de GPU LM en BF16, si cabe en tarjetas con 24 GB o mas (RTX 3090, RTX 4090, L4, A6000). No se han publicado medidas para cuantizaciones GGUF/INT8.
- Opciones de despliegue: `transformers` (v5.26+), vLLM y SGLang (ambos mencionados en la model card); no se menciona soporte oficial de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles (no se publican cifras de tokens por segundo ni latencia en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Idemcore QAT (este modelo) | 56,82B total / ~3B activos | No disponible | Apache 2.0 | Hugging Face, safetensors BF16, transformers v5.26+, vLLM, SGLang |
| Qwen/Qwen4-35B-A3B (base) | 56,82B total / ~3B activos | No disponible | Apache 2.0 | Misma familia y mismo repositorio base; footprint BF16 de 70,03 GB |
| Idemcore Verifiable 0-ULP Open Weights (coleccion) | No disponible | No disponible | Apache 2.0 | Coleccion en Hugging Face; gama de releases verificables |
| Modelos MoE similares de otros laboratorios | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No hay datos publicados en esta informacion sobre MMLU, HumanEval u otros benchmarks que permitan una comparativa de calidad frente a alternativas fuera de la propia familia Qwen4.

## Limitaciones y advertencias

- La compresion introduce una perdida de perplejidad del +3,44% en WikiText-2 test (de 12,7139 a 13,1514); en tareas sensibles a la precision puede haber degradacion adicional no medida.
- La reproducibilidad 0-ULP solo esta verificada en NVIDIA H100 80GB en AWS; la verificacion cruzada AMD MI300X frente a NVIDIA H100 esta pendiente.
- La model card no publica longitud de contexto, cobertura exacta de idiomas ni resultados de benchmarks de tareas (solo WikiText-2).
- Sesgos y riesgos de alucinacion: no hay informacion especifica en la model card; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base, que no se documentan aqui.
- El aviso de uso depende de la licencia Apache 2.0 heredada, sin restricciones adicionales conocidas ni clausulas especificas de Idemcore.
- El modo determinista se refiere a prefill y decodificacion greedy; no se garantiza 0-ULP en muestreo probabilistico, en cambios de version de kernels CUDA o en cuantizaciones de terceros.
- `trust_remote_code=True` es necesario para cargar el modelo con `transformers`, lo que implica ejecutar codigo del repositorio del autor.
- Es un modelo de investigacion/infraestructura con 0 descargas y 0 likes en el momento del registro; su ecosistema y soporte comunitario son nulos en esa fecha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/idemcore-dev/Qwen4-35B-A3B-Idemcore-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Preprint (Zenodo, DOI 10.5281/zenodo.25773216): https://doi.org/10.5281/zenodo.25773216
- Registro Zenodo: https://zenodo.org/records/25773216
- Verificador publico y recibos criptograficos: https://github.com/idemcore/idemcore-verifier/tree/main/proof-of-training
- Coleccion Idemcore Verifiable 0-ULP Open Weights: https://huggingface.co/collections/idemcore-dev/idemcore-verifiable-0-ulp-open-weights-6b34e152d01a649fa489d5d3
- Manifest de verificacion: `verification_manifest.json` y `SHA256SUMS.txt` en el propio repositorio (shards Merkle SHA-256: `3d4590f760727c0cba7525899e6f6d1ce3435f674e0efa7f4c024e1c6ee8a030`)
