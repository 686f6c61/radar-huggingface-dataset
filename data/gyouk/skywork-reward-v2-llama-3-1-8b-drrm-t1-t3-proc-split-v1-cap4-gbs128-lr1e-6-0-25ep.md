# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.25ep es un modelo de recompensa (reward model) discriminativo de tipo Bradley-Terry, obtenido mediante ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta orientado a la evaluacion de respuestas en el ambito medico, dentro del proyecto DRRM sobre conjuntos con rubricas (RubricHub).

El modelo se entrena sobre el subconjunto `medical` del dataset ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap, con un core estricto sin solapamiento de respuestas entre particiones, control anti-bloat de sugerencias y un limite total de 4 rubricas por prompt, con proporcion natural T1:T3 y balance exacto 50:50 tras el cap. Su relevancia radica en que permite puntuar y ordenar respuestas generadas por modelos de lenguaje en dominios clinicos mediante una cabeza de puntuacion en FP32 sobre el backbone en BF16.

El checkpoint corresponde a 0,25 epocas (paso 183, epoca 0,251) de un plan de entrenamiento de 1 epoca, con un total de 7.504.928.768 parametros segun los metadatos del Hub y un tamano de repositorio de 30,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de Skywork-Reward-V2-Llama-3.1-8B) con cabeza de clasificacion de secuencia (`num_labels=1`, `score.weight`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como contexto de inferencia declarado; el entrenamiento usa `max_length=16384` con truncamiento por la derecha |
| Tipos de cuantizacion | No disponible (los pesos se guardan en FP32; no se declaran cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B y anade o mantiene una cabeza de puntuacion para clasificacion con `num_labels=1` (pipeline `text-classification`). El ajuste fino se realizo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05`, 1 epoca planificada y evaluacion/guardado cada 0,25 epocas. El entrenamiento emplea computo del backbone en BF16 con pesos maestros en FP32 y una cabeza de puntuacion y perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo.

La innovacion metodologica esta en los datos: el conjunto `medical` de RubricHub incluye rubricas T1 y T3 en proporcion natural, un core sin solapamiento de respuestas entre particiones, penalizacion anti-bloat y un cap de 4 rubricas por prompt, con un reparto 50:50 exacto tras aplicar el cap. El modelo aprende a ordenar pares de respuestas segun preferencias Bradley-Terry derivadas de esas rubricas. No se documentan datos sobre volumen de tokens de entrenamiento, composicion completa del dataset ni tecnicas de RLHF/DPO adicionales.

## Capacidades

- Puntuacion de respuestas: produce un score escalar por respuesta para ordenar candidatos generados por otros modelos de lenguaje.
- Clasificacion de texto orientada a recompensa: pipeline `text-classification` con una unica salida numerica.
- Evaluacion con rubricas en dominio medico: entrenado especificamente sobre el subconjunto `medical` de RubricHub.
- Comparacion por pares bajo el marco Bradley-Terry (apto para agregacion de preferencias).
- Inferencia con backbone en BF16 y cabeza de puntuacion en FP32 sin perdida de precision en el score.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y con `endpoints_compatible`.
- No se declaran capacidades de tool calling, razonamiento multi-paso, vision, audio ni etiquetas think.

## Casos de uso

- Filtrado de respuestas medicas generadas por LLM: puntuar varias candidatas para una misma consulta clinica y seleccionar la de mayor score Bradley-Terry antes de mostrarla al usuario.
- Evaluacion automatica de modelos en dominios clinicos: usar el score del modelo como metrica de preferencia para comparar checkpoints de un pipeline de generacion medica.
- Construccion de conjuntos de datos de preferencias: integrar el modelo en un pipeline que etiquete pares de respuestas y alimente futuros entrenamientos con DPO o RLHF.
- Agrupacion y ranking de respuestas en un asistente medico: reordenar las salidas de un sistema con varios generadores usando la cabeza de puntuacion en FP32 para preservar la precision del score.
- Control de calidad en revision de contenido sanitario: detectar respuestas con rubricas T1/T3 deficientes (por ejemplo, falta de avisos o exceso de afirmaciones no soportadas) mediante la puntuacion del modelo.
- Servicio de recompensa en produccion: desplegarlo con Text Embeddings Inference o endpoints compatibles para servir scores a baja latencia junto a un generador de texto.
- Investigacion en reward modeling con rubricas: reproducir experimentos sobre los conjuntos RubricHub y comparar variantes T1/T3 y politicas de cap.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al cargarse en FP32 completo, los 7.504.928.768 parametros ocupan aproximadamente 30 GB (coincide con el tamano del repo); con backbone en BF16 y cabeza FP32, la inferencia requiere alrededor de 15-16 GB de pesos mas overhead de activaciones.
- GPU recomendadas: H100 80 GB o A100 80 GB para FP32 completo; para la ruta BF16+FP32 cabe en una A100 40 GB o una RTX 4090 de 24 GB con secuencias moderadas.
- Entrenamiento: el autor documenta 4 GPU H100 80 GB con FSDP2 y `max_length=16384`.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 4090, RTX 3090) usando backbone BF16 y secuencias acotadas; no cabe en GPUs de 8-12 GB sin cuantizacion adicional.
- Opciones de despliegue: `transformers`, Text Embeddings Inference y endpoints compatibles segun las etiquetas del Hub; no se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.25ep | 7.504.928.768 | Entrenamiento a 16.384 tokens; inferencia no disponible | Reward model Bradley-Terry | No disponible | Hugging Face, 0 descargas, 0 likes |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | No disponible en la informacion | No disponible | Reward model | No disponible | Hugging Face (modelo base declarado) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se ha confirmado el modelo base como referencia directa; no se dispone de datos de otros modelos de recompensa para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre el subconjunto `medical` de RubricHub, puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinacion: aunque es un modelo de puntuacion, los scores pueden ser imprecisos fuera de la distribucion de rubricas T1/T3 empleadas en el entrenamiento.
- Dominio limitado: el ajuste fino se realiza sobre datos medicos, por lo que su rendimiento fuera de este ambito no esta garantizada.
- Idioma: no se declaran idiomas soportados; no se puede asumir un rendimiento correcto en castellano o en otros idiomas mas alla de los del modelo base.
- Licencia: no disponible en el Hub, lo que impide confirmar permisos para uso comercial.
- Peso de almacenamiento: los pesos en FP32 completo (30 GB) complican su despliegue en entornos con VRAM limitada.
- Entrenamiento corto: solo 0,25 epocas; puede no haber convergido al optimo para validacion general.
- Estado del modelo: 0 descargas y 0 likes en el momento de redactar la ficha, sin evaluaciones externas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap
