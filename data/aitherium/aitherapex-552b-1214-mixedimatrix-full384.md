# Aitherium/AitherApex-552B-1214-MixedImatrix-Full384

## Resumen

AitherApex-552B-1214-MixedImatrix-Full384 es una compresión cuantizada en formato GGUF del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario Aitherium el 15 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 552.000 millones de parámetros totales y un total de 384 expertos enrutados por capa, que el autor mantiene sin podar en su totalidad (384/384). El modelo está optimizado para ejecutarse en equipos con 64 GB de RAM y almacenamiento NVMe, mediante un motor de inferencia propio en Rust llamado awzeal-d.

El objetivo de esta ficha es reducir el peso del modelo original (aproximadamente 1.100 GB en BF16) a menos de 250 GB mediante una combinación de precisión mixta: expertos cuantizados a 1,125 bits por peso (PTQ1_0), 2,125 bits (PTQ2_0) y 4,25 bits (MXFP4), junto con tablas Engram en IQ4_NL. El resultado es un artefacto de 249,56 GB con una pérdida de calidad medida en KLD de 0,2748 respecto al modelo BF16 original, y un 80,25% de coincidencia Top-1.

Su relevancia radica en que demuestra que es posible comprimir un modelo de 552B parámetros a un tamaño inferior a 250 GB manteniendo una fidelidad razonable, algo crítico para despliegues en hardware de consumo o en servidores con VRAM limitada. No obstante, el propio autor advierte de que esta versión ha sido superada por una versión posterior (MixedV3-Hadamard) con mejor calidad (KLD 0,0884) en el mismo espacio de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, con tablas Engram |
| Parametros totales | 552.000 millones (552B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,125 bpw), PTQ2_0 (2,125 bpw), MXFP4 (4,25 bpw), IQ4_NL (tablas Engram) |
| Idiomas soportados | en, zh |
| Licencia | orrl-1.0 (Other) |
| Formato de pesos | GGUF (shards: Stage0 9 partes, Stage1 3 partes, Engram 9 partes) |
| Tamano total del repo | 388,3 GB |
| Tamano de artefactos verificados | 249,56 GB (232,417 GiB) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (MIT) |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 384 expertos enrutados por capa. La versión cuantizada mantiene el 100% de los expertos sin podar y aplica una selección de precisión mediante un algoritmo de mochila múltiple (MCKP) guiado por una matriz de importancia (imatrix). Los expertos se distribuyen en tres niveles: 35.383 expertos en PTQ1_0 (1,125 bits por peso), 9.219 en PTQ2_0 (2,125 bpw) con balanceo de ceros determinista, y 1.478 en MXFP4 sin pérdida (4,25 bpw). El backbone ocupa 138,95 GB repartidos entre Stage0 (capas 0-29) y Stage1 (capas 30-39 más la capa de salida).

Las tablas Engram, que ocupan 110,60 GB, se cuantizan a IQ4_NL y se almacenan en disco sin ocupar VRAM, accediéndose mediante pread/mmap. Según el autor, esta cuantización añade solo +0,00018 de KLD respecto a usar Q8_0 (208,90 GB), una diferencia estadísticamente indistinguible dentro del error estándar de ±0,0085. El modelo se ejecuta sobre el servidor nativo en Rust awzeal-d, con soporte para CUDA y NVMe slab engine, e incluye funcionalidades como io_uring y dspark.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card no detalla estos datos.

## Capacidades

- Generación de texto en inglés y chino (en, zh).
- Razonamiento y respuesta a instrucciones propias de un modelo de lenguaje de gran escala.
- Capacidad de ejecución en entornos con recursos limitados gracias a la cuantización de precisión mixta y al almacenamiento de tablas Engram en disco.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y chino según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 552B parámetros en un servidor con 64 GB de RAM y almacenamiento NVMe: el modelo está diseñado específicamente para este escenario, con las tablas Engram streamadas desde disco y el backbone cargado en memoria/VRAM.
- Investigación en compresión de modelos: este artefacto sirve como caso de estudio de cuantización de precisión mixta con imatrix y MCKP, permitiendo comparar KLD y Top-1 frente a otras estrategias como Unsloth UD-IQ1_M.
- Evaluación de motores de inferencia en Rust: el modelo está optimizado para awzeal-d, por lo que puede usarse para probar el rendimiento de este servidor con io_uring y CUDA.
- Generación de texto en inglés y chino en entornos con restricciones de VRAM: al mantener el backbone en 138,95 GB y las tablas Engram en disco, es posible ejecutar el modelo sin necesidad de GPU de 80 GB.
- Benchmarking de cuantizaciones: el repositorio incluye un corpus de evaluación (eval_corpus.txt) y métricas reproducibles (KLD, PPL, Top-1, Top-5) que permiten validar la calidad de la cuantización.
- Experimentación con modelos MoE de gran escala sin poda: al conservar los 384 expertos por capa, el modelo es adecuado para estudios sobre el impacto de la cuantización en el enrutamiento de expertos.

## Benchmarks y rendimiento

Los datos de la model card incluyen una evaluación de KLD sobre un vocabulario completo de 129.280 tokens, con 2.040 tokens puntuados en 8 fragmentos de 512 tokens, temperatura 0,0, en una NVIDIA H100 80GB SXM5.

