# lanshi/devlex-qwen3-emb-4b-lora

## Resumen

DevLex Qwen3-4B v1 LoRA Adapter (`lanshi/devlex-qwen3-emb-4b-lora`) es un adaptador PEFT LoRA de 264,3 MB sobre el modelo de embeddings `Qwen/Qwen3-Embedding-4B`, entrenado para recuperación de terminología de desarrollador (retrieval de conceptos y términos técnicos). Lo publica el usuario `lanshi` y se apoya en el dataset DevLex v1 (86 conceptos, 3.200 muestras de entrenamiento y 680 de validación).

El adaptador resuelve un problema concreto: la desambiguación y recuperación de términos técnicos de programación, donde el modelo base tiene margen de mejora (R@1 de 0,9097 en el benchmark común v2, que sube a 0,9736 tras el ajuste LoRA). Emplea LoRA con rango 32 sobre todas las capas lineales y pooling `last_token`, con una longitud máxima de secuencia de 192 tokens.

El repositorio es una versión v1, entrenada sobre 86 conceptos, y queda en la posición 5 de 9 en el benchmark comparativo v2 (720 consultas / 300 conceptos). Existen adaptadores v2 del mismo autor entrenados con 9.892 muestras que superan a esta versión, por lo que este modelo es relevante principalmente como línea base reproducible y por su bajo coste de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-Embedding-4B |
| Parametros totales | 4.087.834.624 (modelo base) |
| Parametros activos | 66.060.288 entrenables (1,616 %) |
| Longitud de contexto | 192 tokens de secuencia máxima |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA, 264.305.872 bytes) |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT LoRA (r=32, alpha=64, dropout=0,05) aplicado a todos los módulos lineales (`all-linear`) del modelo base `Qwen/Qwen3-Embedding-4B`. El pooling es `last_token` y la longitud máxima de secuencia durante el entrenamiento es 192 tokens. El entrenamiento se realizó en bf16 con gradient checkpointing, batch efectivo 32 (32 × 1), 6 épocas, learning rate 0,00015, weight decay 0,01, warmup ratio 0,1 y semilla 42. El job (`409738 + 409843`) duró 0,88 horas, 600 pasos, con un pico de VRAM de 15,7 GB.

El dataset empleado en esta versión v1 tiene 3.200 muestras de train, 680 de validación, 60 de benchmark y 86 conceptos. La función de pérdida integró hard negatives con peso 1,5 y 2 hard negatives por muestra; de ahí los buenos resultados en la tasa de victoria frente a hard negatives (0,9892) y en el margen (0,5002, frente a 0,2103 del modelo base). La pérdida de validación bajó de 1,2763 a 0,5462 (train final 0,5994).

## Capacidades

- Generación de embeddings de texto para `feature-extraction` orientados a recuperación de términos y conceptos técnicos de programación.
- Recuperación semántica (R@1 / MRR@5 / NDCG@5) sobre un corpus de conceptos de desarrollo de software, con mejoras notables sobre el modelo base.
- Desambiguación de términos técnicos (R@1 0,9500 en la tarea `disambiguation`).
- Recuperación one-to-one (R@1 0,9861) y one-to-many (R@1 0,9833).
- Búsqueda inversa entre definiciones y términos (`reverse_search`, R@1 0,9500).
- Discriminación frente a hard negatives en validación (win rate 0,9892).
- No dispone de generación de texto libre, tool calling, agentes ni capacidades multimodales: es exclusivamente un modelo de embeddings.

## Casos de uso

