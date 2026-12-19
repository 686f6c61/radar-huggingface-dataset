# ahpah/Muse-Glimmer-1.5-30B-Uncensored-D50-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-D50-GGUF es una derivación independiente del modelo de texto Muse Glimmer 1.5 30B Uncensored de AtomicChat, que a su vez parte de Meta Muse Glimmer 1.5 30B. El autor, ahpah, aplica una poda por profundidad (depth pruning) que elimina dos bloques transformer completos (los índices 13 y 28, en base cero) de los 52 originales, dejando 50 bloques y reduciendo el total de parámetros de 27.854.794.240 a 26.886.904.832. El resultado se distribuye como un único GGUF cuantizado en IQ3_XXS con un peso de 10,03 GiB (10.772.142.528 bytes), pensado para ejecutarse en GPU de consumo con 12 GB de VRAM.

La relevancia de esta ficha radica en su enfoque: no es un modelo nuevo entrenado desde cero, sino un experimento de compresión estructural que combina poda de capas, cuantización de bajo bit y una edición de dirección de rechazo heredada del modelo base. El autor documenta el criterio de selección de bloques mediante divergencia KL sobre muestras reducidas, y publica mediciones reales de rendimiento en una RTX 5070 (46,0–47,6 tokens/s en prompts cortos y 43,4 tokens/s tras un prompt de 3.718 tokens). Es un caso útil para evaluar hasta dónde se puede comprimir un modelo de ~27B sin reentrenamiento, aunque la evidencia de calidad es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención por ventana deslizante y atención completa (13 bloques de atención completa conservados); arquitectura `muse-glimmer` en llama.cpp |
| Parámetros totales | 26.886.904.832 (modelo podado); 27.854.794.240 en el GGUF de texto fuente |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en la configuración probada por el autor |
| Tipos de cuantización | IQ3_XXS (única variante publicada en este repo); KV cache en Q8_0 en la configuración de prueba |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Muse Glimmer. La información disponible indica que el modelo fuente contiene 52 bloques transformer, de los cuales dos usaban atención por ventana deslizante y fueron eliminados (bloques 13 y 28). Tras la poda quedan 50 bloques: los 13 bloques de atención completa se conservan íntegros y el resto mantiene atención por ventana deslizante. Los índices de capa y el patrón de atención se actualizaron de forma conjunta, y los tensores supervivientes, el tokenizador y la plantilla de chat se preservaron sin cuantización adicional ni fine-tuning posterior.

La selección de bloques se realizó comparando las probabilidades del siguiente token del modelo fuente con las producidas al omitir bloques candidatos. Se exploraron 65 configuraciones únicas (33 bloques individuales y 17 pares). El par 13+28 obtuvo la menor divergencia KL media (0,0786 nats) en la muestra de cribado y también la menor (0,1021 nats) entre los cuatro pares verificados en una segunda muestra. Estas muestras eran pequeñas y escritas a mano (98 y 90 posiciones puntuadas), por lo que no establecen calidad general. El modelo base incluye una edición de dirección de rechazo (refusal-direction edit) realizada por AtomicChat, que produce respuestas sin filtro. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja.
- Razonamiento con esfuerzo configurable (`--reasoning-effort low` en la configuración de prueba); las etiquetas think están soportadas por el runtime.
- Respuestas sin censura por la edición de dirección de rechazo heredada del modelo base.
- Soporte de cuantización de KV cache (Q8_0) y Flash Attention en llama.cpp.
- Capacidades multilingües: no disponible.
- Visión: no incluida (el autor indica explícitamente que esta release no trae proyector de visión).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Asistente conversacional local en escritorio: con 10,03 GiB de pesos y 4.096 tokens de contexto cabe en una GPU de 12 GB como la RTX 5070, lo que permite desplegar un chatbot privado sin conexión a servicios externos.
- Generación de texto creativo sin filtros: la edición de dirección de rechazo del modelo base lo hace adecuado para escritura de ficción o guiones donde se requiere contenido sin censura, siempre que el operador asuma la responsabilidad del filtrado posterior.
- Prototipado de pipelines de razonamiento con presupuesto de cómputo ajustado: el modo de bajo esfuerzo de razonamiento y los 43–47 tokens/s permiten iterar sobre prompts y evaluar respuestas en tiempo real en hardware de consumo.
- Evaluación de técnicas de compresión: el repositorio publica manifiesto de construcción, puntuaciones de candidatos y checksums, lo que lo convierte en un caso de estudio reproducible para investigar poda por profundidad y cuantización IQ3_XXS.
- Servidor local compatible con la API de OpenAI: el comando `llama-server` con `--jinja` y `--host 127.0.0.1` expone un endpoint local que puede conectarse a clientes que hablen el protocolo de endpoints compatible.
- Inferencia en entornos con VRAM limitada: al mapear los embeddings de entrada en CPU y mantener los 50 bloques y la capa de salida en GPU, el modelo se ajusta a presupuestos de memoria de 12 GB con margen para el KV cache.
- Recuperación de información en contextos moderados: la prueba de 3.718 tokens con recuperación de una palabra clave muestra que el modelo mantiene coherencia hasta cerca de su ventana de 4.096 tokens, útil para resúmenes de documentos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento en una RTX 5070 con LM Studio (llama.cpp CUDA 12, backend 2.87.1, un slot, bajo esfuerzo de razonamiento):

