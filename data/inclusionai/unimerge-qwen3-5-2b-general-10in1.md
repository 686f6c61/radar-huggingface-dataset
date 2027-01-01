# inclusionAI/UniMerge-Qwen3.5-2B-General-10in1

## Resumen
UniMerge-Qwen3.5-2B-General-10in1 es un modelo multimodal de 2.000 millones de parámetros publicado por inclusionAI (vinculado a Ant Group) que fusiona diez especialistas open source entrenados sobre el mismo checkpoint base, Qwen/Qwen3.5-2B: cinco LLM de propósito general (matemáticas, razonamiento, código, SQL, instrucciones) y cinco MLLM orientados a OCR, parsing de documentos y GUI grounding. La fusión se realiza con CADS-Flow, una técnica de model merging que no requiere reentrenamiento ni añade sobrecoste de inferencia, y produce un único checkpoint en `bfloat16`.

El modelo cubre la modalidad image-text-to-text (entrada de imagen y texto, salida de texto) y está pensado para consolidar en un solo artefacto de 2B capacidades que normalmente exigirían desplegar varios modelos especializados. Según la model card, frente al base Qwen3.5-2B mejora GSM8K de 20,7 a 79,8, MATH-500 de 12,0 a 65,8, MMLU de 33,5 a 69,8 y MMMU de 36,0 a 48,6.

Su relevancia práctica reside en que ofrece, en un tamaño apto para GPU de consumo, un perfil equilibrado de razonamiento, código, OCR multilingüe (inglés, chino, tailandés y turco) y comprensión de documentos, con pesos GGUF oficiales ya publicados y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fusión de 10 especialistas mediante CADS-Flow |
| Parametros totales | 2B (según nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluación en régimen de 16K thinking, sin especificar la ventana máxima oficial) |
| Tipos de cuantizacion | BF16 (pesos completos en la raíz del repo), GGUF Q8_0 y Q4_K_M con `imatrix`, más `mmproj-F16.gguf` sin pérdida para la torre multimodal |
| Idiomas soportados | Inglés y chino (declarados); evaluación adicional de OCR en tailandés y turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 8,8 GB |
| Fecha de creación / actualización | 2026-12-22 / 2026-12-30 |

## Arquitectura y entrenamiento
El modelo es el resultado de una fusión de pesos, no de un entrenamiento adicional. Los diez expertos participantes derivan del mismo checkpoint base Qwen/Qwen3.5-2B y se combinan con CADS-Flow, el método descrito en el paper arXiv:2612.38977, que según la model card no añade coste de inferencia ni requiere reentrenamiento. Los expertos LLM son empero-ai/Qwen3.8-2B-Distill (matemáticas y razonamiento), allenai/tmax-2b (código), AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B (SQL y código), occ-ai/Qwen3.5-2B-Unloop (razonamiento general) y trl-lab/qwen3.5-2b-grpo-sqale (código e instrucciones, entrenado con GRPO). Los expertos MLLM son tencent/WePocketModel1.0-2B (GUI grounding y OCR), typhoon-ai/typhoon-ocr2-2b (OCR tailandés y de documentos), AminiTech/Soma-1X-lite (OCR de documentos), infly/Infinity-Parser2-Flash (parsing de documentos) y moganai/MoganOCR-TR (OCR en turco).

No se detallan en la información disponible los datos de entrenamiento de los expertos (número de tokens, composición de datasets, uso de RLHF o DPO). La referencia a GRPO procede del nombre del experto `qwen3.5-2b-grpo-sqale`. En cuanto a innovaciones, el propio mecanismo de fusión CADS-Flow es la contribución principal, y la model card menciona el uso de `imatrix` para generar las cuantizaciones GGUF.

## Capacidades
- Generación de texto, razonamiento matemático y de propósito general (MMLU, BBH, ARC-Challenge).
- Código y SQL, con evaluación en HumanEval+, LiveCodeBench e IFEval.
- Comprensión de imágenes (MMMU, MMBench-EN, HallusionBench).
- OCR y parsing de documentos en inglés, tailandés, turco y chino (ThaiOCRBench, TurkishOCR-Bench, olmOCR-Bench).
- GUI grounding mediante el experto WePocketModel1.0-2B (evaluado en ScreenSpot-Pro).
- Modo de razonamiento extendido mencionado como "16K thinking" en la model card; se evalúan MATH-500, GPQA-Diamond y LiveCodeBench en ese régimen.
- Multilingüismo limitado a inglés y chino de forma declarada, con capacidades de OCR adicionales en tailandés y turco.
- No se documenta explícitamente soporte de tool calling, function calling, agentes multi-paso o audio en la información disponible.

