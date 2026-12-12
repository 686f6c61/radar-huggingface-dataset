# Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Jakevin. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 56.376.690.560 parámetros totales según los safetensors del repositorio original, del cual solo una fracción (~3B, segun la nomenclatura A3B) se activa por token. Esta versión GGUF aplica una receta de precisión mixta denominada Speed-D3, orientada a reducir el tráfico de memoria durante la decodificación, combinada con compresión Q1_0 sobre la tabla n-gram PLE de 20B.

La innovación principal de esta ficha es la optimización de ancho de banda: según la model card, los expertos MoE enrutados solo representan ~14,5% del tráfico de memoria por token en decodificación, mientras que los pesos del backbone denso (DeltaNet, Hyper-Connections, LM Head, QSA, Shared Expert) consumen más del 80%. La receta Speed-D3 asigna cuantizaciones diferenciadas por tipo de tensor (q2_k/q3_k/q4_k para expertos, q4_k para DeltaNet y shared experts, q5_k para QSA, q6_k para output, Q8_0 para tensores sensibles) y comprime la tabla PLE de 20B a Q1_0 (1,125 bpw), reduciendo el modelo a 19,52 GB.

El resultado es un GGUF de 19,52 GB (más 0,90 GB de proyector visual BF16) que conserva el cabezal MTP NextN para decodificación especulativa nativa y soporte de visión, con licencia Apache-2.0. Está pensado para despliegue en llama.cpp (versión b12973 o posterior) y orientado a entornos con VRAM limitada o Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet, Hyper-Connections, QSA, Shared Expert y cabezal MTP NextN (según model card) |
| Parametros totales | 56.376.690.560 (safetensors del modelo base) |
| Parametros activos | ~3B (denominación A3B); no se detalla el desglose exacto en la información disponible |
| Longitud de contexto | No disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | Precisión mixta Speed-D3: q2_k/q3_k/q4_k (expertos enrutados), q4_k (DeltaNet, shared experts), q5_k (QSA), q6_k (output), Q8_0 (hc_*, ssm_beta_alpha), Q1_0 (tabla PLE), BF16 (proyector visual) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards principales + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes híbridos: capas DeltaNet (atención lineal con estado recurrente, tensores `attn_qkv_gate` y `ssm_out`), Hyper-Connections (`hc_*`), atención QSA, shared experts y expertos enrutados. Incluye además un cabezal MTP (Multi-Token Prediction) NextN en `blk.40`, que permite decodificación especulativa de un solo modelo. La tabla `per_layer_token_embd.weight` es una embedding n-gram PLE de 20B parámetros que solo lee 16 filas por token, lo que motiva su compresión agresiva.

