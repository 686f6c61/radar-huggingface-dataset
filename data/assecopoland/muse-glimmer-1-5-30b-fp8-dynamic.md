# AssecoPoland/Muse-Glimmer-1.5-30B-FP8-dynamic

## Resumen

Muse-Glimmer-1.5-30B-FP8-dynamic es una versión cuantizada en FP8 dynamic del modelo multimodal Muse Glimmer 1.5 30B, desarrollada por Asseco Poland a partir del checkpoint base de meta-models. El modelo original está orientado a tareas image-text-to-text (entrada de texto, imagen o vídeo; salida de texto) y esta versión mantiene la arquitectura MuseGlimmerForConditionalGeneration con todos los bloques lineales del modelo de lenguaje cuantizados a FP8.

La motivación principal es reducir el coste de inferencia sin sacrificar calidad: el tamaño del repositorio pasa de 59,6 GB del modelo original a 34,4 GB, con una recuperación media de precisión superior al 99 % en los benchmarks evaluados. La cuantización se realizó sin datos de calibración mediante LLM Compressor 0.16.0 con el esquema FP8_DYNAMIC, y ha sido validada específicamente para polaco e inglés, lo que la convierte en una opción relevante para despliegues en producción con vLLM en entornos europeos.

El modelo cuenta con 29.776.626.688 parámetros según los metadatos del Hub y soporta un contexto de hasta 65536 tokens en la configuración de despliegue recomendada. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (multimodal, entrada texto/imagen/vídeo, salida texto) |
| Parámetros totales | 29.776.626.688 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (según configuración de vLLM recomendada) |
| Tipos de cuantización | FP8 dynamic (pesos FP8 estáticos con una escala por canal; activaciones FP8 dinámicas con una escala por token) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, de arquitectura multimodal MuseGlimmerForConditionalGeneration, que acepta texto, imagen y vídeo como entrada y genera texto. La versión publicada por Asseco Poland no es un reentrenamiento, sino una cuantización post-entrenamiento: se aplicó FP8_DYNAMIC con LLM Compressor 0.16.0 mediante `model_free_ptq`, sin requerir datos de calibración.

La cuantización afecta a todas las capas lineales de los bloques transformer del modelo de lenguaje. Se dejaron en precisión original el codificador de visión, los embeddings de tokens, la cabeza de salida y las capas de normalización (patrones ignorados: `re:.*vision.*`, `lm_head`, `re:.*embed_tokens.*`). Los pesos se almacenan en FP8 con una escala estática por canal y las activaciones en FP8 con una escala dinámica por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card menciona `reasoning_effort` (con valores como `xhigh`) en el chat template, lo que sugiere soporte de modo de razonamiento configurable, pero no se detallan los detalles de entrenamiento.

## Capacidades

- Generación de texto con soporte de razonamiento configurable mediante el parámetro `reasoning_effort` en el chat template (valores como `xhigh`).
- Comprensión multimodal: entrada de texto, imagen y vídeo, con salida de texto.
- Soporte de tool calling y function calling, con parser específico `muse_glimmer` y opción `--enable-auto-tool-choice` en vLLM.
- Capacidades de agente y razonamiento multi-paso, evaluadas en PolAgentBench (97.92) y BFCL (71.12).
- Razonamiento matemático avanzado: puntuaciones superiores al 99 % en GSM8K Platinum, MATH-500 y AIME 2025.
- Seguimiento de instrucciones en polaco e inglés, evaluado con Marco-Bench-MIF e IFEval.
- Capacidades de generación aumentada por recuperación (RAG), evaluadas en RAG-IFEval (91.82).
- Multilingüe limitado a polaco e inglés según los metadatos del modelo.

## Casos de uso

- Atención al cliente en polaco e inglés: el modelo gestiona conversaciones multi-turno con hasta 65536 tokens de contexto y tool calling, lo que permite integrar consultas a sistemas internos (pedidos, estado de cuenta) mediante function calling con el parser `muse_glimmer` de vLLM.
- Análisis documental multimodal: al aceptar imágenes y vídeo como entrada, puede procesar facturas escaneadas, capturas de pantalla o documentos visuales y extraer información estructurada, con la ventaja de que el codificador de visión permanece en precisión original.
- Automatización de agentes en flujos de trabajo: las puntuaciones de 97.92 en PolAgentBench y 71.12 en BFCL lo hacen adecuado para pipelines de agentes que encadenan llamadas a herramientas en varios pasos.
- Asistente de código y matemáticas: con resultados superiores al 99 % en GSM8K Platinum y MATH-500, es viable para tutores matemáticos o asistentes técnicos que requieren razonamiento paso a paso.
- RAG sobre corpus en polaco: la puntuación de 91.82 en RAG-IFEval y los resultados en PoQuAD y PolQA (F1 superior a 81 y 86) respaldan su uso en sistemas de preguntas y respuestas sobre documentación en polaco.
- Despliegue de bajo coste en infraestructura europea: la reducción de 59,6 GB a 34,4 GB con una recuperación de precisión superior al 99 % permite servir el modelo en GPUs con menos memoria, relevante para organizaciones que operan bajo requisitos de soberanía de datos.
- Evaluación de instrucciones largas y formateo estructurado: las puntuaciones de 96.36 en IFEval y 74.43 en Marco-Bench-MIF indican buena adherencia a formatos, útil para generación de informes con plantilla fija.

## Benchmarks y rendimiento

### Polaco

