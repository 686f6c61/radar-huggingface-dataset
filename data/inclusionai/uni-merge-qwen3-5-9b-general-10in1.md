# inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1 es un modelo multimodal (imagen-texto a texto) de 9.653.104.368 parámetros desarrollado por inclusionAI mediante la fusión de diez especialistas open source construidos sobre Qwen/Qwen3.5-9B: cinco LLM (código, matemáticas, razonamiento general, seguimiento de instrucciones) y cinco MLLM (GUI grounding, OCR, salida estructurada y razonamiento espacial). El resultado es un único modelo en `bfloat16` obtenido con CADS-Flow, sin reentrenamiento y sin sobrecoste de inferencia.

El interés del modelo reside en que consolida diez capacidades especializadas en un solo checkpoint Apache 2.0, con mejoras notables sobre la base en matemáticas, código y razonamiento: MATH-500 pasa de 51,2 a 87,4 (+36,2), GSM8K de 69,8 a 96,1 (+26,3), LiveCodeBench de 26,9 a 48,6 (+21,7) y MMLU de 67,2 a 86,5 (+19,3). Además mantiene las capacidades de visión del backbone, con mejoras en MMStar, MMMU, ScreenSpot-Pro, ZoomBench, olmOCR-Bench y HR-Bench-4K.

Es relevante para equipos que necesitan un VLM de 9B desplegable en una sola GPU, con soporte para OCR, agentes GUI, código, matemáticas y razonamiento con etiquetas think, bajo licencia permisiva y sin coste adicional de fusión en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM) Qwen3.5; fusión de 10 especialistas mediante CADS-Flow |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible (la evaluación de LiveCodeBench se realizó con ventana de 16K; el contexto máximo del modelo no consta en la ficha) |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint publicado está en bfloat16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers; pipeline image-text-to-text) |
| Tamaño del repositorio | 19,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un VLM de ~9,65B parámetros, y lleva a cabo una fusión de pesos de diez especialistas todos ellos fine-tuned desde el mismo checkpoint base. Los diez expertos son: ornith-ai/Ornith-1.5-9B (código y razonamiento), empero-ai/Qwen3.8-9B-Distill (matemáticas y razonamiento), ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), empero-ai/Qwythos-9B-v2 (razonamiento general), Tesslate/OmniCoder-9B (código), microsoft/Sico-GUI-9B (GUI grounding), Cloudflare/clairic-flash (salida estructurada), tencent/UI-Mate-9B (OCR y GUI grounding), inclusionAI/VISTA-9B (GUI grounding) e inclusionAI/ZoomGain-9B (razonamiento espacial).

La técnica de fusión es CADS-Flow, descrita en el paper arXiv:2612.38977, que no requiere reentrenamiento ni añade coste de inferencia. La model card reporta una retención del 101,62% en el grupo Common-8, una absorción del 108,81% en los benchmarks LLM generales y del 98,64% en los MLLM generales, con una absorción global de especialistas del 102,71%. El checkpoint resultante se sirve en bfloat16 y es compatible con el pipeline image-text-to-text de transformers (AutoModelForImageTextToText / AutoProcessor). La model card menciona además un modo de razonamiento con etiquetas think, evaluado con ventana de 16K en benchmarks como LiveCodeBench y MATH-500.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado mediante etiquetas think.
- Matemáticas de nivel competitivo (MATH-500: 87,4; GSM8K: 96,1) y razonamiento científico-lógico (GPQA-Diamond: 73,23; BBH: 53,19).
- Generación y resolución de código (LiveCodeBench: 48,57; mencionado HumanEval+ en la evaluación de la familia).
- Comprensión multimodal: clasificación y descripción de imágenes (MMStar: 70,80; MMBench-EN: 90,70; MMMU: 59,56; ARC-Challenge: 94,28).
- OCR de documentos (olmOCR-Bench: 52,40) y lectura de imágenes de alta resolución (HR-Bench-4K: 79,50).
- Grounding de interfaces gráficas y agentes GUI (ScreenSpot-Pro: 45,67).
- Razonamiento espacial y de detalle fino (ZoomBench: 52,49; vstar: 83,77).
- Salida estructurada y decisiones sobre documentación (Jev-Decisions: 61,00).
- Seguimiento de instrucciones verbosas (IFEval: 84,47).
- Multilingüe en inglés y chino.
- Compatible con el ecosistema transformers y con endpoints; soporte de tool calling y function calling no se documenta explícitamente en la ficha.

## Casos de uso

