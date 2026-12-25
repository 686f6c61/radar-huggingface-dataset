# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.50ep

## Resumen

El modelo `Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.50ep` es un reward model discriminativo basado en la formulacion Bradley-Terry, desarrollado por el usuario gyouk como ajuste fino de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`. Con 7.504.928.768 parametros, se utiliza para puntuar y ordenar respuestas generadas por modelos de lenguaje en el dominio medico, entrenado sobre el subconjunto `medical` del dataset `ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1` (63.989 muestras de entrenamiento y 3.437 de validacion).

El modelo se publica como `text-classification` con `num_labels=1`, de modo que la salida es una puntuacion escalar que permite construir ranking de respuestas y alimentar pipelines de RLHF, DPO, best-of-N o evaluacion automatica en entornos clinicos. Su relevancia actual esta en ofrecer una alternativa especializada en un nicho (medico) frente a reward models generalistas, con soporte de contexto largo (16384 tokens durante entrenamiento) y despliegue sencillo mediante la libreria `transformers` o `text-embeddings-inference`.

El checkpoint corresponde al paso 500 (epoch 0.5001) de un entrenamiento de una epoca con FSDP2 en 4x H100 80GB, learning rate 5e-7 y batch global 64. No es un modelo generativo: no produce texto, sino una puntuacion de calidad/utilidad para una respuesta dada un prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3.1 (backbone) con cabeza de clasificacion escalar (`num_labels=1`) para reward modeling Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (`max_length=16384` durante entrenamiento, truncamiento por la derecha); contexto nativo de Llama 3.1 no explicitado en la informacion disponible |
| Tipos de cuantizacion | Pesos guardados en FP32; admite cuantizacion a BF16 en el backbone preservando la cabeza `score` en FP32. No se enumeran formatos GGUF/AWQ/GPTQ de forma explicita |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en `torch.float32`) |

## Arquitectura y entrenamiento

El modelo parte del backbone `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, que es un transformer decoder-only de la familia Llama 3.1 con una cabeza lineal de una unica salida (`score.weight`) orientada a reward modeling. Sobre esa base se aplica una formulacion Bradley-Terry: dados un prompt y dos respuestas, la diferencia de puntuaciones se interpreta como logit de preferencia, lo que permite entrenar con pares de comparaciones y usar el modelo como evaluador o como componente de RLHF/DPO.

