# inclusionAI/UniMerge-Qwen3.5-9B-General-10in1

## Resumen

UniMerge-Qwen3.5-9B-General-10in1 es un modelo multimodal (image-text-to-text) desarrollado por inclusionAI que fusiona diez especialistas de código abierto —cinco LLM y cinco MLLM— construidos sobre Qwen/Qwen3.5-9B en un único modelo en bfloat16. La fusión se realiza con CADS-Flow, una técnica de model merging que no requiere reentrenamiento ni añade sobrecoste de inferencia.

El modelo resuelve el problema de tener que elegir entre múltiples especializaciones (matemáticas, código, instrucciones, OCR, GUI grounding, razonamiento espacial) en un único checkpoint de 9.653.104.368 parámetros (9B nominales). Frente al modelo base, las ganancias declaradas son notables en MATH-500 (51,2 → 87,4), GSM8K (69,8 → 96,1), LiveCodeBench (26,9 → 48,6) y MMLU (67,2 → 86,5), con una absorción global de especialistas del 102,71% y una retención del 101,62% en el grupo Common-8.

Su relevancia radica en que demuestra que el model merging multimodal puede consolidar diez expertos en un solo checkpoint sin degradar el rendimiento general, reduciendo el coste operativo de desplegar varios modelos especializados. La longitud de contexto no está declarada en la información disponible, si bien se documentan evaluaciones de razonamiento a 16K en los benchmarks de pensamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fusionada mediante CADS-Flow |
| Parámetros totales | 9.653.104.368 (9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (benchmarks de razonamiento evaluados a 16K) |
| Tipos de cuantización | bfloat16 (checkpoint publicado); cuantizaciones GGUF/AWQ/GPTQ no disponibles en la información |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de la fusión de diez modelos especializados, todos ellos fine-tunes del mismo checkpoint base Qwen/Qwen3.5-9B, por lo que comparten arquitectura y tokenizador. La técnica empleada es CADS-Flow (descrita en el paper arXiv:2612.38977), un método de model merging que combina los pesos de los expertos sin realizar entrenamiento adicional y sin añadir coste de inferencia respecto a un modelo de 9B. El checkpoint resultante se publica en bfloat16 y se carga con `AutoModelForImageTextToText` de transformers.

Los diez expertos fusionados son: ornith-ai/Ornith-1.5-9B (código y razonamiento), empero-ai/Qwen3.8-9B-Distill (matemáticas y razonamiento), ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), empero-ai/Qwythos-9B-v2 (razonamiento general), Tesslate/OmniCoder-9B (código), microsoft/Sico-GUI-9B (GUI grounding), Cloudflare/clairic-flash (salida estructurada), tencent/UI-Mate-9B (OCR y GUI grounding), inclusionAI/VISTA-9B (GUI grounding) e inclusionAI/ZoomGain-9B (razonamiento espacial). No se documentan datos de entrenamiento propios (tokens, composición del dataset, RLHF/DPO) porque no hubo entrenamiento en el proceso de fusión.

## Capacidades

- Generación de texto multimodal imagen-texto (pipeline image-text-to-text) en inglés y chino.
- Razonamiento matemático avanzado: MATH-500 con 87,4 puntos tras la fusión.
- Razonamiento general y conocimiento: MMLU con 86,53, BBH con 53,19, ARC-Challenge con 94,28.
- Generación de código y programación competitiva: LiveCodeBench con 48,57 a 16K.
- Seguimiento de instrucciones: IFEval con 84,47.
- Percepción visual general: MMStar con 70,80, MMMU con 59,56, MMBench-EN con 90,70.
- OCR y comprensión de documentos: olmOCR-Bench con 52,40.
- Grounding de interfaces gráficas (GUI agent): ScreenSpot-Pro con 45,67.
- Razonamiento espacial y de alta resolución: ZoomBench con 52,49, HR-Bench-4K con 79,50, vstar con 83,77.
- Salida estructurada: Jev-Decisions con 61,00.
- Capacidades de razonamiento con etiquetas think (heredadas de los expertos de la familia Qwen3.5).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Automatización de agentes GUI: el modelo incorpora cinco expertos de GUI grounding y OCR, lo que permite interpretar capturas de pantalla y localizar elementos de interfaz (ScreenSpot-Pro 45,67) para agentes que operan aplicaciones de escritorio o web.
- Digitalización y extracción de documentos: con olmOCR-Bench a 52,40 puede procesar documentos escaneados y extraer texto estructurado en colaboración con el experto de salida estructurada (Jev-Decisions 61,00).
- Asistencia en programación en producción: LiveCodeBench 48,57 a 16K lo sitúa como candidato para generación y revisión de código en pipelines de CI/CD, cubriendo pruebas unitarias y análisis de errores.
- Tutoría matemática y resolución de problemas: MATH-500 87,4 y GSM8K 96,06 son cifras competitivas para un modelo de 9B, adecuadas para aplicaciones educativas de resolución de ejercicios paso a paso.
- Análisis de imágenes de alta resolución: HR-Bench-4K 79,50 y ZoomBench 52,49 permiten inspeccionar detalles finos en fotografías, diagramas técnicos o mapas mediante razonamiento espacial.
- Asistentes conversacionales multilingües (en/zh): IFEval 84,47 indica una adherencia fiable a instrucciones complejas en un chatbot de atención al cliente multilingüe.
- Evaluación de modelos y ablaciones: como caso de investigación, el checkpoint sirve para reproducir los resultados de CADS-Flow frente al modelo base y a cada especialista individual.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3.5-9B) | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| MMLU | 67,23 | 86,53 | +19,30 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| MATH-500 (16K thinking) | 51,20 | 87,40 | +36,20 |
| LiveCodeBench (16K thinking) | 26,86 | 48,57 | +21,71 |
| GPQA-Diamond (16K thinking) | 60,10 | 73,23 | +13,13 |

