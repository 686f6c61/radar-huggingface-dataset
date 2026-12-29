# inclusionAI/UniMerge-Qwen3.5-9B-General-10in1

## Resumen

UniMerge-Qwen3.5-9B-General-10in1 es un modelo multimodal (image-text-to-text) de 9B parámetros publicado por inclusionAI el 22 de diciembre de 2026. Se construye mediante un merge de pesos, sin reentrenamiento, de diez especialistas de código abierto (cinco LLM generales y cinco MLLM generales) derivados del mismo checkpoint base, Qwen/Qwen3.5-9B. La técnica empleada es CADS-Flow, presentada en el paper arXiv:2612.38977 y acompañada del toolkit Uni-merge.

El objetivo es aunar en un único checkpoint capacidades que suelen requerir modelos separados: razonamiento matemático, generación de código, seguimiento de instrucciones, grounding de interfaces gráficas, OCR y salida estructurada. La ganancia declarada frente al base en benchmarks de especialista alcanza +36,2 en MATH-500 (51,20 → 87,40), +26,3 en GSM8K (69,75 → 96,06), +21,7 en LiveCodeBench (26,86 → 48,57) y +19,3 en MMLU (67,23 → 86,53), con una mejora media de +12,88 en 11 benchmarks de especialista.

Resulta relevante porque demuestra que el model merging multimodal puede ser competitivo frente al fine-tuning o al mixture-of-experts en modelos de 9B, manteniendo pesos en bfloat16 y disponibilidad oficial en GGUF (Q8_0, Q4_K_M más mmproj-F16), con licencia Apache 2.0 y soporte de inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; fusión por merge CADS-Flow |
| Parametros totales | ~9B (designación comercial; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 (pesos raíz); GGUF Q8_0, Q4_K_M, mmproj-F16 (imatrix) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo no entrena desde cero: aplica un merge de diez especialistas fine-tuned sobre Qwen/Qwen3.5-9B usando CADS-Flow, un método del que no se detalla en la información disponible su formulación matemática ni sus hiperparámetros. Los diez expertos son: ornith-ai/Ornith-1.5-9B (código y razonamiento), empero-ai/Qwen3.8-9B-Distill (matemáticas y razonamiento), ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), empero-ai/Qwythos-9B-v2 (razonamiento general), Tesslate/OmniCoder-9B (código), microsoft/Sico-GUI-9B (GUI grounding), Cloudflare/clairic-flash (salida estructurada), tencent/UI-Mate-9B (OCR y GUI grounding) e inclusionAI/VISTA-9B y inclusionAI/ZoomGain-9B (multimodales generales).

Un dato relevante es el uso de un especialista con etiquetas think para tareas de razonamiento y de 16K de contexto efectivo en las evaluaciones de MATH-500, LiveCodeBench y GPQA-Diamond dentro del apartado "16K Thinking". No se reportan datos sobre composición del dataset de entrenamiento, número de tokens, ni el uso de RLHF o DPO, más allá del nombre del experto ConnorYU que referencia GRPO. La fusión no añade sobrecarga de inferencia ni parámetros extra respecto al checkpoint base.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, con salida textual.
- Razonamiento matemático fuerte: MATH-500 de 87,40 y GSM8K de 96,06 frente a ~51 y ~70 del base.
- Generación y razonamiento sobre código: LiveCodeBench 48,57 y HumanEval+ dentro del promedio de especialistas (+12,88).
- Seguimiento de instrucciones: IFEval 84,47 sobre el base de 82,62.
- Comprensión visual general: MMMU 59,56, MMBench-EN 90,70, MMStar 70,80, HR-Bench-4K 79,50 y vstar 83,77.
- OCR sobre documentos e interfaces: olmOCR-Bench 52,40.
- Grounding de interfaces gráficas y agentes GUI: ScreenSpot-Pro 45,67, Jev-Decisions 61,00 y ZoomBench 52,49.
- Razonamiento científico en modo think: GPQA-Diamond 73,23.
- Soporte multilingüe limitado a inglés y chino.
- No se declara explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Automatización de atención al cliente en inglés o chino: el modelo combina seguimiento de instrucciones (IFEval 84,47) y comprensión multimodal, útil para conversaciones con capturas de pantalla o documentos adjuntos.
- Agentes GUI para escritorio y web: el rendimiento en ScreenSpot-Pro (45,67) y Jev-Decisions (61,00) permite integrarlo como motor de grounding en pipelines de automatización de interfaces.
- Procesamiento OCR de facturas y documentos escaneados: olmOCR-Bench 52,40 lo habilita como extracción gratuita y autoalojable dentro de flujos de archivo.
- Extracción con salida estructurada: la procedencia del experto Cloudflare/clairic-flash (Structured Output) lo hace adecuado para generar JSON validado en backends de datos.
- Generación y revisión de código en CI/CD: LiveCodeBench 48,57 y el origen OmniCoder lo sitúan como opción para asistentes de parcheo y revisión dentro de pipelines internos.
- Tutoría matemática y resolución de problemas: MATH-500 87,40 y GSM8K 96,06 permiten usarlo como explicador paso a paso en entornos educativos.
- Razonamiento científico asistido: GPQA-Diamond 73,23 con etiquetas think orienta su uso en QA técnico con trazabilidad de razonamiento.
- Despliegue en local: las builds GGUF Q4_K_M y Q8_0 con mmproj-F16 permiten correr el modelo en equipos de consumo para prototipos de visión-lenguaje.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| Common-8 improved avg | 74,53 | 75,86 | +1,32 |
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| MMLU | 67,23 | 86,53 | +19,30 |
| MATH-500 (16K think) | 51,20 | 87,40 | +36,20 |
| LiveCodeBench (16K think) | 26,86 | 48,57 | +21,71 |
| GPQA-Diamond (16K think) | 60,10 | 73,23 | +13,13 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| Specialist avg (11 benchmarks) | 56,81 | 69,69 | +12,88 |

