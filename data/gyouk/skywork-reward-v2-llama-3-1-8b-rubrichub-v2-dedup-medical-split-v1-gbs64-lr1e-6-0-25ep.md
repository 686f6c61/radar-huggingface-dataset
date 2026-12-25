# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.25ep es un modelo de recompensa discriminativo (reward model) de tipo Bradley-Terry, obtenido por ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto medical del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 ejemplos de entrenamiento y 3.437 de validación). Lo publica el usuario gyouk en Hugging Face y su función es asignar una puntuación escalar a una respuesta o texto, de modo que pueda usarse para ordenar, filtrar o supervisar salidas generadas por otros modelos.

El interés práctico radica en que es un checkpoint intermedio (0,25 épocas, step 250) de un proceso de destilación con rúbricas orientado al dominio médico, lo que lo convierte en una pieza útil para pipelines de RLHF/RLAIF, evaluación automática o reranking en aplicaciones sanitarias. El modelo tiene 7.504.928.768 parámetros, hereda la arquitectura Llama del backbone y se distribuye en safetensors en FP32, con una ventana de contexto de entrenamiento de 16.384 tokens.

Al ser un experimento con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como un artefacto de investigación más que como un modelo listo para producción: la model card no documenta licencia, idiomas, benchmarks ni datos de evaluación comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (backbone de Skywork-Reward-V2-Llama-3.1-8B) con cabeza de clasificación de secuencia (`num_labels=1`) para puntuación escalar Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima usada en entrenamiento, truncado por la derecha) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP32; no se documentan versiones GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | No disponibles en la model card |
| Licencia | No disponible |
| Formato de pesos | safetensors (`torch.float32`, incluido `score.weight`); tamaño del repositorio 30,0 GB |
| Pipeline | text-classification (reward model, Bradley-Terry) |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Dataset de ajuste | ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (subconjunto medical) |

## Arquitectura y entrenamiento

El modelo parte del backbone Llama de 8B de Skywork-Reward-V2-Llama-3.1-8B y le añade una cabeza de regresión/clasificación con un único logit (`num_labels=1`) que actúa como puntuación de recompensa. El objetivo de entrenamiento es Bradley-Terry, el estándar en modelos de recompensa por pares: se aprende a puntuar más alto la respuesta preferida frente a la rechazada. No hay mezcla de expertos ni componentes SSM: es un transformer denso convencional.

