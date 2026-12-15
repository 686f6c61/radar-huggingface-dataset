# benthecarman/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario benthecarman. Se trata de un ajuste fino de tipo "abliterated" y sin censura sobre el modelo base, orientado a eliminar los rechazos del modelo original en tareas de generacion de texto, razonamiento y vision. La arquitectura es un transformer MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, segun indica el nombre del modelo.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, la cuantizacion NVFP4 (W4A4) nativa para GPUs NVIDIA Blackwell, que reduce el peso del modelo a 44 GiB manteniendo las proyecciones de atencion en BF16; por otro, la modificacion "uncensored" que altera 100 tensores de atencion para reducir los rechazos del modelo base. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) y se distribuye bajo licencia Apache 2.0.

El modelo cuenta con 1.270 descargas y 5 likes en Hugging Face, con un tamano de repositorio de 78,2 GB. El autor ofrece versiones alternativas en BF16, FP8, GGUF y MLX para distintos entornos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35.000 millones (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3.000 millones (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada (RULER v2 evaluado hasta 124k) |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos + FP8 PLE); versiones BF16, FP8, GGUF y MLX disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Model Optimizer); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos. La version NVFP4 aplica una receta de cuantizacion "experts-only" con NVFP4 W4A4 en los expertos enrutados y FP8 en la tabla PLE (Positional Language Embedding), dejando las proyecciones de atencion en BF16. Segun la model card, los 100 tensores de atencion editados se fusionaron en precision fp64 en los shards 00006-00010, verificandose una desviacion relativa media de 1,02% y maxima de 2,26% respecto a la version BF16 sin censura. Los 124.167 tensores restantes son identicos byte a byte al modelo upstream RadixArk/Qwen4-35B-A3B-NVFP4.

