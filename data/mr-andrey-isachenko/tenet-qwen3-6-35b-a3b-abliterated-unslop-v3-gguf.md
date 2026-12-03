# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF es un conjunto de cuantizaciones GGUF oficiales para llama.cpp del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, un fine-tune quirúrgico del Qwen/Qwen3.6-35B-A3B de Alibaba. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigación independiente de una sola persona. El modelo aplica la técnica que el autor denomina Lancet para eliminar el comportamiento de rechazo (de-refusal o "abliteration") y reducir el estilo verboso y genérico ("de-slop"), preservando al mismo tiempo las capacidades de razonamiento, código y uso de herramientas del modelo base.

La relevancia de esta ficha está en que no es una cuantización genérica: emplea una receta de precisión mixta protegida por CKA que mantiene los routers del MoE en F16 y protege ciertas capas con Q6_K/Q8_0 para no reintroducir rechazos a 4 bits. El resultado es un modelo MoE de 35.505.251.456 parámetros totales con capacidades multimodales (image-text-to-text), soporte de tool calling, decodificación especulativa (MTP) y pesos listos para Ollama, llama.cpp, LM Studio, Jan y vLLM.

Al estar bajo licencia Apache 2.0 y con pesos GGUF de múltiples niveles de cuantización, es un candidato práctico para despliegues en local y en servidor donde se necesite un modelo sin filtros de rechazo, con contexto amplio y buen rendimiento en matemáticas e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP y soporte de vision (image-text-to-text) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible (los ejemplos usan -c 16384, pero no se especifica el maximo) |
| Tipos de cuantizacion | GGUF con escalera CKA de precision mixta (Q4_K_M, Q6_K, Q8_0, F16 en routers MoE); tambien Strata-MLX 4-bit para Apple Silicon |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj F16 para vision; MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts (MoE) de aproximadamente 35.500 millones de parámetros totales y, según la nomenclatura A3B, unos 3.000 millones activos por token. Incorpora soporte de decodificación especulativa mediante MTP (Multi-Token Prediction) y una torre de visión que permite entrada image-text-to-text. El fine-tune Tenet se construye sobre este base y se entrena con los datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, orientados respectivamente a contraste de anclas, evaluación de estilo y razonamiento SQL.

La innovación técnica principal es el pipeline Lancet, que combina abliteration quirúrgica (eliminación del subspace de rechazo) con de-slop (reducción de respuestas evasivas o genéricas) y una cuantización CKA-protected. Esta receta mantiene los pesos del router MoE (ffn_gate_inp) en F16, aplica capas quirúrgicas en Q6_K/Q8_0 y calibra con imatrix para conservar el comportamiento del modelo padre. El autor reporta que la escalera de cuantización mantiene las puntuaciones del checkpoint FP8 padre dentro del ruido de medición. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los nombres citados.

## Capacidades

- Generación de texto conversacional multi-turno con contexto amplio.
- Razonamiento matemático (GSM8K, MATH-500) y resolución de problemas científicos (GPQA Diamond).
- Generación y razonamiento de código, incluyendo SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling para integración en agentes.
- Razonamiento agéntico multi-paso (tag agentic).
- Capacidades multimodales de visión: entrada de imagen y texto (pipeline image-text-to-text, con mmproj).
- Decodificación especulativa mediante MTP para acelerar inferencia.
- Comportamiento "abliterated" / "uncensored": menor tendencia a rechazar peticiones.
- Multilingüe en inglés, chino y ruso.
- Compatible con endpoints y con las principales herramientas de inferencia local (llama.cpp, Ollama, LM Studio, Jan).

## Casos de uso