| Categoría | Benchmark | Modelo original | Versión FP8 | Recuperación |
|---|---|---|---|---|
| Conocimiento | LLMzSzŁ | 83,49 | 83,07 | 99,5 % |
| Conocimiento | GPQA-pl | 86,09 | 85,86 | 99,7 % |
| Conocimiento | INCLUDE (Polish) | 84,43 | 84,67 | 100,3 % |
| Lectura y QA | PoQuAD (F1) | 81,92 | 81,91 | 100,0 % |
| Lectura y QA | PolQA (F1) | 86,18 | 86,36 | 100,2 % |
| RAG | RAG-IFEval | 92,07 | 91,82 | 99,7 % |
| Seguimiento de instrucciones | Marco-Bench-MIF (prompt-level strict) | 73,81 | 74,43 | 100,8 % |
| Tool calling | PolAgentBench | 97,92 | 97,92 | 100,0 % |
| Matemáticas | MCLM MATH-100 (Polish) | 98,99 | 98,65 | 99,7 % |

### Inglés

| Categoría | Benchmark | Modelo original | Versión FP8 | Recuperación |
|---|---|---|---|---|
| Razonamiento | MMLU-Pro | 82,84 | 81,41 | 98,3 % |
| Razonamiento | GPQA Diamond | 85,19 | 82,32 | 96,6 % |
| Razonamiento | GSM8K Platinum | 99,39 | 99,42 | 100,0 % |
| Razonamiento | MATH-500 | 99,53 | 99,73 | 100,2 % |
| Razonamiento | AIME 2025 | 99,58 | 100,00 | 100,4 % |
| Seguimiento de instrucciones | IFEval (prompt-level strict) | 95,87 | 96,36 | 100,5 % |
| Tool calling | BFCL | 70,82 | 71,12 | 100,4 % |

Diferencias estadísticamente significativas: solo la de MMLU-Pro (−1,43 puntos porcentuales, p < 0,001). El resto de diferencias no son significativas al 5 %. Las evaluaciones se realizaron con Inspect y vLLM sobre NVIDIA H200, con parámetros de muestreo por defecto (`temperature=1.0`, `top_p=0.95`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio (34,4 GB) sirve como referencia mínima para los pesos.
- GPU recomendadas: NVIDIA H200 es la plataforma utilizada para la evaluación. No se proporcionan recomendaciones específicas de GPU.
- Compatibilidad con GPU de consumo: no disponible; la model card no especifica si cabe en GPUs de consumo.
- Opciones de despliegue: vLLM (validado con la imagen `vllm/vllm-openai:muse-glimmer-15`, tag `0.36.0rc1.dev265+g07131eeac`). No se mencionan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Configuración recomendada de vLLM: `--max-model-len 65536`, `--reasoning-parser muse_glimmer`, `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AssecoPoland/Muse-Glimmer-1.5-30B-FP8-dynamic | 29,78 B | 65536 | FP8 dynamic (34,4 GB) | Apache 2.0 | Hugging Face, vLLM |
| meta-models/Muse-Glimmer-1.5-30B | 29,78 B | no disponible | Precisión original (59,6 GB) | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base sin cuantizar: misma arquitectura, mismo contexto, licencia idéntica y calidad prácticamente equivalente. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Degradación en inglés: MMLU-Pro cae 1,43 puntos porcentuales frente al modelo original con significación estadística (p < 0,001) y GPQA Diamond muestra una recuperación del 96,6 %. En tareas de razonamiento complejo en inglés puede haber una ligera pérdida de precisión.
- Idiomas limitados: solo polaco e inglés según los metadatos; no hay garantía de calidad en otros idiomas.
- Riesgo de alucinación: no se han publicado tasas de alucinación para esta versión; como en todo LLM, conviene aplicar verificaciones en producción.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se ha detallado si existen restricciones adicionales en el paquete de cuantización más allá de la licencia base.
- Compatibilidad: validado solo con una versión concreta de vLLM (build `0.36.0rc1.dev265+g07131eeac` y la imagen `vllm/vllm-openai:muse-glimmer-15`). Otras versiones o motores de inferencia (llama.cpp, Ollama, TGI) no están verificados.
- Cuantización sin calibración: el uso de `model_free_ptq` (data-free) puede introducir diferencias de precisión que no se detectan con los benchmarks evaluados.
- Evaluación solo con entrada de texto: todos los benchmarks se ejecutaron con input text-only, por lo que el rendimiento multimodal no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/AssecoPoland/Muse-Glimmer-1.5-30B-FP8-dynamic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Repositorio de Asseco Poland en Hugging Face: https://huggingface.co/AssecoPoland
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- Inspect (framework de evaluación): https://github.com/UKGovernmentBEIS/inspect_ai
- Dataset LLMzSzŁ: https://huggingface.co/datasets/amu-cai/llmzszl-dataset
- Dataset GPQA multilingüe: https://huggingface.co/datasets/ellamind/gpqa-multilingual
- Dataset INCLUDE: https://huggingface.co/datasets/CohereLabs/include-base-44
- Dataset PoQuAD: https://huggingface.co/datasets/clarin-pl/poquad
- Dataset PolQA: https://huggingface.co/datasets/ipipan/polqa
- RAG-IFEval: https://github.com/OPI-PIB/rag-ifeval
- Dataset Marco-Bench-MIF: https://huggingface.co/datasets/ATH-MaaS/Marco-Bench-MIF
- PolAgentBench: https://github.com/JakubPrejzner/PolAgentBench
- Dataset MCLM: https://huggingface.co/datasets/amphora/MCLM
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset GPQA Diamond: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset GSM8K Platinum: https://huggingface.co/datasets/madrylab/gsm8k-platinum
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset AIME 2025: https://huggingface.co/datasets/math-ai/aime25
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- BFCL / Gorilla: https://github.com/ShishirPatil/gorilla
- Papers referenciados en los tags: arXiv 2501.02266, 2411.19799, 2507.11882, 2502.17407, 2406.01574, 2311.12022, 2502.03461, 2110.14168, 2305.20050, 2103.03874 y 2311.07911.
