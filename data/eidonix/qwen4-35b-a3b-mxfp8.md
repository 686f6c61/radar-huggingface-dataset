# eidonix/Qwen4-35B-A3B-MXFP8

## Resumen

Qwen4-35B-A3B-MXFP8 es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario eidonix. Se trata de una conversión a MXFP8 (formato de coma flotante de 8 bits con escalas de bloque E8M0 de tamaño 32, y mantisa E4M3) diseñada específicamente para inferencia en GPUs NVIDIA Blackwell con arquitecturas SM120 y SM121, como la DGX Spark con chip GB10. El modelo mantiene la estructura MoE del original, con 40 capas y 256 expertos enrutados por capa, y conserva en BF16 las capas densas tempranas (0-3) y los indexadores QSA para preservar la estabilidad del enrutamiento y la precisión en contexto largo.

La propuesta principal es reducir el espacio en disco y la memoria de GPU manteniendo una fidelidad alta respecto al profesor BF16. Según la model card, el resultado ocupa 56,57 GiB en disco y 35,95 GiB en pesos de GPU, con una divergencia KL media de 0,02761 frente al profesor BF16 y una perplejidad de 3,279 (frente a 3,2752 del profesor). El autor reporta una mejora de 1,86 veces en KLD respecto a una cuantización NVFP4 comparable y un 7,0 % más de velocidad en decodificación de un solo token.

Es relevante ahora porque está orientado al ecosistema emergente de Blackwell y al motor de inferencia Flare (hyperflare-inference), y porque demuestra una estrategia de cuantización guiada por sensibilidad por componente en lugar de una conversión uniforme. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el modelo hereda las limitaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDN y QSA, más capa MTP de borrador y encoder de visión |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (según el nombre del modelo base; no se detalla el reparto exacto en la información disponible) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona evaluación en ventanas de 131.008 posiciones y precisión en contexto mayor de 2048 |
| Tipos de cuantizacion | MXFP8 (E4M3 + escalas E8M0 de bloque 32) en expertos MoE, atención densa y expertos compartidos; BF16 en capas 0-3, indexadores QSA, embeddings, LM head, normas, encoder de visión y capa MTP; FP8 E4M3 global en la tabla PLE de la capa 1 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 60,8 GB; pesos en GPU 35,95 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, que combina bloques de atención densa con mecanismos GDN (probablemente atención lineal o híbrida) y QSA (atención con selección dispersa), además de una capa MTP de decodificación especulativa y un encoder de visión. Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La cuantización se realizó con modelopt en modo MIXED_PRECISION, partiendo de un barrido de sensibilidad KLD por componente sobre las 40 capas contra logits canónicos del profesor BF16. Los expertos MoE enrutados de las 40 capas se cuantizaron a MXFP8 directamente desde BF16, igual que la atención densa y los expertos compartidos de las capas 4 a 39. Las capas densas 0-3 y todos los indexadores QSA se conservaron en BF16 para mantener la estabilidad del enrutamiento temprano y la precisión de selección dispersa en contexto largo. La tabla de embeddings N-gram por capa (PLE) de la capa 1 se guardó en FP8 E4M3 global, con aproximadamente 19,1 GiB respaldados en disco en DGX Spark. Las escalas de KV cache FP8 de QSA se tomaron calibradas de la cuantización NVFP4 de local-inference-lab.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Qwen4-35B-A3B.
- Generación de código y matemáticas, con evaluación específica en el panel de benchmarks del autor (Code y Reasoning).
- Capacidades de visión, ya que el encoder de visión se conserva en BF16.
- Conocimiento legal y de recall, evaluado en el panel de confirmación de cuatro ejes.
- Soporte de contexto largo, con evaluación en ventanas de 131.008 posiciones y preservación de indexadores QSA en BF16 para selección dispersa más allá de 2048 tokens.
- Decodificación especulativa mediante la capa MTP de borrador conservada en BF16.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no confirmado en la información disponible.

## Casos de uso

- Inferencia en DGX Spark y GPUs Blackwell SM120/SM121: el modelo está diseñado para el motor Flare con kernels b12x exactos a hardware, por lo que es adecuado para desplegar Qwen4 en estaciones GB10 con 35,95 GiB de pesos en GPU y unos 74 GiB libres para KV cache (aproximadamente 6,6 millones de tokens KV).
- Asistentes de contexto largo: con ventanas evaluadas de 131.008 posiciones y KV cache amplia, encaja en análisis de documentos extensos, revisiones de contratos o resúmenes de repositorios completos.
- Generación de código en producción: el eje Code del panel muestra una KLD de 0,0220 frente al profesor BF16, lo que respalda su uso en autocompletado, revisión de parches y generación de tests dentro de pipelines, aunque la integración con herramientas no está confirmada.
- Razonamiento y resolución de problemas: la KLD de 0,0178 en el eje Reasoning sugiere que la cuantización preserva el comportamiento del modelo base en tareas de razonamiento, útil para agentes de análisis y planificación.
- Recuperación de conocimiento y consultas legales: la KLD de 0,0455 en el eje Legal, con una mejora de 2,0 veces frente a NVFP4 en recall legal, lo hace apto para asistentes documentales con requisitos de fidelidad.
- Evaluación comparativa de cuantizaciones: al incluir métricas KLD, perplejidad y throughput, sirve como referencia para equipos que comparan MXFP8 frente a NVFP4 en hardware Blackwell.
- Sustitución de BF16 en despliegues con restricciones de memoria: con una perplejidad de 3,279 frente a 3,2752 del profesor, puede reemplazar al modelo BF16 cuando la VRAM o el disco son limitados, aceptando una pérdida mínima.

