# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.25ep es un modelo de recompensa discriminativo (reward model) de tipo Bradley-Terry desarrollado por el usuario gyouk, obtenido mediante ajuste fino supervisado de Skywork/Skywork-Reward-V2-Llama-3.1-8B. Se ha entrenado sobre el subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1 (422.293 ejemplos de entrenamiento y 22.074 de validación), y el checkpoint publicado corresponde al paso 413 (época 0,2504) de un entrenamiento de una época con `global_batch_size=256` y `lr=1e-6`.

El modelo no genera texto libre: su tarea es puntuar respuestas o pares (prompt, respuesta) y emitir una puntuación escalar utilizada en RLHF, DPO, selección de candidatos o filtrado de datos en dominios médicos. Su relevancia radica en que la base Llama 3.1 de 8B con ventana de contexto de 128.000 tokens permite evaluar respuestas muy largas (hasta `max_length=16384` durante el entrenamiento), algo poco frecuente en modelos de recompensa de este tamaño.

La arquitectura es un transformer decoder de Llama 3.1 con cabeza de clasificación de un único label (`score.weight`), entrenado con precisión mixta BF16 en el backbone y FP32 estricto en la cabeza y en la pérdida Bradley-Terry. Los pesos se publican en FP32 completo, lo que explica el tamaño de repositorio de 30,0 GB para unos 7.504.928.768 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de tipo Llama (Llama 3.1) con cabeza de clasificación de un único label (`score.weight`), pérdida Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en la base Llama 3.1 8B; `max_length=16384` con truncado por la derecha durante el entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan ficheros GGUF ni AWQ/GPTQ en la información disponible) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, `torch.float32`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model discriminativo construido sobre Llama 3.1 8B con una cabeza lineal que produce una puntuación escalar por par (prompt, respuesta). El ajuste fino se realizó sobre el subconjunto `medical` de ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1, con 422.293 muestras de entrenamiento y 22.074 de validación, usando pérdida Bradley-Terry sobre pares preferidos y datos segmentados por rubrica (tags `rubrichub`, `medical`, `bradley-terry`).

