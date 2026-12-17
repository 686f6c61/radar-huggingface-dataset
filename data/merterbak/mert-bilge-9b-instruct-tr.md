# merterbak/Mert-Bilge-9B-Instruct-TR

## Resumen

Mert-Bilge-9B-Instruct-TR (denominado Kıvılcım-Bilge-9B-Instruct-TR en la model card) es un modelo de lenguaje de 9.031.693.312 parámetros derivado por ajuste fino (finetune) de BILGEM-AI/Bilge-9B-base, un modelo base desarrollado por TÜBİTAK BİLGEM. El autor, merterbak, lo ha especializado en turco mediante SFT sobre 198.316 conversaciones (unos 65,8 millones de tokens) y posteriormente DPO con 1.364 pares de preferencia.

El modelo está etiquetado como qwen3 en el Hub, lo que indica una arquitectura de tipo transformer densa basada en la familia Qwen3, aunque la model card no detalla la arquitectura interna ni la longitud de contexto. Su relevancia radica en que es un ajuste comunitario en turco sobre un modelo base institucional turco, con un pipeline de datos mixto (turco e inglés) y licencia específica Bilge Community 1.0.

El proyecto se presenta como una iniciativa independiente, sin vinculación con TÜBİTAK ni con TÜBİTAK BİLGEM, y el autor indica que los benchmarks y mejoras se publicarán próximamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3 en el Hub; detalle interno no disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors (transformers>=5) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna; el Hub lo etiqueta como qwen3 y el modelo es un ajuste fino del base BILGEM-AI/Bilge-9B-base. Se trata de un modelo denso de ~9.000 millones de parámetros, sin mezcla de expertos.

El entrenamiento se realizó en dos fases: SFT sobre 198.316 conversaciones (~65,8 millones de tokens, con un 4 % aproximado de conversaciones multiturno) durante 2 épocas, seguido de DPO con 1.364 pares de preferencia. El corpus combina 11 conjuntos de datos, mayoritariamente en turco, con contribuciones en inglés (Dolci-Instruct-SFT, 9.956 conversaciones) y suizas (Apertus-v1.5-SFT-mix, 7.893 conversaciones). Destaca Gökada-Instruct-TR, un conjunto sintético creado por el autor (3.972 conversaciones, ~2,0 millones de tokens, 25 % multiturno), cuyas preguntas provienen de mensajes reales de WildChat-4.8M y de preguntas generadas, con respuestas producidas por Qwen4-35B-A3B y puntuadas por Gemma-4-31B-it. Los pares DPO se derivaron de las respuestas mejor y peor puntuadas para la misma pregunta.

## Capacidades

- Generación de texto y conversación multiturno en turco (chat template con mensaje de sistema por defecto; el sistema del usuario tiene prioridad).
- Razonamiento y matemáticas, con datos específicos de CoT (Turkish-CoT-Instruct-Dataset) y preguntas de examen de acceso a la universidad turca.
- Generación de código, escritura y edición de texto, consejo y traducción, según las temáticas declaradas en Gökada-Instruct-TR.
- Soporte de conversaciones multiturno (aproximadamente el 4 % del corpus SFT y el 25 % del sintético).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada: el modelo está declarado exclusivamente para turco (tr).

## Casos de uso

- Atención al cliente en turco: el modelo está ajustado sobre conversaciones reales y sintéticas en turco, por lo que puede gestionar diálogos multiturno con un chat template estándar y un mensaje de sistema configurable para definir el tono y las políticas de la empresa.
- Asistentes educativos para el sistema turco: la inclusión de preguntas del examen de acceso a la universidad y de un conjunto CoT en turco lo hace adecuado para explicar conceptos y resolver ejercicios paso a paso en ese dominio.
- Redacción y edición de textos en turco: el corpus incluye tareas de escritura y edición de texto, por lo que puede emplearse para resumir, corregir estilo o generar borradores en turco.
- Traducción asistida con el turco como lengua principal: aunque el modelo solo declara turco, la presencia de datos en inglés en el SFT permite usarlo como destino o punto de partida en flujos de traducción con revisión humana.
- Generación de código en entornos turcos: la presencia de tareas de programación en el corpus sintético permite asistir en la escritura de código y explicaciones técnicas en turco, siempre con validación en CI/CD.
- Chatbot de conocimiento general y consejo: el modelo cubre consultas de conocimiento general y recomendaciones, adecuado para prototipos de asistentes personales en turco con temperatura 0.6 y top_p 0.9.
- Evaluación de modelos y experimentación académica: al ser un ajuste comunitario con datos documentados y pares DPO, sirve como referencia para estudiar SFT y DPO en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mejoras y los benchmarks se añadirán próximamente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con margen ajustado; en GPUs de 16 GB sería necesario cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB o menos requiere cuantización, que no está publicada oficialmente.
- Opciones de despliegue: transformers>=5 (código de ejemplo de la model card), text-generation-inference (etiqueta en el Hub) y endpoints compatibles; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el Hub: 54,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mert-Bilge-9B-Instruct-TR | 9,03 B | No disponible | tr | bilge-community-1.0 | Hugging Face (1.226 descargas, 12 likes) |
| BILGEM-AI/Bilge-9B-base | ~9 B (base) | No disponible | No disponible | Bilge Community (presumible) | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8 B | No disponible en esta ficha | Multilingüe | Apache-2.0 (según familia Qwen3) | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado benchmarks públicos del modelo que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el corpus sintético generado con otros modelos puede heredar sus sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada y el modelo solo declara turco; el uso en otros idiomas no está garantizado.
- Restricciones de licencia: la licencia bilge-community-1.0 es distinta de las licencias abiertas estándar; deben revisarse LICENSE, NOTICE y TRADEMARK.md antes de uso comercial. Además, el conjunto Apertus-v1.5-SFT-mix tiene condiciones de uso para investigación y educación, y el conjunto de preguntas de examen universitario no declara licencia.
- Caveats de producción: se recomienda temperature=0.6, top_p=0.9 y repetition_penalty=1.0; con penalización de repetición superior a 1.0 las respuestas pueden alargarse innecesariamente y romper tablas. Requiere transformers>=5. El proyecto es comunitario y no está respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en motores de inferencia populares más allá de transformers y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Gökada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- Dataset EuroMultiSynth-Instruct: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1
- Dataset turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset tohum-tr-talimat: https://huggingface.co/datasets/egenksban10/tohum-tr-talimat
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset Apertus-v1.5-SFT-mix: https://huggingface.co/datasets/swiss-ai/Apertus-v1.5-SFT-mix
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-university-entrance-exam-questions: https://huggingface.co/datasets/yeniguno/turkish-university-entrance-exam-questions
- Dataset WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Qwen4-35B-A3B (generador de respuestas sintéticas): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Gemma-4-31B-it (puntuador de respuestas sintéticas): https://huggingface.co/google/gemma-4-31B-it
