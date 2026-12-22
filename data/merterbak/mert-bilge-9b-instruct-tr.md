# merterbak/Mert-Bilge-9B-Instruct-TR

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR (publicado en el Hub como `merterbak/Mert-Bilge-9B-Instruct-TR`) es un ajuste fino instructivo en turco del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM. El autor, merterbak, es un desarrollador independiente y la propia model card aclara que se trata de un trabajo comunitario sin vinculación con TÜBİTAK ni con BİLGEM. El modelo resuelve el problema de disponer de un asistente conversacional de alta calidad específicamente en turco, un idioma con menos recursos que el inglés en el ecosistema open source.

Con 9.031.693.312 parámetros (aproximadamente 9B), arquitectura de tipo transformer derivada de Qwen3 según las etiquetas del Hub, y un proceso de entrenamiento en dos fases (SFT sobre 268.306 conversaciones y ~91,8 millones de tokens, seguido de DPO con 1.364 pares de preferencia), el modelo está orientado a generación de texto, chat multi-turno, razonamiento y matemáticas en turco. Su relevancia actual radica en que combina un backbone de 9B con un corpus instructivo curado y sintético en turco, incluyendo datasets propios como Gökada-Instruct-TR y Pusula-Wiki-TR, y se distribuye con la licencia comunitaria bilge-community-1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del Hub) |
| Parámetros totales | 9.031.693.312 (~9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el repo ocupa 72,3 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Librería | transformers (requiere transformers>=5) |
| Pipeline | text-generation |
| Tamaño del repositorio | 72,3 GB |
| Descargas / likes | 1.784 descargas, 12 likes |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base, un backbone transformer denso de ~9B parámetros desarrollado por TÜBİTAK BİLGEM, y se ajusta mediante SFT seguido de DPO. La fase SFT emplea 268.306 conversaciones que suman aproximadamente 91,8 millones de tokens, con un ~6 % de conversaciones multi-turno, y se entrena durante 2 épocas. Posteriormente se aplica DPO con 1.364 pares de preferencia, generados a partir de respuestas puntuadas con Gemma-4-31B-it sobre preguntas turcas.

El corpus de entrenamiento combina datasets públicos en turco (EuroMultiSynth-Instruct, turkish-instruct-50k, turkish-chat-max-25k, nafie-sft-v1, tohum-tr-talimat, Turkce-Atlas-Instruct, turkish-reasoning-distilled-sft, turkish-chat-sft-v4, ayas-duzeltici-veri, entre otros) con datasets propios del autor: Pusula-Wiki-TR (10.000 pares de pregunta-respuesta generados con DeepSeek-V4.1-Flash a partir de pasajes de Wikipedia turca), Gökada-Instruct-TR (3.972 conversaciones, ~2,0 millones de tokens, con preguntas extraídas de WildChat-4.8M y respuestas generadas por Qwen4-35B-A3B y filtradas con Gemma-4-31B-it), y ejercicios de conteo de letras y ortografía generados por código (2.300 ejemplos). También se incluyen datasets en inglés como Dolci-Instruct-SFT, Apertus-v1.5-SFT-mix, OpenScience y tulu-3-sft-personas-math-grade-filtered, además de preguntas de exámenes de acceso a la universidad turcos (TYT/AYT).

## Capacidades

- Generación de texto y conversación multi-turno en turco, con plantilla de chat integrada (si no se proporciona mensaje de sistema, se añade uno por defecto con la identidad del modelo).
- Razonamiento y matemáticas, reforzados con datasets de CoT en turco y preguntas de exámenes TYT/AYT.
- Resolución de preguntas de conocimiento general a partir de pasajes tipo Wikipedia (Pusula-Wiki-TR).
- Tareas de escritura, edición de texto, consejo, traducción y ayuda con deberes, según la composición de Gökada-Instruct-TR.
- Ejercicios de ortografía y conteo/ordenación de letras en turco.
- Codificación básica (presente en la mezcla de datos, sin benchmarks publicados que la cuantifiquen).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo gestiona diálogos multi-turno con plantilla de chat y respuestas en turco nativo, adecuado para soporte de primer nivel en mercados turcoparlantes.
- Tutor educativo de matemáticas: los datasets de TYT/AYT y CoT en turco permiten explicar paso a paso ejercicios de nivel preuniversitario.
- Generación de contenido editorial en turco: redacción y edición de textos (artículos, resúmenes, correos) aprovechando los datos de escritura y edición de Gökada-Instruct-TR.
- Preguntas y respuestas sobre conocimiento enciclopédico: el entrenamiento con Pusula-Wiki-TR lo hace útil para sistemas de QA sobre documentación o bases de conocimiento en turco.
- Corrección ortográfica y ejercicios lingüísticos: los 2.300 ejemplos de conteo de letras y reglas ortográficas permiten usarlo en herramientas de apoyo a la escritura turca.
- Traducción y adaptación de textos: aunque solo se declara turco como idioma, la mezcla incluye datasets multilingües (EuroMultiSynth, Dolci, Apertus) que pueden facilitar tareas de traducción hacia turco.
- Prototipado de chatbots con transformers: al publicarse en safetensors y con plantilla de chat, se integra directamente en pipelines de `transformers>=5` y en endpoints compatibles con text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mejoras y los benchmarks se añadirán "muy pronto".

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18-20 GB solo para pesos (9B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda GPU de 24 GB o superior para contexto moderado.
- Cuantización: no se publican versiones GGUF/AWQ/GPTQ oficiales; con cuantizaciones de la comunidad a 8 bits se podría reducir a ~10-11 GB y a 4 bits a ~6-7 GB, aunque no están verificadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs consumer de 16 GB solo con cuantización.
- Despliegue: `transformers>=5` con `device_map="auto"`; compatible con text-generation-inference y endpoints compatibles según las etiquetas del Hub. No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR | ~9B | No disponible | Turco | bilge-community-1.0 | Hugging Face (safetensors) |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | No disponible | bilge-community-1.0 (según base) | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8B | No disponible en esta ficha | Multilingüe | Apache 2.0 (según Qwen) | Hugging Face |
| Modelos instruct en turco de 7-9B de la comunidad | Variable | Variable | Turco | Variable | Hugging Face |

La comparativa se limita a datos verificables en la información proporcionada; no hay benchmarks públicos del modelo que permitan comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Sesgos: al entrenarse mayoritariamente con datos sintéticos generados por modelos (DeepSeek-V4.1-Flash, Qwen4-35B-A3B) y filtrados por Gemma-4-31B-it, puede heredar sesgos y estilos de esos modelos.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad; en tareas de conocimiento general conviene verificar las respuestas.
- Idioma: solo se declara turco; el rendimiento en otros idiomas no está garantizado pese a incluir datasets multilingües en el entrenamiento.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia: bilge-community-1.0 es una licencia comunitaria con condiciones específicas (enlace a bilge.gov.tr/license); es necesario revisar las restricciones de uso comercial antes de producción.
- Modelo comunitario no oficial: no está respaldado por TÜBİTAK ni BİLGEM; la model card lo declara explícitamente.
- Requiere `transformers>=5`, lo que puede limitar la compatibilidad con entornos más antiguos.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en motores de inferencia populares (vLLM, llama.cpp, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Gökada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- Dataset Pusula-Wiki-TR: https://huggingface.co/datasets/merterbak/Pusula-Wiki-TR
- Dataset EuroMultiSynth-Instruct: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1
- Dataset turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset nafie-sft-v1: https://huggingface.co/datasets/nafie-ai/nafie-sft-v1
- Dataset tohum-tr-talimat: https://huggingface.co/datasets/egenksban10/tohum-tr-talimat
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-reasoning-distilled-sft: https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset Apertus-v1.5-SFT-mix: https://huggingface.co/datasets/swiss-ai/Apertus-v1.5-SFT-mix
- Dataset ayas-duzeltici-veri: https://huggingface.co/datasets/yuSSelSelim/ayas-duzeltici-veri
- Dataset matematik-ai-qa-tr TYT: https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-tyt
- Dataset matematik-ai-qa-tr AYT: https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-ayt
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-university-entrance-exam-questions: https://huggingface.co/datasets/yeniguno/turkish-university-entrance-exam-questions
- Dataset OpenScience: https://huggingface.co/datasets/nvidia/OpenScience
- Dataset tulu-3-sft-personas-math-grade-filtered: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-math-grade-filtered
- Dataset WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Modelo Qwen4-35B-A3B (generador de respuestas de Gökada): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Gemma-4-31B-it (evaluador de Gökada): https://huggingface.co/google/gemma-4-31B-it
