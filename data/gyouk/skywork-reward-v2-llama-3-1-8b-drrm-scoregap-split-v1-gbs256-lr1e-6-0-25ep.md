# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.25ep es un modelo de recompensa (reward model) discriminativo basado en el esquema Bradley-Terry, obtenido mediante ajuste fino del modelo Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta especializado en evaluacion de respuestas dentro del dominio medico, usando el subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1.

El modelo tiene 7.504.928.768 parametros (aproximadamente 7,5 mil millones) y se distribuye en formato safetensors con pesos en FP32, lo que explica un tamano de repositorio de 30,0 GB. Su proposito es puntuar pares de respuestas o respuestas individuales para tareas de RLHF, filtrado de datos y evaluacion automatica de calidad, y es relevante porque aplica un flujo de entrenamiento con precisión mixta controlada (backbone en BF16 y cabeza de puntuacion en FP32 estricto) sobre un dataset de gran volumen (308.114 ejemplos de entrenamiento y 16.416 de validacion).

El checkpoint corresponde al 25% de una epoca (paso 301) de un entrenamiento de una sola epoca con FSDP2 sobre 8 GPU H100 de 80 GB, con `global_batch_size=256`, `lr=1e-6` y truncamiento a la derecha a `max_length=16384`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) con cabeza de clasificacion de regresion (`num_labels=1`) para puntuacion Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento (truncamiento a la derecha); contexto nativo de Llama 3.1 no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en FP32; no se documentan variantes GGUF, AWQ, GPTQ ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, `torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model de la familia Llama 3.1 con 7,5 mil millones de parametros y una cabeza de clasificacion de una sola salida (`num_labels=1`) que produce una puntuacion escalar. El ajuste fino se realiza con una formulacion Bradley-Terry discriminativa, es decir, el modelo aprende a asignar puntuaciones a respuestas de modo que la preferida en cada par obtenga una puntuacion mayor.

El entrenamiento se llevo a cabo con PyTorch FSDP2 sobre 8 GPU H100 de 80 GB, con `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una sola epoca sobre el subconjunto `medical` del dataset DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1 (308.114 ejemplos de entrenamiento y 16.416 de validacion). La secuencia maxima fue de 16.384 tokens con truncamiento a la derecha. La innovacion tecnica destacable es la precision: el backbone se entrena en BF16 con pesos maestros en FP32, mientras que la cabeza `score` y la perdida Bradley-Terry se mantienen estrictamente en FP32, y los pesos finales se guardan en FP32 completo. El checkpoint publicado corresponde al paso 301, equivalente a 0,25 epocas. El experimento esta registrado en Weights & Biases con el nombre de run `verl-DRRM-rm-ft` / `h100-skywork-v2-llama3.1-8b-medical-scoregap-split-v1-gbs256-lr1e-6` (proyecto `hopittss`).

## Capacidades

- Puntuacion de respuestas: asigna una puntuacion escalar a un texto de entrada para tareas de ranking y seleccion de respuestas.
- Modelado de preferencias Bradley-Terry: apto para entrenamiento con RLHF, DPO o filtrado de datos por pares.
- Clasificacion de texto: la pipeline declarada en el Hub es `text-classification` con una unica etiqueta de salida.
- Evaluacion en dominio medico: ajustado especificamente sobre el subconjunto `medical` del dataset de entrenamiento.
- Procesamiento de entradas largas: entrenado con secuencias de hasta 16.384 tokens.
- Soporte de inferencia en BF16 con cabeza FP32: el autor documenta un flujo de evaluacion que mantiene el backbone en BF16 y la cabeza `score` en FP32 sin perdida de precision.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito; al ser un reward model, su salida es una puntuacion, no texto generado.

## Casos de uso