- Autocompletado y sugerencia de términos técnicos en IDE: indexar un glosario de conceptos de desarrollo y recuperar los candidatos más relevantes con embeddings de 192 tokens de contexto de entrada.
- Búsqueda semántica en documentación interna de una empresa de software: los desarrolladores escriben una consulta en lenguaje natural y el modelo devuelve el concepto del glosario o fragmento de documentación equivalente.
- Desambiguación de acrónimos y términos polisémicos (por ejemplo, siglas de protocolos o patrones): la tarea `disambiguation` del adaptador está entrenada específicamente para separar conceptos con nombres similares.
- Enrutado de incidencias y preguntas a la guía correcta: usar el embedding para clasificar la pregunta del usuario contra un banco de conceptos y redirigirla al artículo correspondiente.
- Sistemas de FAQ o recuperación aumentada (RAG) sobre glosarios técnicos: sustituir el encoder por defecto por este adaptador cuando el dominio sea terminología de desarrollo, con ganancia de +0,0639 en R@1 sobre el base.
- Evaluación y regresión de pipelines de retrieval: el adaptador y su benchmark v2 sirven como referencia reproducible para medir cambios en el índice o en el chunking de la base documental.

## Benchmarks y rendimiento

Evaluación sobre el benchmark común v2 (720 consultas / 300 conceptos), comparando modelo base frente al adaptador LoRA:

| Metric | Base model | LoRA fine-tuned | Delta |
|---|---|---|---|
| Benchmark R@1 | 0,9097 | 0,9736 | +0,0639 |
| Benchmark R@3 | 0,9875 | 1,0000 | +0,0125 |
| Benchmark R@5 | 0,9958 | 1,0000 | +0,0042 |
| MRR@5 | 0,9492 | 0,9868 | +0,0376 |
| Multi-concept R@5 | 0,8523 | 0,8424 | -0,0099 |
| NDCG@5 | 0,8523 | 0,8625 | +0,0102 |
| Val R@1 | 0,8133 | 0,9332 | +0,1199 |
| Val hard-neg win rate | 0,9699 | 0,9892 | +0,0193 |
| Val hard-neg margin | 0,2103 | 0,5002 | +0,2899 |

Rendimiento por tarea (adaptador LoRA v1):

| Task | R@1 | MRR@5 | NDCG@5 |
|---|---|---|---|
| disambiguation | 0,9500 | 0,9750 | 0,9815 |
| one_to_many | 0,9833 | 0,9917 | 0,5937 |
| one_to_one | 0,9861 | 0,9931 | 0,9949 |
| reverse_search | 0,9500 | 0,9750 | 0,6152 |

Ranking comparativo v2 (los 9 adaptadores evaluados sobre las mismas 720 consultas / 300 conceptos):

| Rank | Model | Version | Base R@1 | LoRA R@1 | MRR@5 | NDCG@5 |
|---|---|---|---|---|---|---|
| 1 | Qwen3-4B v2 | v2 | 0,9097 | 0,9917 | 0,9955 | 0,8707 |
| 2 | Qwen3-0.6B v2 | v2 | 0,8486 | 0,9889 | 0,9937 | 0,8493 |
| 3 | Harrier 0.6B v2 | v2 | 0,8653 | 0,9875 | 0,9932 | 0,8537 |
| 4 | Nemotron-8B v2 | v2 | 0,9222 | 0,9764 | 0,9882 | 0,8572 |
| 5 | Qwen3-4B v1 (este adaptador) | v1 | 0,9097 | 0,9736 | 0,9868 | 0,8625 |
| 6 | Harrier 0.6B v1 | v1 | 0,8653 | 0,9639 | 0,9795 | 0,8439 |
| 7 | Nemotron-8B v1 | v1 | 0,9222 | 0,9611 | 0,9799 | 0,8602 |
| 8 | Qwen3-0.6B v1 | v1 | 0,8486 | 0,9569 | 0,9778 | 0,8424 |
| 9 | e5-small v1 | v1 | 0,7097 | 0,9472 | 0,9704 | 0,8331 |

Benchmark original v1 (86 conceptos / 60 consultas, no comparable con la tabla anterior): R@1 0,9833 sobre base 0,9333; MRR@5 0,9917 sobre 0,9617; NDCG@5 0,9724 sobre 0,9414; Val R@1 0,9956.

## Requisitos de hardware

