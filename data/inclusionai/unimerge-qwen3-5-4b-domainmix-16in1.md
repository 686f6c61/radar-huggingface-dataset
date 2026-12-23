# inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-4B-DomainMix-16in1 es un checkpoint multimodal de 4B parámetros publicado por inclusionAI que fusiona 16 especialistas de código abierto (5 LLM generales, 5 MLLM generales, 3 LLM verticales y 3 MLLM verticales) derivados todos del mismo modelo base, Qwen/Qwen3.5-4B. La fusión se realiza mediante CADS-Flow, un método de model merging propietario del autor, y produce un único checkpoint en `bfloat16`.

El modelo resuelve un problema habitual en el despliegue de especialistas: mantener varias capacidades de dominio (OCR, extracción de documentos, grounding de GUI, razonamiento espacial, código, matemáticas, tool use, e-commerce, medicina, multilingüe) sin servir un modelo distinto por tarea. El resultado reporta una retención general del 110,62% sobre el base (Common-8) y una absorción global de especialistas del 98,35%, con mejora de +7,79 puntos porcentuales en razonamiento de 16K tokens en modo thinking.

Es relevante porque demuestra que la fusión de pesos sobre un backbone multimodal de 4B puede preservar capacidades especializadas de 16 modelos distintos en un único artefacto desplegable, con un tamaño de repo de 9,3 GB y compatibilidad con `transformers` y endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; detalles internos no disponibles |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor oficial; se evalúa razonamiento a 16K tokens en modo thinking |
| Tipos de cuantización | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | other |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusión de pesos (model merging) de 16 especialistas fine-tuneados desde el mismo checkpoint base, Qwen/Qwen3.5-4B. El método empleado es CADS-Flow, que combina calibración y flujo de pesos para integrar los expertos en un único checkpoint en `bfloat16` sin degradar las capacidades generales del base.

Los 16 especialistas se reparten en cuatro cuadrantes: LLM General (3D-Coder, Qwen3.8-4B-Distill, h2o-lightning-4b, NeoHorse-1, OCC-4B), MLLM General (OCRia-1, LightOnOCR-3-4B, NuExtract3, WePocketModel1.0-4B, ZoomGain-4B), LLM Vertical (crs-4b, AfriqueQwen3.5-4B-50Langs-Instruct-v1, S5-nano) y MLLM Vertical (MedChain-R1-4B, CaPtain-4B, WeMM-Ecom-4B). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), con evaluación específica a 16K tokens.
- Razonamiento matemático (GSM8K, MATH-500) y de código (HumanEval+, LiveCodeBench).
- Generación y razonamiento de código, incluido código 3D.
- Tool calling y function calling (absorción del especialista NeoHorse-1).
- Structured output / decisiones JSON (absorción de h2o-lightning-4b).
- Capacidades multimodales de visión: OCR de documentos, extracción estructurada de documentos, grounding de GUI, razonamiento espacial.
- Capacidades multilingües, con especial énfasis en inglés y chino y absorción de un especialista multilingüe de 50 idiomas.
- Dominios verticales: medicina (MedChain-R1-4B), e-commerce en chino (WeMM-Ecom-4B) y un vertical adicional (CaPtain-4B).
- Soporte de agentes y razonamiento multi-paso mediante el modo thinking y el uso de herramientas.

## Casos de uso