## Benchmarks y rendimiento

Los datos provienen del panel de confirmación de 64 ventanas (131.008 posiciones) medido con Flare scored_prefill2048 en DGX Spark SM121, con perplejidad del profesor BF16 de 3,2752.

| Modelo | Disco GiB | Pesos GPU GiB | KLD media | KLD mediana | KLD P95 | Top-1% | PPL | Gen | Legal | Code | Reasoning | decode1 (tok/s) | prefill2048 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-MXFP8 (este modelo) | 56,57 | 35,95 | 0,02761 | 0,00326 | 0,1120 | 94,04 % | 3,279 | 0,0234 | 0,0455 | 0,0220 | 0,0178 | 58,0 | 9.860 |
| Qwen4-35B-A3B-NVFP4 (por defecto) | 42,9 | 21,88 | 0,05122 | 0,00618 | 0,2125 | 92,04 % | 3,300 | 0,0448 | 0,0906 | 0,0395 | 0,0260 | 54,2 | 10.031 |
| Qwen4-35B-A3B-NVFP4 (--force-moe-decode-a16) | 42,9 | 21,88 | 0,05201 | 0,00599 | 0,2146 | 91,92 % | 3,307 | 0,0454 | 0,0921 | 0,0403 | 0,0262 | 59,7 | 9.857 |

El autor destaca una KLD global 1,86 veces menor que la NVFP4 por defecto (2,0 veces menor en legal y recall de conocimiento), una perplejidad a +0,004 del BF16 completo y un 7,0 % más de velocidad en decodificación de un solo token. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 35,95 GiB de pesos en GPU, más KV cache. Con unos 74 GiB libres en DGX Spark se cubren aproximadamente 6,6 millones de tokens KV.
- GPU recomendadas: NVIDIA Blackwell SM120 y SM121, en particular DGX Spark con GB10. El motor Flare y los kernels b12x están orientados a esta familia.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos (35,95 GiB) supera la VRAM de la mayoría de GPUs de consumo actuales, y la compatibilidad con RTX 4090 u otras no está documentada.
- Opciones de despliegue: Flare (NVIDIA hyperflare-inference) con kernels b12x MXFP8. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 58,0 tok/s en decode1 y 9.860 tok/s en prefill2048 sin compilar en DGX Spark SM121; la NVFP4 por defecto alcanza 54,2 tok/s y 10.031 tok/s respectivamente.
- Almacenamiento: 56,57 GiB en disco, con la tabla PLE de la capa 1 (aproximadamente 19,1 GiB) respaldada en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD media | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8 | 56,8B totales (35B activos según nombre) | Evaluado a 131.008 posiciones | 0,02761 | 3,279 | Apache 2.0 | Hugging Face (eidonix) |
| Qwen4-35B-A3B-NVFP4 | 56,8B totales (mismo base) | No disponible | 0,05122 | 3,300 | No disponible | Hugging Face (local-inference-lab) |
| Qwen4-35B-A3B-NVFP4 con --force-moe-decode-a16 | 56,8B totales (mismo base) | No disponible | 0,05201 | 3,307 | No disponible | Hugging Face (local-inference-lab) |
| Qwen4-35B-A3B (BF16) | 56,8B totales | No disponible | 0 (profesor) | 3,2752 | Apache 2.0 | Hugging Face (Qwen) |

La comparación se limita a variantes del mismo modelo base y a la referencia BF16, ya que no se dispone de datos de otros modelos de tamaño o categoría similares en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP8 introduce una pérdida de fidelidad medible: KLD media de 0,02761 y P95 de 0,1120 frente al profesor BF16, con perplejidad ligeramente superior (3,279 frente a 3,2752).
- El modelo está diseñado para Blackwell SM120/SM121 y el motor Flare; no se garantiza su funcionamiento en otras arquitecturas o runtimes, y no se documentan alternativas de despliegue.
- La tabla PLE de la capa 1 se respalda en disco (aproximadamente 19,1 GiB), lo que puede afectar a la latencia en sistemas con almacenamiento lento.
- Las capas 0-3 y los indexadores QSA se mantienen en BF16, por lo que el ahorro de memoria es menor que en una cuantización uniforme y el rendimiento depende de kernels mixtos.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni restricciones adicionales del modelo base; deben asumirse las limitaciones de Qwen4-35B-A3B.
- El repositorio no registra descargas ni likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; conviene validar la reproducibilidad de los benchmarks de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y los componentes derivados (escalas KV de la NVFP4 de terceros) mantienen condiciones compatibles.

## Enlaces

- [Hugging Face: eidonix/Qwen4-35B-A3B-MXFP8](https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Cuantización NVFP4 de referencia: local-inference-lab/Qwen4-35B-A3B-NVFP4](https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4)
- [Motor de inferencia Flare: NVIDIA hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)
