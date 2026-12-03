# Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft

## Resumen

Sindhi-Gemma-4-E2B-it-132k-v2-sft es un modelo de lenguaje de 3.268.959.523 parámetros (3,27B) derivado de google/gemma-4-E2B-it, desarrollado por el usuario Kashif786. Se trata de una variante adaptada al sindhi que aplica una poda agresiva de vocabulario y de módulos multimodales sobre el modelo base de Google, reduciendo el total de parámetros un 36,0% (de 5,10B a 3,27B) y el consumo de VRAM en BF16 en 3,43 GB (de 9,54 GB a 6,11 GB). El objetivo es hacer viable el despliegue en el borde (edge) de un modelo capaz de generar texto en sindhi con escritura perso-árabe de 52 letras.

La innovación principal es la sustitución del tokenizador original de 262.144 entradas por uno de 132.608 (131.072 entradas podadas más 1.536 tokens BPE específicos de sindhi), lo que reduce la fertilidad del tokenizador de 2,238 a 1,681 tokens por palabra (-24,9%) y casi triplica la velocidad de generación en sindhi (de 8,01 a 23,54 palabras por segundo en una L40S en BF16). El modelo conserva la ventana de contexto de 131.072 tokens del modelo base.

El modelo es relevante por su enfoque de eficiencia para lenguas de bajos recursos: demuestra que una poda de vocabulario bien dirigida, combinada con un preentrenamiento continuado y un ajuste supervisado de instrucciones, puede mejorar simultáneamente la pureza ortográfica, la calidad de respuesta y el coste computacional. El coste total de cómputo del entrenamiento en H100 se declara en 11,27 dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (transformer decoder-only, solo texto, podado desde Gemma4ForConditionalGeneration multimodal) |
| Parametros totales | 3.268.959.523 (3,27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF Q8_0, Q5_K_M y Q4_K_M en el repo GGUF oficial |
| Idiomas soportados | sindhi (sd), ingles (en), urdu (ur) |
| Licencia | gemma |
| Formato de pesos | safetensors (repo principal); GGUF (repo secundario) |
| Capas / tamano oculto | 35 / 1.536 |
| Cabezas de atencion (Q / KV) | 8 / 1 |
| Tamano de vocabulario | 132.608 (131.072 podadas + 1.536 BPE sindhi) |
| Precision | bfloat16 |
| VRAM pico en BF16 | 6,11 GB |
| Tamano del repo | 6,6 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de 5,10B parámetros con arquitectura Gemma4ForConditionalGeneration. El proceso de adaptación elimina los módulos de visión y audio, convirtiéndolo en un Gemma4ForCausalLM de solo texto, y poda el vocabulario de 262.144 a 131.072 entradas, reduciendo a la mitad la matriz de embeddings. Sobre ese vocabulario podado se integra un tokenizador BPE específico de sindhi de 52 letras con 1.536 tokens adicionales, inicializando los embeddings de los nuevos subwords mediante composición de subpalabras. La arquitectura resultante mantiene 35 capas, tamaño oculto de 1.536 y atención con 8 cabezas de consulta y 1 de clave-valor.

El entrenamiento se organiza en dos etapas. La primera es un preentrenamiento continuado (CPT) con 78,91 millones de tokens de texto sindhi normalizado en escritura perso-árabe de 52 letras, procedente de los corpus sindhi-gemma4-nextgen-cpt-corpus y Sindhi-Wikipedia-Clean-CPT-2026. La segunda etapa es un ajuste supervisado (SFT) de instrucciones y RAG con 6.540 conversaciones sindhi curadas del dataset sindhi-gemma4-nextgen-sft-v3. No se menciona el uso de RLHF ni DPO. El coste total de cómputo en H100 se declara en 11,27 dólares.

## Capacidades

- Generación de texto en sindhi con escritura perso-árabe de 52 letras, con pureza ortográfica declarada de 100/100 filas sin fugas de caracteres prohibidos.
- Comprensión lectora y respuesta a preguntas extractivas y abstractivas en sindhi (evaluado en SdQuAD, Belebele y WikiRAG).
- Generación aumentada por recuperación (RAG) multichunk y multitarea, con soporte para contextos largos de hasta 131.072 tokens.
- Resumen abstractivo de documentos en sindhi.
- Clasificación de temas y etiquetado gramatical (POS) en sindhi.
- Conversación multi-turno e instrucciones (SFT sobre 6.540 conversaciones).
- Capacidades multilingües limitadas a sindhi, inglés y urdu.
- No dispone de visión ni audio: los módulos multimodales del modelo base fueron eliminados en la poda.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Atención al cliente en sindhi: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 131.072 tokens, manteniendo coherencia ortográfica en escritura perso-árabe de 52 letras, algo crítico para usuarios que escriben en sindhi formal.
- Despliegue en el borde y en portátiles: con la versión GGUF Q5_K_M de 2,32 GiB puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp u Ollama, lo que permite asistentes locales sin conexión para comunidades con conectividad limitada.
- RAG documental sobre Wikipedia en sindhi: el modelo está ajustado específicamente para RAG multichunk y multitarea, con F1 de 64,92% en MultiTask-RAG-QA-80, por lo que es adecuado para construir buscadores y asistentes sobre corpus enciclopédicos sindhi.
- Resumen automático de noticias y documentos administrativos en sindhi: el ajuste incluye resumen abstractivo y alcanza ROUGE-L de 24,44 en el benchmark de summarization, útil para digerir textos largos en una lengua con pocos recursos.
- Procesamiento de lenguaje natural educativo: clasificación de temas (80,39% en SIB-200) y etiquetado POS (56,80% en UD Sindhi-Isra) para herramientas de análisis lingüístico y enseñanza del sindhi.
- Investigación en lenguas de bajos recursos: sirve como referencia reproducible de poda de vocabulario y extensión de tokenizador, con coste de entrenamiento declarado de 11,27 dólares en H100, para experimentar con otras lenguas de bajos recursos.
- Traducción y adaptación de contenidos entre sindhi, inglés y urdu en pipelines de publicación, aprovechando el soporte trilingüe y la eficiencia energética de 5,59 J por palabra en L40S.

## Benchmarks y rendimiento

Evaluación determinista con decodificación greedy (temperature=0.0) en una NVIDIA L40S.

| Benchmark | Metrica | Base E2B (5,10B) | E2B-132k (3,27B) | Delta |
|---|---|---|---|---|
| OrthoPurity-100 | Filas puras / fugas prohibidas | 76/100 (42 fugas) | 100/100 (0 fugas) | +24 / -42 |
| WikiRAG-100 | F1 de tokens respondibles (FP Hits) | 54,34% (10/10) | 59,33% (10/10) | +4,99 |
| MultiTask-RAG-QA-80 | F1 global / recall de palabras clave (puro) | 53,22% / 60,00% (73/80) | 64,92% / 77,50% (80/80) | +11,70 / +17,50 |
| MultiChunk-Edge-RAG-45 | Tasa de aprobación (puro) | 100,00% (44/45) | 95,56% (45/45) | -4,44 / +1 puro |
| Instruct-100 | F1 de tokens (puro) | 43,31% (92/100) | 45,01% (100/100) | +1,70 / +8 puro |
| Summarization-100 | ROUGE-L / ChrF++ (puro) | 23,46 / 31,67 (77/100) | 24,44 / 29,95 (98/100) | +0,98 / +21 puro |
| SdQuAD-1860 oficial | F1 de tokens / pureza 52 letras | 22,86% (73,33%) | 25,24% (96,40%) | +2,38 / +23,07 |
| Belebele-900 (sd) de Meta | Precisión en comprensión lectora | 45,22% | 48,00% | +2,78 |
| SIB-200 (204) de ACL | Precisión en clasificación de temas | 75,49% | 80,39% | +4,90 |
| UD_Sindhi-Isra POS-500 | Precisión estricta de 15 etiquetas (UD v2) | 44,00% | 56,80% | +12,80 |

Además, la model card declara mejoras de eficiencia: velocidad de generación en sindhi de 8,01 a 23,54 palabras por segundo (39,66 tokens por segundo, 2,94 veces) y eficiencia energética de 14,34 a 5,59 julios por palabra (-61,0%) en L40S en BF16.

## Requisitos de hardware

- VRAM estimada en BF16: 6,11 GB de pico, frente a los 9,54 GB del modelo base.
- Versión GGUF Q5_K_M: 2,32 GiB, apta para portátiles y equipos de gama media.
- Versiones GGUF Q8_0 y Q4_K_M también disponibles para distintos equilibrios de calidad y tamaño.
- GPU recomendadas: NVIDIA L40S (usada en la evaluación), H100 (usada en el entrenamiento), A100 y RTX 4090; el modelo en BF16 cabe en GPUs de consumo con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, tanto en BF16 (6,11 GB) como en las cuantizaciones GGUF.
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama mediante los GGUF oficiales; no se documenta soporte de vLLM ni TGI en la información disponible.
- Rendimiento declarado: 23,54 palabras por segundo en sindhi en L40S en BF16; 111,5 palabras por segundo en sindhi con Q5_K_M en L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sindhi-Gemma-4-E2B-it-132k-v2-sft | 3,27B | 131.072 | Sindhi, solo texto, vocabulario podado | gemma | Hugging Face (BF16 y GGUF) |
| google/gemma-4-E2B-it (base) | 5,10B | 131.072 | Multimodal, multilingüe general | gemma | Hugging Face |
| Sindhi-Gemma-4-E4B-it-132k-v2-sft | 5,74B | 131.072 | Sindhi, mayor precisión | gemma | Hugging Face (BF16 y GGUF) |

La comparativa se limita a los modelos del mismo ecosistema documentados en la información proporcionada; no se dispone de datos de otros modelos comparables de sindhi de bajos recursos.

## Limitaciones y advertencias

- Modelo de solo texto: ha perdido las capacidades de visión y audio del modelo base, por lo que no puede procesar imágenes ni audio.
- Cobertura lingüística restringida a sindhi, inglés y urdu; el rendimiento fuera de estos idiomas no está documentado y probablemente sea deficiente tras la poda del vocabulario multilingüe.
- Riesgo de alucinación inherente a un modelo de 3,27B ajustado con un volumen relativamente pequeño de SFT (6.540 conversaciones); conviene validar respuestas factuales en producción.
- Los benchmarks son propios del autor y se ejecutan con decodificación greedy; no se dispone de validación independiente.
- La licencia gemma impone condiciones de uso comercial que deben revisarse antes de desplegar en producción.
- El preentrenamiento continuado usa 78,91 millones de tokens, un volumen modesto que puede limitar la profundidad del conocimiento factual en sindhi.
- No se documentan sesgos específicos ni evaluaciones de seguridad; se recomienda auditar el comportamiento en dominios sensibles.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, por lo que no debe asumirse su disponibilidad sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft
- Versión GGUF: https://huggingface.co/Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft-GGUF
- Modelo insignia 5,74B BF16: https://huggingface.co/Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft
- Modelo insignia 5,74B GGUF: https://huggingface.co/Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft-GGUF
- Tokenizador sindhi de 132k: https://huggingface.co/Kashif786/gemma-4-132k-sindhi-optimal-tokenizer
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset CPT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-cpt-corpus
- Dataset SFT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-sft-v3
- Dataset Wikipedia limpio CPT 2026: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-Clean-CPT-2026
- Dataset RAG multichunk: https://huggingface.co/datasets/Kashif786/Sindhi-MultiChunk-Edge-RAG-45
- Dataset RAG multitarea QA: https://huggingface.co/datasets/Kashif786/Sindhi-MultiTask-RAG-QA-80
- Benchmark RAG Wikipedia: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-RAG-Benchmark-100
- Benchmark de instrucciones y pureza: https://huggingface.co/datasets/Kashif786/Sindhi-Instruct-And-Purity-Bench-200
- Benchmark de resumen abstractivo: https://huggingface.co/datasets/Kashif786/Sindhi-Abstractive-Summarization-100
