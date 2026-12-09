# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-1.00ep es un modelo de recompensa (reward model) discriminativo basado en la formulacion Bradley-Terry, obtenido por ajuste fino del modelo Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas generadas por modelos de lenguaje para tareas de alineamiento (RLHF, RLAIF, seleccion de mejores respuestas o filtrado de datos).

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros reales en safetensors) y anade una cabeza de puntuacion FP32 que produce un escalar por par prompt-respuesta. Se entrena con una ventana maxima de 16.384 tokens, lo que permite evaluar respuestas largas y conversaciones con contexto extenso, algo relevante en pipelines de evaluacion de razonamiento cientifico.

Su relevancia es acotada y experimental: es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y orientado especificamente al dominio cientifico. Resulta util como componente de un sistema de recompensas especializado, no como modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de 1 etiqueta (reward model Bradley-Terry) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; compatible con cuantizacion estandar de llama.cpp/vLLM no confirmada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, incluida `score.weight`); libreria transformers |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Dataset de ajuste | ChuGyouk/RubricHub-RM-Distill-v1-dedup (subconjunto `science`) |
| Checkpoint | 1.00ep (step `final`, epoca 1.0) |
| Tamano del repositorio | 30.0 GB |
| Pipeline | text-classification |
| Etiquetas | reward-model, bradley-terry, rubrichub, science |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.1 con 8B parametros, reutilizado como reward model discriminativo: en lugar de generar texto, procesa el par prompt-respuesta y emite una puntuacion escalar mediante una cabeza `score` de una sola salida. La formulacion de perdida es Bradley-Terry, es decir, se aprende a ordenar pares de respuestas segun preferencias, no a predecir tokens.

El ajuste fino se realizo sobre el subconjunto `science` del dataset RubricHub-RM-Distill-v1-dedup, con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, learning rate 5e-7, weight decay 1e-3, scheduler coseno con warmup de 0.05 y una unica epoca. La innovacion tecnica destacable es la mezcla de precisiones: computo del backbone en BF16, pesos maestros en FP32 y cabeza `score` junto con la perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo, lo que explica el tamano de 30 GB del repositorio y garantiza que la cabeza de puntuacion no pierda resolucion numerica.

## Capacidades

- Puntuacion de respuestas: asigna un escalar de calidad a un par prompt-respuesta, util para ranking y seleccion.
- Modelado de preferencias: entrenado con Bradley-Terry, apto para construir pares ganador-perdedor y para RLHF/RLAIF.
- Evaluacion en dominio cientifico: el ajuste se realizo sobre el subconjunto `science`, por lo que esta especializado en respuestas tecnicas y cientificas.
- Contexto largo: ventana de hasta 16.384 tokens para evaluar respuestas y conversaciones extensas.
- Integracion con transformers: se carga con `AutoModelForSequenceClassification` con `num_labels=1`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun etiquetas del repositorio).
- Soporte de Flash Attention 2 en la carga (`attn_implementation="flash_attention_2"`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo.
- Tool calling, agentes, vision, audio y modo thinking: no disponibles en este modelo.

## Casos de uso

- Filtrado de datasets cientificos: puntuar pares pregunta-respuesta de corpus tecnicos y descartar los de menor calidad antes de usarlos en entrenamiento, aprovechando la especializacion en el subconjunto `science`.
- RLHF y RLAIF: usar el modelo como reward model en un bucle de optimizacion de politicas, comparando respuestas candidatas mediante la puntuacion Bradley-Terry.
- Best-of-N sampling: generar N respuestas con un LLM y seleccionar la de mayor puntuacion para tareas de razonamiento cientifico.
- Evaluacion automatica de asistentes tecnicos: medir la calidad de respuestas de un chatbot de divulgacion cientifica con contexto de hasta 16.384 tokens.
- Destilacion de rubricas: el dataset de origen (RubricHub-RM-Distill) sugiere su uso para destilar criterios de evaluacion por rubricas en un scorer compacto de 8B.
- Investigacion en alineamiento: punto de partida reproducible para estudiar el efecto del ajuste por subdominio en reward models, dado que el autor documenta hiperparametros y checkpoint exactos.
- Ranking en pipelines de anotacion: priorizar respuestas para revision humana en lugar de revisarlas todas, reduciendo coste de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, mas activaciones y cache KV; requiere GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- VRAM estimada en BF16 (backbone): unos 15-16 GB de pesos, viable en RTX 4090 (24 GB) y A6000 (48 GB) con margen para contexto moderado.
- Contexto largo: con 16.384 tokens la cache KV crece de forma significativa; en GPUs de 24 GB conviene limitar la longitud o usar atencion eficiente (Flash Attention 2).
- Despliegue: transformers con `AutoModelForSequenceClassification`; vLLM, llama.cpp y Ollama no estan confirmados por el autor para este checkpoint (los pesos FP32 y la cabeza de recompensa requieren soporte especifico).
- text-embeddings-inference y endpoints compatibles aparecen en las etiquetas del repositorio como opciones de servicio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-1.00ep | 7,5B | 16.384 | Reward model, subconjunto `science` | no disponible | Hugging Face (0 descargas) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7,5B | no disponible en esta ficha | Reward model generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Reward models de la familia Llama-3.1-8B ajustados con Bradley-Terry | ~8B | variable | Preferencias generales | variable | Hugging Face |

La comparativa se limita al modelo base y a la categoria general de reward models de 8B, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de integrarlo en productos.
- Idiomas no especificados: el rendimiento fuera del ingles es incierto.
- Especializacion estrecha: el ajuste se limita al subconjunto `science`; puede puntuar peor en dominios creativos, conversacionales o de codigo.
- Riesgo de sesgo heredado: al derivar de Llama 3.1 y de un dataset de destilacion de rubricas, puede reproducir sesgos de las rubricas y del profesor usado en la destilacion.
- Riesgo de recompensa hackeada (reward hacking): como todo reward model, puede ser explotado por politicas que generen respuestas superficialmente plausibles.
- Pesos en FP32: el repositorio de 30 GB complica el despliegue en hardware consumer sin conversion previa a BF16 o cuantizacion.
- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas directas al usuario.
- Checkpoint unico de 1 epoca: no hay informacion sobre barridos de hiperparametros ni sobre estabilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de ajuste: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
