# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-1.00ep

## Resumen

Este repositorio contiene un modelo de recompensa discriminativo (reward model) obtenido mediante ajuste fino del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B, publicado por el usuario gyouk. El modelo sigue el paradigma Bradley-Terry: recibe una conversacion o pares de respuestas y emite una puntuacion escalar con la que se puede ordenar la calidad de las respuestas generadas por otros modelos.

El ajuste se ha realizado sobre un subconjunto del dataset DRRM-RubricHub-T1-T3-Proc-split-v1 centrado en el ambito medico, con 422.293 ejemplos de entrenamiento y 22.074 de validacion. La arquitectura es la de Llama 3.1 de 8B parametros (7.504.928.768 parametros de pesos completos segun los metadatos del Hub), con una cabeza de clasificacion de una salida (`score.weight`) que funciona como cabecera de puntuacion.

Su relevancia es coyuntural y de nicho: se trata de un artefacto experimental de un solo epoch, con 0 descargas y 0 likes en el momento de la consulta, util como referencia para pipelines de RLHF/DPO, filtrado de datos sinteticos y evaluacion automatizada en dominios clinicos, pero sin validacion publica externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1) con cabeza de clasificacion de una etiqueta (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con `max_length=16384` (truncado por la derecha); el contexto nativo de Llama 3.1 es de 131.072 tokens |
| Tipos de cuantizacion | No disponible (los pesos se guardan en FP32 completo; la model card describe inferencia con backbone BF16 y cabeza `score` en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers; tag `text-embeddings-inference`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model de la familia Llama 3.1 8B, y se reentrena como clasificador binario de preferencias segun el esquema Bradley-Terry: la salida escalar (cabeza `score`) se emplea en una perdida de tipo Bradley-Terry sobre pares elegido/rechazado. No se documenta el dataset preentrenado del modelo base ni su composicion, solo el dataset de ajuste.

El ajuste fino se ejecuto con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384` y truncado por la derecha, `global_batch_size=256`, tasa de aprendizaje `lr=5e-7`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y un unico epoch (checkpoint `final`, step `final`). La precision de entrenamiento combina computo del backbone en BF16 con pesos maestros en FP32 y una cabeza `score` y perdida Bradley-Terry estrictamente en FP32. Los pesos publicados estan en FP32 completo, incluida `score.weight`, lo que explica el tamano del repositorio (30,0 GB) frente a un 8B en BF16.

## Capacidades

- Puntuacion de preferencias: asigna un score escalar a un par (consulta, respuesta) o a una conversacion completa, util para ranking.
- Clasificacion mediante `AutoModelForSequenceClassification` con una unica etiqueta de salida.
- Integracion con el ecosistema transformers y con `text-embeddings-inference` (etiqueta incluida en el repositorio).
- Entrenamiento orientado al dominio medico y a rúbricas (tags `medical` y `rubrichub`).
- Inferencia con FlashAttention 2 segun el ejemplo de la model card.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio: es un modelo de recompensa, no un modelo de chat.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- RLHF/DPO y RL con recompensa: el modelo actua como recompensa escalar en pipelines donde un generador produce candidatos y este modelo los ordena por calidad, aprovechando que su cabeza de score se entrena explicitamente con perdida Bradley-Terry.
- Filtrado de datos sinteticos medicos: en un corpus de respuestas generadas para preguntas clinicas, el score permite descartar las respuestas peor valoradas antes de reutilizarlas para nuevo entrenamiento.
- Evaluacion automatica de asistentes clinicos: comparar dos versiones de un asistente comparando la distribucion de scores sobre el mismo conjunto de consultas medicas.
- Seleccion de la mejor de N respuestas en produccion: dado un generador que produce varias respuestas a una consulta medica, el reward model elige la mejor segun el score.
- Investigacion en evaluacion con rubricas: el dataset de entrenamiento proviene de un conjunto etiquetado como RubricHub, por lo que es un candidato natural para estudios sobre coherencia entre rúbricas y puntuaciones aprendidas.
- Validacion de prompt engineering: cuantificar si un cambio en la instruccion de sistema mejora la calidad puntuada de las respuestas en un dominio restringido.
- Linea base para experimentos de alineacion: al tratarse de un ajuste de un solo epoch con hiperparametros documentados, sirve como referencia reproducible frente a otros checkpoints del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en FP32: los pesos publicados suman 7.504.928.768 parametros, aproximadamente 30 GB en FP32, lo que no cabe en una GPU de consumo de 24 GB.
- VRAM en BF16 (si se convierte el backbone, como sugiere la model card): aproximadamente 15 GB de pesos, mas activaciones dependientes de la longitud de secuencia; con `max_length=16384` el coste de activaciones puede ser elevado.
- GPU recomendadas para inferencia a 16K de contexto: H100 80 GB o A100 80 GB; en GPU de consumo, el ajuste en BF16 puede entrar en una RTX 4090 de 24 GB solo con secuencias cortas y gestion cuidadosa de memoria.
- GPU de entrenamiento documentadas: 4x H100 80 GB con FSDP2.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification` y `AutoTokenizer`) y `text-embeddings-inference`, segun las etiquetas del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-1.00ep | 7.504.928.768 | 16.384 tokens | No disponible | Repositorio Hugging Face con 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible | Disponible en Hugging Face como base del ajuste |
| Otros reward models de ~8B en el ecosistema | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Es un ajuste de un unico epoch sobre un subconjunto medico: la generalizacion fuera del dominio clinico no esta documentada.
- La licencia no figura en el repositorio, de modo que el uso comercial debe considerarse no aclarado hasta consultar al autor y al modelo base.
- El repositorio tiene 0 descargas y 0 likes; no existe validacion independiente publicada.
- Los pesos se distribuyen en FP32 (30 GB): el uso requiere conversion explicita a BF16 del backbone para ser practico, con el riesgo de discrepancia numerica si no se mantiene la cabeza `score` en FP32.
- Con longitudes de hasta 16.384 tokens, el consumo de memoria de activaciones crece con la secuencia y puede provocar OOM en GPU de 24 GB.
- Riesgo de alucinacion no aplica de forma directa (el modelo no genera texto), pero el score puede sobrevalorar respuestas plausibles y facticamente incorrectas propias del dominio de entrenamiento.
- No se documentan sesgos, cobertura linguistica ni comportamiento multilingue; los idiomas soportados figuran como no disponibles.
- El truncado por la derecha a 16K implica que conversaciones mas largas pierden informacion del final, lo que puede sesgar el score en contextos extensos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
