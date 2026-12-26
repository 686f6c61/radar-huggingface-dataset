# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-1.00ep es un reward model discriminativo de tipo Bradley-Terry creado por el usuario gyouk mediante fine-tuning de Skywork/Skywork-Reward-V2-Llama-3.1-8B. A diferencia de un LLM generativo, no produce texto: toma una instrucción y una respuesta candidata y devuelve una puntuación escalar única (`num_labels=1`) que permite ordenar respuestas según preferencia. El objetivo es servir como señal de recompensa en pipelines de RLHF, RLAIF, DPO o filtrado de datos sintéticos.

El modelo está especializado en el subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap, con una combinatoria T1:T3 natural y un reparto 50:50 por bins tras aplicar un tope de 4 respuestas por prompt. La arquitectura subyacente es Llama 3.1 de aproximadamente 7,5 mil millones de parámetros (7.504.928.768 según los metadatos del Hub), con ventana de contexto de hasta 16.384 tokens durante el entrenamiento.

El repositorio se publicó el 26 de diciembre de 2026, no registra descargas ni likes y no declara licencia ni idiomas soportados, lo que conviene tener en cuenta antes de integrarlo en producción. Los pesos se guardan en FP32 completos, lo que explica un tamaño de repositorio de 30 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Llama 3.1 con cabeza de clasificación (`AutoModelForSequenceClassification`, `num_labels=1`, head `score`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_length=16384`, truncado por la derecha en entrenamiento); contexto nativo del backbone Llama 3.1: no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos guardados en FP32; entrenamiento con backbone BF16 y head FP32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en `torch.float32`) |

## Arquitectura y entrenamiento

El modelo parte del reward model Skywork/Skywork-Reward-V2-Llama-3.1-8B, basado en un backbone Llama 3.1 de ~7,5B parámetros, y le añade una cabeza de puntuación escalar. El objetivo de entrenamiento es Bradley-Terry: se compara la puntuación de una respuesta preferida frente a una rechazada y se optimiza una pérdida en FP32 estricto. Según la model card, el backbone se calcula en BF16, los pesos maestros se mantienen en FP32 y la cabeza `score` y la pérdida Bradley-Terry se ejecutan íntegramente en FP32.

El fine-tuning se realizó con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, una época, `global_batch_size=128`, tasa de aprendizaje 1e-6, `weight_decay=1e-3`, planificador coseno con `warmup=0.05`, evaluación y guardado cada 0,25 épocas. El dataset de entrenamiento es el subconjunto `medical` de ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap, con núcleo estricto de respuestas disjuntas, anti-bloat completo, máximo de 4 respuestas por prompt, proporción natural T1:T3 y reparto exacto 50:50 por bins tras el tope. No se menciona RLHF ni DPO adicional sobre este checkpoint.

## Capacidades

- Puntuación de respuestas (scoring): devuelve un valor escalar por cada par instrucción/respuesta, adecuado para ranking por ordenación descendente.
- Integración con `AutoModelForSequenceClassification` de Transformers, con `num_labels=1` y soporte de `flash_attention_2`.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- Entrenado específicamente para preferencias en dominio médico (subconjunto `medical`), lo que puede traducirse en mejor discriminación en ese ámbito que la de un reward model generalista.
- No es un modelo generativo: no produce texto, no hace tool calling, no ejecuta agentes ni razonamiento multi-paso de forma autónoma.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Filtrado de respuestas sintéticas en dominio clínico: puntuar pares pregunta-respuesta generados por un LLM y retener las de mayor score para construir datasets de SFT o DPO con menor tasa de contenido erróneo.
- Señal de recompensa en RLHF/RLAIF médico: usar el score como reward escalar para ajustar por PPO o comparar parejas preferidas/rechazadas en DPO sobre datos de salud.
- Ranking de candidatos en un asistente de preguntas médicas: generar varias respuestas con distintos LLM y seleccionar la mejor según score, aprovechando la ventana de 16.384 tokens para contextos largos de historia clínica o artículos.
- Evaluación automática de sistemas de IA sanitaria: comparar dos versiones de un pipeline midiendo la proporción de prompts en los que la salida preferida obtiene mayor puntuación.
- Detección de degradación de calidad en producción: monitorizar la distribución de scores de las respuestas de un chatbot y alertar si cae por debajo de un umbral.
- Construcción de conjuntos de datos anti-bloat: replicar el esquema de entrenamiento (máximo 4 respuestas por prompt, reparto 50:50 por bins) para filtrar respuestas redundantes o infladas antes de entrenar modelos.
- Anonimización de la señal de preferencia en investigación clínica: usar el score como proxy de calidad de respuestas cuando no se dispone de anotadores expertos para todos los pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP32 (formato por defecto del checkpoint): aproximadamente 30 GB solo para pesos, más activaciones; alrededor de 32-36 GB en práctica con batch pequeño, lo que exige GPU A100 40/80 GB, H100 80 GB o L40S 48 GB.
- VRAM estimada en BF16 para el backbone con la cabeza FP32 (configuración recomendada en la model card): aproximadamente 15 GB de pesos más activaciones; cabe en una RTX 4090 de 24 GB con batches pequeños y en RTX A6000 48 GB con más margen.
- En cuantizaciones de 8 bits o 4 bits (GGUF, bitsandbytes) el requisito podría bajar a unos 8-12 GB y 5-7 GB respectivamente, aunque no se proporcionan recetas validadas y puede afectar a la precisión del score.
- Despliegue recomendado: Transformers con `flash_attention_2` sobre CUDA, text-embeddings-inference, o endpoints compatibles según los tags del Hub. No se documentan integraciones con vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-…-1.00ep (este) | 7,50 B | 16.384 tokens (entrenamiento) | Reward model Bradley-Terry, dominio médico | no disponible | Hugging Face, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~8 B | no disponible | Reward model Bradley-Terry generalista | no disponible | Hugging Face |
| Qwen3.5-9B-NT-RM (referido en el nombre del dataset) | ~9 B | no disponible | Reward model | no disponible | Dataset asociado en ChuGyouk |
| Otros reward models de 7-9B (p. ej. series generadas a partir de Llama 3.1) | 7-9 B | variable | Bradley-Terry / generative RM | variable | Hugging Face |

Nota: no hay resultados de benchmarks públicos en la información disponible para establecer comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar especializado en el subconjunto `medical` del dataset indicado, su señal puede sobreajustarse a las convenciones de ese corpus y no generalizar bien a otros dominios.
- Riesgo de alucinación: al ser un clasificador de scoring no genera texto, pero sí puede asigna puntuaciones altas a respuestas plausibles pero incorrectas si el dataset no cubre esos patrones.
- El tamaño de repo de 30 GB en FP32 duplica el de un checkpoint equivalente en BF16; conviene una conversión explícita a BF16 si el almacenamiento o la distribución pesan.
- No se declara licencia: el uso comercial del modelo base Skywork-Reward-V2-Llama-3.1-8B y de este fine-tune debe verificarse directamente con el autor antes de producción.
- Idiomas: no disponibles; no hay garantía de comportamiento en castellano ni en idiomas distintos del inglés, que es el idioma habitual de los corpus médicos de referencia.
- El checkpoint está marcado como 1.00ep y no se han publicado métricas de evaluación: no hay evidencia empírica de su calidad frente al modelo base.
- Uso clínico: debe tratarse como herramienta de filtrado o ranking, nunca como sustituto de validación médica ni de decisión clínica supervisada.
- La model card no documenta restricciones de prompt injection ni robustez frente a entradas adversariales en la respuesta candidata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap
- Resultado web no relacionado con el modelo (planificación mensual de comidas): https://ahumbleplace.com/simple-monthly-meal-planning/
