# internlm/Sage-NCP-Preview-9B-Midtrain

## Resumen

Sage-NCP-Preview-9B-Midtrain es un checkpoint intermedio (paso 96.000 de mid-training) de la familia Sage NCP Preview, desarrollada por InternLM. El modelo introduce Next Concept Prediction (NCP), un mecanismo que combina la predicción clásica de siguiente token con la predicción de representaciones de bloques de cuatro tokens, de modo que el predictor de conceptos estima el bloque siguiente y el decodificador lo genera token a token. La arquitectura es híbrida: capas Gated DeltaNet (atención lineal de estado recurrente) alternadas con Multi-head Latent Attention (MLA), más conexiones residuales aprendidas entre codificador, predictor y decodificador.

Con 8.896.598.298 parámetros (aproximadamente 8,90B), ventana de contexto de 8.192 tokens y soporte para inglés y chino, este checkpoint se distribuye con licencia Apache 2.0 y pesos en safetensors para la librería `transformers` con código personalizado (`SageNCPForCausalLM`). Su relevancia ahora es doble: por un lado, permite a investigadores reproducir y analizar una variante de pre-entrenamiento que separa la predicción de concepto de la de token; por otro, marca el estado intermedio de una serie de checkpoints que incluye variantes Base, Instruct, Agent y Blender.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | híbrida: 8 capas de codificador, 16 de predictor de conceptos (NCP) y 8 de decodificador; bloques de 3 capas Gated DeltaNet + 1 capa MLA; clase `SageNCPForCausalLM` |
| Parametros totales | 8.896.598.298 (aproximadamente 8,90B) |
| Parametros activos | no disponible (no es un modelo MoE denso clásico; el reparto de parámetros es por módulos) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible oficialmente; el ejemplo de la model card usa BF16 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 17,8 GB) |

Otras especificaciones declaradas: dimensión oculta 4.096 y feed-forward 12.288; Gated DeltaNet con 16 cabezas de query/key, 32 cabezas de value y 128 dimensiones por cabeza; MLA con 24 cabezas, rango de query 1.536 y rango de key/value 512; 248.320 filas de embedding de tokens; codificación posicional RoPE con base 10.000.000; predictor de conceptos con 32 codebooks de 128 vectores de 128 dimensiones que producen un vector de concepto de 4.096 dimensiones.

## Arquitectura y entrenamiento

El modelo separa el flujo en tres módulos orientados a tokens y conceptos. El codificador de tokens procesa un embedding por token; el predictor de conceptos opera sobre un estado agregado (pooling) por cada cuatro tokens y estima la representación del bloque siguiente; el decodificador utiliza esa predicción causalmente alineada para generar los cuatro tokens uno a uno. Cada bloque de cuatro capas intercala tres capas Gated DeltaNet, con estado recurrente y coste lineal, y una capa MLA. Unas conexiones residuales aprendidas llevan información del codificador y del predictor al decodificador.

El mid-training se inicializó desde `Sage-NCP-Preview-9B-PretrainMerge`, resultado de promediar en partes iguales los pasos de pre-entrenamiento 584.000, 588.000, 592.000 y 596.047, reteniendo el estado del optimizador del paso 596.047. Durante el mid-training se mantuvo la longitud de secuencia en 8.192 tokens y se aumentó la proporción de código, matemáticas y preguntas de STEM. Cada actualización procesó 4.096 secuencias de 8.192 tokens, lo que suma aproximadamente 3,22 billones de posiciones de token en 96.000 actualizaciones, incluyendo padding. No se indican detalles de RLHF o DPO para este checkpoint intermedio.

## Capacidades

- Generación de texto autoregresiva en inglés y chino con ventana de 8.192 tokens (prompt y respuesta comparten ventana).
- Modelado de lenguaje combinado con predicción de conceptos, orientado a la coherencia en bloques de cuatro tokens.
- Mejora en preguntas factuales de formato abierto: NQ-Open pasa de 22,62 a 24,84 F1 respecto a PretrainMerge, según la model card.
- Evaluación multilingüe de conocimiento en chino mediante C-Eval (todas las 1.346 preguntas de validación, 52 asignaturas).
- Capacidad de continuación de texto y respuestas concisas; el checkpoint no declara un modo de razonamiento explícito ni etiquetas think.
- No se declaran en la información disponible capacidades de visión, audio, tool calling o agentes para esta variante concreta (existen otros checkpoints de la familia denominados Instruct, Agent y Blender).

## Casos de uso

- Investigación sobre arquitecturas híbridas: sirve como punto de control reproducible para comparar Gated DeltaNet y MLA frente a transformers densos, y para estudiar el efecto de NCP en la calidad de generación.
- Reproducción de curvas de entrenamiento: al ser un checkpoint de paso 96.000 con métricas publicadas (C-Eval 70,95 y NQ-Open 24,84), permite validar pipelines de evaluación con BF16 y cinco ejemplos por prompt.
- Evaluación de QA factual en inglés y chino: útil para probar recuperación de hechos sin pasajes y comparar estrategias de decodificación greedy con límite de 256 tokens.
- Estudio de decodificación de bloques de cuatro tokens: investigadores pueden medir cómo el predictor de conceptos afecta la coherencia local y la velocidad efectiva frente a modelos solo de siguiente token.
- Prototipado de cuantización y despliegue: con 8,90B parámetros y pesos safetensors, se puede explorar compatibilidad con el ecosistema transformers y LMDeploy (la model card incluye una sección de inferencia con LMDeploy).
- Base para ajuste posterior en dominios STEM: al haberse aumentado la proporción de código, matemáticas y STEM en mid-training, puede servir como punto de partida para fine-tuning experimental, aunque para producción se recomienda la variante Instruct de la familia.
- Evaluación de mecanismos de memoria a largo plazo dentro de la ventana de 8.192 tokens: útil para estudiar cómo combinan las capas recurrentes Gated DeltaNet con atención MLA en tareas de contexto largo moderado.