| Modelo / Cuantizacion | Tamano en disco | KLD (media ± SE) | PPL (Δ vs BF16) | Top-1 Match | Top-5 Match | NaNs |
|---|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (DeepSeek-V4.1-Flash-1214) | ~1.100 GB | 0,0000 | 5,5072 (+0,000) | 100,00% | 100,00% | 0 |
| Unsloth UD-IQ1_M (referencia externa) | 250,4 GB | 0,1093 | 5,76 (+0,25) | 87,45% | — | 0 |
| Unsloth UD-IQ1_S (referencia externa) | ~217 GB | 0,1437 | 5,97 (+0,46) | 84,46% | — | 0 |
| AitherApex-552B-1214-MixedImatrix-Full384 + IQ4_NL Engram (este repo) | 249,56 GB | 0,2748 ± 0,0085 | 6,4583 (+0,951) | 80,25% | 95,98% | 0 |
| AitherApex-552B-1214-MixedImatrix-Full384 + Q8_0 Engram (ablación) | 347,86 GB | 0,2747 ± 0,0084 | 6,4530 (+0,946) | 79,85% | 96,23% | 0 |
| AitherApex-552B-1214-PTQ1_0-Full384 + Q8_0 Engram (versión previa) | 337,27 GB | 0,4603 | 7,757 (+2,250) | 70,64% | — | 0 |

El autor señala que la combinación de precisión mixta reduce el KLD un 40,3% respecto a PTQ1_0 puro (0,4603 → 0,2748), reduce el delta de PPL un 57,7% (+2,250 → +0,951) y mejora el Top-1 en 9,61 puntos (70,64% → 80,25%), mientras reduce el tamaño en disco en 87,7 GB. La cuantización IQ4_NL de las tablas Engram se considera prácticamente sin pérdida (+0,00018 KLD frente a Q8_0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero el backbone (Stage0 + Stage1) ocupa 138,95 GB y las tablas Engram (110,60 GB) se streaman desde disco sin ocupar VRAM. Se requiere al menos 64 GB de RAM según las etiquetas del repositorio.
- GPU recomendadas: NVIDIA H100 80GB SXM5 (utilizada en la evaluación de benchmarks). No se especifican otras GPU.
- ¿Cabe en GPU de consumo? No hay datos que confirmen que quepa en una GPU de consumo individual; el tamaño del backbone (138,95 GB) supera la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: servidor nativo en Rust awzeal-d con CUDA/NVMe slab engine. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AitherApex-552B-1214-MixedImatrix-Full384 (este) | 552B | 249,56 GB | no disponible | 0,2748 | orrl-1.0 | GGUF en HF |
| Unsloth UD-IQ1_M (referencia) | no disponible | 250,4 GB | no disponible | 0,1093 | no disponible | externa |
| Unsloth UD-IQ1_S (referencia) | no disponible | ~217 GB | no disponible | 0,1437 | no disponible | externa |
| AitherApex-552B-1214-PTQ1_0-Full384 (versión previa) | 552B | 337,27 GB | no disponible | 0,4603 | orrl-1.0 | GGUF en HF |
| AitherApex-552B-1214-MixedV3-Hadamard (versión posterior) | 552B | 249,43 GB | no disponible | 0,0884 | orrl-1.0 | GGUF en HF |

Los modelos Unsloth UD-IQ1_M y UD-IQ1_S son cuantizaciones de referencia de la comunidad con mejor KLD que esta versión, pero con menor tamaño en el caso de UD-IQ1_S. La versión MixedV3-Hadamard del mismo autor mejora el KLD hasta 0,0884 en un tamaño similar, superando incluso a Unsloth UD-IQ1_M en KLD y PPL.

## Limitaciones y advertencias

- La versión ha sido superada por AitherApex-552B-1214-MixedV3-Hadamard, con KLD 0,0884 frente a 0,2748 de esta versión, en un tamaño similar (249,43 GB frente a 249,56 GB). El autor recomienda usar la versión más reciente.
- Existe un aviso de re-descarga: si se descargaron Stage0 o Stage1 antes del 16 de diciembre de 2026 a las 01:30 UTC, hay que volver a descargarlos y verificar contra SHA256SUMS.txt, ya que la versión inicial v1 tenía un sesgo de desempate en PTQ2_0 que causaba un KLD de 3,26.
- La licencia orrl-1.0 es una licencia "other" cuyo texto completo está en el archivo LICENSE del repositorio; no se especifican restricciones de uso comercial en la información proporcionada, por lo que debe revisarse antes de usar en producción.
- Idiomas soportados únicamente inglés y chino; no hay soporte declarado para español ni otros idiomas.
- El modelo requiere hardware específico (64 GB de RAM, NVMe, servidor awzeal-d en Rust) y no se ha verificado su funcionamiento con otros motores de inferencia como llama.cpp, vLLM u Ollama.
- El KLD de 0,2748 indica una degradación notable respecto al modelo BF16 (PPL +0,951), lo que puede afectar a tareas sensibles a la fidelidad del texto generado.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedImatrix-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión posterior recomendada: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Servidor awzeal-d (GitHub): https://github.com/Aitherium/awzeal-core
- Archivo de sumas SHA256: ./SHA256SUMS.txt (dentro del repositorio)