La receta Speed-D3 de esta cuantización asigna precisión por tipo de tensor según su impacto en la perplejidad y en el tráfico de memoria: los expertos enrutados reciben la asignación MCKP D3 (q2_k/q3_k/q4_k), los tensores sensibles de Hyper-Connections y `ssm_beta_alpha` se mantienen en Q8_0, y la tabla PLE se comprime a Q1_0 (bloque de 128, escala `mean(|x|)`, 1,125 bpw) porque sus filas tienen media cercana a cero y outliers, y Q1_0 preserva mejor las estadísticas de magnitud que Q2_0 a la mitad de tamaño. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no cuantificadas en la información disponible.
- Generación de código: soportada por el modelo base; la model card incluye prompts de prueba en inglés y código.
- Visión: soporte multimodal mediante el proyector `mmproj-BF16.gguf` (902.822.144 bytes).
- Decodificación especulativa nativa: cabezal MTP NextN preservado (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Capacidades multilingües limitadas a inglés y chino (tags `en`, `zh`).
- Filtro de chino tradicional (Taiwán): el repositorio incluye `tw_filter/` con proxy `logit_bias` y gramática GBNF para evitar deriva hacia chino simplificado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en Apple Silicon: el modelo está medido en Apple M4 Pro con llama.cpp, alcanzando 55,83 tok/s en decodificación con MTP activo y 587,26 tok/s en prefill (pp512), lo que lo hace adecuado para asistentes locales en Mac con 24-32 GB de memoria unificada.
- Servidor de inferencia en GPU con VRAM limitada: con 19,52 GB en pesos, cabe en GPUs de 24 GB (RTX 4090, A10G) usando `-ngl 99`, permitiendo servir un MoE de 56B totales en hardware consumer de gama alta.
- Atención al cliente multilingüe EN/ZH: el modelo soporta conversaciones multi-turno en inglés y chino; el filtro `tw_filter` permite forzar variante tradicional para mercados de Taiwán sin penalización de velocidad (56,17 tok/s con proxy `logit_bias`, 0,00% de simplificado).
- Procesamiento de documentos con imagen: el proyector visual BF16 permite entrada image-text-to-text, útil para extracción de información de capturas, formularios o diagramas combinada con generación de texto.
- Generación de código asistida en local: con prompts de código verificados en la model card (4/4 coincidencias EN/Code en el benchmark del filtro), puede integrarse en editores o pipelines de CI/CD que requieran inferencia privada sin conexión.
- Prototipado e investigación de MoE: la receta Speed-D3 y el archivo `speed_d3_tensor_types.txt` permiten reproducir y experimentar con asignaciones de precisión por tensor en llama.cpp, útil para estudiar el equilibrio entre perplejidad y ancho de banda.
- Decodificación especulativa de un solo modelo: el cabezal MTP NextN preservado permite acelerar la generación (48,50 a 55,83 tok/s, 86,1% de aceptación) sin necesidad de un modelo draft separado, adecuado para entornos con restricciones de memoria.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro con llama.cpp b12973, sobre WikiText-2 (chunks 0-19, `-c 512`) frente a referencia Q8_0 (PPL 7,2608):

| Métrica | Valor |
|---|---|
| Tamaño modelo principal (00001+00002) | 19,52 GB (19.516.116.224 bytes) |
| Shard PLE (00002, Q1_0) | 2,88 GB (2.880.064.704 bytes) |
| PPL (WT-2, 20 chunks) | 7,8069 |
| KL medio vs Q8_0 | 0,2433 |
| Same Top-1 | 82,43% |
| llama-bench pp512 / tg128 | 587,26 / 48,23 tok/s |
| llama-server decode (sin MTP, 4 prompts) | 48,50 tok/s |
| llama-server decode (con MTP n=1) | 55,83 tok/s (86,1% accept) |

Benchmark del filtro de chino tradicional (20 prompts: 16 ZH + 4 EN/Code, M4 Pro, MTP n=1):

| Modo | Prompts con simplificado (16 ZH) | Tasa simplificado | Velocidad decode | Sobrepeso | EN/Code match |
|---|---|---|---|---|---|
| Baseline (sin filtro) | 12/16 | 10,68% (236/2209) | 56,21 tok/s | 0,00% | 4/4 |
| Proxy `logit_bias` (recomendado) | 0/16 | 0,00% (0/2089) | 56,17 tok/s | -0,07% | 4/4 |
| GBNF (`--grammar-file`) | 0/16 | 0,00% (0/2005) | 37,94 tok/s | -32,50% | 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,52 GB para pesos principales + ~0,90 GB de proyector visual si se usa visión; el espacio adicional para KV cache depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L40S (48 GB), A100 (40/80 GB), H100. Cabe en GPUs consumer de 24 GB con `-ngl 99`.
- Apple Silicon: medido en Apple M4 Pro; requiere memoria unificada suficiente para 19,52 GB + contexto.
- Opciones de despliegue: llama.cpp b12973 o posterior (build `qwen4exp`), con `llama-server` y `llama-bench`. No se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput medidos: pp512 587,26 tok/s; tg128 48,23 tok/s; decode con MTP 55,83 tok/s (86,1% accept) en M4 Pro.
- Decodificación especulativa: requiere `--spec-type draft-mtp --spec-draft-n-max 1` para aprovechar el cabezal MTP NextN.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF (este) | 56,4B totales, ~3B activos | No disponible | GGUF mixto (19,52 GB) | Apache-2.0 | MTP nativo, visión, filtro TW |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 56,4B totales, ~3B activos | No disponible | GGUF mixto (19,52 GB) | No disponible | Variante uncensored, 55,6 tok/s, PPL 7,79 |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF | 56,4B totales, ~3B activos (256E) | No disponible | GGUF (<16 GB) | No disponible | Variante uncensored más pequeña, v2 |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | No disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Deriva hacia chino simplificado en prompts técnicos o chinos, especialmente a baja precisión; requiere el filtro `tw_filter` para forzar tradicional.
- Pérdida de calidad respecto a Q8_0: PPL 7,8069 frente a 7,2608, KL medio 0,2433 y Same Top-1 del 82,43%; no apto para tareas que exijan máxima fidelidad.
- La compresión Q1_0 de la tabla PLE es agresiva (1,125 bpw); puede afectar a la calidad en dominios dependientes de embeddings n-gram.
- Riesgo de alucinación inherente al modelo base; no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Requiere llama.cpp b12973 o posterior (`qwen4exp`); versiones anteriores pueden no cargar el modelo.
- El uso de GBNF para el filtro de chino tradicional reduce el throughput un 32,50%; se recomienda el proxy `logit_bias`.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- No se documentan capacidades de tool calling ni de agentes; verificar antes de usarlo en pipelines que las requieran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante uncensored v2 16GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Colección Speed-D3 & Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