- Digitalización de documentos con OCR y extracción estructurada: el modelo integra OCRia-1, LightOnOCR-3-4B y NuExtract3, por lo que puede procesar imágenes de documentos y devolver texto o campos extraídos en una sola pasada, sin encadenar modelos.
- Automatización de interfaces gráficas (GUI agents): absorbe WePocketModel1.0-4B (ScreenSpot-Pro) y puede localizar elementos en capturas de pantalla para automatizar flujos de escritorio o web.
- Razonamiento espacial sobre imágenes: integra ZoomGain-4B (ZoomBench, vstar, HR-Bench-4K), útil en tareas de comprensión visual que requieren localizar y relacionar objetos.
- Asistentes de código en pipelines de CI/CD: el modelo conserva capacidades de HumanEval+ y LiveCodeBench (16K) y soporta tool calling, lo que permite integrarlo como agente que lee errores de build y propone parches.
- Atención al cliente en e-commerce con imágenes de producto: el especialista WeMM-Ecom-4B y la capacidad multilingüe permiten gestionar consultas que combinan texto e imagen de catálogo.
- Triage o soporte clínico asistido: la absorción de MedChain-R1-4B habilita respuestas de dominio médico, siempre con supervisión humana y sin uso como diagnóstico autónomo.
- Razonamiento matemático y structured output en pipelines de datos: Qwen3.8-4B-Distill y h2o-lightning-4b permiten resolver problemas numéricos y emitir JSON validable en un mismo modelo.
- Despliegue multilingüe en 50 idiomas: AfriqueQwen3.5-4B-50Langs-Instruct-v1 amplía la cobertura idiomática más allá de en/zh.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Métrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| General Retention (Common-8) | 68,95 | 74,09 | 110,62% (+5,14 pp) |
| LLM General Absorption (4 owners) | — | — | 94,11% |
| LLM Vertical Absorption (2 owners) | — | — | 106,71% |
| MLLM General Absorption (4 owners) | — | — | 94,77% |
| MLLM Vertical Absorption (2 owners) | — | — | 105,66% |
| Overall Specialist Absorption (12 owners) | — | — | 98,35% |
| 16K Thinking Reasoning (media de 3 benchmarks) | 46,50 | 54,30 | +7,79 pp |

Benchmarks incluidos en la evaluación: MMStar, MMMU, MMBench-EN, HallusionBench (MLLM); IFEval, C-Eval, ARC-Challenge, BBH (LLM); GPQA-Diamond (198), MATH-500 (500) y LiveCodeBench (175) en modo thinking con `max_tokens=16.384`.

Comparativa dentro de la familia Domain-Mix 16-in-1:

| Modelo | Base | Método | Common-8 Ret. | Overall Abs. | 16K 3-Bench Avg |
|---|---|---|---:|---:|---:|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | Qwen3.5-9B | CalibFlow (λ_gen=1.0, 2-Pass) | 101,15% | 99,33% | 59,63% |
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | Qwen3.5-4B | CADS-Flow | 110,62% | 98,35% | 54,30% |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | Qwen3.5-2B | ModuleFit | 105,48% | 91,47% | 30,91% |

## Requisitos de hardware

- Peso del repo: 9,3 GB en `bfloat16` (4.659.865.088 parámetros). En `fp16`/`bf16` la inferencia requiere aproximadamente 9,3 GB solo para pesos, más KV cache y overhead.
- En cuantización de 8 bits el peso ronda los 4,7 GB; en 4 bits, unos 2,4 GB (estimación basada en el tamaño de parámetros; no se publican cuantizaciones oficiales para este checkpoint).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para `bf16` con contexto largo. En consumer GPU cabe en RTX 4090 (24 GB) en `bf16` con margen, y en GPUs de 8-12 GB solo con cuantización 4/8 bits.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles, y presumiblemente vLLM/TGI para el backbone Qwen3.5; no se confirma soporte de llama.cpp/Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | 4,66B | no disponible (eval 16K) | other | Fusión de 16 especialistas multimodales | HF, inclusión AI |
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | no disponible | no disponible | other | Misma familia, base 9B | HF |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | no disponible | no disponible | other | Misma familia, base 2B | HF |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible | Base multimodal original | HF |

No se dispone de comparativas frente a modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan términos de uso comercial; es necesario revisar el archivo de licencia antes de producción.
- El modelo es una fusión de pesos, no un entrenamiento conjunto: la absorción de especialistas es del 98,35%, lo que implica una pérdida media de ~1,65% respecto al mejor experto en cada benchmark.
- Riesgo de alucinación inherente a modelos de 4B en tareas de dominio (médico, extracción documental); no se publican tasas de error específicas.
- La absorción en MLLM General (94,77%) y LLM General (94,11%) es inferior a la de verticales, por lo que el rendimiento en tareas generales puede degradarse ligeramente frente a especialistas individuales.
- Idiomas declarados: en, zh y multilingual; no hay evaluación por idioma publicada.
- No se especifican cuantizaciones oficiales ni contexto máximo oficial; el uso a 16K se limita a la evaluación de razonamiento en modo thinking.
- El checkpoint se publica en `bfloat16`; el despliegue en hardware sin soporte bf16 requiere conversión manual.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Colección UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
