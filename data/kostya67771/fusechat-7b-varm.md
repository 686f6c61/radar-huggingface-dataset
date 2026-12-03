# Kostya67771/FuseChat-7B-VaRM

## Resumen

FuseChat-7B-VaRM es un modelo de lenguaje conversacional de 7.241.748.480 parámetros (7B) desarrollado por el grupo FuseAI (Sun Yat-sen University), publicado en el repositorio de Hugging Face bajo el identificador Kostya67771/FuseChat-7B-VaRM. Se trata de un modelo resultante de la fusión de conocimiento (knowledge fusion) de varios modelos de chat de 7B, construido sobre openchat/openchat_3.5 como modelo base y entrenado con el dataset FuseAI/FuseChat-Mixture. La técnica de fusión de modelos combina los pesos de varios modelos de origen para obtener un único modelo denso de 7B con capacidades superiores a las de cada componente por separado.

El modelo se presenta como un estado del arte (SOTA) entre los modelos de 7B en MT-Bench, con una puntuación de 8.22, superando a OpenChat-3.5 (7.81) y Starling-LM-7B-alpha (8.09), y acercándose a modelos propietarios como Claude-2.1 (8.18) y GPT-3.5-Turbo-0314 (7.94). Su relevancia radica en que demuestra que la fusión de modelos permite alcanzar rendimiento de modelos mucho mayores (hasta 70B) con un coste de inferencia de 7B.

La arquitectura subyacente es la de un transformer denso tipo Mistral/OpenChat, con licencia Apache 2.0, lo que facilita su uso comercial. El modelo está orientado a generación de texto conversacional y su idioma principal es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en openchat/openchat_3.5, familia Mistral) |
| Parámetros totales | 7.241.748.480 (7B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; se asume compatibilidad con cuantizaciones estándar de la familia Mistral, pero no se confirma) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch), transformers |

## Arquitectura y entrenamiento

FuseChat-7B-VaRM emplea una arquitectura transformer densa heredada de openchat/openchat_3.5, que a su vez se basa en la familia Mistral de 7B. La innovación principal no reside en la arquitectura, sino en el método de entrenamiento: la fusión de conocimiento de modelos de chat (knowledge fusion of chat models). Este enfoque combina los parámetros de varios modelos de chat de 7B (la model card menciona tags como mistral, mixtral y solar, lo que sugiere que los modelos de origen pertenecen a esas familias) para producir un único modelo denso de 7B. El dataset de entrenamiento es FuseAI/FuseChat-Mixture.

El paper asociado (arXiv:2402.16107, "FuseChat: Knowledge Fusion of Chat Models") describe la metodología de fusión. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. La model card no detalla innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 63.71 en 5-shot).
- Razonamiento aritmético y matemático básico (GSM8K 63.46 en 5-shot).
- Razonamiento de sentido común (HellaSwag 84.25, Winogrande 79.16).
- Razonamiento científico y de preguntas de opción múltiple (ARC-Challenge 62.88 en 25-shot).
- Evaluación de veracidad (TruthfulQA 45.67 en 0-shot).
- Capacidad conversacional de alta calidad medida por MT-Bench (8.22).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo puede gestionar diálogos multi-turno en inglés con calidad cercana a GPT-3.5-Turbo-0314 (MT-Bench 8.22 frente a 7.94), adecuado para chatbots de soporte en producción con coste de inferencia de 7B.
- Generación de respuestas a preguntas de conocimiento general: con MMLU de 63.71, puede emplearse en sistemas de FAQ y bases de conocimiento internas donde se requiera un modelo ligero y desplegable en una sola GPU.
- Tutoría y explicación educativa: su rendimiento en ARC-Challenge (62.88) y GSM8K (63.46) permite usarlo en asistentes de aprendizaje de ciencias y matemáticas de nivel escolar y preuniversitario.
- Evaluación y generación de texto controlada: al ser un modelo denso de 7B con licencia Apache 2.0, se puede integrar en pipelines de generación de contenido y resumen en inglés sin restricciones comerciales.
- Prototipado rápido de aplicaciones LLM: su tamaño de 7B y formato safetensors permiten desplegarlo en entornos de desarrollo con una sola GPU consumer, acelerando la iteración sobre productos conversacionales.
- Investigación en fusión de modelos: sirve como referencia reproducible para estudiar técnicas de knowledge fusion y comparar con el modelo base OpenChat-3.5 y otros modelos fusionados.
- Sustitución de modelos mayores en tareas de chat: al alcanzar MT-Bench 8.22 con 7B, puede reemplazar a modelos de 70B en aplicaciones donde la latencia y el coste sean críticos, aceptando una ligera pérdida de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| MT-Bench | score | 8.22 |
| ARC-Challenge (25-shot) | acc_norm | 62.88 |
| HellaSwag (10-shot) | acc_norm | 84.25 |
| MMLU (5-shot) | acc | 63.71 |
| TruthfulQA (0-shot) | mc2 | 45.67 |
| Winogrande (5-shot) | acc | 79.16 |
| GSM8K (5-shot) | acc | 63.46 |

