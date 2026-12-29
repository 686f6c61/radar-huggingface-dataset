# inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1

## Resumen
Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal de 9B parámetros desarrollado por inclusionAI (organización fundada por Ant Group) que fusiona 16 especialistas open source derivados de Qwen/Qwen3.5-9B en un único checkpoint en bfloat16. La fusión se realiza mediante la metodología CalibFlow (λ_gen=1.0, 2-Pass), sin reentrenamiento y sin sobrecoste de inferencia respecto al modelo base. El resultado cubre simultáneamente dominios generales y verticales: razonamiento, matemáticas, código, traducción multilingüe, OCR, agentes GUI, razonamiento espacial, medicina y comercio electrónico.

El problema que resuelve es la fragmentación de especialistas: en lugar de desplegar 16 checkpoints distintos de 9B (con su coste de almacenamiento y selección de experto en producción), se obtiene un solo modelo de 9B que integra las capacidades de todos ellos. Según la model card, las ganancias sobre el modelo base son notables: MATH-500 pasa de 51,2 a 81,0 (+29,8), GSM8K de 69,8 a 95,4 (+25,6), MMLU de 67,2 a 84,6 (+17,4) y LiveCodeBench de 26,9 a 38,3 (+11,4).

Es relevante ahora por su licencia Apache 2.0, la disponibilidad de pesos BF16 y GGUF oficiales (Q8_0, Q4_K_M y mmproj-F16) con matriz imatrix, y su pipeline image-text-to-text, lo que permite desplegarlo tanto en vLLM o transformers como en llama.cpp, Ollama y LM Studio en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen3.5-9B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se mencionan evaluaciones "16K Thinking" en benchmarks, sin especificar la ventana maxima) |
| Tipos de cuantizacion | BF16 (raiz), GGUF con imatrix: Q8_0, Q4_K_M, mmproj-F16 |
| Idiomas soportados | en, zh y multilingue (FLORES-200 evaluado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo es el resultado de una fusión de modelos (model merging) de 16 especialistas todos ellos afinados desde el mismo checkpoint base, Qwen/Qwen3.5-9B. La técnica empleada se denomina CalibFlow, con λ_gen=1.0 y 2-Pass, descrita en el paper arXiv:2612.38977. La model card indica explícitamente que la fusión se hace sin reentrenamiento y sin incurrir en sobrecoste de inferencia: el modelo resultante es un único checkpoint bfloat16 con el mismo coste computacional que el base.

Los 16 especialistas se reparten en 10 de carácter general (Ornith-1.5-9B para código y razonamiento, Qwen3.8-9B-Distill para matemáticas, Qwen3.5-9B-GRPO-ifeval para seguimiento de instrucciones, Qwythos-9B-v2 para razonamiento general, OmniCoder-9B para código, entre otros) y 6 verticales (Sico-GUI-9B y UI-Mate-9B para agentes GUI, VISTA-9B para razonamiento espacial, HuatuoGPT-3-9B y MedChain-R1-9B para medicina, WeMM-Ecom-9B para comercio electrónico, Index-Translate-9B para traducción y AfriqueQwen3.5-9B para multilingüismo africano). La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO en el proceso de fusión, aunque varios de los especialistas de origen (por ejemplo, el GRPO-ifeval) proceden de entrenamiento con refuerzo.

## Capacidades
- Generación de texto y razonamiento general en inglés y chino, con evaluación en BBH, MMLU y C-Eval.
- Resolución de problemas matemáticos (MATH-500, GSM8K) y código (LiveCodeBench, HumanEval+).
- Razonamiento multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- OCR y comprensión de documentos (olmOCR-Bench evaluado).
- Interacción con interfaces gráficas: ScreenSpot-Pro y tareas de agente GUI.
- Razonamiento espacial (EmbSpatial) y tareas de percepción de alta resolución (HR-Bench-4K, ZoomBench).
- Dominio médico y sanitario (PathVQA), comercio electrónico en chino (Chinese-EcomQA) y toma de decisiones financieras (Jev-Decisions).
- Traducción multilingüe evaluada en FLORES-200 y cobertura de lenguas africanas (AfriMMLU).
- Seguimiento de instrucciones (IFEval) y modo de razonamiento extendido, con ajustes de etiquetas think.
- No se detalla soporte explícito de tool calling ni de function calling en la información proporcionada.

## Casos de uso
- Automatización de atención al cliente multilingüe: el modelo combina capacidad conversacional en inglés y chino con resultados sólidos en MMLU (84,6) y GSM8K (95,4), por lo que puede gestionar consultas con cálculos sencillos y respuestas en distintos idiomas sin cambiar de checkpoint.
- Agentes que operan interfaces gráficas: gracias a las mejoras en ScreenSpot-Pro (+5,12) y la fusión de Sico-GUI-9B y UI-Mate-9B, el modelo es adecuado para agentes RPA que localizan y pulsan elementos de pantalla a partir de capturas.
- Extracción y comprensión de documentos escaneados: con olmOCR-Bench y HR-Bench-4K evaluados, se puede usar en pipelines de digitalización documental que requieren leer texto de imágenes de alta resolución.
- Asistente de programación integrado en CI/CD: las mejoras en LiveCodeBench (+11,43) y la presencia de OmniCoder-9B y Ornith-1.5-9B permiten generar y revisar código en un modelo único de 9B para entornos con recursos contenidos.
- Soporte sanitario con análisis de imágenes clínicas: la combinación de PathVQA, HuatuoGPT-3-9B y MedChain-R1-9B permite prototipar asistentes de triaje o búsqueda de literatura médica acompañados de visualización de patologías.
- Analítica de comercio electrónico en chino: Chinese-EcomQA (+2,89) y WeMM-Ecom-9B permiten clasificar productos, responder preguntas sobre fichas de producto y generar descripciones a partir de imágenes.
- Traducción y localización: FLORES-200 y AfriqueQwen3.5 aportan capacidades multilingües, útil para localización de contenidos a lenguas con poca cobertura en otros modelos.
- Despliegue en estaciones de trabajo: al ofrecerse GGUF Q4_K_M y Q8_0 con imatrix y mmproj-F16, se puede usar en local con llama.cpp, Ollama o LM Studio para experimentación sin GPU de datacenter.

## Benchmarks y rendimiento

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| General | MMStar | 67,53 | 70,53 | +3,00 |
| General | MMMU | 57,78 | 60,33 | +2,55 |
| General | BBH | 52,44 | 53,78 | +1,34 |
| General | MMBench-EN | 89,90 | 90,60 | +0,70 |
| General | C-Eval | 77,27 | 77,86 | +0,59 |
| General | Media Common-8 (5 benchmarks) | 68,98 | 70,62 | +1,64 |
| LLM general | GSM8K | 69,75 | 95,38 | +25,63 |
| LLM general | MMLU | 67,23 | 84,63 | +17,40 |
| LLM vertical | AfriMMLU | 41,80 | 50,00 | +8,20 |
| LLM vertical | FLORES-200 | 60,55 | 62,13 | +1,58 |
| MLLM general | Jev-Decisions | 55,40 | 66,50 | +11,10 |
| MLLM general | HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| MLLM general | ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| MLLM general | ZoomBench | 48,70 | 51,66 | +2,96 |
| MLLM general | olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| MLLM vertical | EmbSpatial | 70,40 | 81,60 | +11,20 |
| MLLM vertical | Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| MLLM vertical | PathVQA | 36,90 | 37,30 | +0,40 |
| Razonamiento 16K | MATH-500 | 51,20 | 81,00 | +29,80 |
| Razonamiento 16K | LiveCodeBench | 26,86 | 38,29 | +11,43 |
| Media especialistas (14 benchmarks) | Media | 54,81 | 64,42 | +9,61 |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales sobre benchmarks comparativos frente a modelos de terceros en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 36,6 GB, lo que corresponde a pesos BF16 de 9B más los ficheros GGUF auxiliares. La VRAM real de inferencia depende de la cuantización elegida.
- Con cuantización GGUF Q4_K_M (no se especifica el tamaño exacto del fichero en la información proporcionada), el modelo cabe previsiblemente en GPUs de consumo con 8-12 GB de VRAM; con Q8_0 se aproxima a los 9-10 GB.
- En BF16 completo se estiman alrededor de 18-20 GB de VRAM, lo que requiere una GPU de 24 GB o superior (RTX 4090, A6000, L40S, A100, H100).
- Para multimodalidad es necesario cargar también el fichero mmproj-F16.gguf, lo que añade unos cientos de MB adicionales de VRAM.
- Opciones de despliegue: vLLM, TGI y transformers para servidor; llama.cpp, Ollama y LM Studio para local (los GGUF incluyen imatrix y mmproj-F16, lo que indica soporte previsto en esos entornos).
- Latencia y throughput estimados: no disponibles.
- La model card no especifica requisitos concretos de GPU ni cifras de rendimiento; las recomendaciones anteriores son estimaciones basadas en el tamaño del modelo y de los ficheros publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | Apache 2.0 | Fusión de 16 especialistas; BF16 + GGUF imatrix |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | Modelo base del que derivan los 16 especialistas |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | Apache 2.0 | Variante con solo los especialistas generales |
| Ornith-1.5-9B | 9B | no disponible | no disponible | Especialista en código y razonamiento integrado en la fusión |
| OmniCoder-9B | 9B | no disponible | no disponible | Especialista en código integrado en la fusión |

No se tienen datos de benchmarks comparativos con modelos externos al conjunto de especialistas en la información disponible.

## Limitaciones y advertencias
- La model card no detalla sesgos conocidos ni limitaciones lingüísticas específicas. Los idiomas documentados son inglés y chino, con multilingüismo evaluado en FLORES-200 y lenguas africanas; el soporte de calidad en otros idiomas no está verificado.
- Al ser una fusión de pesos, el modelo no ha sido entrenado de forma conjunta: el comportamiento en tareas que combinen varios dominios puede fluctuar y las garantías de coherencia entre capacidades son menores que en un modelo entrenado de forma nativa para todas ellas.
- Riesgo de alucinación no evaluado en la información disponible. Las puntuaciones de PathVQA (37,30) y olmOCR-Bench (50,40) sugieren margen de mejora en dominios médicos y OCR, por lo que conviene validar estos usos con revisión humana.
- La licencia Apache 2.0 permite uso comercial, pero varios especialistas integrados desconocen su licencia exacta en esta ficha, ya que solo se proporciona la del modelo resultante.
- El tamaño del repositorio (36,6 GB) incluye múltiples formatos; conviene descargar solo los ficheros necesarios para evitar consumo innecesario de disco.
- La longitud máxima de contexto no se especifica; los benchmarks de razonamiento se hicieron a 16K, y no hay garantía de comportamiento correcto por encima de esa ventana.
- El recuento de parámetros proviene del nombre del modelo y no está verificado según la información del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1/tree/main/gguf
- Collection: https://huggingface.co/collections/inclusionAI/uni-merge
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Organización inclusionAI: https://huggingface.co/inclusionAI
- Web de inclusionAI: https://www.inclusion-ai.org/
- GitHub de inclusionAI: https://github.com/inclusionAI
- Contacto: mailto:yanhong.sjtu@gmail.com