El ajuste fino se hizo en PyTorch con FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384` y truncado por la derecha, `global_batch_size=64`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una época completa; el checkpoint publicado corresponde al step 250 (0,25 épocas). La precisión combina cómputo del backbone en BF16, pesos maestros en FP32 y cabeza `score` y pérdida Bradley-Terry estrictamente en FP32. Los pesos guardados están en FP32 íntegro, lo que explica los 30 GB del repositorio. La model card no detalla la composición del dataset más allá del dominio médico, ni si hubo filtrado adicional, deduplicación (el nombre lo sugiere) o rondas de RL/DPO posteriores.

## Capacidades

- Puntuación escalar de textos o pares (prompt, respuesta) mediante una cabeza de un único logit.
- Clasificación y reranking: ordenar múltiples candidatos por preferibilidad según el criterio aprendido de rúbricas médicas.
- Evaluación automática de respuestas generadas por otros LLM (model-as-a-judge discriminatorio).
- Selección de datos para entrenamiento (best-of-N, filtrado de respuestas de baja calidad).
- Soporte de contexto largo: hasta 16.384 tokens por muestra en la configuración de entrenamiento.
- Dominio especializado en contenido médico, al haberse ajustado sobre el subconjunto medical de RubricHub-RM-Distill-v2-dedup.
- Compatible con `transformers` (`AutoModelForSequenceClassification`), con FlashAttention 2 y con Text Embeddings Inference / endpoints compatibles según las etiquetas del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito: su salida es una puntuación, no texto libre.

## Casos de uso

- Reranking en sistemas de preguntas y respuestas clínicas: dada una consulta y N respuestas candidatas de un LLM generalista, puntuar cada una con el modelo y devolver la de mayor score, aprovechando su especialización en rúbricas médicas.
- Filtrado de datos sintéticos para entrenamiento médico: pasar pares de respuestas generadas y descartar las penalizadas por el reward model antes de construir un dataset de SFT.
- Best-of-N en asistentes sanitarios: generar varias respuestas y seleccionar la mejor según la puntuación, reduciendo salidas poco adecuadas en un dominio sensible.
- Evaluación automática de modelos: usar la puntuación como métrica proxy para comparar checkpoints o configuraciones de prompt sin revisión humana exhaustiva.
- Construcción de datasets de preferencias: emplear el score para etiquetar o priorizar pares en pipelines de RLHF con anotación reducida.
- Control de calidad en documentación clínica generada: puntuar resúmenes o borradores y marcar para revisión humana aquellos con puntuaciones bajas.
- Integración en pipelines de serving: al ser compatible con `transformers` y Text Embeddings Inference, puede desplegarse como microservicio de scoring dentro de un flujo de generación en dos fases (generar y puntuar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en FP32: aproximadamente 30 GB de VRAM solo para los parámetros, más activaciones y overhead del runtime; no cabe en GPU de consumo de 24 GB sin cuantizar.
- Con backbone en BF16 (patrón recomendado en la model card): en torno a 15-16 GB de pesos, lo que permite ejecución en GPU de 24 GB (RTX 3090/4090) si se controla la longitud de secuencia.
- GPU recomendadas: H100 80 GB o A100 80 GB para el modo FP32 completo y secuencias largas; RTX 4090/A6000 48 GB para BF16 con secuencias moderadas.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que llama.cpp, Ollama o vLLM en cuantización no están documentados; la vía soportada es `transformers` con `AutoModelForSequenceClassification` y `flash_attention_2`.
- Despliegue: `transformers` (referencia de la model card), Text Embeddings Inference y endpoints compatibles según las etiquetas del Hub.
- Latencia y throughput: no disponibles. A modo orientativo, un modelo de 8B en BF16 sobre H100 suele situarse en decenas de milisegundos por secuencia corta, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gyouk, 0.25ep) | 7,5B | 16.384 tokens (entrenamiento) | Reward model Bradley-Terry, dominio médico | No disponible | Hugging Face, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~8B | No disponible en esta ficha | Reward model generalista | No disponible en esta ficha | Hugging Face (modelo base) |
| Skywork-Reward-Llama-3.1-8B (versión anterior de la familia) | ~8B | No disponible en esta ficha | Reward model generalista | No disponible en esta ficha | Hugging Face |
| Modelos de recompensa de 7-8B de otras familias (p. ej. ArmoRM, Nemotron-Reward) | ~7-8B | Variable | Reward model | Variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: ni la model card ni la información del Hub incluyen resultados de benchmarks de este checkpoint frente a sus alternativas. La diferencia principal documentada respecto al modelo base es el ajuste sobre el subconjunto médico de RubricHub y el checkpoint intermedio a 0,25 épocas.

## Limitaciones y advertencias

- Checkpoint intermedio (step 250, 0,25 épocas): no representa el final del entrenamiento y su calidad puede ser inferior a la de un modelo totalmente ajustado.
- Licencia no especificada: no se puede asumir uso comercial; conviene consultar la licencia del modelo base Skywork-Reward-V2-Llama-3.1-8B antes de cualquier despliegue.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe más allá de lo heredado del backbone.
- Especialización en dominio médico: fuera de ese ámbito, la puntuación puede ser poco fiable.
- Riesgo de sesgo heredado del dataset de distilación con rúbricas y del backbone Llama; no se documentan análisis de sesgo ni de robustez.
- Al ser un modelo de recompensa, puede favorecer respuestas que imitan el estilo del dataset de ajuste (verbosidad, formato) en lugar de la corrección factual; no debe usarse como única fuente de verdad en decisiones clínicas.
- No hay cuantizaciones oficiales ni benchmarks publicados, lo que dificulta estimar rendimiento y coste en producción.
- Uso en entornos sanitarios: cualquier aplicación real requiere supervisión humana y validación clínica independiente.
- El repositorio ocupa 30 GB por almacenar los pesos en FP32, lo que encarece el almacenamiento y la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de ajuste: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
