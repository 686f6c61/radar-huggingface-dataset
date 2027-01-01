# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-NVFP4

## Resumen

Temple-Tiny-Nanbeige43-3B-NVFP4 es una variante cuantizada en NVFP4A16 del modelo base Nanbeige4.3-3B, publicada por el usuario LeonidasTGBU dentro de una familia de variantes denominada Temple Models (asociada a las etiquetas `runa-os` y `temple-models`). El modelo está pensado para generación de texto conversacional y se distribuye en formato `safetensors` compatible con `transformers` y `compressed-tensors`, con licencia Apache 2.0.

La variante NVFP4A16 reduce el peso de los pesos BF16 originales de 8,340 GB a 3,813 GB (2,19 veces más pequeña) con `n_drift=0` según la model card. El repositorio ocupa 7,2 GB en total, lo que incluye pesos y artefactos auxiliares. La model card documenta una batería amplia de benchmarks (ARC-Challenge, GPQA-Diamond, GSM8K, MATH-500, IFEval, HumanEval+, MBPP+, BFCL) comparando las variantes BF16, NVFP4 y Neutrino.

El interés actual radica en que es un ejemplo de cuantización agresiva de 8 bits (NVFP4) aplicada a un modelo de 3B con evaluación completa publicada, incluyendo técnicas auxiliares como Engram-v2, DFlash-2 (drafter para decodificación especulativa) y KV-QAT INT4. La información disponible no detalla la arquitectura interna, el número exacto de parámetros ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Nanbeige4.3-3B; tags indican transformer con `custom_code`, sin detalle de capas ni atención) |
| Parametros totales | No disponible (el nombre sugiere ~3B, pero no se confirma en la información proporcionada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona una "16K Long-Horizon Suite", lo que sugiere contexto de al menos 16K, pero no se confirma como spec oficial) |
| Tipos de cuantizacion | NVFP4A16 (8 bits, `compressed-tensors`); la familia incluye también BF16 y "Neutrino SuperTern-v3.5 (`vq4d_256`)" |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `compressed-tensors`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Nanbeige4.3-3B (tipo de transformer, número de capas, mecanismo de atención, datos de entrenamiento, tokens vistos ni si hubo RLHF/DPO). Los tags del repositorio apuntan a `custom_code`, `kv-qat`, `dflash2`, `engram-v2`, `ws-loop` y `supertern-v3.5`, lo que indica que la variante incorpora componentes propios del autor (cuantización KV con QAT, un drafter DFlash-2 para decodificación especulativa, y un módulo "Engram" con variante Cuckoo Engram-v2).

La model card documenta una secuencia de "levers" aditivos aplicados sobre el modelo: S1 KL-Anchored Riemann Soup (`alpha=0.5`) que reduce la NLL retenida de 1,56845 a 1,52694 (KL=0,01424); L2 Engram + Cuckoo Engram-v2 con NLL `on=0,57998` frente a `shuf=1,10389` y `off=1,10413` (499 hits); DFlash-2 Drafter con MSE de 8,82168 a 0,17812 y coseno 0,9808; KV-QAT Fixed-Well INT4 con `kv_int4_nll=1,47132` y KL frente a BF16 de 0,14118; y la cuantización Super NVFP4A16 que reduce de 8,340 GB a 3,813 GB. Se menciona también una variante Neutrino SuperTern-v3.5 (`vq4d_256`) que baja a 2,879 GB (2,90 veces más pequeña) con 154 capas lineales y coseno medio 0,94746. Un "Fail-Closed Ship Gate" (`verify_ship_gate.py --on`) reporta PASS con 0 fallos.

## Capacidades

- Generación de texto y razonamiento general (evaluado en ARC-Challenge y GPQA-Diamond).
- Razonamiento matemático (GSM8K, MATH-500).
- Generación de código (HumanEval+, MBPP+, pass@1).
- Seguimiento de instrucciones (IFEval, `prompt_strict`).
- Tool calling / function calling evaluado con BFCL (Tool AST Exact), con resultados del 97,50% en BF16 y 100,00% en NVFP4 sobre 40 casos.
- Capacidad de agente en horizontes largos: existe un suite "16K Long-Horizon Suite v2" con resultado de 0/6 (0,00%) en todas las variantes evaluadas.
- Capacidades multilingües: no disponible.
- Capacidades especiales: módulo Engram-v2 y drafter DFlash-2 integrados en la familia; soporte de decodificación especulativa implícito por el drafter.

## Casos de uso

