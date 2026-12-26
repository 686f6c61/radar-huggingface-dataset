# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-0.25ep es un modelo de recompensa (reward model) discriminativo de tipo Bradley-Terry, obtenido por ajuste fino de `Skywork/Skywork-Reward-V2-Llama-3.1-8B` sobre el subconjunto medico del dataset `DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip`. El autor es el usuario de Hugging Face gyouk y el repositorio se publico el 26 de diciembre de 2026.

Resuelve una tarea concreta de modelado de preferencias: asignar una puntuacion escalar a una respuesta para ordenar alternativas, entrenado con un objetivo de perdida Bradley-Terry con un 25 % de etiquetas invertidas aleatoriamente en el conjunto de entrenamiento y un limite de cuatro pares por prompt. El checkpoint publicado corresponde al paso 183 (epoca 0,251) de un entrenamiento de una epoca.

Su relevancia es acotada: es un modelo derivado de investigacion con 0 descargas y 0 "likes" en el momento de la consulta, orientado a experimentar con robustez frente a ruido de etiquetas en anotacion de preferencias, no a un despliegue generalista. Conserva 7.504.928.768 parametros dadas sus cabeceras heredadas del backbone Llama 3.1 8B, con pesos guardados en FP32 completo (repositorio de 30,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1) con cabecera de clasificacion escalar (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; el entrenamiento uso `max_length=16384` con truncamiento por la derecha |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en `torch.float32`; la model card indica que el backbone puede ejecutarse en BF16 con cabecera `score` en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Dataset de entrenamiento | ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip (subconjunto `medical`) |
| Dominio objetivo | Medico (`medical`) |
| Checkpoint | `0.25ep` (paso 183, epoca 0,251) |
| Tamano del repositorio | 30,0 GB |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del modelo de recompensa `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, de arquitectura transformer decoder tipo Llama 3.1 con 7.504.928.768 parametros, adaptado a clasificacion de secuencia con un unico logit (`num_labels=1`). La tarea es discriminativa: se puntua una respuesta completa y la perdida se formula bajo el modelo Bradley-Terry a partir de pares de preferencias. No se emplea generacion autoregresiva de texto en produccion, aunque el backbone subyacente sea un modelo de lenguaje.

El entrenamiento se realizo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, `max_length=16384` con truncamiento por la derecha, `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05`, una epoca completa y evaluacion y guardado cada 0,25 de epoca. El calculo del backbone se hizo en BF16 con pesos maestros en FP32, mientras que la cabecera `score` y la perdida Bradley-Terry se mantuvieron estrictamente en FP32 para una estimacion de puntuaciones con mayor precision. Los pesos guardados estan en FP32 completo. La innovacion metodologica es el tratamiento del ruido de etiquetas: el 25 % de etiquetas del conjunto de entrenamiento se invirtieron aleatoriamente dentro de un esquema de limite por prompt (<=4 pares por prompt, "Option B"), y la evaluacion se realizo sobre un conjunto de validacion limpio.

## Capacidades

- Puntuar respuestas y producir un valor escalar de recompensa para ordenar alternativas en tareas de modelado de preferencias.
- Clasificacion de texto mediante `AutoModelForSequenceClassification` con `num_labels=1`.
- Uso como recompensa o filtro en pipelines de datos de dominio medico, donde la model card identifica el subconjunto `medical`.
- Evaluacion de robustez frente a ruido de etiquetas (inversion del 25 % durante el entrenamiento), util para estudiar estabilidad del entrenamiento con anotaciones de preferencias ruidosas.
- Entrada limitada a 16.384 tokens por defecto segun la configuracion de entrenamiento (con truncamiento por la derecha).
- Capacidades generativas: no disponibles como objetivo; el modelo hereda el backbone Llama 3.1 8B, pero la cabecera de clasificacion reemplaza la cabeza de vocabulario en la tarea de clasificacion.
- Tool calling y capacidad de agentes: no disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Filtrado de respuestas generadas por un LLM en un servicio de informacion medica: el modelo puntua cada candidato y un umbral escalar descarta las respuestas peor valoradas antes de enviarlas al usuario, aprovechando la ventana de 16.384 tokens de entrenamiento para casos con contexto clinico extenso.
- Seleccion de la mejor respuesta entre varias muestras de decodificacion (best-of-N): se generan N candidatas con un modelo generativo independiente y este reward model las ordena para entregar la de mayor puntuacion.
- Construccion de conjuntos de datos de preferencias en el dominio medico: un pipeline de anotacion asistida puede usar la puntuacion del modelo para priorizar pares ambiguos que requieran revision humana.
- Deteccion de respuestas de baja calidad en un corpus de conversaciones sanitarias: el modelo puntua pares (prompt, respuesta) para auditar un dataset antes de reentrenar otro modelo.
- Entrenamiento de politicas con RLHF o DPO en el dominio medico: la puntuacion del modelo puede actuar como recompensa escalar en un bucle de optimizacion de preferencias, aunque la model card no documenta calibracion extremo a extremo.
- Investigacion sobre ruido de etiquetas en reward modeling: mediante comparacion con el modelo base `Skywork/Skywork-Reward-V2-Llama-3.1-8B` y con checkpoints entrenados con distintas tasas de inversion, este checkpoint permite medir el efecto del 25 % de flip en la perdida Bradley-Terry.
- Evaluacion offline de un asistente conversacional medico: se puntuan respuestas de referencia y variantes degradadas para comprobar la sensibilidad del modelo a errores factuales, siempre con las advertencias de sesgo pertinentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni metricas especificas de reward modeling (como precision pairwise o accuracy de Bradley-Terry) para este checkpoint.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos estan en FP32 completo (unos 30 GB para 7.504.928.768 parametros). En BF16 el backbone requeriria aproximadamente 15 GB, mas la cabecera `score` en FP32.
- GPUs recomendadas: H100 80 GB o A100 80 GB para comodidad con contexto de hasta 16.384 tokens y FP32. Con BF16 el backbone cabe en una A100 40 GB o L40S 48 GB.
- GPU consumer: el checkpoint en FP32 no cabe en una RTX 4090 (24 GB). Si se ejecuta el backbone en BF16 y la cabecera en FP32, el modelo cabe en RTX 4090 o RTX 5090 (32 GB), aunque el repositorio no documenta tests en consumer.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `attn_implementation="flash_attention_2"` (requiere GPU Ampere o superior); tambien se etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub.
- Latencia y throughput estimados: no disponibles.
- Entrenamiento documentado: 4 GPU H100 80 GB con FSDP2 para el ajuste fino.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-0.25ep | 7.504.928.768 | 16.384 (entrenamiento) | Clasificacion escalar / reward Bradley-Terry, dominio medico | No disponible | Hugging Face, `gyouk` |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | 7.504.928.768 (cabecera de recompensa del backbone) | No disponible en esta ficha | Reward model generico de Skywork | No disponible | Hugging Face, `Skywork` |
| Otros modelos DRRM-RubricHub con otras tasas de flip o de limite por prompt | No disponibles | No disponibles | Variantes del mismo esquema de entrenamiento | No disponibles | No disponibles |

La comparativa se limita al modelo base y a variantes del mismo autor no detalladas en la informacion proporcionada; no hay datos de rendimiento que permitan comparar accuracy pairwise con dichos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dominio medico introduce riesgos de afirmaciones clinicas inventadas que el modelo podria no penalizar si no aparecen en los datos de entrenamiento.
- Riesgo de alucinacion: el checkpoint es un scorer, no un generador, pero puede asignar puntuaciones altas a respuestas plausibles y explicitamente falsas. La model card no reporta calibracion ni pruebas de robustez factual.
- Limitaciones de contexto e idioma: la model card no especifica idiomas soportados; el entrenamiento uso una ventana maximum de 16.384 tokens con truncamiento por la derecha, por lo que entradas mas largas se recortan.
- Restricciones de licencia: no disponible. No se ha publicado licencia, lo que impide asumir uso comercial permitido sin consultar al autor y al del modelo base.
- Caveats de produccion: los pesos publicados estan en FP32 completo (30 GB); ejecutar en BF16 solo el backbone es la unica optimizacion documentada. El checkpoint corresponde al paso 183 (epoca 0,251) de un entrenamiento de una epoca con un 25 % de etiquetas invertidas, por lo que su calidad absoluta debe validarse con un conjunto limpio propio antes de cualquier uso productivo. El modelo tiene 0 descargas y 0 likes y ninguna evaluacion publicada.
- La evaluacion se realizo con backbone en BF16 y cabecera FP32; usarlo integramente en FP32 o en BF16 completo puede alterar las puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip
