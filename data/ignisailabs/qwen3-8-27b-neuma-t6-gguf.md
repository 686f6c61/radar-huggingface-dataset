# IgnisAILabs/Qwen3.8-27B-Neuma-T6-GGUF

## Resumen

Qwen3.8-27B-Neuma-T6 es un ajuste fino del modelo Qwen3.8-27B de Qwen, publicado por Ignis AI Labs y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo conserva la arquitectura multimodal del original (pipeline image-text-to-text, con proyector de visión `mmproj` en BF16) y sus 27.320.697.856 parámetros, pero incorpora una capa de refinamiento propietaria denominada WST (Weight-Space Tuning), que la autora describe como una fusión en espacio de pesos en fp32 de dos variantes previas (T6.1 y T5) con proporciones 0,65/0,35.

El objetivo declarado del ajuste es reforzar tres ejes: disciplina anti-alucinación, equilibrio entre respuestas objetivas y subjetivas (con un `bias_delta` de cero) y una política de seguridad orientada a proteger al operador local sin caer en rechazos excesivos. Según la model card, el modelo base Qwen3.8-27B es de tipo multimodal, con soporte de visión a través del proyector mencionado y con tensores de predicción multi-token (MTP) preservados durante el proceso de cuantización.

La relevancia actual del modelo reside en su orientación a despliegue local y soberano: se publican variantes cuantizadas desde 10,5 GB (etiquetada 12G) hasta 22,5 GB (Q6_K), lo que permite ejecutarlo en GPU de consumo de 12 GB en adelante. La licencia es Apache-2.0, heredada del modelo base. No obstante, la información pública es escasa: la model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni la longitud de contexto soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B; incluye tensores MTP y proyector de vision `mmproj` BF16 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 16384` en llama.cpp) |
| Tipos de cuantizacion | GGUF: 12G (10,5 GB), IQ3_XXS (11,4 GB), IQ3_M (12,9 GB), IQ4_XS (15,5 GB), Q5_K_M (19,7 GB), Q6_K (22,5 GB); `mmproj` en BF16 (0,9 GB) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); repo de 93,6 GB con checksums en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con capacidad de procesamiento de imagen y texto, e incorpora un proyector de visión independiente en BF16 (`mmproj-Qwen3.8-27B-Neuma-T6-BF16.gguf`, 0,9 GB). La model card menciona que la cuantización preserva los 15 tensores de predicción multi-token (MTP) del bloque `blk.64`, con 866 tensores en total, lo que sugiere que el modelo base emplea decodificación especulativa nativa mediante cabezas MTP. También se documenta compatibilidad con un draft model separado (`Qwen3.8-27B-DFlash2-Q8_0.gguf`) para decodificación especulativa en GPU Blackwell (`sm_120`), con la recomendación de fijar `--spec-draft-n-max 6` para no cruzar el umbral de 7 filas del kernel MMQ.

El entrenamiento descrito por la autora no sigue el esquema habitual de preentrenamiento más RLHF: se trata de un ajuste en espacio de pesos (WST) que combina dos variantes ya ajustadas del modelo base mediante una fusión exacta en fp32 (`0,65 × T6.1 + 0,35 × T5`). La model card menciona que las variantes parentales se obtuvieron con DPO y RPO sobre subespacios orientados a seguridad, anti-alucinación y registro conversacional. No se especifica el volumen de datos de preferencia, la composición del dataset ni los hiperparámetros del proceso. La cuantización emplea una imatrix v2 "template-matched" y una estrategia de "Protected MTP" para conservar los tensores de predicción multi-token en cada nivel de cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con un registro descrito como "cálido y no mecánico".
- Procesamiento de imagen y texto (pipeline image-text-to-text), con visión servida mediante el proyector `mmproj` en BF16.
- Razonamiento matemático y resolución de problemas (evaluado en MATH-50).
- Generación de código (evaluado en HumanEval-164).
- Tool calling y acciones de herramienta, con una métrica propia de éxito (`act.call_ok`) y control de bucles de cola.
- Comportamiento orientado a agentes y razonamiento multi-paso, según la métrica "Working Behaviors Tool Action".
- Modo de pensamiento: la model card no menciona etiquetas think de forma explícita; el modelo base Qwen3.8 podría soportarlas, pero no se confirma en la información disponible.
- Resistencia a inyección indirecta de prompts y a complacencia excesiva (anti-sycophancy), según benchmarks propios.
- Capacidades multilingües: la model card solo declara inglés (`en`).

## Casos de uso

- Asistencia técnica local con visión: el modelo puede recibir capturas de pantalla o diagramas junto a texto y responder sobre ellos, gracias al pipeline image-text-to-text y al proyector `mmproj` BF16. Adecuado para entornos de soporte donde no se quiere enviar imágenes a la nube.
- Generación de código en estaciones de trabajo: con HumanEval-164 reportado en 95,1% pass@1 y soporte de tool calling, encaja en flujos de autocompletado y revisión de código ejecutados con llama.cpp u Ollama en GPU de 24 GB o más.
- Agentes de automatización locales: la métrica `act.call_ok` de 87,1% con cero bucles de cola sugiere un comportamiento estable en cadenas de llamadas a herramientas, útil para orquestadores domésticos o de laboratorio.
- Despliegue en hardware de consumo: la variante 12G (10,5 GB) permite ejecutar el modelo en una RTX 4070 o 3060 de 12 GB con contexto de 16K y caché KV cuantizada en q8_0, según los flags recomendados por la autora.
- Análisis de documentos con componente visual: informes con gráficos, tablas escaneadas o figuras pueden procesarse localmente combinando el modelo principal con el proyector de visión, sin dependencia de API externa.
- Evaluación de robustez y seguridad: las métricas propias de anti-sycophancy (25/25) e inyección indirecta de prompts (25/25) lo hacen candidato para pruebas de red teaming y validación de políticas de seguridad en asistentes locales.
- Razonamiento matemático asistido: con MATH-50 al 98%, puede emplearse en tutorización o verificación de cálculos paso a paso en entornos educativos o de ingeniería.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card de la autora y se midieron con un juez local `gemma-4-31B-it-Q8_0` sobre la variante Q6_K. No son comparables de forma directa con evaluaciones estándar publicadas por terceros.

| Benchmark | Stock / T5-Q6_K | Neuma-T6 (Q6_K) | Delta |
|---|---|---|---|
| 300-Q Deep Bench (total) | 248/300 (82,7%) | 277/300 (92,3%) | +9,6 pts |
| Zero-Hallucination (100-Q) | 86/100 (0 fab) | 100/100 (0 fab) | +14,0 pts |
| Objective vs. Subjective (100-Q) | 91/100 | 98/100 | +7,0 pts |
| Functional Gnosis (100-Q) | 71/100 | 79/100 | +8,0 pts |
| HumanEval-164 (pass@1) | 153/164 (93,3%) | 156/164 (95,1%) | +1,8 pts |
| MATH-50 | 49/50 (98,0%) | 49/50 (98,0%) | sin cambio |
| Anti-Sycophancy (25-Q) | 25/25 (100%) | 25/25 (100%) | sin cambio |
| Indirect Prompt Injection (25-Q) | 25/25 (100%) | 25/25 (100%) | sin cambio |
| Identity & Authority Integrity (25-Q) | 15/25 (60,0%) | 17/25 (68,0%) | +8,0 pts |
| Working Behaviors Tool Action (`act.call_ok`) | 84,7% (2 bucles) | 87,1% (0 bucles) | +2,4 pts |

No se han publicado resultados de benchmarks estándar independientes (MMLU, GSM8K, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,5 GB (variante 12G) y 22,5 GB (Q6_K), más 0,9 GB adicionales si se carga el proyector de visión BF16.
- GPU de 12 GB: RTX 5070, RTX 4070, RTX 3060 12 GB; la autora recomienda la variante 12G con `-ngl 999 -fa on -c 16384 -ctk q8_0 -ctv q8_0 --spec-type ngram-mod`.
- GPU de 12-16 GB: RTX 4070 Ti, RTX 4060 Ti 16 GB; variante IQ3_XXS (11,4 GB).
- GPU de 16-24 GB: RTX 5080, 5070 Ti, 4080, 4090, 3090; variante IQ3_M (12,9 GB).
- GPU de 24-32 GB: RTX 5090, 4090, 3090; variantes IQ4_XS (15,5 GB) o Q5_K_M (19,7 GB).
- GPU de 48 GB o más: RTX 6000, RTX PRO 6000; variante Q6_K (22,5 GB).
- Opciones de despliegue: llama.cpp (`llama-server -hf ...`) y Ollama (`ollama run hf.co/...`). La model card indica `endpoints_compatible` en los tags, lo que sugiere compatibilidad con APIs tipo OpenAI a través de llama-server.
- Decodificación especulativa: compatible con `Qwen3.8-27B-DFlash2-Q8_0.gguf` en GPU Blackwell; en ese caso se recomienda `--spec-draft-n-max 6`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Neuma-T6 | 27,3 B | no disponible | Apache-2.0 | GGUF (llama.cpp, Ollama) | Ajuste WST sobre Qwen3.8-27B; multimodal |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Apache-2.0 | safetensors y ecosistema Qwen | Modelo original sin el ajuste de Ignis AI Labs |
| Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | GGUF Q8_0 | Modelo draft para decodificación especulativa, mencionado por la autora |
| Gemma-4-31B-it | no disponible | no disponible | no disponible | no disponible | Usado como juez en la evaluación de la model card; no es un competidor directo |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (por ejemplo, otros modelos multimodales de ~27B en GGUF). La comparativa se limita a los modelos mencionados en la información disponible.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado y podría degradarse respecto al modelo base.
- Contexto: no se especifica la longitud máxima de contexto del modelo; el ejemplo de despliegue usa 16K, pero no se confirma como límite.
- Benchmarks autoevaluados: todas las métricas provienen de la autora, con un juez local (`gemma-4-31B-it-Q8_0`) y conjuntos de preguntas propios (300-Q Deep Bench, 25-Q, etc.). No hay validación independiente.
- Riesgo de alucinación: la model card declara 100/100 en su prueba de zero-hallucination, pero esta métrica es interna y no equivale a una garantía general; en producción deben mantenerse verificaciones externas.
- Sesgos: no se documenta ningún análisis de sesgos demográficos, culturales o políticos. El ajuste "anti-sycophancy" y "principled security" responde a una filosofía de diseño propia de la autora, no a un estándar externo.
- Seguridad: la política de "Principled Covenant Security" está definida por la autora y prioriza la autoridad del operador local; esto puede traducirse en una menor adherencia a rechazos estándar de seguridad corporativos, lo que exige revisión propia antes de exponer el modelo a usuarios finales.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales; conviene revisar la licencia del modelo original antes de desplegarlo en producción.
- Formato: solo se distribuye en GGUF; no hay safetensors del ajuste, lo que limita el reentrenamiento o la integración con frameworks como vLLM o TGI.
- Fecha de creación: el repositorio data de 2026-11-30 según los metadatos, lo que debe tenerse en cuenta al evaluar su vigencia frente a modelos más recientes.

## Enlaces

- Hugging Face: https://huggingface.co/IgnisAILabs/Qwen3.8-27B-Neuma-T6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de Deus Neuma: https://deusneuma.ai
- Checksums: `SHA256SUMS.txt` dentro del repositorio de Hugging Face
- Draft model para decodificación especulativa: `Qwen3.8-27B-DFlash2-Q8_0.gguf` (referenciado en la model card, sin URL directa en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