- Asistente conversacional en producción con presupuesto de VRAM ajustado: al ocupar 3,813 GB en NVFP4, puede desplegarse en GPU de consumo (por ejemplo, RTX 4090 o incluso GPUs de 8 GB) manteniendo un rendimiento cercano al BF16 en ARC-Challenge (50,09% frente a 51,45%).
- Generación de código en pipelines de integración: HumanEval+ pass@1 de 68,90% en NVFP4 y MBPP+ de 63,49% lo hacen adecuado para autocompletado y generación de tests en CI/CD cuando se requiere baja huella de memoria.
- Agentes con tool calling: BFCL Tool AST Exact de 100,00% en NVFP4 sobre el subconjunto evaluado permite integrarlo en flujos de function calling estructurado (APIs, consultas a bases de datos).
- Razonamiento matemático asistido en entornos educativos: GSM8K 70,43% y MATH-500 41,60% permiten resolver problemas de nivel escolar y competición básica en local.
- Evaluación e investigación de técnicas de cuantización: la model card publica cifras detalladas de NLL, KL y coseno por lever, lo que lo convierte en un caso de estudio para comparar NVFP4 frente a BF16 y cuantizaciones ternarias (Neutrino).
- Despliegue en edge o entornos sin GPU dedicada: al ser `safetensors` con `compressed-tensors` y 3,813 GB, puede ejecutarse en servidores con CPU y GPU modestas usando frameworks compatibles con transformers.
- Seguimiento de instrucciones en tareas acotadas: IFEval 30,31% en NVFP4 es limitado, por lo que su uso más realista es en tareas de formato laxo más que en instrucciones estrictas.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto completo de evaluación, v2):

| Benchmark | BF16 (`-Complete`) | NVFP4 (`-NVFP4`) | Neutrino (`-Neutrino`) |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 51,45% | 50,09% | 24,06% |
| GPQA-Diamond (198, zeroshot) | 46,46% | 45,45% | 23,74% |
| GSM8K (1319, flexible-extract) | 78,17% | 70,43% | — |
| MATH-500 (500) | 52,20% | 41,60% | — |
| IFEval (541, prompt_strict) | 30,50% | 30,31% | — |
| HumanEval+ (164, pass@1) | 72,56% | 68,90% | — |
| MBPP+ (378, pass@1) | 63,49% | 63,49% | — |
| BFCL (40, Tool AST Exact) | 97,50% | 100,00% | 0,00% |
| Coherency-v2 (64 probes, 0 leaks) | 56/64 (0 leaks) | 56/64 (0 leaks) | 1/64 (0 leaks) |
| 16K Long-Horizon Suite v2 | 0/6 (0,00%) | 0/6 (0,00%) | — |

No se han publicado comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,813 GB para los pesos NVFP4; con overhead de KV cache y activaciones, la inferencia puede requerir en torno a 4,5–6 GB según contexto, aunque no se proporciona dato oficial.
- GPUs recomendadas: no disponible en la información; por tamaño, encaja en RTX 4090 (24 GB), RTX 3090, A100 y H100, y probablemente en GPUs de 8 GB para contextos moderados.
- Consumer GPU: sí, previsiblemente en tarjetas de 8 GB o superiores (dato no confirmado por el autor).
- Despliegue: `transformers` con `compressed-tensors`; no se mencionan soporte oficial en vLLM, llama.cpp, Ollama ni TGI. El tag `custom_code` implica cargar código propio del repositorio.
- Latencia y throughput: no disponibles. La presencia de DFlash-2 Drafter sugiere uso de decodificación especulativa para acelerar la inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Nanbeige43-3B-NVFP4 (este) | No disponible (~3B por el nombre) | No disponible | Ver tabla de benchmarks | apache-2.0 | Hugging Face |
| Temple-Tiny-Nanbeige43-3B BF16 (`-Complete`) | No disponible | No disponible | Ver tabla de benchmarks | apache-2.0 | Hugging Face |
| Temple-Tiny-Nanbeige43-3B Neutrino | No disponible | No disponible | Ver tabla de benchmarks | apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables externos en la búsqueda proporcionada (los resultados web devueltos no son relevantes al modelo). Por tanto, la comparativa se limita a las propias variantes de la familia Temple.

## Limitaciones y advertencias

- La cuantización NVFP4 degrada el rendimiento observado respecto a BF16 en GSM8K (70,43% frente a 78,17%), MATH-500 (41,60% frente a 52,20%) y HumanEval+ (68,90% frente a 72,56%); conviene validar en la tarea concreta antes de producir.
- Sequedad de IFEval (30,31% en NVFP4) indica seguimiento de instrucciones estrictas limitado.
- Long-Horizon 16K Suite: 0/6 en todas las variantes, lo que sugiere incapacidad documentada para tareas de largo horizonte pese a que el suite es de 16K.
- Coherency-v2: 56/64 (0 leaks), es decir, 8 probes no superadas.
- La variante Neutrino muestra un colapso severo (ARC-Challenge 24,06%, BFCL 0,00%, Coherency-v2 1/64).
- No hay datos de sesgos, alucinación ni idiomas soportados; el modelo base no está descrito.
- El tag `custom_code` implica ejecución de código personalizado al cargar el modelo; conviene revisar la implementación antes de desplegar en producción.
- Licencia Apache 2.0 permite uso comercial, pero la variante es un derivado de un modelo base del que no se detallan términos distintos en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web proporcionada (los resultados devueltos no guardan relación con el modelo).
