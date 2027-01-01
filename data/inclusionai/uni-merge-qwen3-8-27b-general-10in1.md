# inclusionAI/Uni-Merge-Qwen3.8-27B-General-10in1

## Resumen
Uni-Merge-Qwen3.8-27B-General-10in1 es un modelo multimodal de 27.000 millones de parámetros publicado por inclusionAI (Ant Group) que fusiona diez especialistas open source —cinco LLM y cinco MLLM— construidos todos sobre Qwen/Qwen3.8-27B. El checkpoint resultante es un único modelo en bfloat16 que cubre razonamiento, matemáticas, código, agentes, uso de herramientas, OCR, grounding visual y GUI sin añadir coste de inferencia ni etapas de reentrenamiento.

La técnica empleada es TR-CalibFlow (Base-Anchored Trust-Region CalibFlow), un método de model merging anclado al modelo base que combina los pesos de los diez expertos preservando el rendimiento general del original. Según la model card, mejora 23 de 24 benchmarks evaluados y eleva la media global de precisión de 66,25 a 71,06 (+4,81 puntos), con una retención del 105,15 % en los benchmarks generales.

Es relevante porque demuestra una vía de bajo coste para consolidar capacidades dispersas en modelos especializados: en lugar de entrenar un modelo generalista desde cero, se fusionan checkpoints ya existentes bajo licencia Apache-2.0. El resultado es un VLM de 27B con contexto y arquitectura heredados de Qwen3.8-27B, distribuido en safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM/VLM) derivado de Qwen3.8-27B; detalles internos de capas y atención no disponibles |
| Parámetros totales | 27B (según denominación del modelo y modelos base) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 de referencia; GGUF disponible en el repositorio; ficheros imatrix incluidos |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 97,0 GB |
| Librería | transformers |

## Arquitectura y entrenamiento
El modelo no se ha entrenado desde cero: es el resultado de una fusión de pesos (model merging) de diez checkpoints completos en BF16, todos ellos ajustes o derivados de Qwen/Qwen3.8-27B. La técnica propuesta, TR-CalibFlow (Base-Anchored Trust-Region CalibFlow), introduce una región de confianza anclada al modelo base para combinar los expertos sin degradar las capacidades generales del original. No hay, por tanto, datos nuevos de entrenamiento ni etapa de RLHF/DPO en este checkpoint: las capacidades proceden íntegramente de los diez modelos fusionados.

Los diez especialistas son: nerkyor/Qwen3.8-27B-Coder390-EfficientThink-... (código y pensamiento eficiente), RadixArk/DaisyRose-27B (matemáticas con RL puro y alineamiento), tsinghua-sigs-robot-lab/VeriLoop-E2 (verificación SWE y terminal), BAAI/AREX-2 (ejecución de agentes de largo horizonte), agentionai/Signal-3.8-27B (razonamiento conciso y estilo), inclusionAI/LBS-27B (visión de alta resolución 4K/8K y GUI), inclusionAI/ZwZ2-27B-Qwen3.8, autotrust/AutoTrust-Decider-Pro-Vision-27B (decisión estructurada), Cloudflare/clairic y grafanalabs/o11y-1-flash (observabilidad). La fusión se realizó con la librería Uni-merge, publicada en GitHub, y el método se describe en el paper arXiv:2612.38977.

## Capacidades
- Generación de texto y razonamiento multimodal (entrada de imagen + texto).
- Razonamiento matemático avanzado: AIME-2026 (84,2) y MATH-500 (85,4).
- Generación y verificación de código: LiveCodeBench, HumanEval+ y tareas de terminal/CLI.
- Uso de herramientas y function calling multi-turno (BFCL-v3).
- Ejecución de agentes de largo horizonte (herencia del experto BAAI/AREX-2).
- Comprensión de documentos y OCR (olmOCR-Bench, DocVQA).
- Grounding visual y espacial (EmbSpatial, RefCOCO, ScreenSpot-Pro/v2).
- Interacción con interfaces gráficas (GUI grounding).
- Decisión estructurada y formateo controlado (Jev-Decisions, StyleTune-100).
- Capacidades multilingües en inglés, chino y otros idiomas.
- Modo de pensamiento: etiquetas think mencionadas en la model card (pensamiento eficiente y conciso).

## Casos de uso
- Atención al cliente multimodal: el modelo acepta imágenes de tickets, capturas de pantalla o documentos y mantiene conversaciones multi-turno con razonamiento; su contexto, aunque no especificado, hereda el de Qwen3.8-27B y permite diálogos complejos.
- Automatización de agentes de navegador/GUI: con las puntuaciones de ScreenSpot-Pro (59,7) y ScreenSpot-v2 (96,6), puede localizar elementos en pantallas y ejecutar acciones sobre aplicaciones.
- Procesado de documentos y OCR: con DocVQA (95,0) y olmOCR-Bench (47,9) es adecuado para extraer información de facturas, formularios o escaneos con alta resolución (experto LBS-27B para 4K/8K).
- Asistente de programación en producción: integrable en pipelines de CI/CD para revisión de código y generación con tool calling (HumanEval+ 90,2, LiveCodeBench 53,1).
- Automatización de terminal y CLI: Terminal-Bench-2.1 (9,5) y VeriLoop-E2 permiten tareas de shell con verificación de resultados.
- Razonamiento matemático y resolución de problemas científicos: GPQA-Diamond (72,2) y AIME-2026 (84,2) lo hacen apto para tutoría técnica y resolución de problemas STEM.
- Análisis de observabilidad/logs: el experto grafanalabs/o11y-1-flash lo orienta a tareas de monitorización y diagnóstico.
- Decisión estructurada en flujos de negocio: Jev-Decisions (64,4 / 68,8) para clasificación y enrutamiento de casos.

