# lugman/Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS-Seed42

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS-Seed42 es un ajuste fino supervisado del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El propósito del ajuste es mejorar la capacidad de razonamiento multi-salto (multi-hop) en preguntas encadenadas, usando para ello 2.000 preguntas del conjunto MuSiQue (de 2 y 3 saltos) cuyas soluciones del profesor fueron reescritas por gpt-oss-120b bajo una instrucción afinada por Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que produciría el propio modelo estudiante.

El modelo conserva la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales, y se distribuye en formato safetensors bajo licencia Apache 2.0. Está etiquetado únicamente para inglés y su pipeline es text-generation. El repositorio ocupa 9,3 GB e incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres épocas de entrenamiento.

Es relevante como ejemplo de destilación de cadenas de razonamiento desde un modelo profesor grande (gpt-oss-120b) hacia un estudiante pequeño (1.5B), con una estrategia de reescritura que busca alinear la distribución del texto de entrenamiento con la del estudiante. Su utilidad práctica es acotada: es un experimento de investigación sobre razonamiento multi-hop, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, y se somete a un ajuste fino supervisado (SFT) sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos. Las soluciones del profesor fueron generadas por gpt-oss-120b y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR), una técnica guiada por una instrucción afinada por Claude Opus 5.5 que busca reducir la perplejidad de las reescrituras respecto al estudiante, es decir, acercar el texto de entrenamiento a lo que el propio modelo base tendería a producir. El entrenamiento se realizó con semilla 42 y tres épocas, publicándose los pesos intermedios en las ramas `epoch-1` y `epoch-2`.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las 2.000 preguntas MuSiQue, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se detallan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-salto sobre preguntas encadenadas (2 y 3 saltos), objetivo principal del ajuste.
- Respuesta a preguntas de comprensión lectora multi-documento, al estar entrenado sobre MuSiQue.
- Razonamiento matemático básico, evaluado en MATH.
- Seguimiento de instrucciones, evaluado en IFEval.
- Generación de código a nivel introductorio, evaluado en MBPP.
- Razonamiento científico de opción múltiple, evaluado en ARC-Challenge.
- Conversación multi-turno heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling: no confirmado para este ajuste (el modelo base lo soporta, pero no se documenta aquí).
- Capacidades de agente y multi-step reasoning: parcialmente, vía razonamiento multi-hop, sin documentación específica de uso agéntico.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en destilación de razonamiento: sirve para estudiar cómo la reescritura SGR de soluciones de un profesor grande afecta al rendimiento de un estudiante de 1.5B en tareas multi-hop, comparando las ramas `epoch-1` y `epoch-2`.
- Preguntas multi-salto sobre corpus documentales: el modelo puede encadenar evidencia de 2 o 3 documentos para responder, por lo que encaja en pipelines de QA sobre bases documentales pequeñas en inglés.
- Evaluación de técnicas de aumento de datos sintéticos: útil como línea base para comparar SGR frente a otras estrategias de reescritura de cadenas de razonamiento.
- Prototipado de asistentes de lectura comprensiva: con 1.5B parámetros puede desplegarse en entornos con recursos limitados para responder preguntas sobre textos en inglés.
- Experimentos académicos de ajuste fino: al ser Apache 2.0 y pequeño, es adecuado como punto de partida para réplicas y ablaciones en entornos de investigación con presupuesto de cómputo reducido.
- Tareas de razonamiento científico y matemático de nivel básico: puede usarse en demos educativas para resolver problemas de ARC-Challenge o MATH de dificultad baja, con supervisión humana.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card.

| Benchmark | Resultado |
|---|---|
| MuSiQue (F1) | 47,7 |
| MuSiQue (exact match) | 38,3 |
| MATH (accuracy) | 37,7 |
| IFEval (accuracy) | 33,7 |
| ARC-Challenge (accuracy) | 67,5 |
| MBPP (pass rate) | 41,9 |

No se proporcionan resultados de modelos comparables en la información disponible, por lo que no es posible establecer una comparación directa con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 4-6 GB según longitud de contexto y batch.
- En cuantización de 8 bits: alrededor de 1,6-2 GB de pesos; en 4 bits, alrededor de 0,9-1,2 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16 o cuantizado; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (el modelo está etiquetado como compatible con endpoints), y previsiblemente vLLM y llama.cpp/Ollama tras conversión a GGUF, aunque no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS-Seed42 | 1,54B | no disponible | Apache 2.0 | Ajuste específico para MuSiQue multi-hop |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | 32.768 tokens (según documentación de Qwen, no confirmado aquí) | Apache 2.0 | Modelo generalista de referencia |
| Alternativas de 1-2B para razonamiento multi-hop | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se han publicado en la información disponible resultados del modelo base ni de alternativas sobre los mismos benchmarks, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas, incluido el castellano, no está evaluado y previsiblemente será deficiente.
- Ajuste muy especializado: 2.000 preguntas de MuSiQue con tres épocas sobre un modelo de 1.5B; riesgo de sobreajuste al dominio y de degradación de capacidades generales del modelo base.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en razonamiento multi-hop donde debe encadenar evidencia de varios documentos.
- Los benchmarks publicados son medias de tres ejecuciones sin intervalos de confianza ni detalles del protocolo de evaluación; deben interpretarse con cautela.
- IFEval de 33,7 % y MBPP de 41,9 % indican un seguimiento de instrucciones y una generación de código limitados; no es adecuado como asistente de código en producción.
- No se documentan sesgos específicos del ajuste; hereda los del modelo base Qwen2.5-1.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de robustez en producción.
- El repositorio incluye pesos de varias épocas (ramas `epoch-1`, `epoch-2`), lo que puede confundir sobre qué checkpoint corresponde a los resultados reportados; la model card no aclara cuál se evaluó.
- No se publican pesos cuantizados ni instrucciones de despliegue, lo que añade fricción para uso práctico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
