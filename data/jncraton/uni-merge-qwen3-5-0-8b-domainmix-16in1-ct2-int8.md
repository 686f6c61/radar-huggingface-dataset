# jncraton/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-ct2-int8

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 es un checkpoint multimodal (image-text-to-text) de 0,8B parámetros obtenido por fusión de pesos de 16 especialistas derivados de Qwen/Qwen3.5-0.8B: 10 de propósito general (5 LLM y 5 MLLM) y 6 verticales de dominio (LLM y MLLM). Lo publica el usuario jncraton como conversión a formato CT2 int8 del modelo original de inclusionAI, y la técnica de fusión es ModuleFit (ajuste jerárquico de activaciones en FP64) descrita en el paper arXiv:2612.38977.

El problema que resuelve es la consolidación de capacidades dispersas: en lugar de desplegar un especialista por tarea (OCR, grounding de GUI, código, matemáticas, médico, comercio electrónico, multilingüe), la fusión integra todas ellas en un único checkpoint de 1,75 GB en bfloat16 sin reentrenamiento ni sobrecoste de inferencia. Frente al modelo base Qwen3.5-0.8B, la model card reporta incrementos notables: MMLU de 3,86 a 52,84, GSM8K de 0,00 a 48,98, ARC-Challenge de 43,43 a 66,30 y MMBench-EN de 62,70 a 80,20; además corrige el bucle del base en modo thinking, que no cerraba la etiqueta think.

Es relevante ahora porque demuestra que la fusión de modelos puede rescatar capacidades ausentes del base en un presupuesto de 0,8B parámetros, adecuado para enrutado local, periferia y prototipado multimodal con licencia Apache-2.0. La versión publicada aquí aplica cuantización int8 en CT2 (CTranslate2), lo que reduce el peso del repo a 0,8 GB, a costa de salir del ecosistema estándar de transformers para pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) basada en Qwen3.5-0.8B, fusionada con ModuleFit |
| Parametros totales | 0,8B (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se citan evaluaciones en modo thinking a 16K) |
| Tipos de cuantizacion | int8 (CT2), además de bfloat16 en el checkpoint original |
| Idiomas soportados | en, zh, fr, th y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | CT2 int8 (repo de 0,8 GB) |
| Libreria | transformers (tag declarado; el autor enlaza endpoints compatibles) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un VLM compacto de 0,8B parámetros con backbone Qwen3.5-0.8B, sobre el que se combinan pesos de 16 especialistas todos ellos fine-tune del mismo base y bajo Apache-2.0. Los especialistas cubren instrucciones y razonamiento (Unloop), agentes y SFT general (Apodex), uso de herramientas (BotPsy), código (Coder-Calude), matemáticas (Beaker-math), visión general y OCR (VisionPsy2), grounding de GUI (Holo-3.1), OCR documental (OvisOCR3), decisiones (Sage-Decision), razonamiento institucional (OneJev), embebidos/espacial (Luth-2), traducción africana (TranslatePsy), clínico (WSP-Clinical), OCR en tailandés (typhoon-ocr2), comercio electrónico chino (WeMM-Ecom) y escalado de juego (GameScaling).

La innovación técnica es ModuleFit: una fusión jerárquica que ajusta activaciones globales en FP64 por módulo, en lugar de promediar parámetros o mezclar tareas, y que según la model card no añade sobrecoste de inferencia ni requiere reentrenamiento. El autor aplica además una conversión CT2 int8 (CTranslate2) para reducir el repo a 0,8 GB, pensada para despliegues con memoria limitada; no se documenta el impacto exacto de esta cuantización en precisión.

## Capacidades

- Generación de texto, razonamiento multi-paso y modo thinking con cierre correcto de la etiqueta think.
- Matemáticas y razonamiento cuantitativo (GSM8K, MATH-500 en contexto de 16K).
- Código y QA general (Coder-Calude, LiveCodeBench).
- Visión general: VQA, MMMU, MMStar, HR-Bench-4K, vstar.
- OCR documental (OvisOCR3, olmOCR-Bench) y OCR en tailandés (ThaiOCRBench).
- Grounding de GUI y razonamiento espacial (Holo-3.1, ScreenSpot-Pro, ZoomBench).
- Comercio electrónico en chino (WeMM-Ecom, Chinese-EcomQA).
- Dominio médico (MedQA, MedMCQA) con el especialista clínico.
- Multilingüe: inglés, chino, francés, tailandés y capacidades africanas vía AfriMMLU.
- Soporte de tool calling y agentes indicado por los especialistas BotPsy y Apodex.

## Casos de uso

