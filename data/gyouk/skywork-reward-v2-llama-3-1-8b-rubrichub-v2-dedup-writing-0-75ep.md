# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.75ep es un modelo de recompensa (reward model) de tipo Bradley-Terry obtenido por ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B, a su vez derivado de la arquitectura Llama 3.1 de 8B parametros. Lo publica el usuario gyouk en Hugging Face y esta especializado en la evaluacion de respuestas dentro del subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup.

El modelo no genera texto: es un clasificador de secuencias con una cabeza escalar (`score`) que asigna una puntuacion de preferencia a una respuesta dada, lo que lo hace util como componente de sistemas de RLHF, DPO o filtrado de datos sinteticos. Se distribuye como checkpoint intermedio de un entrenamiento de una epoca, concretamente en el paso 558 (epoch 0,75), y conserva los pesos en FP32 completo.

Su relevancia es acotada y muy especifica: se trata de un artefacto de investigacion sin descargas ni validacion publica, pensado para experimentacion con reward models especializados en calidad de escritura, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar para Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el model card sugiere BF16 para el backbone) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, `torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork-Reward-V2-Llama-3.1-8B, un reward model basado en el transformer decoder-only de Llama 3.1 con 8.000 millones de parametros, al que se le anade una cabeza lineal de una sola salida (`score`) para producir un escalar de recompensa. La formulacion es Bradley-Terry discriminativa: el modelo puntua respuestas individuales y la perdida compara pares preferido/rechazado.

El ajuste fino se realizo sobre el subconjunto `writing` de ChuGyouk/RubricHub-RM-Distill-v2-dedup con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una sola epoca. La precision de entrenamiento combina computo en BF16 en el backbone, pesos maestros en FP32 y cabeza `score` y perdida Bradley-Terry estrictamente en FP32. El checkpoint publicado corresponde al paso 558 (epoch 0,75), por lo que no es el modelo final de la epoca.

## Capacidades

- Puntuacion de preferencia: asigna un escalar de recompensa a una respuesta de texto, util para ranking y filtrado.
- Evaluacion especializada en escritura: el ajuste se limita al subconjunto `writing` del dataset RubricHub, por lo que su senal esta sesgada hacia criterios de calidad de redaccion.
- Clasificacion de secuencias: se carga con `AutoModelForSequenceClassification` con `num_labels=1`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Filtrado de datos sinteticos de escritura: puntuar grandes lotes de respuestas generadas y descartar las de menor recompensa antes de incorporarlas a un dataset de entrenamiento.
- RLHF y DPO: usar la puntuacion como recompensa o como senal de preferencia en pipelines de alineamiento centrados en calidad de redaccion.
- Evaluacion automatica de respuestas largas: con contexto de 16.384 tokens puede puntuar documentos completos sin truncar en la mayoria de casos.
- Ranking de candidatos en sistemas de generacion multiple: ordenar varias respuestas generadas por un LLM y seleccionar la mejor segun el reward model.
- Investigacion en reward models: al ser un checkpoint intermedio (epoch 0,75) con pesos FP32, sirve para estudiar dinamica de entrenamiento y calibracion.
- Control de calidad en pipelines editoriales: detectar respuestas de baja calidad en tareas de redaccion asistida antes de la revision humana.
- Destilacion de rubricas: el dataset de origen (RubricHub-RM-Distill) sugiere su uso para transferir criterios de evaluacion basados en rubricas a un modelo discriminativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, mas activaciones; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en BF16 (backbone): alrededor de 15 GB para pesos, viable en RTX 4090 (24 GB) con margen limitado segun longitud de secuencia.
- Configuracion recomendada por el autor: backbone en BF16 con cabeza `score` en FP32 y `flash_attention_2`.
- Despliegue: transformers con `AutoModelForSequenceClassification`; los tags indican compatibilidad con text-embeddings-inference y endpoints compatibles.
- vLLM, llama.cpp u Ollama no estan indicados en la informacion disponible; al ser un modelo de clasificacion con cabeza escalar, su soporte en esos motores no esta garantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.75ep) | 7,5B | 16.384 | Reward model Bradley-Terry especializado en writing | no disponible | 0 descargas, 0 likes |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | 7,5B | no disponible | Reward model generalista | no disponible | Repositorio oficial de Skywork |
| Modelos de recompensa de 7-8B de otros laboratorios (p. ej. familias RewardBench) | 7-8B | variable | Reward model generalista | variable | Publicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 558, epoch 0,75), no el modelo final del entrenamiento; su calidad puede ser inferior a la de un checkpoint completo.
- Especializacion estrecha: entrenado solo en el subconjunto `writing`, por lo que su senal fuera de tareas de redaccion es poco fiable.
- Sin descargas ni likes ni evaluacion publica: no hay evidencia externa de su calidad.
- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el modelo base.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Riesgo de sesgo heredado del dataset de destilacion de rubricas y del modelo base Llama 3.1.
- Al ser un reward model, puede ser explotado (reward hacking) si se usa como objetivo de optimizacion sin regularizacion.
- Pesos en FP32: el repositorio ocupa 30 GB, lo que encarece el almacenamiento y la carga.
- No es un modelo generativo: no debe usarse para producir texto.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
- Papers, blogs, repos y demos adicionales: no disponible