- Filtrado de datos de entrenamiento en dominio medico: el modelo puntua respuestas candidatas generadas por un LLM y permite descartar las de menor calidad antes de construir un dataset de ajuste supervisado o de preferencias.
- RLHF y DPO en asistentes clinicos: sirve como reward model para optimizar politicas de generacion de respuestas medicas, comparando pares de respuestas y penalizando las peores.
- Evaluacion automatica de calidad en pipelines de QA medico: se usa para asignar una puntuacion escalar a cada respuesta producida por un sistema y detectar regresiones entre versiones del modelo generador.
- Seleccion best-of-N en generacion de respuestas: dada una pregunta y N respuestas candidatas de un LLM, el reward model puntua cada una y se elige la de mayor puntuacion.
- Construccion de datasets de preferencias sinteticas: al puntuar pares de respuestas se pueden etiquetar automaticamente como preferidas o rechazadas para entrenar modelos posteriores.
- Monitorizacion de calidad en produccion: integrado como clasificador de texto en un endpoint de inferencia de texto (el Hub declara compatibilidad con text-embeddings-inference y endpoints), permite puntuar respuestas en tiempo real y activar alertas cuando la puntuacion cae por debajo de un umbral.
- Investigacion sobre recompensas en dominios especializados: permite estudiar el efecto de la especializacion por dominio (medico) frente a reward models generalistas en el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (RewardBench, RM-Bench, MMLU u otros) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP32 (7,5 mil millones de parametros) se requieren aproximadamente 30 GB solo para los pesos, mas overhead de activaciones; en BF16 el backbone ocupa unos 15 GB y la cabeza FP32 es despreciable, por lo que el total practico ronda los 16-18 GB con secuencias moderadas. Con secuencias de 16.384 tokens las activaciones incrementan notablemente el consumo.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento o inferencia con secuencias largas; A100 40 GB o L40S 48 GB para inferencia en BF16 con contexto moderado.
- GPU de consumo: en BF16 cabe en una RTX 4090 de 24 GB con contexto corto o moderado; en FP32 completo no cabe en ninguna GPU de consumo actual. No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) que reduzcan el requisito.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (flujo documentado por el autor), text-embeddings-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.25ep | 7,5 B | 16.384 (entrenamiento) | Reward model Bradley-Terry, dominio medico | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7,5 B (mismo backbone) | no disponible en la informacion proporcionada | Reward model generalista | no disponible en la informacion proporcionada | Hugging Face (Skywork) |
| Otros reward models de 7-8 B de la familia Llama | no disponible | no disponible | Reward model | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye datos de benchmarks ni especificaciones de alternativas. No se dispone de numeros de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un reward model, no un modelo generativo: no produce texto, solo una puntuacion escalar; no debe usarse como chatbot ni como generador.
- Especializacion en dominio medico: el ajuste se realizo sobre el subconjunto `medical` del dataset, por lo que su comportamiento fuera de ese dominio no esta caracterizado y puede degradarse.
- Checkpoint intermedio: corresponde al 25% de una epoca (paso 301), no a un entrenamiento completado; el autor no documenta si existen checkpoints posteriores ni cual es el mejor.
- Riesgo de sobreajuste a sesgos del dataset de entrenamiento: el modelo hereda los sesgos de los datos de preferencias utilizados, que no se describen en detalle.
- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- Idiomas no disponibles: no se documenta que idiomas cubre el ajuste, por lo que el rendimiento multilingue es desconocido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta justificar su eleccion en produccion.
- Requisitos de memoria elevados en FP32: los pesos guardados en FP32 (30 GB de repositorio) obligan a convertir a BF16 para inferencia practica, y el flujo documentado requiere mantener la cabeza en FP32 para reproducir el comportamiento de entrenamiento.
- Sin cuantizaciones oficiales: no hay versiones GGUF, AWQ ni GPTQ publicadas, lo que limita el despliegue en hardware de consumo.
- Fecha de creacion futura en los metadatos del Hub (2026-12-31): conviene verificar la procedencia y el estado del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-ScoreGap-split-v1-gbs256-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-ScoreGap-split-v1
- Run de Weights & Biases: proyecto `hopittss`, run `h100-skywork-v2-llama3.1-8b-medical-scoregap-split-v1-gbs256-lr1e-6` (no se proporciona URL directa en la informacion disponible)