- Agente de automatización de escritorio: el modelo puede localizar elementos de interfaz en capturas de pantalla (ScreenSpot-Pro de 45,67 sobre ScreenSpot-Pro base de 41,75) y ejecutar clics/rellenado de formularios en pilas de GUI web y de escritorio; es adecuado por la fusión de diez especialistas centrados en GUI grounding.
- Procesado inteligente de documentos: extracción de texto y campos de PDFs e imágenes (olmOCR-Bench 52,40) combinada con salida estructurada (Jev-Decisions 61,00), útil en flujos jurídicos, facturación y digitalización de archivos.
- Tutoría y resolución de problemas matemáticos: la mejora de MATH-500 de 51,2 a 87,4 y GSM8K de 69,8 a 96,1 lo hace apto para asistentes de aprendizaje con explicaciones paso a paso en modo think.
- Asistente de programación en CI/CD: LiveCodeBench 48,57 sobre 26,86 base permite usar el modelo para revisión de código, generación de tests y explicaciones de parches en pipelines de integración, con un único servicio sirviendo tareas de código y de imagen.
- Análisis de imágenes médicas o técnicas de detalle fino: las mejoras en ZoomBench (+3,79), vstar (+2,09) y HR-Bench-4K (+6,88) favorecen tareas de inspección donde hay que ampliar regiones concretas de la imagen.
- Asistente de atención al cliente multimodal: acepta texto e imagen (capturas, comprobantes) y responde en inglés y chino, con más de 84 puntos en IFEval, lo que reduce el riesgo de incumplir instrucciones de formato.
- Evaluación comparativa rápida de modelos en entornos de investigación: al ser una fusión sin coste de inferencia adicional, sirve como línea base de 9B para medir el efecto de especialistas vs. un modelo base; los autores publican retención y absorción por categoría.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando la base Qwen/Qwen3.5-9B con el modelo fusionado:

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| Media Common-8 (7 benchmarks) | 74,53 | 75,86 | +1,32 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| MMLU | 67,23 | 86,53 | +19,30 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| MATH-500 (think 16K) | 51,20 | 87,40 | +36,20 |
| LiveCodeBench (think 16K) | 26,86 | 48,57 | +21,71 |
| GPQA-Diamond | 60,10 | 73,23 | +13,13 |
| Media Specialist (11 benchmarks) | 56,81 | 69,69 | +12,88 |

Retención y absorción reportadas por el autor: retención Common-8 del 101,62%, absorción LLM general del 108,81%, absorción MLLM general del 98,64% y absorción global del 102,71%.

## Requisitos de hardware

- En bfloat16 el modelo ocupa aproximadamente 19,3 GB de pesos; requiere VRAM ≥ 24 GB para inferencia en precisión completa con margen para activaciones y caché KV (p. ej. RTX 4090 24 GB, A6000 48 GB, L40S 48 GB, H100 80 GB, A100 80 GB). En GPU de 24 GB conviene emplear cuantización o reducir el tamaño de lote.
- Cuantizaciones de 8 bits y 4 bits (GPTQ/AWQ/GGUF Q4_K_M, Q5_K_M) no están publicadas por el autor; el checkpoint oficial es safetensors bfloat16. La ficha marca como no disponible la lista de cuantizaciones soportadas.
- En GPU consumer: RTX 4090 24 GB o RTX 3090 24 GB soportan el modelo en bfloat16 con lotes pequeños; tarjetas de 12-16 GB requieren cuantización de 4 bits con cuantizaciones generadas por terceros, no verificadas en esta ficha.
- Despliegue: transformers (AutoModelForImageTextToText + AutoProcessor, `device_map="auto"`), endpoints compatibles y servidores de inferencia con soporte de Qwen3.5; vLLM, llama.cpp, Ollama o TGI no están confirmados en la documentación del modelo. La ventana de evaluación con modo think es de 16K tokens.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 (este) | 9,65B | no disponible (evaluación think a 16K) | Apache 2.0 | Hugging Face, transformers | Fusión de 10 especialistas con multimodal incluida |
| Qwen/Qwen3.5-9B (base) | 9B (no disponible el decimal exacto) | no disponible | Apache 2.0 | Hugging Face | Referencia base del autor: peor en matemáticas, código y visión |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | no disponible | Apache 2.0 | Hugging Face | Variante de menor tamaño de la misma familia |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | Apache 2.0 | Hugging Face | Variante con 16 especialistas de dominio mixto |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está evaluado y no se garantiza paridad.
- Riesgo de alucinación en tareas de OCR y grounding de interfaz: aunque mejoran sobre la base, los valores absolutos de ScreenSpot-Pro (45,67) y olmOCR-Bench (52,40) no son equiparables a un modelo de producción específico; se recomienda verificación humana en flujos críticos.
- El modelo es una fusión de pesos sin reentrenamiento: puede degradar capacidades residuales de los especialistas en dominios no cubiertos por los diez expertos; la ficha no documenta evaluación de seguridad, sesgos ni toxicidad.
- No se detalla el tamaño de contexto nativo ni la configuración de cuantización oficial; las evaluaciones con think usan 16K, lo que puede sobreestimar ventanas nativas más cortas.
- La ficha no confirma soporte de tool calling, function calling ni de esquemas de agente multi-paso estandarizados; la disponibilidad de agentes GUI depende de pipelines externos.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia heredada de Qwen3.5-9B y de los nueve especialistas base en caso de redistribución.
- Los datos de benchmarks son reportados por el autor y no constan replicaciones independientes.
- El modelo es nuevo (publicado el 22-12-2026) con poca tracción (253 descargas, 8 likes); conviene validar el rendimiento en la carga concreta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio de herramientas Uni-merge: https://github.com/inclusionAI/Uni-merge
- Paper en arXiv: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes menores: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Contacto: mailto:yanhong.sjtu@gmail.com
- Especialistas participantes: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/empero-ai/Qwen3.8-9B-Distill, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, https://huggingface.co/empero-ai/Qwythos-9B-v2, https://huggingface.co/Tesslate/OmniCoder-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/Cloudflare/clairic-flash, https://huggingface.co/tencent/UI-Mate-9B, https://huggingface.co/inclusionAI/VISTA-9B, https://huggingface.co/inclusionAI/ZoomGain-9B