Resumen agregado: Common-8 Retention 101,62% (74,50 → 75,60); absorción LLM General 108,81%; absorción MLLM General 98,64%; absorción global de especialistas 102,71%.

## Requisitos de hardware

- VRAM aproximada en bfloat16 (2 bytes/parámetro): ~19,3 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 19,3 GB en disco.
- En cuantización de 8 bits (~9,7 GB) o 4 bits (~5 GB) cabría en GPUs de consumo, aunque los autores no publican recetas de cuantización para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bfloat16; RTX 4090 (24 GB) es el mínimo marginal en bfloat16 con overhead reducido.
- Cabe en GPU de consumo en cuantizaciones de 8/4 bits (RTX 3090, RTX 4090, RTX 5090), sujeto a verificar compatibilidad de la arquitectura Qwen3.5 con los backends.
- Opciones de despliegue: transformers (AutoModelForImageTextToText, tal como indica la model card). vLLM, llama.cpp, Ollama y TGI no están confirmados explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| UniMerge-Qwen3.5-9B-General-10in1 | 9,65B (9B) | no disponible (eval. 16K) | Apache-2.0 | Fusión multimodal 10-en-1, en/zh |
| Qwen/Qwen3.5-9B (base) | 9B nominales | no disponible | Apache-2.0 (herencia) | Rinde peor en MATH-500 (51,2), GSM8K (69,8), LiveCodeBench (26,9) |
| Ornith-1.5-9B | 9B nominales | no disponible | no disponible | Experto LLM en código y razonamiento, uno de los 10 fusionados |
| OmniCoder-9B | 9B nominales | no disponible | no disponible | Especialista en código, no multimodal |

El modelo supera al base Qwen3.5-9B en los 18 benchmarks reportados, con ganancias de hasta +36,2 puntos en MATH-500, mientras conserva el 101,62% del rendimiento general. Frente a los especialistas individuales, agrega sus capacidades con una absorción media del 102,71% (por encima del 100%).

## Limitaciones y advertencias

- Solo se documenta soporte para inglés y chino; el rendimiento en castellano no está verificado.
- La longitud de contexto máxima no está declarada explícitamente; los benchmarks de razonamiento se midieron a 16K, sin garantía de contextos más largos.
- Riesgo de alucinación no cuantificado; los benchmarks reportados no incluyen métricas de calibración ni de veracidad factual (p. ej., TrueQA, SimpleQA).
- Al ser una fusión de especialistas, el rendimiento puede degradarse en dominios ajenos a los diez expertos fusionados; la absorción MLLM General fue del 98,64%, ligeramente por debajo del 100%, lo que indica una pequeña pérdida frente a los especialistas originales.
- No se publican recetas de cuantización certificadas (GGUF, AWQ, GPTQ) para este checkpoint, por lo que el despliegue cuantizado es responsabilidad del usuario.
- El soporte de tool calling, agentes multi-paso y despliegue en vLLM/llama.cpp no está confirmado en la información proporcionada; validar antes de integrar en producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar igualmente las licencias de los diez modelos base para confirmar compatibilidad de obligaciones.
- El checkpoint tiene ~2 días de antigüedad en el momento de la consulta (creado el 22 de diciembre de 2026, actualizado el 24 de diciembre de 2026), con 253 descargas y 8 likes: ecosistema de validación todavía incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
- Proyecto: https://www.inclusion-ai.org/Uni-merge/
- GitHub (toolkit): https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes UniMerge-Qwen3.5:
  - 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
  - 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
  - 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante DomainMix 16-en-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Expertos fusionados:
  - https://huggingface.co/ornith-ai/Ornith-1.5-9B
  - https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
  - https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200
  - https://huggingface.co/empero-ai/Qwythos-9B-v2
  - https://huggingface.co/Tesslate/OmniCoder-9B
  - https://huggingface.co/microsoft/Sico-GUI-9B
  - https://huggingface.co/Cloudflare/clairic-flash
  - https://huggingface.co/tencent/UI-Mate-9B
  - https://huggingface.co/inclusionAI/VISTA-9B
  - https://huggingface.co/inclusionAI/ZoomGain-9B
