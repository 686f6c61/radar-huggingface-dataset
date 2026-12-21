# 0xref/Swift-Qwen4-35B-A3B-FiskQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-FiskQ-GGUF es una cuantización en formato GGUF del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de razonamiento con eficiencia de tokens derivado de Qwen4-35B-A3B. Lo publica el usuario 0xref mediante la pipeline FiskQ V11+, un cuantizador open source (Apache 2.0) que emplea asignación exacta por knapsack de curvatura KL-Fisher y descenso de coordenadas con conciencia Hessiana para optimizar los superbloques GGML. El resultado es una cuantización IQ4_XS de 18,80 GB que cabe en una GPU de 24 GB de VRAM.

El modelo base es un transformer MoE de 35.037.607.040 parámetros totales, con 34,53B de pesos en el tronco de 40 capas y una tabla de embeddings de 1,02 GB en BF16. La cuantización emplea exclusivamente formatos de bloque GGML estándar, sin formatos personalizados ni forks de runtime, por lo que funciona directamente con llama.cpp, Strata y cualquier motor GGUF que soporte la arquitectura qwen4_moe. Incluye además un proyector de visión BF16 opcional (mmproj) de 0,90 GB para inferencia multimodal texto-imagen.

Su relevancia radica en que permite ejecutar un modelo MoE de razonamiento de 35B en hardware de consumo (RTX 3090/4090/5090 o Mac con 32+ GB) con una pérdida de calidad medida y documentada: KL divergencia media de 0,04196 y 92,76% de acuerdo top-1 frente al BF16 de referencia en seis dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas en el tronco |
| Parametros totales | 35.037.607.040 (34,53B en tronco + 1,02 GB de token_embd en BF16) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin dato confirmado) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de llama.cpp usa -c 32768 |
| Tipos de cuantizacion | IQ4_XS (publicado); IQ3_S, IQ3_XXS e IQ2_S anunciados como proximos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con 40 capas en el tronco y 35.037.607.040 parámetros totales. El nombre del base model (Swift-Qwen4-35B-A3B) indica una variante con aproximadamente 3B de parámetros activos por token, aunque la ficha no detalla el número exacto de expertos ni la configuración de enrutamiento. El fine-tune del base model se describe en la model card como un ajuste de razonamiento con eficiencia de tokens ("token-efficient reasoning fine-tune").

La cuantización se realizó con FiskQ V11+, que aplica en tres etapas: perfilado de curvatura KL exacta sobre el vocabulario completo (248.320 tokens) en los 230 tensores cuantizables del tronco y resolución de un knapsack por programación dinámica para el presupuesto de VRAM objetivo; descenso de coordenadas con conciencia Hessiana (CD-VP, GPTAQ, Qronos) con kernels NVRTC en GPU, shrinkage de Hessian por split-half empírico-bayesiano, suavizado de canales sin pérdida y ecualización SwiGLU; y recuperación KL de extremo a extremo con optimización de escalas de superbloque, normas y alineación consciente del router, con Scale Soup EMA. La evaluación se hizo con enrutamiento MoE en FP32 y PLE en BF16 idéntico al de referencia, sobre seis dominios estrictamente held-out.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Generación de código, con KL de 0,02693 y 96,18% de acuerdo top-1 en el dominio Code.
- Matemáticas: KL de 0,02875 y 93,40% de acuerdo top-1 en el dominio Math.
- Capacidades multimodales texto-imagen mediante el proyector mmproj BF16 opcional (pipeline image-text-to-text).
- Conversación multi-turno (tag conversational en el repo).
- Inferencia en contexto largo: el ejemplo de llama.cpp usa ventana de 32.768 tokens con flash attention activada; el dominio 4K LongCtx obtiene KL de 0,03265 y 92,42% de acuerdo top-1.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento en local con GPU de 24 GB: el modelo IQ4_XS de 18,80 GB cabe en una RTX 3090, 4090 o 5090, permitiendo ejecutar un MoE de 35B con razonamiento de eficiencia de tokens sin depender de la nube.
- Asistente de código en el IDE: el dominio Code alcanza 96,18% de acuerdo top-1 frente al BF16, lo que lo hace adecuado para autocompletado, generación de tests y explicación de código en flujos de desarrollo local.
- Resolución de problemas matemáticos paso a paso: el dominio Math mantiene 93,40% de acuerdo top-1, útil para tutoría o verificación de cálculos en entornos sin conexión.
- Análisis de documentos e imágenes: con el proyector mmproj BF16 (0,90 GB) se puede hacer inferencia texto-imagen, por ejemplo descripción de capturas, extracción de datos de gráficos o soporte a preguntas sobre documentos escaneados.
- Chat conversacional con contexto largo: el modelo soporta ventanas de 32.768 tokens con flash attention, adecuado para atención al cliente multi-turno o resumen de conversaciones extensas con KL de 0,03265 en el dominio 4K LongCtx.
- Despliegue en Mac con 32+ GB de memoria unificada: el formato GGUF y el tamaño de 18,80 GB permiten ejecutar el modelo en Apple Silicon mediante llama.cpp, útil para prototipado y demos sin GPU dedicada.
- Integración en pipelines de CI/CD o servicios backend: al ser GGUF estándar compatible con llama.cpp y Strata, se puede servir con llama-server y exponer una API compatible con endpoints.

