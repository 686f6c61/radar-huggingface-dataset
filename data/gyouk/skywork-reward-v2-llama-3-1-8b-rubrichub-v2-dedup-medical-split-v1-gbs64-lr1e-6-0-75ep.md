# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.75ep es un modelo de recompensa discriminativo basado en Bradley-Terry, obtenido por ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto medico del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 muestras de entrenamiento y 3.437 de validacion). Lo publica el usuario gyouk en Hugging Face como un checkpoint experimental de un proceso de destilacion de rubricas orientado al dominio medico.

El modelo hereda la arquitectura Transformer de Llama 3.1 (8B) y se usa como clasificador de secuencias con una unica salida escalar (`num_labels=1`) que puntua respuestas, permitiendo ordenar pares de respuestas en pipelines de RLHF o evaluacion automatica. Su relevancia radica en que demuestra un caso concreto de especializacion por dominio de un reward model generico, entrenado con FSDP2 en 4x H100 80GB, contexto de hasta 16.384 tokens y precision mixta (backbone BF16 con cabeza de puntuacion en FP32 estricto).

Se trata de un checkpoint intermedio (paso 750, epoca 0,7501 de 1 epoca) con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados en los metadatos. Debe considerarse material de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de un unico escalar (`num_labels=1`) |
| Parametros totales | 7.504.928.768 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_length=16384` en entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | no disponible (pesos guardados en FP32; el autor recomienda backbone en BF16 para inferencia) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model derivado de Llama 3.1 de 8B parametros, y anade una cabeza de puntuacion escalar entrenada con una perdida Bradley-Terry sobre pares de respuestas. El ajuste fino se realizo sobre el subconjunto `medical` de `ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1`, con 63.989 ejemplos de entrenamiento y 3.437 de validacion, en un esquema de destilacion basado en rubricas (RubricHub).

El entrenamiento uso PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `global_batch_size=64`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una sola epoca. La computacion del backbone se realizo en BF16 con pesos maestros en FP32, mientras que la cabeza `score` y la perdida Bradley-Terry se mantuvieron estrictamente en FP32; los pesos guardados estan en FP32 completo (`torch.float32`, incluida `score.weight`). El checkpoint corresponde al paso 750 (epoca 0,7501).

## Capacidades

- Puntuacion de respuestas individuales mediante una salida escalar (clasificacion de texto con `num_labels=1`).
- Ordenacion de pares de respuestas segun preferencia (esquema Bradley-Terry), apta para construir rankings.
- Evaluacion automatica de calidad de respuestas en el dominio medico, entrenada especificamente con rubricas medicas.
- Procesamiento de entradas largas de hasta 16.384 tokens, adecuado para respuestas extensas o contextos con documentacion clinica.
- Integracion con la libreria `transformers` (`AutoModelForSequenceClassification`) y soporte de FlashAttention 2 (`attn_implementation="flash_attention_2"`).
- Compatible con Text Embeddings Inference y endpoints, segun los tags del repositorio.
- No se declaran capacidades de generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo, no generativo.

## Casos de uso

- Filtrado de datos de entrenamiento para LLMs medicos: puntuar pares de respuestas generadas por modelos candidatos y conservar las de mayor puntuacion antes de construir datasets de SFT o DPO.
- RLHF y DPO en dominio sanitario: usar el score como recompensa en pipelines de optimizacion de politicas para asistentes clinicos o de divulgacion medica.
- Evaluacion automatica de respuestas medicas: comparar la salida de distintos modelos frente a una referencia usando el score escalar como metrica de preferencia.
- Control de calidad en bases de conocimiento clinicas: ordenar resumenes o respuestas generadas sobre historiales, guias o articulos para detectar las mas fieles.
- Enrutado y seleccion de respuestas en sistemas de preguntas y respuestas medicas: elegir entre varias candidatas la mejor puntuada antes de mostrarla al usuario.
- Investigacion sobre reward models especializados: analizar el efecto del ajuste fino por dominio comparando este checkpoint con el modelo base Skywork-Reward-V2.
- Benchmarking interno de modelos generativos: integrar el reward model en un arnes de evaluacion para medir la calidad relativa de distintas versiones de un asistente medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32 (formato de guardado): aproximadamente 30 GB para los pesos, mas activaciones; requiere GPU de 40 GB o superior para cargar el checkpoint tal cual.
- VRAM estimada con backbone en BF16 y cabeza FP32 (configuracion recomendada por el autor): aproximadamente 15-16 GB de pesos, lo que permite inferencia en GPU consumer de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB).
- GPU de entrenamiento empleadas por el autor: 4x H100 80GB con FSDP2.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y FlashAttention 2; Text Embeddings Inference (segun tags); no se documentan recetas para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Skywork-Reward-V2-Llama-3.1-8B medical RubricHub) | 7,50B | 16.384 tokens | Reward model Bradley-Terry, dominio medico | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | ~8B | no disponible en esta ficha | Reward model generalista | no disponible | Hugging Face (Skywork) |
| Reward models de 7-8B de la familia Llama (p. ej. variantes RewardBench) | ~7-8B | variable | Reward model generalista | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 750 (epoca 0,7501 de 1), por lo que no es necesariamente la mejor version del proceso de entrenamiento.
- Especializacion estrecha: entrenado solo con el subconjunto medico, su comportamiento fuera del dominio sanitario no esta caracterizado.
- Licencia no declarada: no hay informacion sobre permisos de uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay garantia documentada de soporte multilingue.
- Riesgo de sesgo y de amplificacion de preferencias presentes en los datos de rubricas medicas; no se documentan analisis de sesgo.
- El score es una salida escalar calibrada para comparaciones relativas; no debe interpretarse como una probabilidad absoluta de correccion clinica.
- Uso en ambito sanitario: no sustituye validacion por profesionales; cualquier aplicacion debe someterse a revision humana.
- Pesos en FP32 completos (repo de 30 GB): el almacenamiento y la carga son costosos si no se convierte el backbone a BF16.
- Sin datos publicados de evaluacion, descargas ni adopcion: el soporte de la comunidad es inexistente en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