## Casos de uso
- Procesamiento de documentos en producción: el modelo puede extraer texto y estructura de PDFs escaneados y facturas gracias a la combinación de los expertos de OCR y parsing (typhoon-ocr2, Soma-1X-lite, Infinity-Parser2-Flash), con salidas evaluadas en olmOCR-Bench.
- OCR multilingüe en mercados de Asia y Europa: cubre inglés y chino de forma nativa, y tailandés y turco a través de los expertos fusionados, útil para digitalización de documentos en Tailandia o Turquía.
- Automatización de interfaces (GUI grounding): el experto WePocketModel1.0-2B permite localizar elementos de pantalla para agentes RPA o pruebas E2E, con el respaldo de evaluación en ScreenSpot-Pro.
- Asistente de consultas SQL: el experto qwen-3.5-sql-27B-Distill-2B permite generar y revisar consultas SQL en aplicaciones de BI o cuadros de mando.
- Generación y revisión de código en pipelines de CI/CD: los expertos tmax-2b y grpo-sqale aportan capacidades de HumanEval+ y IFEval adecuadas para completado de código y chequeos automatizados.
- Tutoría matemática o resolución de problemas: el aumento de GSM8K (20,7 → 79,8) y MATH-500 (12,0 → 65,8) lo hace apto para asistentes educativos con modo de razonamiento extendido.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B con GGUF oficiales Q4_K_M y Q8_0, puede ejecutarse en portátiles o servidores pequeños para inferencia multimodal local.
- Chat conversacional multilingüe: la model card incluye la etiqueta "conversational" y soporte inglés/chino para asistentes de atención al cliente.

## Benchmarks y rendimiento

| Categoría | Benchmark | Base (Qwen3.5-2B) | UniMerge | Δ vs Base |
|---|---|---:|---:|---:|
| General | MMMU | 36,00 | 48,56 | +12,56 |
| General | BBH | 37,78 | 42,96 | +5,18 |
| General | MMBench-EN | 82,30 | 85,80 | +3,50 |
| General | C-Eval | 54,09 | 57,21 | +3,12 |
| General | HallusionBench | 68,03 | 69,72 | +1,69 |
| General | ARC-Challenge | 80,46 | 81,57 | +1,11 |
| General | Common-8 Improved Avg (6 benchmarks) | 59,78 | 64,30 | +4,53 |
| LLM General | GSM8K | 20,70 | 79,76 | +59,06 |
| LLM General | MMLU | 33,47 | 69,82 | +36,35 |
| MLLM General | ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| MLLM General | TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| MLLM General | olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| 16K Thinking | MATH-500 | 12,00 | 65,80 | +53,80 |
| 16K Thinking | GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| 16K Thinking | LiveCodeBench | 1,71 | 15,43 | +13,72 |
| Specialist Improved Avg | 8 benchmarks | 28,39 | 57,74 | +29,36 |

No se proporcionan en la información disponible resultados de estos benchmarks para los modelos comparables elegidos en la sección siguiente.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4 GB en BF16 (2B × 2 bytes); alrededor de 2,2-2,5 GB en GGUF Q8_0; en torno a 1,3-1,6 GB en GGUF Q4_K_M (estimación basada en el tamaño del modelo; no verificada).
- GPU recomendadas: entra holgadamente en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; para despliegue en servidor puede usarse A10, L4, A100 o H100 sin necesidad de reparto multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los GGUF oficiales (`Q8_0`, `Q4_K_M` y `mmproj-F16.gguf`); también compatible con transformers dado que la librería declarada es transformers. No se especifican vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| UniMerge-Qwen3.5-2B-General-10in1 | 2B | No disponible | Apache 2.0 | Fusión de 10 especialistas, multimodal (imagen y texto) |
| Qwen/Qwen3.5-2B | 2B | No disponible | Licencia del modelo base (no verificada en la información disponible) | Checkpoint base; GSM8K 20,70, MMLU 33,47, MMMU 36,00 en la model card |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | No disponible | Apache 2.0 | Misma técnica CADS-Flow, mayor tamaño, no se aportan cifras en la información disponible |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8B | No disponible | Apache 2.0 | Variante pequeña de la misma familia, sin cifras en la información disponible |

## Limitaciones y advertencias
- La información sobre sesgos no está disponible en la model card. Al estar entrenado principalmente en inglés y chino, los sesgos culturales y lingüísticos de esos datos pueden persistir.
- Riesgo de alucinación inherente a los modelos de 2B; las mejoras de MMLU (69,82) y GPQA-Diamond (38,89) indican margen notable de error en tareas factuales y científicas.
- La ventana de contexto máxima no está documentada; el modelo se evalúa en "16K thinking" pero eso no garantiza la ventana máxima oficial.
- Idiomas declarados: inglés y chino. El OCR en tailandés y turco proviene de especialistas fusionados y puede degradarse fuera de los dominios de evaluación.
- La licencia es Apache 2.0, lo que permite uso comercial, pero conviene revisar las licencias de los diez modelos fusionados individualmente antes de producción, ya que algunos pueden tener condiciones distintas.
- La fusión de diez dominios puede diluir capacidades específicas (por ejemplo, HumanEval+ no se reporta directamente, solo LiveCodeBench).
- El recuento de parámetros no está verificado en la información proporcionada; debe confirmarse antes de planificar despliegues.
- No se documenta soporte de tool calling, agentes ni audio; no presuponer dichas capacidades.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
- Pesos GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Contacto: mailto:yelan.lj@antgroup.com, mailto:yanhong.sjtu@gmail.com
