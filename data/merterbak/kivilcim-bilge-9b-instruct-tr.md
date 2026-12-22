# merterbak/Kivilcim-Bilge-9B-Instruct-TR

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR es un ajuste fino (fine-tuning) en turco del modelo base Bilge-9B-Base, desarrollado originalmente por TÜBİTAK BİLGEM. El modelo ha sido entrenado por el autor independiente merterbak sobre un corpus de 268.306 conversaciones (aproximadamente 91,8 millones de tokens) y posteriormente refinado mediante DPO con 1.364 pares de preferencias. La arquitectura subyacente es de tipo transformer con 9.031.693.312 parámetros totales (unos 9B), etiquetada como qwen3 en los metadatos de Hugging Face.

El modelo está orientado exclusivamente al idioma turco (`language: tr`) y a tareas de generación de texto conversacional, con soporte para instrucciones, razonamiento, matemáticas, código y preguntas de exámenes universitarios turcos (TYT/AYT). Su relevancia radica en ser una de las pocas alternativas comunitarias afinadas específicamente para turco sobre una base soberana como Bilge, con licencia `bilge-community-1.0` y disponibilidad en formato safetensors para `transformers>=5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en metadatos; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | turco (`tr`) |
| Licencia | `bilge-community-1.0` (licencia comunitaria de Bilge) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base (TÜBİTAK BİLGEM) y se afina con un conjunto de datos instruccional en turco compuesto por 268.306 conversaciones y unos 91,8 millones de tokens, de las cuales aproximadamente el 6 % son multiturno. El entrenamiento se realizó durante 2 épocas, seguido de una fase de DPO con 1.364 pares de preferencia. La model card no detalla la arquitectura interna (número de capas, cabezas de atención, dimensiones ocultas) ni la longitud de contexto nativa, aunque los metadatos la etiquetan como `qwen3`.

Los datos de entrenamiento provienen de una mezcla de conjuntos turcos e internacionales: EuroMultiSynth-Instruct (59.738 conversaciones), turkish-instruct-50k (53.797), turkish-chat-max-25k (19.472), nafie-sft-v1 (17.997), tohum-tr-talimat (15.434), Turkce-Atlas-Instruct (14.934), turkish-reasoning-distilled-sft (14.593), turkish-chat-sft-v4 (14.327), Pusula Wiki TR (10.000), Dolci-Instruct-SFT (9.956), ayas-duzeltici-veri (8.000), Apertus-v1.5-SFT-mix (7.893), matemáticas TYT/AYT (6.000), Turkish-CoT-Instruct-Dataset (4.512), Gökada-Instruct-TR (3.972), ejercicios de letras y ortografía (2.300), preguntas de examen universitario turco (2.281), OpenScience (1.600) y tulu-3-sft-personas-math-grade-filtered (1.500). Destaca Gökada-Instruct-TR, un conjunto sintético propio donde las respuestas fueron generadas con Qwen4-35B-A3B y puntuadas con Gemma-4-31B-it; los pares DPO se derivaron de la comparación de respuestas puntuadas.

## Capacidades

- Generación de texto conversacional en turco con formato de chat (chat template con mensaje de sistema por defecto).
- Razonamiento de tipo cadena de pensamiento (CoT), reforzado con el conjunto Turkish-CoT-Instruct-Dataset y turkish-reasoning-distilled-sft.
- Matemáticas, incluyendo preguntas de los exámenes universitarios turcos TYT y AYT.
- Conocimiento general y de tipo enciclopédico (Pusula Wiki TR, derivado de Wikipedia en turco).
- Corrección ortográfica y de estilo (ayas-duzeltici-veri, ejercicios de letras y ortografía).
- Capacidades de código y ciencia (OpenScience, tulu-3-sft-personas-math-grade-filtered), aunque no se documentan benchmarks específicos.
- Soporte de conversaciones multiturno (aproximadamente el 6 % del corpus de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multiturno en turco con un chat template estándar de `transformers`, adecuado para asistentes virtuales de empresas que operan en el mercado turco.
- Asistencia educativa y preparación de exámenes: el entrenamiento incluye preguntas TYT/AYT y matemáticas turcas, por lo que puede usarse como tutor para estudiantes que preparan el examen universitario de Turquía.
- Generación de contenido y redacción en turco: útil para redactar textos, resúmenes y correcciones ortográficas gracias a los datos de ayas-duzeltici-veri y ejercicios de escritura.
- Razonamiento con cadena de pensamiento: el modelo incorpora datos CoT en turco, lo que permite usarlo en tareas que requieren explicar el razonamiento paso a paso antes de la respuesta final.
- Sistemas de preguntas y respuestas sobre conocimiento general: el conjunto Pusula Wiki TR lo hace adecuado para QA sobre temas enciclopédicos en turco.
- Investigación sobre ajuste fino comunitario: sirve como referencia para estudiar el efecto del DPO y de mezclas de datasets turcos sobre una base soberana como Bilge-9B.
- Integración en pipelines de generación de texto con `transformers>=5`: el modelo se carga con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"`, facilitando su despliegue en entornos con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mejoras y los benchmarks se añadirán próximamente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18-20 GB para los 9,03B parámetros (2 bytes por parámetro más overhead de activaciones y KV cache).
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs consumer de 12-16 GB solo con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 con bfloat16; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: `transformers>=5` (método documentado), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles. No se documenta soporte explícito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en Hugging Face: 72,3 GB (incluye múltiples artefactos; el peso en bfloat16 del modelo es de unos 18 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR | 9,03B | no disponible | Turco | `bilge-community-1.0` | Hugging Face |
| Bilge-9B-Base (TÜBİTAK BİLGEM) | 9B | no disponible | Turco (base) | `bilge-community-1.0` | Hugging Face |
| Qwen3-8B (referencia de la familia) | ~8B | no disponible en esta ficha | Multilingue | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas fiables.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado exclusivamente en turco; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Sesgos: al entrenarse con datasets comunitarios y sintéticos (Gökada-Instruct-TR generado con Qwen4-35B-A3B), puede heredar sesgos de esos modelos y de las fuentes originales.
- Alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 9B, existe riesgo de alucinación, especialmente en conocimiento factual.
- Licencia: `bilge-community-1.0` es una licencia comunitaria con condiciones específicas (enlace en https://bilge.gov.tr/license); es necesario revisar sus restricciones antes de uso comercial.
- El modelo es un trabajo comunitario independiente y no está afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM, según indica la propia model card.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones muy largas.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines agénticos.
- Requiere `transformers>=5`, lo que puede suponer incompatibilidades con entornos más antiguos.
- El tamaño del repositorio (72,3 GB) implica un coste de descarga y almacenamiento elevado.

## Enlaces

- Hugging Face: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Gökada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- Dataset Pusula Wiki TR: https://huggingface.co/datasets/merterbak/Pusula-Wiki-TR
- Dataset EuroMultiSynth-Instruct: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1
- Dataset turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset nafie-sft-v1: https://huggingface.co/datasets/nafie-ai/nafie-sft-v1
- Dataset tohum-tr-talimat: https://huggingface.co/datasets/egenksban10/tohum-tr-talimat
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-reasoning-distilled-sft: https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset ayas-duzeltici-veri: https://huggingface.co/datasets/yuSSelSelim/ayas-duzeltici-veri
- Dataset Apertus-v1.5-SFT-mix: https://huggingface.co/datasets/swiss-ai/Apertus-v1.5-SFT-mix
- Dataset matematik-ai-qa-tr TYT: https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-tyt
- Dataset matematik-ai-qa-tr AYT: https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-ayt
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-university-entrance-exam-questions: https://huggingface.co/datasets/yeniguno/turkish-university-entrance-exam-questions
- Dataset OpenScience: https://huggingface.co/datasets/nvidia/OpenScience
- Dataset tulu-3-sft-personas-math-grade-filtered: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-math-grade-filtered
- Modelo Qwen4-35B-A3B (generador de respuestas sintéticas): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Gemma-4-31B-it (puntuador): https://huggingface.co/google/gemma-4-31B-it