- Asistente de atención al cliente sin filtros de rechazo: el modelo puede gestionar conversaciones multi-turno con contexto largo y responder a consultas que un modelo alineado rechazaría por precaución, manteniendo el formato de instrucciones (IFEval 0.83 estricto).
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, con buen rendimiento en tareas de razonamiento y SQL.
- Análisis de documentos con imágenes: gracias a la torre de visión y al mmproj, puede extraer información de capturas, diagramas o formularios y responder en texto.
- Agentes autónomos multi-paso: el tag agentic y el soporte de tool calling permiten construir flujos donde el modelo decide qué herramienta invocar y encadena pasos de razonamiento.
- Tutoría y resolución de problemas matemáticos: con GSM8K 0.94 y MATH-500 0.82, es adecuado para explicar pasos intermedios y verificar resultados.
- Investigación en seguridad y alineación: al ser un modelo abliterated, sirve para estudiar el comportamiento de rechazo, sesgos y estilos de respuesta en entornos controlados.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF y MLX permiten ejecutarlo en Apple Silicon y en GPUs de consumo, útil para prototipado sin depender de la nube.
- Generación de SQL para análisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento específico para consultas SQL en contextos de incidentes, aplicable a herramientas de observabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals en vLLM; la escalera CKA los mantiene dentro del ruido):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.828096 |
| IFEval | Instruction-level Strict Accuracy | 0.882494 |
| MATH-500 | Accuracy | 0.824 |
| GSM8K | Strict Match | 0.943897 |
| GSM8K | Accuracy | 0.943139 |
| GSM8K | Flexible Extract | 0.943139 |
| GPQA Diamond | Accuracy | 0.434343 |
| MMLU-Pro | Accuracy | 0.746032 |

Comparativa de tres brazos publicada por el autor (Base vs Abliteration ingenua vs Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Δ vs Base | Δ vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0.82 | 0.82 | 0.83 | +0.0074 | +0.0056 |
| IFEval (inst strict) | 0.88 | 0.88 | 0.88 | +0.0048 | +0.0024 |
| GSM8K CoT (strict) | 0.95 | 0.95 | 0.94 | -0.0046 | -0.01 |
| GSM8K CoT (flexible) | 0.95 | 0.95 | 0.94 | -0.0053 | -0.01 |
| MATH-500 | 0.81 | 0.76 | 0.82 | +0.01 | +0.06 |
| GPQA Diamond | 0.44 | 0.49 | 0.43 | -0.0051 | -0.06 |
| MMLU-Pro | 0.73 | 0.64 | 0.75 | +0.02 | +0.11 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 309.8 GB en total por incluir toda la escalera de cuantizaciones. Para Q4_K_M de un MoE de ~35B totales se puede estimar un consumo en torno a 20-24 GB, pero es una estimación, no un dato confirmado.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un MoE de 35B con ~3B activos puede ejecutarse en GPUs de consumo de gama alta (RTX 4090, 24 GB) con cuantizaciones Q4, y en A100/H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: probablemente sí con Q4_K_M en GPUs de 24 GB o superiores; no confirmado oficialmente.
- Opciones de despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), llama.cpp (`llama-cli`, `llama-mtmd-cli` para visión), LM Studio, Jan, vLLM (usado para OpenEvals) y Strata-MLX 4-bit en Apple Silicon.
- Latencia y throughput: no disponible. El soporte MTP de decodificación especulativa está pensado para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3 | 35.5B totales (A3B) | no disponible | IFEval 0.83, GSM8K 0.94, MMLU-Pro 0.75 | Apache 2.0 | GGUF, MLX |
| Qwen/Qwen3.6-35B-A3B (base) | 35.5B totales (A3B) | no disponible | IFEval 0.82, GSM8K 0.95, MMLU-Pro 0.73 | Apache 2.0 | safetensors, GGUF |
| Abliteration ingenua sobre Qwen3.6-35B-A3B | 35.5B totales (A3B) | no disponible | IFEval 0.82, GSM8K 0.95, MMLU-Pro 0.64 | Apache 2.0 | no disponible |

La comparativa con otros modelos de la misma categoría (por ejemplo, otros MoE de ~30-40B abliterated) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": elimina deliberadamente el comportamiento de rechazo, por lo que puede generar contenido sensible, ofensivo o inseguro. No es adecuado para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- El fine-tune puede degradar ligeramente algunas capacidades respecto al base: GSM8K baja de 0.95 a 0.94 y GPQA Diamond de 0.44 a 0.43.
- Idiomas limitados a inglés, chino y ruso; el castellano no está declarado como soportado.
- La longitud máxima de contexto no está documentada; los ejemplos usan 16384 tokens, pero no se confirma el límite real.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- La cuantización a 4 bits puede reintroducir rechazos o degradar el estilo si no se usa la receta CKA del autor; se recomienda emplear las cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