## Benchmarks y rendimiento

Evaluación bajo BF16 con vLLM y chat template oficial de Qwen3.8-27B:

| Benchmark | Base (Qwen3.8-27B) | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| HallusionBench | 70,6 | 78,1 | +7,5 |
| MMStar | 67,1 | 73,1 | +6,0 |
| MMMU | 66,8 | 71,0 | +4,2 |
| MMLU-Pro | 78,1 | 81,9 | +3,8 |
| IFEval | 85,2 | 87,8 | +2,6 |
| C-Eval | 86,3 | 88,7 | +2,4 |
| MMBench-EN | 90,0 | 91,5 | +1,5 |
| General Avg (7) | 77,73 | 81,73 | +4,00 |
| GPQA-Diamond | 48,0 | 72,2 | +24,2 |
| AIME-2026 | 67,5 | 84,2 | +16,7 |
| MATH-500 | 83,0 | 85,4 | +2,4 |
| LiveCodeBench | 38,9 | 53,1 | +14,2 |
| HumanEval+ | 89,6 | 90,2 | +0,6 |
| Terminal-Bench-2.1 (CLI) | 0,0 | 9,5 | +9,5 |
| BFCL-v3 Multi-Turn | 35,0 | 38,5 | +3,5 |
| EmbSpatial | 72,7 | 79,3 | +6,6 |
| olmOCR-Bench | 43,8 | 47,9 | +4,1 |
| DocVQA | 94,1 | 95,0 | +0,9 |
| Jev-Decisions (off) | 62,8 | 64,4 | +1,6 |
| Jev-Decisions (low) | 67,6 | 68,8 | +1,2 |
| StyleTune-100 | 97,2 | 98,2 | +1,0 |
| ScreenSpot-Pro | 59,0 | 59,7 | +0,7 |
| ScreenSpot-v2 | 96,1 | 96,6 | +0,5 |
| RefCOCO-val | 30,7 | 31,1 | +0,4 |
| Specialist Avg (16) | 61,62 | 67,13 | +5,51 |
| When2Call | 60,0 | 59,0 | -1,0 |
| Overall Avg (24) | 66,25 | 71,06 | +4,81 |

24 benchmarks evaluados; se mejoran 23 de 24 (la única regresión es When2Call). BFCL-v3 Multi-Turn promedia 4 suites (Base, MissFunc, MissParam, LongContext) con 800 episodios totales.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: ~54–60 GB (27B × 2 bytes más overhead). En GGUF Q4/Q5 se reduce aproximadamente a 15–20 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (2×A100 40 GB con reparto tensorial).
- Consumer GPU: en GGUF cuantizado (Q4_K_M) puede ejecutarse en una RTX 4090 (24 GB) con contexto moderado; en Q8 o BF16 no cabe en una sola tarjeta consumer.
- Opciones de despliegue: vLLM (referencia usada para benchmarks en BF16), transformers, llama.cpp/Ollama para GGUF, TGI si se genera el formato adecuado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.8-27B-General-10in1 | 27B | no disponible | Apache-2.0 | Avg 71,06 en 24 benchmarks | HF (safetensors, GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache-2.0 | Avg 66,25 en 24 benchmarks | HF |
| Especialistas individuales (p. ej. AREX-2, VeriLoop-E2) | 27B | no disponible | Apache-2.0 | Mejor en su dominio, peor en general | HF |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al propio base Qwen3.8-27B (+4,81 de media). No se dispone de datos comparativos con modelos externos en la información proporcionada.

## Limitaciones y advertencias
- Alucinación: como VLM de 27B, puede producir contenido no fiel en tareas abiertas; los benchmarks no eliminan este riesgo.
- Contexto: la longitud de contexto no está documentada en la información disponible; hay que verificarla en el config del repositorio antes de usarlo con documentos extensos.
- Idiomas: la model card declara en, zh y multilingüe; el rendimiento en otras lenguas no está medido específicamente.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los diez modelos fusionados (todos Apache-2.0 según la card).
- Una única regresión documentada (When2Call: 60,0 → 59,0), por lo que puede no ser óptimo en tareas de decisión de llamada de herramientas.
- El repositorio ocupa 97 GB entre safetensors y GGUF; planificar almacenamiento y ancho de banda de descarga.
- No se han publicado detalles de arquitectura interna, contexto ni hiperparámetros de la fusión en la información proporcionada; la reproducibilidad depende del paper y del toolkit Uni-merge.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.8-27B-General-10in1
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