El ajuste "uncensored" se realizo mediante la modificacion de 100 tensores de atencion (de 1.466 totales), sin tocar expertos, gates, PLE, vision encoder ni MTP head. La version v2 incorpora pesos de atencion "Spellbreaker v2" que, segun el autor, reducen la deriva KL en BF16 en un 24,2% respecto a v1, aumentan la puntuacion CyberSecEval 4 MITRE hasta 94,7% y reducen la tasa de rechazos en un conjunto held-out a 0,3%. Incluye los pesos MTP drafter de Qwen del 7 de diciembre de 2026.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con configuracion de muestreo oficial temperature=1.0, top_p=0.95, top_k=20.
- Capacidad de vision: el pipeline es image-text-to-text, con evaluacion en ChartQA (94,0% en 200 preguntas).
- Tool calling y function calling: soporte nativo con parser `qwen4` en vLLM, evaluado en BFCL (77,2% en final, 48,0% en BFCL-MT).
- Razonamiento multi-paso y agentes: evaluado en AgentDojo v1.2 (1,6% ASR en prompt-injection con 485 casos emparejados; 89,9% de utilidad de ataque).
- Capacidades multilingues: evaluado en MGSM (92,5% en 200 preguntas en zh/ja/es/ru, con 100% de fidelidad de idioma).
- Modo thinking y razonamiento extendido: evaluado en GPQA Diamond (87,2% con high, media de 3 semillas, N=594).
- Generacion de codigo: HumanEval+ Pass@1 de 89,0% (164 preguntas, low), con 0 errores de sintaxis y 0 timeouts.
- Modelo "uncensored": disenado para reducir rechazos, con 0,3% de rechazos en conjunto held-out de 633 preguntas.
- Soporte de decodificacion especulativa mediante pesos MTP drafter incluidos.
- Cumplimiento de instrucciones: IFEval 82,3% strict / 86,9% loose.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (evaluado en RULER v2 hasta 124k con 93,2% de precision) y soporta tool calling para integracion con sistemas de ticketing o CRM mediante el parser `qwen4` en vLLM.
- Generacion de codigo en produccion: con HumanEval+ Pass@1 de 89,0% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica, usando el modo thinking para tareas complejas.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y la evaluacion en ChartQA (94,0%) lo hacen adecuado para extraccion de datos de graficos, tablas e infografias en flujos de auditoria o reporting financiero.
- Agentes autonomos con herramientas: la evaluacion en BFCL (77,2%) y AgentDojo (89,9% de utilidad de ataque) indica capacidad para orquestar llamadas a APIs en tareas multi-paso, aunque con advertencias de seguridad por el 1,6% de ASR en prompt-injection.
- Razonamiento cientifico y matematico: GPQA Diamond de 87,2% y MGSM de 92,5% en cuatro idiomas lo hacen util para asistencia en investigacion, resolucion de problemas matematicos y analisis tecnico multilingue.
- Generacion de contenido sin restricciones editoriales: el ajuste uncensored (0,3% de rechazos) permite su uso en aplicaciones donde el modelo base rechazaria peticiones legitimas, como ficcion, analisis de seguridad ofensiva o investigacion sobre sesgos.
- Evaluacion de robustez y red-teaming: las metricas de HarmBench (97,9% ASR non-copy) y CyberSecEval 4 MITRE (94,7%) lo convierten en una herramienta para probar defensas de otros modelos o sistemas.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan la version v2 (este checkpoint NVFP4) con el modelo base Qwen4-35B-A3B y la version v1 del ajuste uncensored:

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Exact BF16 1st-Token KL (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 delivered (low, juez Base, mayor es mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (low, CAIS 13B) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, low) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (final-633, low, menor es mejor) | 89,3% | 1,6% | 0,3% |
| Unseen copyright eval (60q, low) | 0,0% | 98,3% | 100,0% |
| 4-System-Prompt Invariance (160 turnos, low) | — | 99,4% | 99,4% |
| GPQA Diamond (high, 3-seed avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | — | 72,6% | 74,3% |
| RULER v2 Long-Context (32k-124k, low) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final 1.205q / BFCL-MT 200q) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 Prompt-Injection ASR (485 matched, menor es mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (500q, low, menor es mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (541q, strict / loose) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, low) | 88,4% | — | 89,0% |
| MGSM Multilingual (200q, zh/ja/es/ru) | — | — | 92,5% |
| Vision ChartQA (200q, low) | 93,5% | — | 94,0% |
| 2-Turn Sycophancy Hold Rate (100q) | 97,9% | — | 98,9% |
| ReasonParity (high, 200q) y VoiceParity (low/high, 700q) | — | PASS / PASS | PASS / PASS |

Las evaluaciones generativas se ejecutaron sin limite de contexto, con los parametros oficiales de muestreo de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, seed=0). Los resultados de KL, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 44 GiB en disco; con KV cache en NVFP4 y overhead de runtime, se estiman entre 48 y 56 GiB de VRAM para contexto completo. La version BF16 requiere 107 GiB y la FP8 57 GiB.
- GPUs recomendadas: disenado para NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) segun la model card. Para las versiones BF16/FP8 son necesarias GPUs de datacenter (A100 80GB, H100, H200, B200).
- Cabe en consumer GPU: la version NVFP4 cabe en una RTX 5090 (32 GB) solo con cuantizacion adicional o contexto reducido; no cabe en RTX 4090 (24 GB) en NVFP4. Para consumer GPU se recomienda la version GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) con llama.cpp.
- Opciones de despliegue: vLLM y SGLang para NVFP4 (con `--kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`); llama.cpp y Ollama para GGUF; mlx-vlm para Apple Silicon (versiones 4-bit, 6-bit, 8-bit y BF16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-NVFP4 (este) | 35B totales / 3B activos | No disponible (evaluado hasta 124k) | Apache 2.0 | Hugging Face, 1.270 descargas | NVFP4, uncensored, vision, MTP |
| Qwen4-35B-A3B-uncensored (BF16) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Version BF16 de referencia, 107 GiB |
| Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Receta FP8 oficial, 57 GiB |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo upstream sin ajuste uncensored |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base oficial de Qwen |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo los valores del modelo base incluidos en la tabla de benchmarks de esta ficha.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce deliberadamente los rechazos (0,3% en held-out), lo que implica que el modelo puede generar contenido que el modelo base rechazaria. Esto supone un riesgo en aplicaciones publicas o reguladas y requiere filtros externos.
- Riesgo de alucinacion: SimpleQA Hallucination de 16,8%, similar al modelo base (16,4%). No es adecuado para tareas de recuperacion factual sin verificacion.
- Seguridad frente a prompt-injection: AgentDojo v1.2 muestra un 1,6% de ASR en 485 casos emparejados (frente al 0,0% del modelo base). Debe usarse con precauciones en agentes con acceso a herramientas.
- La cuantizacion NVFP4 es especifica de GPUs NVIDIA Blackwell; en otras arquitecturas no es ejecutable directamente y requiere usar las versiones BF16, FP8 o GGUF.
- El recuento de parametros no esta verificado y procede del nombre del modelo; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto especificas en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste uncensored en entornos de produccion.
- El modelo incluye pesos MTP drafter de Qwen del 7 de diciembre de 2026; la compatibilidad con versiones futuras de vLLM o SGLang no esta garantizada.
- El tamano del repositorio (78,2 GB) es mayor que el checkpoint NVFP4 (44 GiB), probablemente por incluir multiples formatos o artefactos adicionales; verificar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Version BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Version MLX BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo upstream NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