No se mencionan comparativas frente a otros modelos en los benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada (aproximada, según tamaño del repo de 36,6 GB y cuantizaciones disponibles): BF16 en torno a 18-20 GB; Q8_0 en torno a 10-11 GB; Q4_K_M en torno a 6-7 GB más el mmproj-F16 para la torre de visión.
- GPU de centro de datos: A100 40/80 GB, H100, L40S o A10G sobran para BF16 y Q8.
- GPU de consumo: RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080/5080 (16 GB) pueden cargar Q8_0 o Q4_K_M; en 8-12 GB conviene Q4_K_M en llama.cpp con offload parcial o cuantizaciones más agresivas.
- Despliegue: transformers para inferencia de referencia; llama.cpp, Ollama y LM Studio vía las builds GGUF incluidas; vLLM y TGI si se preparan los pesos correspondientes, aunque no se confirman explícitamente en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 | ~9B | No disponible | Multimodal merge (VLM + LLM) | Apache 2.0 | HF, GGUF |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Multimodal | Apache 2.0 | HF |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9B | No disponible | Merge multimodal de 16 especialistas de dominio | Apache 2.0 | HF |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | ~4B | No disponible | Merge multimodal | Apache 2.0 | HF |

La información disponible no permite comparar frente a referencias externas como Gemma 3 12B, Qwen2.5-VL-7B o InternVL3; solo se dispone del base y de los demás tamaños y variantes de la propia colección Uni-Merge.

## Limitaciones y advertencias

- Cobertura idiomática limitada a inglés y chino; no se garantiza calidad en español ni en otros idiomas.
- El proceso de merge no está detallado en la información proporcionada; su reproducibilidad depende del paper arXiv:2612.38977 y del toolkit Uni-merge.
- Riesgo de alucinación habitual en modelos de 9B; sin RLHF documentado, conviene validar salidas críticas.
- No se reporta soporte explícito de tool calling/function calling ni de agentes multi-paso, aunque el rendimiento en benchmarks de GUI sugiera capacidades en esa dirección.
- La longitud de contexto no se declara; los benchmarks "16K Thinking" sugieren soporte al menos en ese rango, pero no se confirma oficialmente.
- Licencia Apache 2.0 permite uso comercial, hotsting y redistribución; deben mantenerse las atribuciones al proyecto y a los especialistas originales.
- El tamaño del repo (36,6 GB) refleja el conjunto completo de pesos y GGUF; descargar solo la carpeta gguf/ o solo los safetensors si se necesita menos espacio.
- Los benchmarks publicados son del autor; no se ha verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
- GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1/tree/main/gguf
- Proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- Paper PDF: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Expertos: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/empero-ai/Qwen3.8-9B-Distill, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, https://huggingface.co/empero-ai/Qwythos-9B-v2, https://huggingface.co/Tesslate/OmniCoder-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/Cloudflare/clairic-flash, https://huggingface.co/tencent/UI-Mate-9B, https://huggingface.co/inclusionAI/VISTA-9B
- Contacto: yanhong.sjtu@gmail.com