Comparativa de MT-Bench recogida en la model card:

| Modelo | Parámetros | MT-Bench |
|---|---|---|
| GPT-4-1106-preview | - | 9.32 |
| GPT-4-0613 | - | 9.18 |
| Qwen1.5-72B-Chat | 72B | 8.61 |
| Mistral Medium | - | 8.61 |
| GPT-3.5-Turbo-0613 | - | 8.39 |
| Nous-Hermes-2-Mixtral-8x7B-DPO | 8x7B | 8.33 |
| Mixtral-8x7B-Instruct-v0.1 | 8x7B | 8.30 |
| FuseChat-7B-VaRM | 7B | 8.22 |
| Claude-2.1 | - | 8.18 |
| Starling-LM-7B-alpha | 7B | 8.09 |
| GPT-3.5-Turbo-0314 | - | 7.94 |
| OpenChat-3.5 | 7B | 7.81 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 14,5 GB solo para los pesos (7.241.748.480 parámetros × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits, unos 7-8 GB; en 4 bits, unos 4-5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 (40/80 GB), H100, L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más en cuantización 8 bits; en 4 bits podría caber en GPUs de 8 GB, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp y Ollama por compatibilidad con la familia Mistral, aunque no se confirma explícitamente en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MT-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FuseChat-7B-VaRM | 7B | no disponible | 8.22 | Apache 2.0 | Hugging Face |
| OpenChat-3.5 (modelo base) | 7B | no disponible | 7.81 | Apache 2.0 | Hugging Face |
| Starling-LM-7B-alpha | 7B | no disponible | 8.09 | no disponible | Hugging Face |
| Mixtral-8x7B-Instruct-v0.1 | 8x7B (MoE) | no disponible | 8.30 | Apache 2.0 | Hugging Face |

FuseChat-7B-VaRM supera a su modelo base OpenChat-3.5 en MT-Bench (8.22 frente a 7.81) y a Starling-LM-7B-alpha (8.09), y se acerca a Mixtral-8x7B-Instruct-v0.1 (8.30) con un coste de inferencia mucho menor al ser un modelo denso de 7B. Los datos de longitud de contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos de género, raza y culturales, pero no se confirma.
- Riesgo de alucinación: el resultado de TruthfulQA (45.67 en mc2) indica una veracidad limitada; el modelo puede generar afirmaciones incorrectas con aparente seguridad.
- Limitaciones de contexto o idioma: el modelo está declarado únicamente en inglés; no se especifica la longitud máxima de contexto, lo que impide garantizar un rendimiento fiable en conversaciones muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se recomienda revisar las condiciones del modelo base openchat/openchat_3.5 y de los modelos de origen de la fusión.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index); el modelo tiene muy pocas descargas (427) y ningún like, lo que sugiere una validación comunitaria escasa; la fecha de creación indicada (2026-11-29) es anómala y conviene verificar la procedencia y el estado del repositorio antes de usarlo en producción.
- No se dispone de información sobre tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kostya67771/FuseChat-7B-VaRM
- Repositorio oficial FuseAI: https://huggingface.co/FuseAI
- Modelo original de referencia: https://huggingface.co/FuseAI/FuseChat-7B-VaRM
- Paper: https://arxiv.org/abs/2402.16107
- Repositorio GitHub: https://github.com/fanqiwan/FuseLLM
- Modelo base: https://huggingface.co/openchat/openchat_3.5
- Dataset: https://huggingface.co/datasets/FuseAI/FuseChat-Mixture
- MT-Bench (espacio): https://huggingface.co/spaces/lmsys/mt-bench
- Open LLM Leaderboard: https://huggingface.co/spaces/HuggingFaceH4/open_llm_leaderboard?query=FuseAI/FuseChat-7B-VaRM
