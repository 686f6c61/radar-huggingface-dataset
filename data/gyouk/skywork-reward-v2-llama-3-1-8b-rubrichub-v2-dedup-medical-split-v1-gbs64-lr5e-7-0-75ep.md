# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.75ep

## Resumen

Este modelo es un reward model discriminativo de tipo Bradley-Terry obtenido mediante fine-tuning de Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto médico del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 ejemplos de entrenamiento y 3.437 de validación). Lo publica el usuario gyouk en Hugging Face y está pensado para puntuar respuestas en el dominio médico dentro de un pipeline de post-entrenamiento o ranking de salidas generadas por LLM.

El problema que resuelve es la falta de modelos de recompensa específicos para literatura clínica y biomédica: los reward models generalistas como Skywork-Reward-V2 puntúan bien en tareas abiertas, pero carecen de matices para preferencias médicas (precisión terminológica, apego a guías clínicas, prudencia en dosificación). Este checkpoint ajusta un backbone Llama de 8B parámetros con un head de puntuación escalar, entrenado con pérdida Bradley-Terry en FP32 y backbone en BF16 con FSDP2 sobre 4x H100 80GB.

El checkpoint corresponde al 0,75 de época (step 750), lo que indica que se trata de una iteración intermedia dentro de una campaña de entrenamiento de 1 época, con longitud máxima de 16.384 tokens y global batch size 64. Es relevante ahora porque los reward models abiertos específicos de dominio son una pieza clave para RLAIF y RLHF en aplicaciones sanitarias, donde no abundan checkpoints reproducibles ni con hiperparámetros documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Llama 3.1 (base Skywork-Reward-V2-Llama-3.1-8B) con head de clasificación escalar (num_labels=1) |
| Parametros totales | 7.504.928.768 (~7,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento; el contexto nativo de Llama 3.1 es 131.072) |
| Tipos de cuantizacion | no disponible en la model card (los pesos se guardan en float32; técnicamente admite cualquier esquema estándar de cuantización soportado por transformers/BF16) |
| Idiomas soportados | no disponibles (heredados de Llama 3.1: multi-idioma, no documentado en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32), librería transformers |
| Pipeline | text-classification |
| Tipo de tarea | Reward model, scoring Bradley-Terry |
| Tamaño del repositorio | 30,0 GB |
| Dataset de entrenamiento | ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (split medical: 63.989 train / 3.437 validación) |
| Checkpoint | step 750, época 0,7501 |

## Arquitectura y entrenamiento

El backbone es Llama 3.1 8B pre-entrenado y posteriormente adaptado por Skywork (familia Skywork-Reward-V2), sobre el que se añade un head lineal de puntuación escalar. El model card indica que se entrenó con precisión mixta estricta: cómputo del backbone en BF16, master weights en FP32 y head `score` más pérdida Bradley-Terry en FP32. Los pesos guardados están en `torch.float32` completo, incluido `score.weight`.

El entrenamiento se realizó con PyTorch FSDP2 sobre 4x H100 de 80 GB, global batch size 64, learning rate 5e-7, weight decay 1e-3, scheduler coseno con warmup 0,05 y una sola época. La longitud máxima fue de 16.384 tokens con truncamiento por la derecha. El paso a `0.75ep` indica que es un checkpoint intermedio.

Dado que se trata de un reward model discriminativo, la pérdida Bradley-Terry compara pares (respuesta preferida, respuesta rechazada) y ajusta la puntuación relativa entre ambas. No se documenta RLHF adicional, DPO posterior ni decodificación especulativa. La innovación principal respecto al modelo base es el ajuste fino de dominio sobre el split médico del dataset RubricHub v2, con deduplicación aplicada en la construcción del dataset.

## Capacidades

- Puntuación escalar de pares pregunta-respuesta: devuelve un logit continuo que ordena la calidad/preferibilidad de una respuesta, adecuado para filtrar, rankear o seleccionar candidatas.
- Evaluación específica del dominio médico: preferencias entrenadas sobre 63.989 ejemplos del split `medical` de RubricHub v2 deduplicado.
- Truncamiento robusto a 16.384 tokens: cubre historiales clínicos o razonamientos extensos hasta esa longitud.
- Integración con `text-classification` y `text-embeddings-inference` (tags de Hugging Face), lo que facilita su uso detrás de `endpoints_compatible`.
- Carga directa con `AutoModelForSequenceClassification` y `AutoTokenizer` de transformers.
- Compatible con FlashAttention 2 (el ejemplo del autor usa `attn_implementation="flash_attention_2"`).
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo “thinking”; es un modelo de scoring, no un asistente generativo en producción.

## Casos de uso

