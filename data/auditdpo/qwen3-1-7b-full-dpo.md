# auditdpo/qwen3-1.7b-full-dpo

## Resumen

auditdpo/qwen3-1.7b-full-dpo es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) construido sobre el modelo Qwen3-1.7B, a su vez previamente sometido a un SFT (supervised fine-tuning) por el mismo autor. Lo desarrolla el usuario auditdpo como parte del proyecto audit_dpo, un repositorio de GitHub que documenta el procedimiento de entrenamiento con preferencias. El modelo resuelve el problema de alinear una base Qwen3 de 1.700 millones de parámetros con un conjunto de pares de preferencia de 60.679 ejemplos, empleando un valor de beta de 0,01 y una tasa de aprendizaje de 8e-07.

Arquitectónicamente se trata de un transformer decoder-only de la familia Qwen3, con 1.720.574.976 parámetros totales confirmados en los pesos safetensors. Es un modelo denso (no MoE), de tamaño pequeño y orientado a despliegue en hardware modesto. La relevancia actual reside en que demuestra un pipeline completo SFT + DPO reproducible, con logs por par y pérdida media de entrenamiento publicada, lo que facilita la auditoría del proceso.

El contexto máximo, los idiomas soportados y los detalles de composición del dataset de preferencias no están documentados en la model card disponible. El repositorio ocupa 6,9 GB y acumula 40 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | auditdpo/qwen3-1.7b-sft (commit 416063e281b929eddc7b53f4b3b2fe2b355c4eda) |
| Dataset de entrenamiento | auditdpo/train, config full_dpo (commit 170c3d02551571b22eea2c667e5f73d2b1eb18e0) |
| Pares de preferencia | 60.679 |
| Beta (DPO) | 0,01 |
| Learning rate | 8e-07 |
| Batch efectivo | 128 |
| Perdida media de entrenamiento | 0,609557 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso, y se obtiene en dos fases. Primero un SFT que produce auditdpo/qwen3-1.7b-sft, y después un ajuste por DPO sobre el conjunto auditdpo/train en su configuración full_dpo. El entrenamiento DPO emplea 60.679 pares de preferencia, beta de 0,01, tasa de aprendizaje 8e-07 y batch efectivo de 128, con semilla 42. La pérdida media por par reportada es 0,609557, y los logs y pérdidas individuales están disponibles en el directorio run/ del repositorio.

La innovación destacable no es arquitectónica sino metodológica: el proyecto audit_dpo publica el pipeline completo y los artefactos de auditoría (pares, pérdidas, commits exactos del modelo base y del dataset), lo que permite reproducir o verificar el entrenamiento. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset más allá del número de pares, ni uso de RLHF adicional, decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva propia de la familia Qwen3.
- Razonamiento y matemáticas básicas, heredadas de la base Qwen3-1.7B (sin benchmarks publicados para este checkpoint).
- Generación de código, con el mismo caveat de ausencia de evaluación específica.
- Soporte multilingüe: no confirmado en la model card; depende de la base Qwen3 subyacente.
- Tool calling y function calling: no documentado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking: no documentado; la model card no menciona etiquetas think ni modo de razonamiento explícito.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en alineación: el checkpoint sirve para estudiar el efecto de DPO sobre una base SFT concreta, comparando las pérdidas por par publicadas en run/ con el comportamiento final del modelo en generación.
- Reproducción de experimentos: al fijarse commits exactos del modelo base y del dataset, se puede replicar el entrenamiento con la misma semilla 42 y verificar la pérdida media de 0,609557.
- Evaluación de pipelines DPO a pequeña escala: con 1.700 millones de parámetros, permite iterar sobre hiperparámetros (beta, learning rate) en hardware de una sola GPU sin los costes de modelos de mayor tamaño.
- Generación de texto en entornos con recursos limitados: el tamaño permite ejecución en GPUs de consumo, útil para prototipos de asistentes conversacionales.
- Fine-tuning posterior y destilación: sirve como punto de partida para nuevos ajustes SFT o DPO dentro del mismo proyecto audit_dpo.
- Auditoría de datasets de preferencia: los pares de auditdpo/train y las pérdidas asociadas permiten analizar qué tipo de preferencias aprende el modelo y cuáles quedan mal calibradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,4 GB solo para pesos (1.720.574.976 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 1,7 GB para pesos; en 4 bits, en torno a 0,9 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Cabe en GPUs de consumo.
- Opciones de despliegue: transformers (según el snippet de la model card), y previsiblemente vLLM, llama.cpp, Ollama o TGI si se generan cuantizaciones GGUF o se convierte el checkpoint, aunque no se documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-1.7b-full-dpo | 1.720.574.976 | no disponible | Apache 2.0 | Checkpoint DPO sobre Qwen3-1.7B-SFT; 60.679 pares |
| Qwen3-1.7B (base oficial) | ~1.700 millones | no disponible en esta ficha | Apache 2.0 | Modelo original sin ajuste DPO del autor |
| auditdpo/qwen3-1.7b-sft | ~1.700 millones | no disponible | Apache 2.0 | Fase previa SFT del mismo pipeline |
| Otros modelos de ~1,5-2B (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1.000-2.000 millones | variable | Apache 2.0 / Llama | Alternativas de tamaño comparable; sin comparación de rendimiento publicada para este checkpoint |

La comparación de rendimiento con alternativas no está disponible porque no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- Sesgos: no evaluados ni documentados; al derivar de Qwen3, hereda los sesgos de su corpus de preentrenamiento.
- Riesgo de alucinación: inherente a los modelos de 1,7B y no cuantificado para este checkpoint.
- Contexto e idiomas: la model card no especifica longitud de contexto ni lista de idiomas; no deben asumirse valores concretos sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la base Qwen3 y del dataset auditdpo/train por si imponen restricciones adicionales.
- Trazabilidad: el modelo depende de commits concretos del SFT y del dataset; cualquier reproducción debe fijar esos mismos commits.
- Madurez: 40 descargas y 0 likes indican un artefacto de investigación poco validado por la comunidad; no se recomienda para producción sin evaluación propia.
- Ausencia de benchmarks: no hay evidencia publicada de calidad en tareas estándar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-full-dpo
- Modelo base SFT: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
