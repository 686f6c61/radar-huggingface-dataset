# AMAImediacom/Qwen3.5-9B-Uni-Merge-DomainMix-16in1-MLX-fp16

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal (imagen-texto a texto) de 9.653.104.368 parámetros obtenido mediante la fusión de 16 especialistas de código abierto, todos ellos ajustados a partir del mismo checkpoint base Qwen/Qwen3.5-9B. La fusión se realiza con el método CalibFlow (λ_gen=1,0, 2-Pass) y da como resultado un único modelo en `bfloat16` sin reentrenamiento ni sobrecoste de inferencia. El autor de esta publicación es AMAImediacom, que distribuye también una variante en formato MLX fp16.

El modelo agrupa diez expertos de propósito general y seis verticales, cubriendo dominios como OCR, agentes GUI, programación, matemáticas, razonamiento espacial, medicina, *embodied AI*, comercio electrónico y traducción multilingüe. La motivación es conseguir un único modelo pequeño que herede las capacidades de todos los especialistas en lugar de desplegar un conjunto de modelos separados.

Su relevancia radica en las mejoras declaradas frente al modelo base en tareas verticales: MATH-500 pasa de 51,20 a 81,00 (+29,80), GSM8K de 69,75 a 95,38 (+25,63) y MMLU de 67,23 a 84,63 (+17,40). La licencia es Apache 2.0 y el repositorio ocupa 19,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (campo `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No distribuida en este repo (pesos fp16/MLX fp16 publicados; el autor menciona cuantizaciones GGUF/MoE como trabajo aparte) |
| Idiomas soportados | En, zh y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); etiqueta MLX fp16 en el nombre del repo |

## Arquitectura y entrenamiento

El modelo es una fusión (model merging) de 16 especialistas derivados de Qwen/Qwen3.5-9B: Qwen/Qwen3.5-9B, ornith-ai/Ornith-1.5-9B, empero-ai/Qwen3.8-9B-Distill, ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, empero-ai/Qwythos-9B-v2, Tesslate/OmniCoder-9B, microsoft/Sico-GUI-9B, Cloudflare/clairic-flash, tencent/UI-Mate-9B, inclusionAI/VISTA-9B, inclusionAI/ZoomGain-9B, IndexTeam/Index-Translate-9B, FreedomIntelligence/HuatuoGPT-3-9B, McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1, adidukrembzuai/MedChain-R1-9B, Alibaba-DAMO-Academy/RynnBrain1.1-9B y tencent/WeMM-Ecom-9B. Todos parten del mismo checkpoint base.

La fusión emplea CalibFlow con λ_gen=1,0 y configuración de 2-Pass, técnica descrita en el artículo Uni-Merge (arXiv:2612.38977). No hay entrenamiento adicional ni aumento de latencia por arquitectura. El modelo base Qwen3.5-9B es de naturaleza multimodal imagen-texto, por lo que el modelo fusionado conserva esa capacidad además de las tareas textuales. No se dispone de detalles sobre la composición del dataset de fusión, ni sobre si el proceso incluyó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general (benchmarks BBH, MMLU, C-Eval).
- Razonamiento matemático (GSM8K, MATH-500).
- Generación de código y evaluación en LiveCodeBench.
- Comprensión multimodal imagen-texto: MMMU, MMStar, MMBench-EN.
- OCR (olmOCR-Bench) y agentes GUI (ScreenSpot-Pro, HR-Bench-4K, ZoomBench).
- Razonamiento espacial en *embodied AI* (EmbSpatial).
- Dominio médico (PathVQA) y comercio electrónico en chino (Chinese-EcomQA).
- Traducción multilingüe (FLORES-200, AfriMMLU).
- Modo de pensamiento (etiquetas think) declarado a través de los benchmarks de 16K Thinking.
- Idiomas: inglés, chino y multilingüe.

## Casos de uso

- Automatización de agentes GUI: el modelo ha sido fusionado con especialistas como Sico-GUI-9B y UI-Mate-9B, y evalúa ScreenSpot-Pro (46,87) y HR-Bench-4K (78,63), lo que permite usarlo en tareas de navegación visual de interfaz.
- OCR y digitalización documental: heredado del pipeline de olmOCR-Bench (50,40), apto para extracción de texto de imágenes y documentos.
- Asistente matemático y de razonamiento: con MATH-500 en 81,00 y GSM8K en 95,38 puede integrarse en tutoría automática o resolución de problemas paso a paso.
- Generación de código asistida: LiveCodeBench en 38,29 lo hace utilizable en revisión de código, generación de tests o completado en IDE.
- Traducción multilingüe: FLORES-200 en 62,13 y AfriMMLU en 50,00 habilitan pipelines de traducción para idiomas africanos y multilingües.
- Aplicaciones médicas y de salud: fusiona HuatuoGPT-3-9B y MedChain-R1-9B; útil en preguntas sobre patología visual (PathVQA).
- Comercio electrónico en chino: hereda WeMM-Ecom-9B y evalúa Chinese-EcomQA (77,46), adecuado para tareas de producto y atención al cliente.
- Robótica y *embodied AI*: con EmbSpatial en 81,60 es candidato para razonamiento espacial en escenarios robóticos de bajo presupuesto.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Δ |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,53 | +3,00 |
| MMMU | 57,78 | 60,33 | +2,55 |
| BBH | 52,44 | 53,78 | +1,34 |
| MMBench-EN | 89,90 | 90,60 | +0,70 |
| C-Eval | 77,27 | 77,86 | +0,59 |
| GSM8K | 69,75 | 95,38 | +25,63 |
| MMLU | 67,23 | 84,63 | +17,40 |
| AfriMMLU | 41,80 | 50,00 | +8,20 |
| FLORES-200 | 60,55 | 62,13 | +1,58 |
| Jev-Decisions | 55,40 | 66,50 | +11,10 |
| HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| ZoomBench | 48,70 | 51,66 | +2,96 |
| olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| EmbSpatial | 70,40 | 81,60 | +11,20 |
| Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| PathVQA | 36,90 | 37,30 | +0,40 |
| MATH-500 | 51,20 | 81,00 | +29,80 |
| LiveCodeBench | 26,86 | 38,29 | +11,43 |

Promedio mejorado en Common-8: 68,98 → 70,62 (+1,64). Promedio mejorado de los 14 benchmarks especialistas: 54,81 → 64,42 (+9,61).

## Requisitos de hardware

- VRAM estimada: pesos fp16 de ~9,65 B requieren aproximadamente 19,3 GB; con cuantización de 8 bits baja a ~9,7 GB y con 4 bits a ~4,8 GB.
- GPU recomendadas: A100 40/80 GB, H100, H200 o Blackwell para fp16 sin cuantizar. El autor indica que el trabajo con modelos de 9 B+ y búsquedas requiere GPU alquilada tipo H200/Blackwell.
- Consumer GPU: no cabe en fp16 en una RTX 3060 6 GB; con cuantización 4 bits podría caber en una RTX 4090 24 GB sin problema, y en consumer cards de 8-12 GB solo en cuantizaciones moderadas.
- Opciones de despliegue: transformers (formato original safetensors), MLX (variante fp16 publicada), y según el autor cuantizaciones GGUF/MSL con llama.cpp/Ollama y servidores vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | ~9,65 B | No disponible | Apache 2.0 | HF |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4 B | No disponible | Apache 2.0 | HF |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2 B | No disponible | Apache 2.0 | HF |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0,8 B | No disponible | Apache 2.0 | HF |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9 B | No disponible | Apache 2.0 | HF |

En rendimiento, UniMerge supera al base Qwen/Qwen3.5-9B en todos los benchmarks publicados (véase tabla anterior). Frente a sus hermanos de menor tamaño no hay cifras de comparación directa disponibles.

## Limitaciones y advertencias

- Model fusionado sin evaluación independiente; todos los números provienen del propio autor y del proyecto Uni-Merge.
- Riesgo de alucinación habitual en LLM de 9 B; en especial en dominios verticales con poca cobertura de entrenamiento.
- La longitud de contexto no está publicada, lo que limita el diseño de aplicaciones con contextos largos.
- Idiomas declarados solo en/zh/multilingüe; no hay garantía de rendimiento en castellano ni en otros idiomas.
- Aplicaciones médicas o de salud: no sustituye a un profesional sanitario; PathVQA con 37,30 es un valor bajo.
- Licencia Apache 2.0, que permite uso comercial; verificar siempre las licencias de los 16 especialistas base.
- El repo ocupa 19,3 GB; el despliegue en producción requiere planificar cuantización y VRAM.
- La existencia de requisitos para modelos de 9 B+ con H200/Blackwell implica que en local la inferencia será lenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImediacom/Qwen3.5-9B-Uni-Merge-DomainMix-16in1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Papel Uni-Merge (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Colección HF: https://huggingface.co/collections/inclusionAI/uni-merge
- Hermano 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Hermano 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Hermano 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Autor: https://www.amaimedia.com | https://x.com/AMAImediacom
- Telegram del autor: https://t.me/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
