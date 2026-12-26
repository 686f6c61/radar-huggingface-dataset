# inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-4B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 4,66 mil millones de parametros desarrollado por inclusionAI mediante la tecnica de fusion de modelos CADS-Flow. Parte de Qwen/Qwen3.5-4B como punto de partida y fusiona 16 especialistas open source derivados del mismo checkpoint base (10 generales y 6 verticales) en un unico modelo en bfloat16, sin reentrenamiento ni sobrecoste de inferencia.

El modelo resuelve un problema practico habitual: consolidar especializaciones dispersas (OCR de documentos, codigo, matematicas, razonamiento espacial, GUI grounding, medicina, comercio electronico, multilingue) en un solo artefacto de 4B desplegable. Los expertos fusionados incluyen variantes como LightOnOCR-3-4B, OCRia-1, NuExtract3, WePocketModel1.0-4B, ZoomGain-4B, crs-4b, AfriqueQwen3.5-4B-50Langs-Instruct-v1 y WeMM-Ecom-4B, entre otros.

Su relevancia actual radica en los incrementos reportados frente al modelo base en benchmarks clave: MATH-500 pasa de 50,4 a 79,0 (+28,6), MMLU de 57,0 a 83,0 (+26,0), GSM8K de 75,4 a 94,0 (+18,7) y MMMU de 40,4 a 56,3 (+15,9), todo dentro de un modelo de 4B con licencia abierta en el Hub y pipeline de image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B, resultante de fusion de modelos (CADS-Flow) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (etiqueta "16K Thinking" en benchmarks sugiere ventana de 16K) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal Qwen3.5-4B, con salida "image-text-to-text" (integrando un codificador visual en un MLLM), y el modelo publicado es el resultado de fusionar 16 especialistas derivados del mismo checkpoint base. La tecnicia de fusion es CADS-Flow, presentada en el paper arXiv:2612.38977 del proyecto Uni-merge, y produce un unico modelo en bfloat16. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF/DPO, ya que el modelo no se reentrena: es una fusion de checkpoints existentes.

Los 16 especialistas fusionados son: ccore/Qwen3.5-4B-3D-Coder (codigo y razonamiento 3D), empero-ai/Qwen3.8-4B-Distill (matematicas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada), TokenRhythm/NeoHorse-1-4B (tool use y codigo), occ-ai/OCC-4B (codigo), llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B (OCR de documentos), numind/NuExtract3 (extraccion de documentos), tencent/WePocketModel1.0-4B (GUI grounding y OCR), inclusionAI/ZoomGain-4B (razonamiento espacial), charcot-ai/crs-4b (medico-clinico), McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (lenguas africanas), maritaca-ai/S5-nano, adidukrembzuai/MedChain-R1-4B, YijiaFan/CaPtain-4B y tencent/WeMM-Ecom-4B (comercio electronico).

## Capacidades

- Generacion de texto y razonamiento multi-paso en tareas generales (MMLU, BBH, ARC-Challenge).
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y evaluacion en LiveCodeBench, con soporte de tool calling y uso de herramientas.
- Vision por computador y entendimiento de imagenes: MMMU, MMStar, MMBench-EN, HallusionBench.
- OCR de documentos y extraccion estructurada (olmOCR-Bench, HR-Bench-4K).
- GUI grounding y parsing de interfaces (ScreenSpot-Pro).
- Razonamiento espacial y de alta resolucion (ZoomBench, EmbSpatial, vstar).
- Conocimiento medico-clinico (MedMCQA, VQA-RAD).
- Capacidades multilingues, incluyendo lenguas africanas (AfriMMLU, BLUEX) y chino (C-Eval).
- Reconocimiento de entidades y decisiones estructuradas (Jev-Decisions, NuExtract3).
- Comercio electronico en chino (Chinese-EcomQA).
- Modo de razonamiento extendido con ventana de 16K ("16K Thinking", segun benchmarks).

## Casos de uso