- Atención al cliente multilingüe en periferia: el modelo responde en en, zh, fr y th y combina visión para procesar capturas de pedidos; el tamaño de 0,8B lo permite en Edge/NPU.
- Digitalización de documentos: OCR documental más VQA sobre facturas y formularios con salida estructurada; el especialista OvisOCR3 fue fusionado específicamente para esto.
- Automatización de GUI y agentes visuales: grounding de elementos de pantalla y ejecución de instrucciones sobre aplicaciones de escritorio con ScreenSpot-Pro como referencia.
- Asistencia médica de primera línea: el especialista WSP-Clinical aporta capacidades de dominio que el base no tiene, útil para triaje o resumen de notas clínicas.
- Generación y revisión de código en pipelines CI/CD: con tool calling y matemáticas integradas, se puede usar para resolver pruebas unitarias pequeñas y cálculos de presupuesto de bucles.
- E-commerce en China: análisis de imágenes de productos y QA en chino con WeMM-Ecom.
- Robótica y espacios embebidos: razonamiento espacial (EmbSpatial, +7,6 de mejora sobre la base) para decidir rutas sencillas.
- Prototipos de traducción multilingüe: cobertura de tailandés y africanas sin añadir otro checkpoint.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 66,30 | +22,87 |
| MMBench-EN | 62,70 | 80,20 | +17,50 |
| MMMU | 22,33 | 37,78 | +15,45 |
| BBH | 31,26 | 38,37 | +7,11 |
| IFEval | 52,50 | 57,30 | +4,80 |
| C-Eval | 42,35 | 46,73 | +4,38 |
| MMStar | 50,20 | 51,93 | +1,73 |
| Common-8 Improved Avg | 43,54 | 54,09 | +10,55 |
| GSM8K | 0,00 | 48,98 | +48,98 |
| MMLU | 3,86 | 52,84 | +48,98 |
| AfriMMLU | 24,40 | 29,60 | +5,20 |
| MedQA | 38,65 | 41,95 | +3,30 |
| MedMCQA | 38,30 | 40,20 | +1,90 |
| Jev-Decisions | 35,00 | 37,20 | +2,20 |
| ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| EmbSpatial | 57,90 | 65,50 | +7,60 |
| ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| MATH-500 (16K) | 0,00 | 30,60 | +30,60 |
| LiveCodeBench | 0,00 | 6,29 | +6,29 |
| GPQA-Diamond | 0,00 | 4,04 | +4,04 |
| Specialist Improved Avg (13) | 23,60 | 36,48 | +12,88 |

Los resultados corresponden al checkpoint bfloat16 de inclusionAI; la versión CT2 int8 publicada por jncraton no tiene benchmarks propios documentados.

## Requisitos de hardware

- VRAM para inferencia: ~0,8 GB en int8 (CT2) y ~1,75 GB en bfloat16, más overhead de KV cache y procesador de imagen.
- GPU recomendadas: cualquier GPU con 4 GB o más; el modelo es apto para RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 (sobrada). En A100 y H100 se despliega en particiones múltiples.
- Cabe en GPU de consumo integrada: sí, en GPUs con 4 GB o más y en SoCs con NPU (Apple Silicon, Snapdragon).
- Opciones de despliegue: transformers (tag declarado), CTranslate2 (formato del repo), endpoints compatibles. No se documentan artefactos GGUF ni llama.cpp/Ollama para esta versión; vLLM y TGI no están confirmados para el formato CT2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (este) | 0,8B | no disponible | Apache-2.0 | Fusión 16-en-1 multimodal, arXiv:2612.38977 |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Apache-2.0 | Base; MMLU 3,86, GSM8K 0,00 (bucle en thinking) |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8B | no disponible | Apache-2.0 | Variante solo general, sin verticales |
| inclusionAI/Uni-Merge-Qwen3.5-2B / 4B / 9B | 2–9B | no disponible | Apache-2.0 | Misma técnica a mayor escala |

## Limitaciones y advertencias

- Las cifras reportadas son del checkpoint bfloat16 original; la cuantización CT2 int8 puede degradar ligeramente precisión en tareas sensibles como medical y OCR.
- El modelo hereda los sesgos de los 16 especialistas fusionados; no hay evaluación de sesgo documentada.
- Riesgo de alucinación presente, como en cualquier modelo de menos de 1B, especialmente en razonamiento multi-paso y contextos largos.
- Contexto declarado no disponible; el uso en modo thinking a 16K indica que puede consumir mucha memoria de KV en aplicaciones reales.
- LiveCodeBench 6,29 y GPQA-Diamond 4,04 son resultados muy bajos; no es fiable para código de producción complejo ni preguntas de posgrado.
- La versión CT2 int8 puede no ser compatible con herramientas que esperan safetensors; habrá que convertir o usar CTranslate2.
- ScreenSpot-Pro 18,72 indica que el grounding de GUI todavía requiere supervisión humana en tareas críticas.
- Licencia Apache-2.0 sin restricción comercial explícita, pero el uso médico exige revisión adicional por responsabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/jncraton/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variantes 2B/4B/9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Paper arXiv:2612.38977: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Repositorio GitHub Uni-merge: https://github.com/inclusionAI/Uni-merge
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Colección: https://huggingface.co/collections/inclusionAI/uni-merge
- Contacto: yanhong.sjtu@gmail.com