- VRAM estimada: el entrenamiento consumió un pico de 15,7 GB en bf16. Para inferencia con el modelo base de 4,09 B parámetros más el adaptador de 264 MB se requiere aproximadamente 8-9 GB en bf16, o 5-6 GB en cuantización de 8 bits, sin calcular específicamente en la documentación disponible.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento reproducible; A10G / RTX 4090 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en tarjetas de 8 GB; no hay tabla específica de cuantizaciones publicada.
- Opciones de despliegue: `peft` + `transformers` (según el ejemplo de uso de la model card); vLLM y TGI pueden servir modelos de embeddings Qwen3 con adaptadores LoRA siempre que se configuren para ello, aunque el autor no documenta configuraciones concretas.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de entrenamiento (0,88 h, 600 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B v1 (este adaptador) | 4,09 B + 66 M entrenables | 192 | 0,9736 | no disponible | Hugging Face (PEFT) |
| Qwen3-4B v2 | 4,09 B | no disponible | 0,9917 | no disponible | Hugging Face |
| Qwen3-0.6B v2 | ~0,6 B | no disponible | 0,9889 | no disponible | Hugging Face |
| Harrier 0.6B v2 | ~0,6 B | no disponible | 0,9875 | no disponible | Hugging Face |
| Nemotron-8B v2 | ~8 B | no disponible | 0,9764 | no disponible | Hugging Face |

El rendimiento de esta versión v1 queda por detrás de todos los adaptadores v2 de la misma familia, y modelos de 0,6 B en v2 ya superan su R@1. La conclusión del informe del autor es que los datos v2 mejoran a todas las familias entre +1,53 y +3,20 puntos porcentuales en R@1, lo que sitúa a este v1 como línea base. Hay que considerar además que con 720 consultas una sola consulta mueve el R@1 en 0,14 puntos porcentuales, por lo que diferencias inferiores a ~1 pp no son decisivas.

## Limitaciones y advertencias

- Licencia no disponible: no hay declaración explícita de licencia, lo que bloquea el uso comercial sin verificación previa con el autor.
- Idiomas no documentados: el adaptador está orientado a terminología de desarrollo en inglés presumiblemente, pero no se confirma; la use en español o en otros idiomas no tiene respaldo empírico.
- Ventana corta: la longitud máxima de secuencia es de 192 tokens, insuficiente para chunking de documentación extensa; habría que partir los documentos en fragmentos muy cortos.
- Degradación en consultas multi-concepto: Multi-concept R@5 baja de 0,8523 a 0,8424 (-0,0099), es decir, el adaptador empeora ligeramente en consultas que cubren varios conceptos a la vez.
- Versión superada: el propio autor demuestra que los adaptadores v2 superan a este v1 en todas las métricas; para producción conviene evaluar la versión v2 antes de desplegar.
- Entrenamiento muy pequeño: 86 conceptos y 3.200 muestras de train limitan la generalización fuera del dominio de términos de desarrollo.
- Alucinación no aplicable en sentido generativo (es un modelo de embeddings), pero sí hay riesgo de recuperaciones falsas: el margen frente a hard negatives baja de 0,50 a 0,93 en R@1 aunque el win rate mejora, por lo que conviene usar umbrales de similitud y re-ranking.
- Las métricas del benchmark original v1 (60 consultas) no son comparables con las del benchmark v2 (720 consultas); no mezclar ambos conjuntos.
- Sin alta de popularidad: 26 descargas y 0 likes en el momento de la ficha, sin comunidad que haya reportado problemas de producción.

## Enlaces

- Hugging Face: https://huggingface.co/lanshi/devlex-qwen3-emb-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Informe técnico: https://huggingface.co/datasets/lanshi/devlex-eval-results/blob/main/TECHNICAL_REPORT.md
- Resultados brutos: https://huggingface.co/datasets/lanshi/devlex-eval-results
- Leaderboard v2: https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_leaderboard.png
- Heatmap por tarea: https://huggingface.co/datasets/lanshi/devlex-eval-results/resolve/main/assets/v2_per_task_heatmap.png
