# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.75ep es un modelo de recompensa (reward model) discriminativo de tipo Bradley-Terry desarrollado por el usuario gyouk, obtenido mediante ajuste fino supervisado de Skywork/Skywork-Reward-V2-Llama-3.1-8B. Su función es puntuar pares de respuestas para indicar cuál es preferible, lo que lo convierte en una pieza útil para RLHF/DPO, filtrado de datos y evaluación automática.

El ajuste se realizó sobre el subconjunto médico de un dataset de rúbricas denominado DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1 (422.293 ejemplos de entrenamiento y 22.074 de validación). Es relevante porque muestra cómo un reward model generalista de 7.500 millones de parámetros puede especializarse en dominio médico mediante entrenamiento con FSDP2 sobre 4 GPUs H100 y objetivo Bradley-Terry, todo con un presupuesto de una época.

Se trata de un checkpoint intermedio (step 1239, época 0.7511) guardado en FP32 completo, por lo que ocupa 30 GB en el repositorio, aunque en inferencia puede cargarse con backbone BF16 y cabeza de puntuación FP32. El uso previsto es la clasificación de secuencias con salida escalar, no la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1) con cabeza de clasificación de secuencias (`num_labels=1`) para puntuación escalar Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens durante entrenamiento (truncado por la derecha) |
| Tipos de cuantizacion | no disponible (pesos publicados en `torch.float32`; compatible con BF16 en backbone) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Skywork-Reward-V2-Llama-3.1-8B, un backbone Llama 3.1 de aproximadamente 7.500 millones de parámetros, al que se añade una cabeza de clasificación escalar. La función de pérdida es Bradley-Terry, que maximiza la probabilidad de que la respuesta preferida obtenga una puntuación mayor que la rechazada en cada par del dataset.

El entrenamiento se ejecutó con PyTorch FSDP2 sobre 4 GPUs H100 de 80 GB, con `max_length=16384` (truncado por la derecha), `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05` y una sola época. La configuración de precisión combina cálculo del backbone en BF16, pesos maestros en FP32 y una cabeza `score` estricta y pérdida Bradley-Terry en FP32. Los pesos guardados están en FP32 completo (incluido `score.weight`), de ahí el tamaño de 30 GB del repositorio. No se documenta el número total de tokens procesados ni la composición detallada del dataset más allá del subconjunto médico y los recuentos de entrenamiento/validación.

## Capacidades

- Puntuación de pares de respuestas para inferir preferencias (task de recompensa discriminativa).
- Clasificación de secuencias con salida escalar (`AutoModelForSequenceClassification`, `num_labels=1`).
- Evaluación de textos largos hasta 16.384 tokens, adecuada para respuestas extensas o conversaciones completas.
- Especialización en dominio médico gracias al ajuste sobre el subconjunto `medical` del dataset de rúbricas.
- Uso como fuente de señal para RLHF, DPO, filtrado de datos y selección de candidatos en pipelines de generación.
- Compatibilidad con `text-embeddings-inference` y despliegue vía endpoints compatibles con la API de Hugging Face.
- No es un modelo generativo: no produce texto, sino puntuaciones.

## Casos de uso

- RLHF en modelos generativos ligeros: utilizar la puntuación escalar del reward model para filtrar o ponderar respuestas candidatas en ciclos de entrenamiento por preferencia, aprovechando el objetivo Bradley-Terry con el que fue entrenado.
- Filtrado de datos de dominio médico: puntuar pares (respuesta_propuesta, respuesta_ref) sobre grandes lotes de respuestas clínicas o de preguntas y respuestas, descartando las peores antes de construir datasets de ajuste.
- Selección de candidatos en pipelines de RAG médico: cuando se generan varias respuestas a una consulta, ordenarlas con el reward model y presentar la de puntuación más alta.
- Evaluación automática de asistentes de salud: sustituir juicios humanos parciales usando la puntuación escalar sobre pares de conversaciones para medir regresiones entre versiones.
- Construcción de datasets de preferencias: a partir de listas de respuestas a la misma pregunta, generar pares preferido/rechazado ordenando por la puntuación del modelo y derivar datos para DPO.
- Investigación en reward models: servir como punto de comparación frente al modelo base Skywork-Reward-V2-Llama-3.1-8B para medir el efecto de un fine-tune adicional sobre un subconjunto de rúbricas médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 30 GB porque los pesos están en FP32; para cargarlo hace falta disponer de al menos ese espacio en disco o memoria según el formato de almacenamiento elegido.
- En inferencia puede cargarse con backbone BF16 y cabeza FP32 (según el código de la model card), lo que reduce los requisitos a aproximadamente 16 GB de VRAM para los pesos, más memoria para el contexto (hasta 16.384 tokens).
- Se entrenó sobre 4x H100 80GB con FSDP2; el entrenamiento con esa ventana de contexto y batch global 256 no cabe en GPUs de consumo.
- Para inferencia es posible usar GPUs con FlashAttention 2, como A100 40/80GB o H100. En RTX 4090 (24 GB) es viable si se reduce el contexto o se aplica cuantización, aunque la cuantización no está documentada en la model card.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (etiqueta declarada) y endpoints compatibles de Hugging Face.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.75ep | ~7.500 M | 16.384 tokens (entrenamiento) | no disponible | Reward model fine-tune sobre subconjunto médico de rúbricas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~7.500 M | según el base Llama 3.1 (128k en el backbone, no confirmado en la info disponible) | no disponible | Modelo original antes del fine-tune |
| Otros reward models de 7-8B | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no detallados; al estar especializado en datos médicos y de rúbricas, puede sobrerrepresentar criterios de evaluación de ese dominio.
- Riesgo de alucinación: no aplica en sentido generativo, pero puede asignar puntuaciones no fiables fuera del dominio de entrenamiento.
- Limitaciones de contexto: ventana máxima de 16.384 tokens aplicada por truncado a la derecha durante el entrenamiento; no hay evidencia de confiabilidad por encima.
- Licencia: no disponible, por lo que el uso comercial no está confirmado y debe verificarse con el autor antes de utilizarlo en producción.
- Checkpoint intermedio: se guardó en época 0.7511 (step 1239), no al final del entrenamiento, por lo que puede no representar el máximo rendimiento de la corrida.
- El repositorio ocupa 30 GB por pesos en FP32; conviene convertir o cuantizar antes de desplegar, aunque no haya documentación oficial de esa conversión.
- Sin benchmarks ni evaluaciones publicadas, no se puede afirmar su rendimiento relativo frente al modelo base.
- No es un modelo de generación: cualquier pipeline debe tratarlo como scorer con salida escalar.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
