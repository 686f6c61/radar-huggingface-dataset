# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.75ep es un modelo de recompensa discriminativo (reward model, RM) afinado por el usuario gyouk a partir del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B. Su funcion es asignar una puntuacion escalar a una respuesta, evaluando la calidad de la misma segun criterios rubricheados del dominio medico; se entrena con una pérdida Bradley-Terry para modelizar preferencias entre respuestas.

El modelo tiene 7.504.928.768 parametros (aproximadamente 7,5 mil millones), es de tipo Llama, y su pipeline es text-classification con `num_labels=1`. El afinado se realizo con PyTorch FSDP2 sobre 8 GPUs H100 de 80 GB, con un protocolo de entrenamiento especifico (max_length=16384 con truncado a la derecha, batch global 256, learning rate 1e-6, cosine schedule, 1 epoca, checkpoint 0.75ep). Es relevante como componente de sistemas RLHF/RLAIF y pipelines de evaluacion automatica con rubricas, especialmente en el ambito medico. Licencia, idiomas y datos de benchmark no estan disponibles en la informacion recogida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (clasificador de secuencias con cabeza `score` de salida escalar) |
| Parametros totales | 7.504.928.768 (aprox. 7,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | max_length de entrenamiento 16384 tokens (truncado a la derecha); contexto del modelo base no disponible en la informacion |
| Tipos de cuantizacion | no disponible en la model card; pesos guardados en FP32 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors; repo de 30,0 GB; pesos en `torch.float32` (incluida `score.weight`) |
| Pipeline | text-classification (`num_labels=1`) |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Dataset de entrenamiento | ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1 (subconjunto `medical`: 308.114 train / 16.416 validacion) |
| Funcion de perdida | Bradley-Terry (FP32) |

## Arquitectura y entrenamiento

El modelo es un reward model discriminativo basado en Skywork-Reward-V2-Llama-3.1-8B. La arquitectura es un transformer causal tipo Llama con una cabeza de clasificacion (`AutoModelForSequenceClassification`, `num_labels=1`) que emite una puntuacion escalar por secuencia. El entrenamiento utiliza una pérdida Bradley-Terry en FP32 estricto, con una cabeza `score` tambien en FP32.

El afinado se realizo con PyTorch FSDP2 sobre 8x H100 80GB, con `max_length=16384` y truncado a la derecha, `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3`, `cosine schedule` con `warmup=0.05` y 1 epoca. El checkpoint publicado corresponde a `0.75ep` (step 903, epoch 0.75). La precision de entrenamiento combina computo BF16 en el backbone con pesos maestros FP32. Los pesos guardados estan en FP32 completo, incluida `score.weight`. El dataset de entrenamiento es el subconjunto `medical` con 308.114 ejemplos de entrenamiento y 16.416 de validacion. La evaluacion recomendada asume backbone en BF16 y cabeza `score` en FP32 (calidad sin perdida notable).

## Capacidades

- Puntuacion de respuestas mediante un score escalar unico para ranking y comparacion de pares de respuestas.
- Modelado de preferencias con perdida Bradley-Terry, apto para entrenamiento RLHF/RLAIF (reward modeling) y evaluacion automatica.
- Evaluacion con rubricas (etiquetas `rubrichub`) y foco en el dominio medico.
- Procesamiento de conversaciones y textos con contexto de hasta 16384 tokens durante el entrenamiento.
- Integracion en pipelines de evaluacion batch mediante `transformers` y despliegue con `text-embeddings-inference` / endpoints compatibles segun los tags del repo.
- Soporte de Flash Attention 2 en la carga de evaluacion recomendada.
- No se documentan capacidades de tool calling, agentes, vision o audio en la model card.
- No se documenta explicitamente capacidad multilingue (idiomas no disponibles).

## Casos de uso

- Evaluacion automatica de respuestas médicas generadas por LLM: el modelo asigna un score escalar a cada respuesta candidata y se usa para filtrar o rankear respuestas en pipelines de validacion con rubricas medicas, dado el dataset de entrenamiento focalizado en `medical`.
- Entrenamiento RLHF/RLAIF: el score Bradley-Terry permite definir una funcion de recompensa para ajustar politicas de generacion; se usaria como recompensa intermedia en algoritmos como PPO o DPO.
- Evaluacion comparativa de pares de respuestas (pairwise ranking): el modelo puntua cada respuesta de un par y su diferencia se utiliza para preference scoring.
- Despliegue como endpoint text-classification: habilitado por los tags de Integration para endpoints compatibles; ideal para lotes de evaluacion masiva de outputs.
- Deteccion de respuestas de baja calidad en contexto medico: puntuaciones bajas pueden marcar respuestas para revision humana en sistemas de asistencia al diagnostico o consulta.
- Generacion de datos de preferencia: servira para anotar automaticamente pares de respuestas con etiquetas de calidad, reduciendo la necesidad de anotacion manual.
- Integracion en frameworks de RL: dado el uso de `verl` en el entrenamiento (registro de W&B), es natural usarlo como recompensa en el flujo de entrenamiento de modelos generadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos estan almacenados en FP32 y el repo ocupa 30 GB.
- Inferencia tipica recomendada en BF16 para el backbone: aproximadamente 15-16 GB de VRAM mas overhead (estimacion basada en 7,5 B parametros); FP32 completo requeriria aproximadamente 30 GB de VRAM mas overhead y KV cache.
- GPUs recomendadas: A100 80GB, H100 80GB, y A100 40GB para BF16; el modelo cabe en RTX 4090 (24 GB) en BF16 con `max_length` moderado, con riesgo por KV cache a 16384 tokens.
- Despliegue posible con transformers (ejemplo en la model card), text-embeddings-inference y endpoints compatibles segun los tags; llama.cpp/Ollama/vLLM no se mencionan en la informacion.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.75ep | 7,5 B | 16384 (entrenamiento) | reward model discriminativo (Bradley-Terry) | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | no disponible | no disponible | reward model (modelo base) | no disponible | Hugging Face (Skywork) |
| Otros reward models de ~8 B de la familia Llama | no disponible | no disponible | reward model | no disponible | no disponible |

No hay mas comparativas detalladas disponibles; la informacion de los modelos alternativos no se ha proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: relevante en el uso del score como juicio de calidad; el modelo puntua, no genera y no verifica hechos, por lo que una puntuacion alta no garantiza correccion factual.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el contexto de entrenamiento es 16384 con truncado a la derecha (pierde informacion por encima de ese limite).
- Restricciones de licencia para uso comercial: licencia no disponible, por lo que no puede garantizarse uso comercial sin verificacion con el autor.
- Caveats de produccion: los pesos estan en FP32 y el repo pesa 30 GB (despliegue mas costoso en memoria); la carga recomendada requiere mimo y precision mixta (backbone BF16, cabeza FP32) para preservar la fidelidad del score; es un checkpoint intermedio (0.75 epoca), no final.
- El modelo esta entrenado especificamente en el dominio medico; su validez fuera de ese dominio no esta documentada.
- El numero de descargas y likes es 0 en el momento de la consulta, indicando que es un checkpoint experimental del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