## Benchmarks y rendimiento

La model card publica dos evaluaciones comparando `PretrainMerge` con este checkpoint de paso 96.000, con pesos BF16 y cinco ejemplos por prompt; las puntuaciones están en escala 0-100.

| Checkpoint | C-Eval (accuracy) | NQ-Open (F1) |
|---|---:|---:|
| PretrainMerge | 73,63 | 22,62 |
| Midtrain (paso 96.000) | 70,95 | 24,84 |

Detalles metodológicos declarados: C-Eval usa las 1.346 preguntas de validación de 52 asignaturas, seleccionando la letra más probable y desempatando por orden de opción; NQ-Open usa 3.610 preguntas sin pasajes recuperados, decodificación greedy con límite de 256 tokens, puntuando la primera línea no vacía y tomando el mayor F1 de token normalizado entre respuestas de referencia.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,8 GB solo para pesos, más estado de activaciones y caché; para inferencia cómoda se recomiendan 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer GPU, RTX 4090 24 GB o RTX 5090, con margen ajustado en BF16.
- Cuantización: la model card no publica GGUF ni int8/int4 oficiales; para caber en GPUs de 12-16 GB sería necesario aplicar cuantización propia o usar desarrollo comunitario no oficial, no disponible en la información.
- Despliegue: el autor documenta uso directo con `transformers` (torch 2.9.1, transformers 5.18.0, accelerate 1.12.0, flash-linear-attention 0.5.1, fla-core 0.5.1), Python 3.12 y CUDA con soporte BF16, además de inferencia con LMDeploy. No se documentan vLLM, llama.cpp, TGI ni Ollama para esta arquitectura con código personalizado.
- Nota de implementación: la implementación de Transformers espera entradas sin padding y recalcula todo el prefijo en cada paso de decodificación (`use_cache=False` en el ejemplo), por lo que la latencia y el throughput estimados no están disponibles y serán peores que en un transformer estándar con caché. La guía de LMDeploy está orientada a mejorar ese rendimiento.
- Restricción de longitud: con `max_new_tokens=24`, el prompt debe mantenerse en 8.168 tokens o menos, porque prompt y generación comparten la ventana de 8.192.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia de categoría (modelos de 8-9B con licencia permisiva), las alternativas razonables serían Llama 3.1 8B, Qwen2.5 7B o Gemma 2 9B, pero no hay datos de rendimiento cruzados en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Sage-NCP-Preview-9B-Midtrain | 8,90B | 8.192 | Apache 2.0 | Hugging Face, transformers con código personalizado |
| Llama 3.1 8B | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | no evaluado aquí |
| Qwen2.5 7B | no disponible en la fuente | no disponible en la fuente | no disponible en la fuente | no evaluado aquí |

En la propia familia Sage NCP Preview existen los checkpoints Base, Instruct, Agent y Blender, además de PretrainMerge, todos enlazados desde la model card; son las alternativas más directamente comparables por arquitectura y entrenamiento compartidos.

## Limitaciones y advertencias

- Es un checkpoint de mid-training, no un modelo final ajustado para instrucciones ni para conversación; no debe desplegarse como asistente sin post-entrenamiento.
- Idiomas limitados a inglés y chino; no hay declaración de soporte multilingüe más amplio.
- Contexto limitado a 8.192 tokens compartidos entre entrada y salida, menor que el de muchos modelos de 7-9B actuales.
- Riesgo alto de alucinación en tareas factuales abiertas: NQ-Open F1 de 24,84 sin pasajes recuperados, por lo que requiere RAG o verificación externa en producción.
- Código personalizado (`trust_remote_code=True`) y dependencias específicas (flash-linear-attention, fla-core, versión concreta de transformers); la falta de integración estándar en runners de alto rendimiento complica el despliegue y la portabilidad.
- Implementación de referencia sin caché (`use_cache=False`) y recálculo completo del prefijo; el throughput será bajo si no se usa un motor optimizado como LMDeploy.
- Licencia Apache 2.0 permite uso comercial, pero el modelo carece de evaluación de seguridad, filtros de contenido o tarjetas de uso responsable en la información disponible.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue en GPUs de consumo con poca VRAM.
- C-Eval empeoró en 2,68 puntos respecto a PretrainMerge, indicando una posible regresión en conocimiento en chino tras el mid-training.
- El repositorio es muy reciente (creado el 22 de diciembre de 2026) y con 2 descargas, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain
- Colección Sage NCP Preview 9B: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Checkpoint Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- PretrainMerge: https://huggingface.co/internlm/Sage-NCP-Preview-9B-PretrainMerge
- Artículo citado (arXiv:2609.10715): https://arxiv.org/abs/2609.10715
- Requisitos de instalación: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Midtrain/blob/main/requirements.txt