| Medición | Resultado |
|---|---:|
| Buffer de modelo en CUDA | 9.709,50 MiB |
| KV caches en CUDA | 71,88 MiB |
| Buffer de cómputo en CUDA | 43,82 MiB |
| Buffer de modelo mapeado en CPU | 551,09 MiB |
| Generación en tres prompts cortos | 46,0–47,6 tokens/s |
| Generación tras prompt de 3.718 tokens | 43,4 tokens/s |

Las tasas incluyen tokens de razonamiento y excluyen el procesamiento del prompt. Los tests cortos cubrieron una pregunta factual, aritmética y una explicación; el test largo pedía recordar una palabra clave tras relleno repetido.

## Requisitos de hardware

- VRAM estimada: ~9,8 GiB en CUDA (9.709,50 MiB de modelo + 71,88 MiB de KV cache + 43,82 MiB de cómputo) más 551,09 MiB mapeados en CPU; el archivo GGUF ocupa 10,03 GiB en disco.
- GPU recomendadas: RTX 5070 de 12 GB (probada por el autor); cualquier GPU con 12 GB o más de VRAM y soporte CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB como la RTX 5070; en tarjetas de 8 GB no cabe con todos los bloques en GPU.
- Opciones de despliegue: llama.cpp (build CUDA con soporte de arquitectura `muse-glimmer`), llama-server, LM Studio con runtime CUDA.
- Configuración de referencia: `-ngl 99 -fit off -np 1 -c 4096 -b 256 -ub 128 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-effort low`.
- Latencia y throughput: 46,0–47,6 tokens/s en prompts cortos y 43,4 tokens/s tras 3.718 tokens de contexto, según la prueba del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ahpah/Muse-Glimmer-1.5-30B-Uncensored-D50-GGUF | 26,89B (podado) | 4.096 (probado) | 43–48 tokens/s en RTX 5070 | Apache 2.0 | GGUF único, 10,03 GiB |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (fuente) | 27,85B | No disponible | No disponible | Apache 2.0 | GGUF |
| Meta Muse Glimmer 1.5 30B (original) | No disponible | No disponible | No disponible | No disponible | Repositorio de Meta |

La comparativa se limita a la cadena de derivación documentada; no se dispone de datos de benchmarks ni de contexto de los modelos fuente en la información proporcionada.

## Limitaciones y advertencias

- La poda por profundidad y la cuantización IQ3_XXS pueden degradar razonamiento, precisión factual y seguimiento de instrucciones; el autor lo advierte explícitamente.
- La selección de bloques se validó con muestras muy pequeñas (98 y 90 posiciones puntuadas), por lo que no hay garantía de calidad general ni de fiabilidad en contexto largo.
- Solo se probó generación de texto; no hay evidencia sobre otras tareas.
- El modelo es "uncensored": las respuestas pueden contener contenido inseguro o sin filtrar, lo que exige controles adicionales en producción.
- No incluye proyector de visión, por lo que no admite entradas de imagen.
- La ventana de contexto probada es de 4.096 tokens; no hay datos sobre comportamiento más allá de ese límite.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- La licencia Apache 2.0 proviene del repositorio fuente; conviene verificar las condiciones del modelo original de Meta antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ahpah/Muse-Glimmer-1.5-30B-Uncensored-D50-GGUF
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Manifiesto de construcción: Muse-Glimmer-1.5-30B-Uncensored-D50-IQ3_XXS.json (en el repositorio)
- Puntuaciones de candidatos: scores.json (en el repositorio)
- Tests cortos: tests.json (en el repositorio)
- Test de contexto: context-test.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
