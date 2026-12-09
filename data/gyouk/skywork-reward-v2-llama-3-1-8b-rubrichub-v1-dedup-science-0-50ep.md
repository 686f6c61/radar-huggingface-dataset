# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.50ep es un modelo de recompensa (reward model) de tipo discriminativo basado en la formulacion Bradley-Terry, obtenido por ajuste fino del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas generadas por modelos de lenguaje para tareas de alineamiento, filtrado de datos y optimizacion de politicas (por ejemplo, RLHF o busqueda por mejor de N).

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros segun los pesos en safetensors) y se ha especializado en el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. La salida es una puntuacion escalar por par prompt-respuesta, no texto generado, por lo que se usa con AutoModelForSequenceClassification y num_labels=1.

Es relevante porque los reward models especializados por dominio permiten afinar y evaluar modelos en areas tecnicas concretas con criterios mas finos que un reward model generico. El checkpoint publicado corresponde al paso 278 (epoca 0,50 de 1), con backbone en BF16 y cabeza de puntuacion en FP32, lo que da una senal de recompensa numericamente estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (reward head) y objetivo Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en entrenamiento (max_length=16384, truncamiento por la derecha); contexto nativo de Llama 3.1: 131.072 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos guardados en FP32); compatible con cuantizacion estandar de transformers/llama.cpp no documentada |
| Idiomas soportados | no disponibles (hereda el multilingue de Llama 3.1, no declarado por el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, incluido score.weight); tamano del repo 30,0 GB |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Dataset de ajuste | ChuGyouk/RubricHub-RM-Distill-v1-dedup (subconjunto science) |
| Checkpoint | paso 278, epoca 0,5027 (0.50ep) |
| Precisión de entrenamiento | BF16 en backbone, pesos maestros FP32, cabeza de score y perdida Bradley-Terry en FP32 estricto |
| Pipeline | text-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1 con 8B parametros, al que se anade una cabeza lineal de una sola salida (`score.weight`) que produce la recompensa escalar. El objetivo de entrenamiento es Bradley-Terry, es decir, se aprende a ordenar pares de respuestas (preferida vs. rechazada) minimizando la perdida logistica sobre la diferencia de puntuaciones. No genera texto: la salida es un unico valor por par prompt-respuesta.

El ajuste fino se realizo sobre el subconjunto `science` del dataset RubricHub-RM-Distill-v1-dedup, con FSDP2 en PyTorch, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, learning rate 5e-7, weight decay 1e-3, scheduler coseno con warmup del 5 % y una sola epoca. La innovacion practica es la separacion de precisiones: computo en BF16 para el backbone pero pesos maestros y cabeza de score en FP32 estricto, de modo que la senal de recompensa no pierde resolucion numerica; los pesos guardados estan en FP32 completo. No se documentan tecnicas como decodificacion especulativa ni atencion lineal, ya que no aplican a un modelo discriminativo.

## Capacidades

- Puntuacion de respuestas: asigna un escalar de recompensa a cada par prompt-respuesta, util para ranking y seleccion.
- Preferencia por pares: implementa implicitamente la comparacion Bradley-Terry entre dos respuestas.
- Especializacion en dominio cientifico: entrenado sobre el subconjunto `science`, adecuado para evaluar respuestas tecnicas y de razonamiento cientifico.
- Contexto largo: entrenado con secuencias de hasta 16.384 tokens, lo que permite puntuar conversaciones o documentos extensos.
- Integracion con transformers: carga directa con AutoModelForSequenceClassification y num_labels=1.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del repo).
- No soporta generacion de texto, tool calling, vision ni audio: es exclusivamente un modelo de clasificacion/puntuacion.

## Casos de uso

- Filtrado de datos de entrenamiento: puntuar pares prompt-respuesta sinteticos y descartar los de menor recompensa antes de un ajuste supervisado, usando el modelo como juez escalar en pipelines de curación de datos cientificos.
- RLHF y optimizacion de politicas: servir como reward model en PPO o DPO para alinear un LLM en tareas de ciencia, aprovechando la cabeza FP32 para una senal estable.
- Mejor de N (best-of-N): generar varias respuestas con un LLM y seleccionar la de mayor puntuacion, con contexto de hasta 16.384 tokens para respuestas largas.
- Evaluacion automatica de asistentes cientificos: comparar versiones de un modelo mediante ranking por pares en lugar de metricas n-gram, reduciendo el coste de evaluacion humana.
- Destilacion de rubricas: usar las puntuaciones para destilar criterios de calidad (rubricas) desde un modelo mayor hacia uno menor en el dominio cientifico.
- Enrutado y control de calidad en produccion: puntuar respuestas de un chatbot cientifico y derivar a revision humana o a un modelo mayor cuando la recompensa cae por debajo de un umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en FP32: aproximadamente 30 GB solo para pesos, mas activaciones; requiere GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100).
- VRAM en BF16 (backbone) con cabeza FP32: en torno a 16 GB de pesos, viable en una RTX 4090 (24 GB) o L40S con margen para activaciones a contextos moderados.
- Contexto de 16.384 tokens: las activaciones crecen de forma apreciable; para secuencias largas se recomienda A100/H100 o FlashAttention 2, que la model card indica como `attn_implementation`.
- Despliegue: transformers con `AutoModelForSequenceClassification`, FlashAttention 2, y compatibilidad declarada con text-embeddings-inference y endpoints compatibles. vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; al ser un modelo discriminativo de una sola pasada, el coste por par es similar a un forward de Llama 3.1 8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.50ep | 7,5B | 16.384 (entrenamiento) | Reward model Bradley-Terry, dominio science | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7,5B | no disponible en esta ficha | Reward model Bradley-Terry general | no disponible | Hugging Face (Skywork) |
| Modelos de recompensa de la familia Llama-3.1-8B (p. ej. ArmoRM, Nemotron-4-340B-Reward de mayor tamano) | variable | variable | Reward models generales | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks. Frente al modelo base Skywork-Reward-V2-Llama-3.1-8B, este checkpoint esta especializado en el subconjunto cientifico, por lo que cabe esperar mejor calibracion en ese dominio y posible perdida de generalidad fuera de el.

## Limitaciones y advertencias

- Es un modelo de recompensa, no un generador: no produce texto y no debe usarse como chatbot.
- Especializacion estrecha: el ajuste se limita al subconjunto `science`; su comportamiento en otros dominios puede degradarse respecto al modelo base.
- Checkpoint intermedio: corresponde a la epoca 0,50 (paso 278) de 1, no al modelo final; puede no estar completamente convergido.
- Licencia no declarada: no hay garantia explicita de uso comercial; conviene verificar la licencia del modelo base Skywork y de Llama 3.1 antes de produccion.
- Riesgo de recompensa mal calibrada (reward hacking): como todo reward model, puede ser explotado por politicas que maximicen la puntuacion sin mejorar la calidad real.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base y del dataset de preferencias.
- Idiomas y contexto: no se declaran idiomas soportados; el truncamiento a 16.384 tokens en entrenamiento limita la fiabilidad mas alla de esa longitud aunque el contexto nativo sea mayor.
- Pesos en FP32 (30 GB): el repositorio es pesado y dificulta el despliegue en GPUs de consumo sin conversion previa a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de ajuste: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- Repositorio Skywork-Reward-V2 (referencia del modelo base): https://github.com/SkyworkAI/Skywork-Reward