- Atencion al cliente multimodal: atender conversaciones multi-turno que incluyen imagenes (capturas, tickets, formularios) gracias al pipeline image-text-to-text y al soporte multilingue del modelo.
- Automatizacion de back office con OCR: extraer datos de facturas, contratos y PDFs escaneados usando las capacidades heredadas de OCRia-1, LightOnOCR-3-4B y NuExtract3, con salida estructurada.
- Agente de automatizacion de GUI: reconocer pantallas y localizar elementos de interfaz (capacidad de WePocketModel1.0-4B) para RPA sobre aplicaciones web o de escritorio.
- Asistente de programacion en IDE: completado de codigo, generacion de tests y refactorizacion con soporte de tool calling, aprovechando los expertos 3D-Coder y OCC-4B.
- Analisis documental medico y clinico: clasificacion y extraccion sobre informes o cuestionarios, con la mejora en MedMCQA y VQA-RAD de crs-4b y MedChain-R1-4B.
- Atendimiento de e-commerce multilingue: responder preguntas de producto y extraer atributos combinando los datos de Chinese-EcomQA (WeMM-Ecom-4B) con idiomas adicionales.
- Razonamiento matematico y cientifico en asistente educativo: resolver problemas paso a paso, con ganancias sustanciales en MATH-500 y GSM8K.
- Razonamiento sobre documentos visuales de alta resolucion: analisis de planos, capturas o graficos con HR-Bench-4K y ZoomBench.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3.5-4B) | UniMerge | Delta |
|---|---:|---:|---:|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Common-8 Improved Avg (7 bench.) | 67,04 | 73,92 | +6,88 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |
| MATH-500 (16K) | 50,40 | 79,00 | +28,60 |
| LiveCodeBench (16K) | 28,00 | 30,86 | +2,86 |
| Specialist Improved Avg (15 bench.) | 58,53 | 67,03 | +8,50 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 9,5-10 GB solo para los pesos (4,66B x 2 bytes), mas KV cache y buffers; con cuantizacion 4-bit bajaria a unos 3-4 GB (aunque el autor no publica pesos cuantizados).
- GPU recomendadas: cualquier GPU con >= 12 GB para bfloat16 en FP16/BF16 sin cuantizar, o para cuantizacion 8/4 bits una RTX 3060/4060 o superiores.
- Cabe en GPU de consumo (RTX 3090/4090, RTX 4070 Ti, RTX 4080) en bfloat16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatible (etiqueta endpoints_compatible), y en principio vLLM, TGI o llama.cpp con conversion a GGUF, aunque el autor no las documenta explicitamente.
- Latencia y throughput estimados: no disponibles (no hay datos publicados en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | 4,66B | no disponible | other | Fusion de 16 especialistas sobre Qwen3.5-4B; pipeline image-text-to-text |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | segun Qwen | Modelo base del que parte la fusion; MMMU 40,44, MMLU 56,98 |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | other | Version mayor del mismo proyecto Uni-merge |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | other | Version menor, pensada para entornos mas restringidos |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0,8B | no disponible | other | Version sub-1B del mismo metodo |

## Limitaciones y advertencias

- Licencia "other": al ser una fusion de 16 checkpoints con licencias heterogeneas (el propio autor marca "other"), conviene revisar las condiciones de cada modelo base antes de uso comercial en produccion.
- La model card no detalla sesgos conocidos, pero al proceder de un modelo Qwen y de especialistas independientes, hereda los sesgos de sus fuentes.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los datos de HallusionBench (74,34 sobre 100) indican margen de mejora en tareas de fidelidad visual.
- Ventana de contexto oficial no publicada; la etiqueta "16K Thinking" solo alude a benchmarks de razonamiento de 16K, no a un limite contractual.
- Rendimiento en lenguas distintas de en, zh y multilingue generico no garantizado; AfriMMLU (44,00) y BLUEX (72,60) muestran margen amplio en lenguas africanas y portugues respectivamente.
- Mezclar 16 dominios distintos puede degradar tareas muy especificas sin fine-tuning posterior; MedMCQA apenas sube +0,30 puntos.
- El modelo es de 4,6B parametros: no es competitivo con modelos 30B-70B en tareas complejas de razonamiento o generacion de codigo de dificultad alta (LiveCodeBench 30,86).
- No se publican datos de cuantizacion oficial, ni de throughput/latencia, por lo que la planificacion de produccion debe medirse internamente.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Especialistas destacados: ccore/Qwen3.5-4B-3D-Coder, empero-ai/Qwen3.8-4B-Distill, h2oai/h2o-lightning-4b, TokenRhythm/NeoHorse-1-4B, occ-ai/OCC-4B, llamaindex/OCRia-1, lightonai/LightOnOCR-3-4B, numind/NuExtract3, tencent/WePocketModel1.0-4B, inclusionAI/ZoomGain-4B, charcot-ai/crs-4b, McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, maritaca-ai/S5-nano, adidukrembzuai/MedChain-R1-4B, YijiaFan/CaPtain-4B, tencent/WeMM-Ecom-4B.