El entrenamiento empleó PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384` y truncado por la derecha, `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05` y 1 época. La precisión de cómputo fue BF16 en el backbone con pesos maestros en FP32 y cabeza de puntuación y pérdida estrictamente en FP32. El checkpoint publicado corresponde al paso 413 (época 0,2504), y los pesos finales se guardaron en FP32 completo, incluida `score.weight`. En inferencia se recomienda cargar en FP32 y convertir el backbone a BF16 para preservar la cabeza en FP32.

## Capacidades

- Puntuación de respuestas: asigna un score escalar a un par (prompt, respuesta) o a una conversación completa, apto para ranking de candidatos y comparación por pares.
- Evaluación de preferencias con formulación Bradley-Terry, útil para construir conjuntos de datos de preferencias y para entrenar políticas con RLHF o DPO.
- Filtrado de datos médicos: al haberse afinado sobre el subconjunto `medical`, está orientado a discriminar calidad en contenido sanitario y de rubricas clínicas.
- Manejo de entradas largas: entrenado con `max_length=16384`, relevante para historiales clínicos, informes extensos o razonamientos largos.
- Integración con la librería transformers como `AutoModelForSequenceClassification` con `num_labels=1`.
- Compatible con text-embeddings-inference y con endpoints (tags `text-embeddings-inference`, `endpoints_compatible`).
- No se documentan capacidades de generación de texto, tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Selección de respuestas en asistentes médicos: dado un prompt clínico y varias respuestas candidatas de un LLM, el modelo puntúa cada una y permite elegir la mejor usando el score escalar de la cabeza Bradley-Terry.
- Construcción de datasets de preferencias para DPO: el modelo ordena pares (respuesta A, respuesta B) y proporciona la señal de preferencia necesaria para crear pares `chosen`/`rejected` a escala, incluidos los 422.293 ejemplos ya etiquetados en el dataset de entrenamiento.
- Filtrado de corpus sintéticos médicos: puntuación masiva de respuestas generadas por modelos como Qwen3.5-9B para descartar las de baja calidad antes de incorporarlas a un pipeline de entrenamiento.
- Evaluación offline de un asistente sanitario: uso como métrica automática de calidad al comparar versiones de un modelo sobre un banco de prompts médicos, aprovechando el contexto de hasta 16.384 tokens para conversaciones multi-turno.
- Re-ranking en pipelines de recuperación aumentada (RAG) sanitario: puntuar respuestas generadas a partir de fragmentos recuperados y ordenar variantes antes de mostrarlas al usuario.
- Control de calidad en generación de informes clínicos largos: evaluar borradores de informes de hasta 16.384 tokens para detectar respuestas incompletas o incoherentes en un flujo de revisión previa a validación humana.
- Investigación en alineación: servir como señal de recompensa en experimentos de RLHF o como modelo de referencia para medir la calidad de políticas médicas frente a una base Llama genérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta el esquema de evaluación (backbone en BF16 con cabeza de puntuación en FP32), sin métricas de accuracy, win rate ni comparaciones numéricas con otros reward models.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 completo: aproximadamente 30 GB solo para pesos (7,5B × 4 bytes), más activaciones, por lo que encaja en una GPU de 40 GB (A100 40GB) o 80 GB (H100, A100 80GB).
- Configuración recomendada por el autor: backbone en BF16 y cabeza en FP32, con lo que los pesos ocupan unos 15 GB y el modelo puede ejecutarse en una RTX 4090 de 24 GB o en una A6000 de 48 GB, siempre ajustando la longitud de secuencia.
- Para secuencias cercanas a 16.384 tokens, la memoria de activaciones crece de forma significativa; se recomienda `attn_implementation="flash_attention_2"` (usado en el ejemplo oficial) y GPUs de 40-80 GB.
- Entrenamiento original: 4 × H100 80 GB con FSDP2, `global_batch_size=256`, BF16 y pesos maestros FP32.
- Opciones de despliegue documentadas: transformers (`AutoModelForSequenceClassification` con `num_labels=1`) y text-embeddings-inference (etiqueta `endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la información disponible, y al no haber ficheros GGUF publicados no hay ruta de cuantización lista.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.25ep | 7,50B | 128.000 (entrenado a 16.384) | Reward model Bradley-Terry, subconjunto médico | no disponible | Base: Skywork-Reward-V2-Llama-3.1-8B |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 8B (aprox.) | 128.000 | Reward model generalista | no disponible en la información proporcionada | Modelo base del que deriva este checkpoint |
| ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1 | dataset, no modelo | no disponible | Dataset de preferencias por rubricas | no disponible | Corpus de entrenamiento (medicina, 422.293/22.074 muestras) |
| Otros reward models de 8B (p. ej. familias basadas en Llama 3.1) | no disponible | no disponible | Reward model | no disponible | No se dispone de datos comparativos en la información suministrada |

## Limitaciones y advertencias

- Sesgos: al estar afinado sobre un subconjunto `medical` de un dataset generado con un modelo Qwen3.5-9B, hereda los sesgos y el estilo del generador de datos; la puntuación fuera de dominio puede degradarse notablemente.
- Riesgo de sobreajuste: el checkpoint corresponde a la época 0,2504 (paso 413) de 1 época planificada, por lo que el entrenamiento está incompleto y el comportamiento puede no ser estable ni representativo del modelo final.
- Alucinación: es un modelo de puntuación, no genera texto, pero puede asignar puntuaciones altas a respuestas plausibles pero factualmente incorrectas si el dataset de preferencias no penaliza ese patrón.
- Idioma: no se documentan los idiomas soportados; no hay garantía de que el subconjunto médico cubra contenido en castellano.
- Licencia: la licencia no está indicada en el repositorio, lo que bloquea su uso comercial sin aclaración previa con el autor; debe revisarse también la licencia de Skywork/Skywork-Reward-V2-Llama-3.1-8B, base del modelo.
- Descarga y tracción: 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria ni resultados publicados, lo que desaconseja su uso en producción sin evaluación propia.
- Precisión numérica: la pérdida Bradley-Terry en FP32 implica que cualquier cuantización del fichero de pesos (p. ej. a BF16 completo) puede alterar el ranking de candidatos; la model card recomienda mantener la cabeza de puntuación en FP32.
- Coste de almacenamiento: los pesos en FP32 ocupan 30,0 GB, sensiblemente más que una versión BF16 equivalente.
- Contexto efectivo: aunque la base soporta 128.000 tokens, el entrenamiento usó `max_length=16384` con truncado por la derecha; secuencias más largas quedan truncadas y pueden perder la parte final de la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
