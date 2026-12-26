# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-1.00ep

## Resumen
Este modelo es un reward model discriminativo de tipo Bradley-Terry, derivado de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, publicado por el usuario `gyouk`. Se obtiene por ajuste fino sobre el subconjunto `medical` del dataset DRRM RubricHub (generado con Qwen3.5-9B como modelo de anotacion), con un diseno experimental concreto: limite de muestras por prompt (`PerPromptCap`, maximo 4), particion train/validacion ("Proc-split") y un 25 % de inversion aleatoria de etiquetas en entrenamiento, evaluando sobre validacion limpia. Esto sugiere un estudio sobre robustez al ruido de etiquetas en el entrenamiento de reward models.

El modelo tiene 7.504.928.768 parametros y se usa como clasificador de secuencia con una unica salida escalar (`num_labels=1`), apto para puntuar respuestas en pipelines de RLHF/RLAIF o de filtrado de datos. Con `max_length=16384` durante el entrenamiento, esta pensado para criterios de evaluacion largos en el dominio medico.

Su relevancia radica en documentar un checkpoint intermedio de investigacion: los pesos se guardan en FP32 completo y la evaluacion requiere un backbone en BF16 con cabeza `score` en FP32 para ser fiel al procedimiento de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 (clasificador de secuencia con cabeza escalar `score`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens (usados en entrenamiento con truncamiento por la derecha); el contexto nativo de Llama 3.1 no se indica en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `torch.float32`; etiqueta `text-embeddings-inference` en metadatos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (kernel `transformers`) |

## Arquitectura y entrenamiento
El modelo reutiliza la torre Llama 3.1 de 8B de `Skywork/Skywork-Reward-V2-Llama-3.1-8B` y anade/carga una cabeza de puntuacion de una sola dimension (`score.weight`), entrenada con objetivo Bradley-Terry para puntuar pares respuesta-criterio. El ajuste se hizo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, `max_length=16384` con truncamiento por la derecha, `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y 1 epoca completa (checkpoint final, `epoch=1.0`, `eval_steps=save_steps=0.25`).

La precision de entrenamiento combina computo del backbone en BF16, pesos maestros en FP32 y una cabeza `score` y una perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo, incluida `score.weight`; por eso la model card recomienda inferencia con backbone en BF16 y cabeza en FP32 (`model.model.to(torch.bfloat16)`), ademas de `flash_attention_2`. El dataset de entrenamiento es el subconjunto `medical` de `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip`, con un 25 % de inversion aleatoria de etiquetas en train y evaluacion sobre validacion limpia. No se describe una fase separada de RLHF/DPO; el modelo es el reward model resultante del ajuste supervisado sobre pares preferenciales.

## Capacidades
- Puntuacion de respuestas (escalar) para clasificacion de texto con `text-classification` y `num_labels=1`.
- Reordenacion y filtrado de candidatos generados en flujos RLHF/RLAIF y en seleccion de datos sinteticos.
- Juicio de pares respuesta-criterio con contexto de hasta 16384 tokens en entrenamiento.
- Aplicacion en dominio medico segun el subconjunto de entrenamiento (`medical`).
- Integracion con `transformers` (`AutoModelForSequenceClassification`) y con Text Embeddings Inference / endpoints compatibles segun metadatos del Hub.
- No se especifican capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Estudio de robustez al ruido de etiquetas: el checkpoint con 25 % de inversion aleatoria en train permite comparar la sensibilidad del reward model frente a uno entrenado con etiquetas limpias en el mismo dataset, como ablation controlada.
- Reordenacion de respuestas medicas generadas por un LLM: puntuar N candidatos por prompt y seleccionar el de mayor score como paso de best-of-N antes de la revision humana.
- Filtrado de datos de instrucciones medicas: puntuar pares respuesta-criterio del corpus RubricHub para descartar ejemplos de baja calidad antes de un SFT.
- Evaluacion de rubricas largas: el `max_length=16384` permite incluir criterio, contexto clinico y respuesta completa en una sola pasada sin truncar, algo habitual en rúbricas medicas detalladas.
- Componente de recompensa en un bucle DPO/PPO offline: usar el score como senal de preferencia para generar pares sinteticos en una fase posterior de RLHF sobre dominio biomedico.
- Monitorizacion de calidad en produccion: puntuar respuestas de un asistente clinico de triaje para activar alertas cuando el score cae por debajo de un umbral, derivando a revision humana.
- Analisis comparativo de checkpoints: el sufijo `gbs128-lr1e-6-1.00ep` permite reproducir exactamente el valor de hiperparametros y compararlo con variantes del mismo autor (por ejemplo, otras epocas o `PerPromptCap`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con pesos FP32 y 7.504.928.768 parametros el almacenamiento bruto ronda 30 GB; en BF16 aproximadamente 15 GB, mas cache KV para 16384 tokens.
- GPU recomendadas: H100 80 GB (entorno original de entrenamiento con 4 GPUs), A100 80 GB para inferencia holgada con 16384 tokens de contexto.
- Consumer GPU: en cuantizacion 8 bits o 4 bits (no documentada por el autor) cabe teoricamente en tarjetas de 24 GB (RTX 4090) para contextos cortos; con el formato FP32 publicado no cabe.
- Despliegue: `transformers` con `flash_attention_2` es la opcion documentada; los metadatos del Hub incluyen `text-embeddings-inference` y `endpoints_compatible`. No hay instrucciones publicadas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-... (este) | 7.504.928.768 | 16384 (entrenamiento) | Reward model Bradley-Terry | no disponible | Hugging Face (0 descargas, 0 likes) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | no disponible en la informacion | no disponible | Reward model base | no disponible | Hugging Face (modelo base) |
| Qwen3.5-9B (generador del dataset citado) | no disponible | no disponible | LLM generativo | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial sin confirmar con el autor; la licencia heredada de Skywork no aparece en la informacion proporcionada.
- Entrenado sobre un unico subconjunto (`medical`): el rendimiento fuera de ese dominio no esta evaluado y probablemente se degrade.
- Presencia intencionada de 25 % de etiquetas invertidas en el entrenamiento: el score puede estar calibrado de forma distinta a un reward model limpio; no debe usarse como umbral absoluto de calidad sin recalibrar.
- Puntua rubricas generadas con un LLM (Qwen3.5-9B): hereda los sesgos y errores de ese anotador.
- Un reward model no genera texto: no sustituye a un LLM en tareas de respuesta.
- Los pesos en FP32 ocupan ~30 GB, lo que complica su despliegue en consumer GPUs sin conversiones no documentadas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de puntuaciones erroneas en entradas fuera de distribucion o truncadas.
- Repositorio con 0 descargas y creado el 2026-12-26: es un artefacto de investigacion, sin garantia de mantenimiento ni de reproducibilidad fuera del entorno de entrenamiento declarado.

## Enlaces
- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip
