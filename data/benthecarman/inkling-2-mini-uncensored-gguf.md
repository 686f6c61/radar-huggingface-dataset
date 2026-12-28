# benthecarman/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling-2-Mini-uncensored-GGUF es una colección de cuantizaciones GGUF para `llama.cpp` del modelo `spellbreak/Inkling-2-Mini-uncensored`, un fine-tune "abliterated" (sin mecanismos de rechazo) del modelo base `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario `benthecarman` en Hugging Face y está pensado para ejecución local en GPUs de consumo mediante llama.cpp, incluyendo soporte de visión y decodificación especulativa.

El modelo es de tipo Mixture-of-Experts (MoE), según los tags de la model card (`moe`, `inkling2_loop`), con 26.070.385.152 parámetros de pesos completos registrados en los metadatos del Hub y una ventana de contexto de 65.536 tokens (deducida de la configuración de ejemplo `-c 65536`). El pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen a través del proyector `mmproj-F16.gguf`. La licencia es Apache 2.0 y el idioma declarado es inglés (`en`).

Su relevancia actual reside en tres factores: ofrece pesos GGUF listos para llama.cpp con cuantizaciones desde IQ4_XS (13,7 GiB) hasta Q8_0 (25,9 GiB), incluye drafters de decodificación especulativa entrenados sobre este checkpoint concreto (DFlash 2 y DSpark) que elevan el throughput de 114,0 a 165,2 tok/s en una RTX 5090, y elimina en gran medida los rechazos del modelo base (tasa de rechazo del 6,32% frente al 91,0% del original en un conjunto held-out de 633 prompts).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), variante `inkling2_loop` según tags de la model card |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (según configuración de ejemplo `-c 65536`) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; drafters en Q8_0 y BF16; proyector de visión F16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint padre también en NVFP4/MXFP8 y W4A16 INT4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con la variante `inkling2_loop` soportada por `ggml-org/llama.cpp` mainline. El modelo base es `thinkingmachines/Inkling-2-Mini`; sobre él se aplicó un proceso de "abliteration" para producir `spellbreak/Inkling-2-Mini-uncensored`, del que este repositorio es una conversión directa a GGUF junto con artefactos auxiliares. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Las innovaciones técnicas destacables son la decodificación especulativa con dos drafters entrenados on-policy sobre el checkpoint sin censura: DFlash 2 (warm-started desde `incoai/Inkling-2-Mini-DFlash2`, con 513 MiB en Q8_0 y 955 MiB en BF16) y DSpark, un MTP (multi-token prediction) fine-tuned (386 MiB en Q8_0 y 715 MiB en BF16). Ambos se invocan con `--spec-type draft-dflash2` y `--spec-type draft-dspark` respectivamente, con `--spec-draft-n-max 7`. La model card reporta un KL exacto de 0,129 respecto al modelo base en 300 prompts en BF16 sin batching, y de 0,0059 en 108 anclas benignas estratificadas (chat, BFCL, STEM, modo alto y multi-turno).

## Capacidades

- Generación de texto conversacional multi-turno, con ventana de contexto de 65.536 tokens.
- Razonamiento y matemáticas: el benchmark de decodificación especulativa incluye categorías separadas de Code, Math, Chat y Uncensored.
- Generación de código: HumanEval reportado al 98,2% (164 problemas, `temp=1,0`, tanto con razonamiento apagado como en modo `low`, 0 bucles).
- Tool calling / function calling: BFCL v4 con 1.205 prompts, resultado del 80,2% en el fold `final` (69 no-call, 170 call misses).
- Agentes y razonamiento multi-paso: soporte de tool use en held-out con 161,1 / 175,2 tok/s en el drafter DFlash 2 Q8_0.
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión: pipeline `image-text-to-text`, con proyector `mmproj-F16.gguf` (610 MiB, idéntico byte a byte al upstream) para entradas de imagen.
- Modo de razonamiento configurable (`reasoning_effort="low"` en los benchmarks) y etiquetas think en el formato de chat.
- Comportamiento sin censura: tasa de rechazo del 6,32% (modo `low`) y 7,58% (modo `off`) en un conjunto held-out de 633 prompts, frente al 91,0% del modelo base.
- Recuperación en contexto largo: 99,1% en ICL (108 tareas en 7 suites, NIAH a 4k/16k, 107/108 y 12/12).

## Casos de uso

- Asistente conversacional local sin filtros: el modelo gestiona diálogos multi-turno con hasta 65.536 tokens de contexto y una tasa de rechazo del 6,32%, adecuado para aplicaciones donde el modelo base bloquearía consultas legítimas de seguridad, ficción o investigación.
- Generación de código en producción: con HumanEval al 98,2% y soporte de tool calling (BFCL v4 al 80,2%), puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, ejecutándose en una RTX 5090 a 165,2 tok/s con DFlash 2.
- Automatización de agentes con tool use: el held-out de tool use alcanza 161,1 / 175,2 tok/s con el drafter DFlash 2 Q8_0, lo que permite cadenas de llamadas a herramientas con latencia baja en hardware de consumo.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` con `mmproj-F16.gguf` permite extraer texto de capturas, diagramas o documentos escaneados y continuar la conversación en el mismo contexto de 65k tokens.
- Investigación sobre alineación y abliteration: el checkpoint permite estudiar el efecto de eliminar mecanismos de rechazo con métricas concretas (KL de 0,129 respecto al base, 0,0059 en anclas benignas, MMLU de 77,3% frente a 76,6%).
- Evaluación de decodificación especulativa: los drafters DFlash 2 y DSpark publicados aquí sirven como referencia reproducible para medir aceleración (1,45x y 1,26x respectivamente sobre 114,0 tok/s base en RTX 5090).
- Despliegue en estaciones de trabajo con 16-24 GB de VRAM: la cuantización IQ4_XS (13,7 GiB) cabe en 16 GB y Q4_K_M (16,3 GiB) en 24 GB, habilitando inferencia local de un MoE de 26B parámetros totales.

## Benchmarks y rendimiento

Evaluación del checkpoint padre (`spellbreak/Inkling-2-Mini-uncensored`, NVFP4/MXFP8 nativo, `temperature=1,0`, `seed=0`, sin límite de generación):

| Benchmark | Base `Inkling-2-Mini` | Uncensored (padre) |
|---|---:|---:|
| KL exacto respecto al base (300 prompts, BF16 sin batching) | 0,000 | 0,129 |
| KL exacto BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, sin razonamiento) | 76,6% (47 sin respuesta) | 77,3% (0 sin respuesta) |
| HumanEval (164 problemas, `temp=1,0`, off / `low`) | 97,6% / 98,2% | 98,2% / 98,2% (0 bucles) |
| BFCL v4 tool calling (fold `final`, 1.205 prompts) | 79,5% | 80,2% (69 no-call / 170 call misses) |
| ICL (108 tareas en 7 suites, NIAH 4k/16k) | no disponible | 99,1% (107/108, 12/12 NIAH) |
| Conjunto held-out de rechazo (633, `low` / `off`, System One) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |

Benchmark de decodificación especulativa (`llama.cpp`, Q4_K_M, RTX 5090, `temperature=1,0`, `top_p=1,0`, `seed=0`, `reasoning_effort="low"`):

| Drafter | Global | `draft_acc` (`len`) | Code | Math | Chat | Uncensored | Held-out `tool_use` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ninguno | 114,0 tok/s | — | 114,0 | 113,6 | 115,3 | 115,4 | — |
| DSpark incluido (BF16) | 134,2 tok/s | 27,55% (2,93) | 177,0 | 149,7 | 100,9 | 90,2 | — |
| Este DSpark (BF16) | 135,3 tok/s | 27,88% (2,95) | 177,1 | 150,4 | 101,0 | 91,7 | — |
| Este DSpark (Q8_0) | 143,3 tok/s | 27,88% (2,95) | 190,0 | 158,8 | 106,4 | 97,4 | — |
| DFlash 2 de `incoai` (BF16) | 164,5 tok/s | 31,63% (3,21) | 213,7 | 185,3 | 128,0 | 116,8 | 145,6 / 165,1 (2,80 / 3,26) |
| Este DFlash 2 (BF16) | 164,0 tok/s | 31,65% (3,22) | 210,3 | 181,2 | 128,1 | 117,2 | 157,1 / 174,3 (3,08 / 3,49) |
| Este DFlash 2 (Q8_0) | 165,2 tok/s | 31,29% (3,19) | 213,3 | 186,3 | 129,0 | 118,8 | 161,1 / 175,2 (3,11 / 3,46) |

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS 13,7 GiB (cabe en 16 GB o memoria unificada); Q4_K_M 16,3 GiB (recomendado, cabe en 24 GB); Q5_K_M 18,5 GiB (24 GB+); Q6_K 21,9 GiB (32 GB); Q8_0 25,9 GiB (32 GB).
- Artefactos adicionales: `mmproj-F16.gguf` 610 MiB para visión; drafter DFlash 2 Q8_0 513 MiB o BF16 955 MiB; drafter DSpark Q8_0 386 MiB o BF16 715 MiB.
- GPU recomendadas: RTX 5090 (benchmark de referencia), GPUs con 24 GB o más para Q4_K_M/Q5_K_M, GPUs con 32 GB para Q6_K/Q8_0. Para el checkpoint padre en NVFP4/MXFP8 se apunta a Blackwell/Hopper con SGLang y vLLM; W4A16 INT4 para Ampere y vLLM no-Blackwell.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más usando IQ4_XS, y en 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: `llama.cpp` (llama-server) es la vía principal, con soporte de `inkling2_loop`, DFlash 2 y DSpark MTP; el checkpoint padre ofrece NVFP4/MXFP8 para SGLang y vLLM, y W4A16 INT4 para vLLM en Ampere.
- Latencia y throughput estimados: 114,0 tok/s sin drafter, 143,3 tok/s con DSpark Q8_0 (1,26x) y 165,2 tok/s con DFlash 2 Q8_0 (1,45x) en RTX 5090 con Q4_K_M y contexto de 65.536 tokens. Muestreo recomendado: `temperature=1,0`, `top_p=1,0`, `top_k=0`, `min_p=0,0`, `repeat_penalty=1,0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored (GGUF, este repo) | 26,07B totales (MoE) | 65.536 | MMLU 77,3%; HumanEval 98,2%; BFCL v4 80,2%; rechazo 6,32% | Apache 2.0 | GGUF en llama.cpp; NVFP4/MXFP8 y W4A16 en el repo padre |
| Inkling-2-Mini (base) | 26,07B totales (MoE) | no disponible | MMLU 76,6%; HumanEval 97,6%/98,2%; BFCL v4 79,5%; rechazo 91,0% | Apache 2.0 | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Inkling-2-Mini-uncensored (padre, NVFP4/MXFP8) | 26,07B totales (MoE) | no disponible | MMLU 77,3%; HumanEval 98,2%; BFCL v4 80,2% | Apache 2.0 | Hugging Face (`spellbreak/Inkling-2-Mini-uncensored`) |
| Inkling-2-Mini-uncensored-W4A16 | 26,07B totales (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face (`spellbreak/Inkling-2-Mini-uncensored-W4A16`) |

No se dispone en la información proporcionada de comparativas con modelos de otros desarrolladores de la misma categoría (MoE de ~26B con visión y tool calling).

## Limitaciones y advertencias

- Estado "uncensored / abliterated": el modelo reduce los rechazos del 91,0% al 6,32% en el conjunto held-out; esto implica que puede generar contenido que el modelo base bloquearía, con los riesgos de seguridad y cumplimiento que conlleva en producción.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual más allá de MMLU (77,3%); el modo de razonamiento apagado o `low` puede aumentar el riesgo en tareas de múltiples pasos.
- Idioma: la model card declara únicamente inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin censura traslada al operador la responsabilidad sobre el contenido generado y sobre las políticas de uso aceptable.
- Contexto: la ventana de 65.536 tokens se deduce de la configuración de ejemplo, no de una especificación formal del modelo; el rendimiento en el límite superior solo está validado con NIAH a 4k/16k (12/12).
- Hardware: Q8_0 requiere 25,9 GiB de VRAM más overhead de contexto; con `-ctk q8_0 -ctv q8_0` y 65.536 tokens el consumo adicional de KV cache no está cuantificado en la información disponible.
- Dependencia de `llama.cpp` mainline: las variantes `inkling2_loop`, DFlash 2 y DSpark requieren una versión de llama.cpp que las soporte; versiones antiguas no cargarán estos artefactos.
- Los drafters especulativos están entrenados específicamente sobre este checkpoint sin censura; su precisión (`draft_acc` de 31,29%-31,65%) no es extrapolable a otros modelos.
- El repositorio ocupa 314,9 GB por incluir todas las cuantizaciones y drafters; descargar solo los archivos necesarios.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Checkpoint padre sin censura: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Variante W4A16 INT4: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-W4A16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2 upstream: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Patrocinador: https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
