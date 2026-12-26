# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.75ep es un modelo de recompensa discriminativo (reward model) basado en el esquema Bradley-Terry, obtenido por ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta orientado a la evaluacion de respuestas generadas por modelos de lenguaje, con un enfasis declarado en el ambito medico.

El modelo se entrena sobre el subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1, con 422.293 ejemplos de entrenamiento y 22.074 de validacion, y se publica en el checkpoint `0.75ep` (paso 1239, epoca 0.7511). Su utilidad practica es puntuar respuestas y servir como senal de preferencia en pipelines de RLHF, RLAIF o seleccion de candidatos (best-of-N), especialmente en dominios clinicos o de salud.

Con 7.504.928.768 parametros y un repositorio de 30 GB en safetensors, la relevancia actual reside en que ofrece una cabeza de puntuacion en FP32 con backbone en BF16, pensada para conservar precision numerica en la comparacion de pares, y se integra con la libreria transformers y con Text Embeddings Inference para despliegue como endpoint compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) con cabeza de clasificacion de secuencia (`AutoModelForSequenceClassification`, `num_labels=1`) y objetivo Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16384 tokens (`max_length=16384` durante el entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en FP32 y el uso recomendado es backbone BF16 con cabeza de puntuacion FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos guardados en `torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model de la familia Llama 3.1 de 8B parametros, y lo adapta como clasificador de secuencia con una unica etiqueta de salida que actua como puntuacion escalar. El ajuste fino se realizo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `global_batch_size=256`, `lr=5e-7`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una unica epoca, truncando las secuencias a 16384 tokens por la derecha. El entrenamiento empleo computo BF16 en el backbone, pesos maestros en FP32 y una cabeza `score` y perdida Bradley-Terry estrictamente en FP32.

La innovacion tecnica destacable es ese reparto de precision: el backbone se ejecuta en BF16 para reducir memoria y aumentar throughput, mientras que la cabeza de puntuacion permanece en FP32 para evitar perdida numerica al comparar pares de respuestas. El conjunto de datos de entrenamiento tiene 422.293 ejemplos de entrenamiento y 22.074 de validacion, procedentes del subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1. No se detalla la composicion interna del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del ajuste con perdida Bradley-Terry.

## Capacidades

- Puntuacion de respuestas: asigna una puntuacion escalar a una respuesta dada una instruccion o contexto, en el esquema Bradley-Terry.
- Comparacion de pares: permite ordenar dos respuestas candidatas y construir preferencias para RLHF o RLAIF.
- Clasificacion de texto (`text-classification`, pipeline declarada en el Hub) con una sola etiqueta numerica.
- Razonamiento sobre contexto largo: ventana de 16384 tokens, adecuada para historiales clinicos o conversaciones extensas.
- Dominio medico: entrenado sobre el subconjunto `medical` del dataset de referencia, lo que orienta su senal de preferencia a contenido sanitario.
- Integracion con ecosistema transformers y Text Embeddings Inference, con soporte de `attn_implementation="flash_attention_2"`.
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Seleccion de mejores respuestas en best-of-N para asistentes medicos: el modelo puntua N respuestas candidatas generadas por un LLM y se elige la de mayor puntuacion, aprovechando su entrenamiento sobre el subconjunto `medical`.
- RLHF/RLAIF en dominio sanitario: la puntuacion del reward model se usa como recompensa en un bucle de optimizacion de politicas de un modelo generador, con la cabeza FP32 aportando estabilidad en la senal.
- Filtrado de datos de entrenamiento: puntuar pares de respuestas de un corpus clinico para descartar las de baja calidad antes de reentrenar un modelo generador.
- Evaluacion automatica de respuestas en QA biomedico: con contexto de hasta 16384 tokens, puede puntuar respuestas que requieren leer un historial o articulo largo completo.
- Sistemas de moderacion o priorizacion de contenido clinico: ordenar respuestas por preferencia estimada para decidir cuales se muestran o requieren revision humana.
- Investigacion en modelos de recompensa: como punto de partida para ablaciones sobre datos rubricados (`rubrichub`), ajuste de hiperparametros o comparativas de reward models de 8B.
- Integracion como endpoint de inferencia: mediante Text Embeddings Inference puede exponerse como servicio compatible con clientes HTTP para puntuar lotes de pares en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32 completo (formato en que se publican los pesos): aproximadamente 30 GB solo para pesos, mas activaciones y cache KV, lo que exige al menos 40-48 GB de VRAM.
- Uso recomendado (backbone BF16 + cabeza FP32): en torno a 15-16 GB para pesos, con overhead de activaciones segun la longitud de secuencia; encaja en GPU de 24 GB o superiores.
- GPU recomendadas: H100 80GB o A100 40/80GB para entrenamiento o inferencia con secuencias de 16384 tokens; RTX 4090 (24 GB) viable en inferencia si se controla la longitud de contexto y el tamano de lote.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 4090 o RTX 3090 con el backbone en BF16 y longitudes moderadas; con cuantizacion no se documentan recetas oficiales.
- Opciones de despliegue: transformers (carga directa con `AutoModelForSequenceClassification`), Text Embeddings Inference para servicio de endpoints; vLLM, llama.cpp, Ollama o TGI no aparecen documentados para este checkpoint.
- Latencia y throughput: no disponibles. El entrenamiento se ejecuto con 4x H100 80GB y `global_batch_size=256`, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Skywork-Reward-V2-Llama-3.1-8B-DRRM-...-0.75ep) | 7.504.928.768 | 16384 | Reward model Bradley-Terry (fine-tune medico) | no disponible | Hugging Face, repositorio de 30 GB |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 8B (familia Llama 3.1) | no disponible | Reward model | no disponible | Hugging Face (modelo base) |
| Otros reward models de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: antes de uso comercial es imprescindible verificar los terminos del repositorio y, por herencia, los del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B y la licencia de Llama 3.1.
- Modelo especializado en el subconjunto `medical`: su senal de preferencia puede degradarse fuera de dominio y no debe extrapolarse a tareas generales sin validar.
- No es un modelo generativo: no produce texto ni respuestas, solo puntuaciones; no dispone de tool calling ni capacidades de agente documentadas.
- Riesgo de sesgo y de alucinacion heredado del modelo base y de los datos rubricados de entrenamiento; no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas soportados no declarados: aunque la arquitectura Llama 3.1 es multilingue, no hay confirmacion de cobertura linguistica para este fine-tune.
- Los pesos se publican en FP32 (30 GB), lo que incrementa requisitos de almacenamiento y VRAM; cargarlos en otra precision sin respetar el reparto BF16/FP32 puede alterar ligeramente el ranking de pares.
- Checkpoint intermedio (`0.75ep`, paso 1239): no es el final del entrenamiento y no se ha documentado su curva de validacion.
- Sin datos de benchmarks publicados: la calidad relativa frente a otros reward models no esta verificada.
- Fecha de creacion reciente y escasa traccion (0 descargas, 0 likes en el momento de la consulta): el repositorio no cuenta con validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