El ajuste fino se realizo sobre el subconjunto `medical` del dataset `ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1` (63.989 ejemplos de entrenamiento y 3.437 de validacion), un dataset construido con rubricas y destilacion orientada a la evaluacion de respuestas. La configuracion de entrenamiento fue PyTorch FSDP2 en 4x H100 80GB, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05` y una unica epoca. La precision combina computo en BF16 en el backbone, pesos maestros en FP32 y cabeza `score` junto con la perdida Bradley-Terry estrictamente en FP32; los pesos guardados se distribuyen en FP32 completo, incluido `score.weight`.

En inferencia se recomienda cargar el modelo con `dtype=torch.float32` y `attn_implementation="flash_attention_2"`, y luego convertir solo el backbone a BF16 (`model.model.to(torch.bfloat16)`) para mantener la cabeza de puntuacion en FP32 sin perdida apreciable de precision numerica.

## Capacidades

- Puntuacion de respuestas mediante un escalar unico, utilizable como reward model en ranking pairwise (Bradley-Terry).
- Evaluacion de calidad de respuestas en el dominio medico: adecuacion clinica, precision terminologica y consistencia con la rubrica.
- Soporte para contextos largos (hasta 16384 tokens en entrenamiento), lo que permite evaluar respuestas extensas y prompts con historial clinico.
- No es un modelo generativo: no produce texto, solo puntuaciones.
- Compatible con la libreria `transformers` (`AutoModelForSequenceClassification`, `num_labels=1`) y con `text-embeddings-inference` en despliegues endpoint.
- Uso en pipelines de RLHF, DPO, best-of-N y evaluacion automatica de respuestas generadas por LLMs.
- Multi-idioma: no disponible de forma explicita (cobertura idiomatica del backbone no detallada en la model card).
- Tool calling y agentes: no aplica de forma directa, al no ser un modelo generativo con decodificacion autoregresiva.

## Casos de uso

- Evaluacion automatica de respuestas clinicas: dada una pregunta medica y dos respuestas candidatas, el modelo asigna puntuaciones y determina la preferida para construir rankings y auditar asistentes clinicos.
- Ajuste RLHF en LLMs medicos: usar la puntuacion como reward en PPO/DPO para alinear un modelo generativo con respuestas preferidas por especialistas.
- Best-of-N en produccion sanitaria: generar N respuestas candidatas con un LLM medico y seleccionar la mejor segun la puntuacion del reward model, reduciendo respuestas con menor calidad antes de mostrarlas al profesional.
- Filtrado de datasets medicos: puntuar pares de respuestas anotadas para depurar y priorizar datos de entrenamiento en pipelines de data-centric AI.
- Monitorizacion de regresiones en chatbots clinicos: integrar el modelo en CI/CD para detectar degradaciones de calidad en nuevas versiones de un asistente, comparando la puntuacion media de un banco de prompts de validacion.
- Sistemas de evaluacion por rubricas (LLM-as-a-judge asistido): combinar el reward model con rubric scoring para revisiones de protocolos y documentos medicos extensos ademas de 16k tokens de contexto.
- Investigacion en reward modeling: uso como checkpoint de referencia en experimentos de RLHF sobre dominios especializados, permitiendo comparar frente a modelos base generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia con pesos en FP32: aproximadamente 30 GB solo de pesos, mas activaciones y overhead de contexto (puede superar 40-60 GB con `max_length=16384`).
- VRAM en BF16 (backbone) + FP32 (cabeza): aproximadamente 15-16 GB de pesos, mas activaciones; requiere refactorizar el cargado como en la model card.
- GPU recomendadas: H100 80GB o A100 80GB para FP32 completo con contextos largos; A100 40GB o L40S para BF16 en contextos moderados.
- Consumer GPU: con BF16 el backbone cabe en RTX 4090 (24 GB) para contextos cortos; con FP32 completo no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: `transformers` (con `flash_attention_2` en Ampere/Hopper), `text-embeddings-inference` (tag de la model card), y despliegue como endpoint en Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Entrenamiento de referencia: 4x H100 80GB con FSDP2, `global_batch_size=64`, 16384 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`Skywork-Reward-V2-Llama-3.1-8B-RubricHub-medical`) | 7.504.928.768 | 16384 (entrenamiento) | Medico | No disponible | Hugging Face (`gyouk`) |
| `Skywork/Skywork-Reward-V2-Llama-3.1-8B` | ~7,5B | no disponible en esta ficha | General | No disponible en esta ficha | Hugging Face (`Skywork`) |
| Reward models Llama 3.1 8B generalistas (p. ej. de la familia Skywork-Reward-V2) | ~7,5B | no disponible en esta ficha | General | No disponible en esta ficha | Hugging Face |

No se dispone de mas alternativas documentadas en la informacion proporcionada; los datos de licencia y contexto del modelo base no estan explicitados en la model card citada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde a prompts con texto, solo puntuaciones; su uso requiere un LLM generador y un pipeline de ranking.
- Niche medico: la especializacion puede reducir el rendimiento fuera de ese dominio; no se han publicado evaluaciones cruzadas.
- Riesgo de alucinacion del LLM supervisado no mitigado completamente: el reward model acota, pero no garantiza veracidad clinica; no debe usarse como unico criterio de seguridad.
- Sesgos conocidos: no disponibles; hereda los sesgos del backbone `Skywork-Reward-V2-Llama-3.1-8B` y del dataset `RubricHub-RM-Distill-v2-dedup-medical-split-v1`.
- Contexto limitado a 16384 tokens durante entrenamiento, con truncamiento por la derecha; prompts mas largos pueden perder informacion relevante.
- Licencia no especificada: antes de uso comercial es necesario verificar la licencia del modelo base y del dataset.
- Checkpoint intermedio (`0.50ep`, step 500): puede no representar el mejor estado de convergencia; la model card no reporta metricas de validacion finales.
- El repo ocupa 30,0 GB por los pesos en FP32; conviene aplicar BF16 al backbone en inferencia para reducir requisitos de VRAM, verificando que la cabeza `score` se mantiene en FP32.
- Idiomas soportados no documentados: cobertura multilingue del backbone no verificada en esta ficha.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