- **Filtrado de respuestas médicas generadas por LLM**: puntuar N completions de un asistente clínico y seleccionar la de mayor score antes de mostrarla al usuario; reduce respuestas indefinidas o con terminología imprecisa gracias al ajuste sobre el split médico de RubricHub v2.
- **RLAIF en dominio sanitario**: usar el score como señal de recompensa para políticas PPO/GRPO o para construcción de pares preferidos en DPO, sin necesidad de anotadores humanos en cada iteración.
- **Construcción de datasets de preferencias**: comparar pares de respuestas sobre preguntas médicas del corpus RubricHub y generar etiquetas automáticas de “ganador/perdedor” con umbral en la diferencia de score Bradley-Terry.
- **Ranking de resúmenes clínicos**: dado un informe largo y varios resúmenes candidatos (hasta 16.384 tokens de entrada), ordenarlos por adecuación clínica percibida.
- **Evaluación de RAG médico**: puntuar respuestas generadas por un sistema que recupera de guías clínicas o artículos, para detectar cuándo el retriever + generador produce respuestas de baja calidad.
- **Alineación de modelos de transcripción médica**: cuando se dispone de varias hipótesis de transcripción o de varias generaciones de notas SOAP, el modelo puede puntuar coherencia y estilo clínico.
- **Control de calidad offline en MLOps**: ejecutar el reward model como evaluador automático tras cada release de un copiloto clínico, generando métrica agregada de preferibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se documenta la evaluación del autor en el ejemplo de uso con `AutoModelForSequenceClassification`, sin métricas numéricas publicadas (ni RewardBench, ni uso del split de validación con accuracy).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 30 GB en FP32 (los pesos se publican en `torch.float32` con ~7,5B parámetros), unos 15 GB si se convierte el backbone a BF16 y se mantiene solo el head `score` en FP32 (el patrón recomendado por el autor reduce la huella a la de un 8B en BF16). Con cuantización INT8 o INT4 las estimaciones serían ~8 GB y ~4-5 GB, aunque este esquema no está documentado en la ficha.
- GPU recomendadas: H100 80 GB o A100 80 GB para servir en FP32 con contexto largo; A100 40 GB o L40S para BF16 backbone + FP32 score head.
- Consumer GPU: cabe en RTX 4090 (24 GB) en BF16/INT8; con cuantización 4-bit entra en GPUs de 8-12 GB, pero este formato no está validado por el autor.
- Opciones de despliegue: `transformers` (patrón oficial del model card), Hugging Face Text Embeddings Inference (`text-embeddings-inference` está en tags y `endpoints_compatible` está marcado), y cualquier runner que cargue safetensors de `AutoModelForSequenceClassification`. No se documenta vLLM, llama.cpp ni Ollama, y el hecho de que los pesos estén en FP32 dificulta el uso directo en runners que esperan BF16.
- Nota importante: los 30 GB del repo corresponden a pesos en float32, lo que encarece el despliegue frente a una conversión BF16 estándar.
- Latencia y throughput: no disponibles (no se aportan mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrenamiento | Dominio | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Skywork-Reward-V2-Llama-3.1-8B + RubricHub medical split) | ~7,5B | 16.384 | Médico (RubricHub v2 medical) | no disponible | Checkpoint 0,75ep, pesos FP32 |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~7,5B | no disponible dentro de los datos aportados | Generalista | no disponible | Modelo base exacto de este fine-tune |
| Otros reward models de 7-8B (p. ej. Llama-based reward models generalistas) | ~7-8B | variable | Generalista | variable | No se aportan en la información recibida |

La comparativa con alternativas concretas no puede detallarse más allá del propio modelo base: no se han proporcionado cifras de benchmark ni comparativas frente a otros reward models, y los campos de licencia e idiomas quedan sin confirmar en la ficha del autor.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; cualquier uso comercial debe verificar primero la licencia heredada de Skywork-Reward-V2-Llama-3.1-8B y de Llama 3.1 (ambas con cláusulas de uso aceptable).
- Es un checkpoint intermedio (0,75 de época, step 750): no hay evidencias publicadas de que sea el punto óptimo de la campaña, y la validación sobre split `medical` no está cuantificada.
- Es un reward model, no un generador: no debe usarse directamente como chatbot; su salida es un logit escalar que requiere calibración según la aplicación.
- Sesgo de dominio: entrenado exclusivamente sobre el split `medical` deduplicado de RubricHub v2, por lo que su rendimiento fuera de ese dominio (código, matemáticas, dialogía general) no está garantizado y puede degradarse significativamente.
- Riesgo de alucinación: aunque el modelo no genera texto, puede sobrevalorar respuestas plausibles pero incorrectas si el dataset contiene preferencias ruidosas; conviene combinarlo con filtros factuales o verificación externa en contextos clínicos.
- La etiqueta “medical” no garantiza seguridad clínica; el modelo no debe emplearse como validador único en decisiones de diagnóstico o tratamiento.
- Idio­mas soportados no documentados: se asume herencia de Llama 3.1, pero no hay evidencia de cobertura multilingüe en el ajuste médico.
- Los pesos en FP32 (30 GB) multiplican el coste de almacenamiento y de memoria respecto a un equivalente BF16 de ~15 GB.
- Formato de cuantización no validado por el autor: aplicar GGUF, AWQ, GPTQ o similar es una decisión del usuario y puede romper la calibración de los scores.
- Contexto: si se supera 16.384 tokens, el modelo trunca a la derecha, lo que puede eliminar la parte final de la respuesta o del contexto clínico y sesgar el score.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
