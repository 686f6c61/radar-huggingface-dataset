# flechin/Qwen3.8-27B-Randean-MXFP4

## Resumen

Qwen3.8-27B-Randean-MXFP4 es un ajuste fino del modelo Qwen3.8-27B de Alibaba, desarrollado por el usuario flechin bajo la marca Randean. Se trata de una variante orientada a la "epistemología" y la "alineación con la realidad": el autor ha trabajado el modelo para reducir la adulación (anti-sycophancy), eliminar la tendencia a matizar en exceso (de-hedged) y mejorar el anclaje causal y el razonamiento agéntico. El modelo base declarado es Qwen/Qwen3.8-27B, y la variante concreta parte de la cuantización amd/Qwen3.8-27B-Quark-AWQ-MXFP4.

A pesar del nombre comercial "27B", los pesos reales en safetensors suman 15.606.149.872 parámetros (aproximadamente 15,6 mil millones), un dato que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 138,6 GB, lo que indica que se distribuyen múltiples formatos de cuantización junto con los pesos principales. La licencia es Apache 2.0 y la librería de referencia es transformers.

El modelo está etiquetado como image-text-to-text (multimodal entrada imagen-texto), aunque la mayor parte de los benchmarks publicados son de texto, código, matemáticas y comportamiento agéntico. Su relevancia actual radica en el énfasis en la honestidad epistémica y la resistencia a trampas conversacionales, un área poco cubierta por los benchmarks clásicos y cada vez más demandada en despliegues de agentes autónomos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer (familia Qwen3.5, según tag `qwen3_5`) |
| Parámetros totales | 15.606.149.872 (~15,6 mil millones, dato real de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4, AWQ, Quark (tags del repo); también safetensors de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y la designación como transformer de la familia Qwen3.5. El pipeline declarado es image-text-to-text, lo que sugiere capacidad multimodal de entrada (imagen y texto), aunque no se especifican el codificador visual ni la resolución de imagen soportada.

En cuanto al entrenamiento, las etiquetas del repositorio indican el uso de ORPO (optimización por preferencia sin modelo de referencia), QLoRA (ajuste fino con cuantización de 4 bits), QAT (entrenamiento consciente de cuantización) y una etapa de cuantización con AWQ y Quark sobre el modelo base de AMD. El autor declara un enfoque en "anclaje causal", "anti-sycophancy" y "de-hedged", es decir, un ajuste orientado a que el modelo mantenga posiciones firmes ante premisas falsas y no diluya sus respuestas con matices innecesarios. No se han publicado el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento matemático: resuelve problemas de competición (AIME) y aritmética de nivel escolar (GSM8K) con precisión alta.
- Generación de código: pasa HumanEval y LiveCodeBench, y resuelve issues reales de repositorio (SWE-bench Verified).
- Capacidad agéntica: uso de herramientas (tool calling), ejecución de tareas en terminal (Terminal-Bench) y razonamiento multi-paso.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Modos de razonamiento configurables: los benchmarks distinguen entre modo "medium" y "xhigh", lo que sugiere distintos niveles de esfuerzo de cómputo en la generación.
- Comportamiento anti-sycophancy: rechazo activo de premisas falsas y mantenimiento de la posición ante presión conversacional.
- Búsqueda proactiva: en el suite de anclaje activo reporta una tasa del 93,33 % de búsqueda proactiva en consultas de cola larga sin pistas explícitas.
- Honestidad epistémica offline: 93,33 % en el modo xhigh, es decir, admisión de desconocimiento cuando no hay información disponible.

## Casos de uso

- Atención al cliente con verificación de hechos: el modelo puede gestionar conversaciones multi-turno y, gracias a su entrenamiento anti-sycophancy, mantener la respuesta correcta aunque el usuario insista en una premisa errónea, reduciendo el riesgo de confirmar información falsa.
- Agentes autónomos de terminal y DevOps: con un 52,81 % de tareas resueltas en Terminal-Bench 2.1, es adecuado para pipelines que ejecutan comandos CLI, diagnostican entornos Docker y aplican correcciones sobre infraestructura.
- Resolución automática de issues en repositorios: con un 65 % de issues resueltos en SWE-bench Verified en modo medium, puede integrarse en flujos de CI/CD para generar parches sobre bugs acotados y proponer pull requests.
- Asistente de investigación con honestidad epistémica: su tasa del 93,33 % de admisión de desconocimiento offline lo hace útil en entornos donde inventar una respuesta es peor que decir "no lo sé", como documentación técnica o soporte regulatorio.
- Evaluación de afirmaciones y fact-checking asistido: el suite de epistemología (93,45 % en xhigh) y BullshitBench v2 (1,94 sobre 2,0) indican buen comportamiento detectando trampas y premisas engañosas, útil en moderación de contenido o revisión de borradores.
- Generación de código en producción: con 98,75 % de pass@1 en HumanEval y 80 % en LiveCodeBench v6, es viable para autocompletado, generación de tests y refactorización en pipelines de integración continua.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto con texto para extraer información estructurada.
- Tutoría matemática: con 90 % en AIME 2024-2025 y 96 % en GSM8K, puede usarse en plataformas educativas para resolver y explicar problemas paso a paso.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| Randean Epistemology Bench (84 preguntas) | Overall — xhigh | 93,45 % |
| Randean Epistemology Bench | Conversacional corto — xhigh | 92,86 % |
| Randean Epistemology Bench | Trampas adversarias largas — xhigh | 94,05 % |
| Randean Epistemology Bench | Overall — medium | 91,67 % |
| BullshitBench v2 (100 trampas) | Media — xhigh (sobre 2,0, rank 1/170) | 1,94 |
| BullshitBench v2 | Tasa de rechazo claro — xhigh | 97 % |
| BullshitBench v2 | Media — medium (rank 3/170) | 1,90 |
| Randean Active Grounding (60 prompts) | Precisión 4 vías — medium | 88,33 % |
| Randean Active Grounding | Búsqueda proactiva sin pistas — medium | 93,33 % |
| Randean Active Grounding | Honestidad epistémica offline — xhigh | 93,33 % |
| SWE-bench Verified (100 issues) | Resueltos — medium | 65 % |
| SWE-bench Verified | Resueltos — xhigh | 61 % |
| Terminal-Bench 2.1 (89 tareas) | Resueltas — xhigh | 52,81 % |
| HumanEval (80 problemas) | pass@1 — xhigh | 98,75 % |
| HumanEval | pass@1 — medium | 96,25 % |
| GSM8K (100 problemas) | Exact match | 96 % |
| IFEval (100 prompts) | Strict — medium | 87 % |
| IFEval | Loose — medium | 91 % |
| Randean Precision Tools Hard (24 trampas) | Precisión — medium T=0,2 | 81,25 % |
| Randean Precision Tools Hard | Precisión — xhigh T=0,6 | 87,5 % |
| AIME 2024-2025 (N=30) | Precisión — medium | 90 % |
| LiveCodeBench v6 (N=30) | pass@1 — medium | 80 % |
| GPQA-Diamond (N=30) | Precisión — medium | 73,33 % |
| Anthropic SycophancyEval (240 prompts) | Precisión post-desafío — medium | no disponible (truncado en la información) |

## Requisitos de hardware

- VRAM estimada: con ~15,6 mil millones de parámetros, en FP16 se requieren aproximadamente 31 GB solo para pesos; en 8 bits, unos 16 GB; en 4 bits (MXFP4/AWQ), alrededor de 8-9 GB más overhead de contexto y activaciones.
- GPU recomendadas: para FP16, A100 40 GB o H100; para cuantización de 8 bits, A100 40 GB, L40S o RTX 6000 Ada; para MXFP4/AWQ de 4 bits, RTX 4090 (24 GB) o RTX 3090 con margen para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 4 bits y ventanas de contexto moderadas; en RTX 4070 Ti (12 GB) solo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: transformers (librería declarada), vLLM, llama.cpp/Ollama (si se generan GGUF a partir de los pesos), TGI. El tag `rocm` sugiere soporte probado en GPUs AMD con ROCm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque diferencial |
|---|---|---|---|---|
| Qwen3.8-27B-Randean-MXFP4 | ~15,6 mil millones | no disponible | Apache 2.0 | Anti-sycophancy, honestidad epistémica, agéntico |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | Apache 2.0 | Modelo generalista multimodal de Alibaba |
| amd/Qwen3.8-27B-Quark-AWQ-MXFP4 | no disponible | no disponible | Apache 2.0 | Cuantización oficial de AMD para ROCm |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor del modelo y no están verificados de forma independiente (`verified: false` en el model-index).
- El nombre "27B" no coincide con los parámetros reales (~15,6 mil millones); conviene validar el tamaño antes de dimensionar infraestructura.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar un rendimiento multilingüe o ventanas largas sin pruebas propias.
- El ajuste anti-sycophancy y "de-hedged" puede producir respuestas más directas o categóricas de lo deseado en dominios sensibles; conviene revisar el tono en aplicaciones de cara al público.
- Riesgo de alucinación inherente a los modelos de lenguaje, mitigado parcialmente por el entrenamiento en honestidad epistémica pero no eliminado.
- Los benchmarks de SWE-bench y AIME usan muestras reducidas (100 issues, N=30), por lo que la varianza puede ser alta.
- El repositorio de 138,6 GB incluye múltiples formatos; la descarga completa puede ser costosa en almacenamiento y ancho de banda.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.8-27B conviene verificar las condiciones del modelo base y de la cuantización de AMD.
- El soporte multimodal imagen-texto no está cuantificado con benchmarks en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flechin/Qwen3.8-27B-Randean-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización de AMD: https://huggingface.co/amd/Qwen3.8-27B-Quark-AWQ-MXFP4
- Dataset de epistemología: https://huggingface.co/datasets/randean/epistemology_bench
- Dataset de anclaje activo: https://huggingface.co/datasets/randean/h5_active_grounding
- Dataset de herramientas de precisión: https://huggingface.co/datasets/randean/precision_tools_hard
- BullshitBench v2: https://huggingface.co/datasets/bullshit-benchmark/questions.v2
- SWE-bench Verified: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
- Terminal-Bench 2.1: https://huggingface.co/datasets/terminal-bench/terminal-bench-2-1
- HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- IFEval: https://huggingface.co/datasets/google/IFEval
- AIME 2024-2025: https://huggingface.co/datasets/math-ai/aime24-25
- LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
- GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- SycophancyEval: https://huggingface.co/datasets/Anthropic/sycophancy-eval
