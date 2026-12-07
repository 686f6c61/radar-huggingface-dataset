# mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2 es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it`, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko bajo la marca Tenet. El modelo parte de la arquitectura MoE de Gemma 4 (26B de parametros totales, aproximadamente 4B activos por token, de ahi el sufijo A4B) y aplica un proceso de "cirugia" denominado Lancet, orientado a eliminar comportamientos de rechazo excesivos y artefactos de estilo ("slop") en las respuestas, seguido de un entrenamiento GRPO con compuertas de calidad y una exportacion en FP8 (E4M3) lista para proveedores de inferencia.

La propuesta de valor es practica: el repositorio no requiere codigo personalizado, ni `trust_remote_code`, ni `auto_map`, por lo que se integra directamente en vLLM, proveedores de OpenRouter, llama.cpp (via GGUF) y MLX. El autor publica ademas la cadena de cuantizaciones protegidas con CKA y pesos MLX-4bit para Apple Silicon, lo que amplia el abanico de despliegues posibles.

Es relevante en el contexto actual porque combina tres tendencias: modelos MoE de tamano medio con coste de inferencia reducido, tecnicas de edicion de subespacios (abliteration quirurgica) para modificar el comportamiento de rechazo sin reentrenar desde cero, y optimizacion con RL (GRPO) sobre tareas agenticas, tool use y SQL. El modelo se publica bajo licencia Apache 2.0, aunque hereda las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Gemma 4), ajuste fino con edicion de subespacios Lancet y GRPO |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | aproximadamente 4B (sufijo A4B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el repo principal; escalera GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repo companion; MLX-4bit mixto (Strata-MLX) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 (con condiciones heredadas del modelo base de Google) |
| Formato de pesos | safetensors (FP8 E4M3); GGUF y MLX en repositorios companion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B-it de Google: un transformer con mezcla de expertos (MoE) de aproximadamente 26B de parametros totales y unos 4B activos por token, con torre de vision para entrada image-text-to-text. Sobre esa base, el autor aplica el motor Lancet, descrito como una cirugia de subespacios con preservacion de norma y doble proyeccion: la direccion de rechazo se identifica tanto en la proyeccion de entrada (residual stream) como en la de salida (unembedding), y el componente se elimina preservando la ortogonalidad del subespacio. Esto difiere de la abliteration ingenua, que suele degradar capacidades al restar una unica direccion global.

La fase final de entrenamiento emplea GRPO (Group Relative Policy Optimization) con compuertas de calidad ("gated unslop GRPO"), orientado a eliminar muletillas, formato redundante y respuestas evasivas, manteniendo intacto el razonamiento y la salida JSON. El autor menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR (este ultimo orientado a SQL y RLVR). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. El checkpoint se exporta en FP8 (E4M3) y se calibra con la suite Tenet OpenEvals sobre vLLM con 3.566 prompts.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico: 87,0% en MATH-500 segun el autor.
- Capacidades de codigo y SQL, reforzadas mediante el dataset Tenet-Incident-SQL-RLVR y entrenamiento RLVR.
- Tool calling y function calling, segun los tags `tool-use` y `agentic` de la model card.
- Razonamiento agentico multi-paso (tag `agentic`).
- Entrada image-text-to-text (pipeline declarado), heredada de la torre de vision de Gemma 4.
- Cumplimiento de instrucciones estricto: 87,99% prompt-level y 91,37% instruction-level en IFEval.
- Modo de razonamiento con etiquetas think, con una variante "terse-think" disponible a traves de la herramienta tenet-lab.
- Salida estructurada JSON preservada tras la cirugia Lancet, segun el autor.
- Capacidad de ser reajustado con LoRA en formato GGUF mediante la CLI `tenet-lab`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con salida JSON estructurada para integracion en CRM, y su reduccion de rechazos evita respuestas evasivas ante consultas legitimas. La longitud de contexto no esta confirmada, por lo que conviene validar el limite real antes de desplegar.
- Generacion de codigo en produccion: los tags `coding` y `tool-use` y el entrenamiento con SQL-RLVR lo hacen adecuado para asistentes de IDE y pipelines de CI/CD que requieran llamadas a herramientas y generacion de consultas SQL.
- Agentes autonomos multi-paso: con soporte declarado de tool calling y razonamiento agentico, puede orquestar flujos de recuperacion, ejecucion de comandos y sintesis de resultados.
- Analisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto para extraccion estructurada.
- Razonamiento matematico asistido: con 87% en MATH-500, es util para tutoria, verificacion de calculos y generacion de explicaciones paso a paso en entornos educativos.
- Despliegue en hardware de consumo: gracias a los GGUF oficiales (IQ4_XS a Q8_0) y a los pesos MLX-4bit, puede ejecutarse en estaciones con GPU consumer o Mac con memoria unificada mediante Ollama o LM Studio.
- Backend de bajo coste para proveedores: el checkpoint FP8 E4M3 sin codigo personalizado se integra directamente en vLLM y en proveedores de OpenRouter, reduciendo el coste por token frente a modelos densos de tamano equivalente.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy (zero-shot) | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

El contraste entre MATH-500 (0,87) y GSM8K (0,46) es llamativo y sugiere que la metrica estricta de GSM8K penaliza el formato de respuesta del modelo, o bien que el ajuste prioriza razonamiento avanzado sobre aritmetica de primaria. MMLU-Pro con 0,246 y GPQA Diamond con 0,323 indican un conocimiento enciclopedico y cientifico limitado en este checkpoint. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 26 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 32-40 GB para contexto moderado.
- VRAM estimada en GGUF Q4_K_M: en torno a 15-16 GB, viable en GPUs de 16 GB como RTX 4080/4090 o A4000.
- VRAM estimada en IQ4_XS: ligeramente inferior a Q4_K_M, apta para GPUs de 12-16 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100 para produccion con vLLM; RTX 4090 (24 GB) para FP8 o Q8_0 con contexto limitado; RTX 4080/3090 para cuantizaciones Q4/Q5.
- Consumer GPU: si, en RTX 4090 con Q8_0 o FP8 y en RTX 4080/4070 Ti Super con Q4_K_M; en Apple Silicon mediante MLX-4bit con memoria unificada de 24 GB o superior.
- Opciones de despliegue: vLLM (recomendado por el autor para FP8), llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con aproximadamente 4B activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 | 25,8B totales / ~4B activos | no disponible | Apache 2.0 | Ajuste con Lancet + GRPO, FP8, GGUF y MLX oficiales |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Gemma (condiciones de Google) | Modelo base; sin cirugia de rechazo ni GRPO unslop |
| Gemma 3 27B IT (referencia de familia) | 27B densos | 128K (segun documentacion de Google) | Gemma | Denso, mas costoso por token, sin variante MoE |
| Qwen3-30B-A3B (referencia MoE comparable) | 30B totales / ~3B activos | 128K (segun documentacion de Qwen) | Apache 2.0 | Alternativa MoE de tamano similar, sin edicion de rechazo |

La comparativa con modelos de la misma categoria es aproximada: no hay datos publicados que permitan contrastar directamente los benchmarks del Tenet con los de las alternativas bajo la misma suite. El principal diferenciador del Tenet es la combinacion de edicion de subespacios, GRPO orientado a agentes y artefactos de cuantizacion oficiales protegidos con CKA.

## Limitaciones y advertencias

- La edicion de rechazo (Lancet) reduce las negativas del modelo; esto puede aumentar el riesgo de generar contenido que el modelo base rechazaria, con implicaciones de seguridad y cumplimiento en produccion.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- MMLU-Pro (0,246) y GPQA Diamond (0,323) son bajos para un modelo de este tamano; no es adequado como base de conocimiento enciclopedico sin RAG.
- GSM8K estricto (0,433) sugiere fragilidad en el formato de respuesta aritmetica; conviene usar extraccion flexible o post-procesado.
- La longitud de contexto no se especifica en la informacion disponible; hay que validarla empiricamente antes de disenar aplicaciones con contexto largo.
- Solo se declaran idiomas en, zh y ru; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 del ajuste no elimina las condiciones de uso del modelo base de Google (Gemma); es necesario revisar los terminos de Gemma para uso comercial.
- El autor advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y las compuertas del router MoE; se recomienda usar exclusivamente los GGUF oficiales protegidos con CKA.
- Es un proyecto de una sola persona sin proceso de publicacion revisado por pares; el informe tecnico esta en GitHub y el DOI de Zenodo, pero la validacion externa es limitada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la reduccion de rechazos y por el bajo rendimiento en tareas de conocimiento factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub (codigo y informe tecnico): https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion de la familia Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- GGUF oficiales: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Pesos MLX-4bit: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Notebook Colab de personalizacion: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI del informe: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