## Benchmarks y rendimiento

La model card publica KL divergencia sobre vocabulario completo (248.320 tokens) y acuerdo top-1 frente al BF16 oficial de ukisai/Swift-Qwen4-35B-A3B, en seis dominios held-out. Solo se han publicado resultados para el tier IQ4_XS.

| Tier | Tamano | FineWeb KL↓ (Top-1↑) | WT2 OOD KL↓ (Top-1↑) | Math KL↓ (Top-1↑) | Code KL↓ (Top-1↑) | Chat KL↓ (Top-1↑) | 4K LongCtx KL↓ (Top-1↑) | Media 6 dom. KL↓ | Media Top-1↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ4_XS | 18,80 GB | 0,05078 (91,56%) | 0,08032 (87,83%) | 0,02875 (93,40%) | 0,02693 (96,18%) | 0,03232 (95,18%) | 0,03265 (92,42%) | 0,04196 | 92,76% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,80 GB en GPU para el tier IQ4_XS (17,78 GB excluyendo la tabla token_embd de 1,02 GB, que llama.cpp mantiene en RAM del sistema); el proyector de visión añade 0,90 GB.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB de VRAM); Mac con 32+ GB de memoria unificada. Los tiers IQ3_XXS (15,15 GB) e IQ2_S (13,40 GB) apuntan a GPUs de 16 GB, pero están anunciados como próximos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090/5090 y en Apple Silicon con 32+ GB.
- Opciones de despliegue: llama.cpp (llama-server), Strata y cualquier motor GGUF que soporte qwen4_moe. Comando de ejemplo: `llama-server -m Swift-Qwen4-35B-A3B-IQ4_XS.gguf -ngl 99 -c 32768 -fa on`; para multimodal, añadir `--mmproj mmproj-Swift-Qwen4-35B-A3B-BF16.gguf`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FiskQ-GGUF (IQ4_XS) | 35,04B totales (MoE) | no disponible (ejemplo con 32K) | KL medio 0,04196; Top-1 92,76% vs BF16 | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35,04B totales (MoE) | no disponible | Referencia de calidad (KL 0) | Apache 2.0 | Pesos BF16 en Hugging Face |
| Qwen4-35B-A3B | 35B (MoE) | no disponible | no disponible | no disponible | no disponible |
| Otros cuantizadores (p. ej. ISTA-DASLab GSQ+RCO) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a la relación entre esta cuantización y su modelo base.

## Limitaciones y advertencias

- La cuantización introduce pérdida respecto al BF16: KL medio de 0,04196 y acuerdo top-1 medio de 92,76%, con el peor dominio en WT2 OOD (KL 0,08032, Top-1 87,83%). En tareas sensibles a precisión conviene validar con el BF16.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la ficha; el modelo base es un fine-tune de razonamiento y no se documentan tasas de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no está documentada; los idiomas soportados no están disponibles. El ejemplo de llama.cpp usa 32.768 tokens, pero no se confirma como máximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución y las licencias del modelo base y del pipeline FiskQ.
- Los tiers IQ3_S, IQ3_XXS e IQ2_S están anunciados pero no publicados; no deben asumirse disponibles.
- El proyector de visión es opcional y añade 0,90 GB de VRAM; sin él no hay capacidades multimodales.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Los resultados de KL se han medido con enrutamiento MoE en FP32; el comportamiento con enrutamiento cuantizado en producción puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Swift-Qwen4-35B-A3B-FiskQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pipeline FiskQ (GitHub): https://github.com/daboisadasd/fiskq
- Colección FiskQ: https://huggingface.co/collections/0xref/fiskq-open-source-stock-gguf-quants-6b27aa76092425b27f7c7d6e
- ISTA-DASLab (inspiración): https://huggingface.co/ISTA-DASLab
- Ficheros auxiliares en el repo: SHA256SUMS.txt, allocations/, kl_summary.json
