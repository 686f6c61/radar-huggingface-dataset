# LiamCarter/Llama-3-8B-GRASPrune-50pct-20261212

## Resumen

Llama-3-8B-GRASPrune-50pct-20261212 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 50 % nominal mediante el método GRASPrune. Lo publica el usuario LiamCarter en Hugging Face y se presenta como una línea base ("baseline") del método, no como un modelo afinado para una tarea concreta. El interés está en que las anchuras de atención y de las proyecciones FFN varían por capa, de modo que el checkpoint no es un Llama 3 8B estándar recortado de forma uniforme, sino una arquitectura con dimensiones específicas por capa que hay que reconstruir antes de cargar los pesos.

El proceso de poda se ejecutó el 12 de diciembre de 2026 en 683 segundos (unos 11,4 minutos) y el repositorio ocupa 9,1 GB en formato safetensors. La licencia declarada es la Llama 3 Community License, heredada del modelo base, y el modelo no incluye información sobre idiomas soportados ni sobre tareas evaluadas. Es, por tanto, un artefacto de investigación útil para estudiar compresión de modelos y eficiencia de inferencia, pero sin evidencias publicadas de calidad tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con anchuras de atención y FFN específicas por capa tras poda estructurada |
| Parametros totales | No disponible (el 50 % es la tasa nominal solicitada; puede diferir de la fracción real de parámetros eliminados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3 8B soporta 8 192 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones listadas) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors (pruned_state_dict.safetensors) + meta.json + provenance.json |

## Arquitectura y entrenamiento

El checkpoint parte de Meta-Llama-3-8B, un transformer decoder-only con atención multi-cabeza agrupada (GQA) y FFN SwiGLU. Sobre esa base se aplica GRASPrune con una tasa nominal del 50 %, que produce dimensiones de atención y de FFN distintas por capa. El resultado se almacena como un state dict en safetensors acompañado de un `meta.json` con las dimensiones por capa y de un `provenance.json` con la revisión del modelo base y las marcas temporales del proceso de poda (inicio 2026-12-12 19:19:51 +08:00, fin 2026-12-12 19:31:14 +08:00).

No se ha realizado un entrenamiento posterior a la poda según la información disponible: no se mencionan fine-tuning, recuperación de pesos, RLHF ni DPO. Tampoco se detallan la composición del dataset original de Llama 3 ni innovaciones de decodificación. La única particularidad técnica reseñable es el formato de checkpoint: las proyecciones de atención y FFN deben reconstruirse con las dimensiones de `meta.json` antes de cargar los pesos en modo estricto, y la función `rebuild_from_meta` de GRASPrune soporta ese layout. Un cargador estándar de Transformers no puede inferir estas formas.

## Capacidades

- Generación de texto autorregresiva heredada de Llama 3 8B, aunque sin evaluación publicada tras la poda.
- No hay información sobre soporte de tool calling o function calling en este checkpoint.
- No hay información sobre capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío en la ficha de Hugging Face).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.
- Requiere el tokenizador original de Llama 3 para la tokenización.

## Casos de uso

- Investigación en compresión de modelos: sirve como línea base para comparar métodos de poda estructurada frente a GRASPrune con la misma tasa nominal del 50 %, midiendo perplejidad y tareas downstream antes y después.
- Estudio de eficiencia de inferencia: al reducir anchuras de atención y FFN por capa, permite medir ahorro real de memoria y latencia en GPUs consumer frente al Llama 3 8B original.
- Prototipado de pipelines de poda: el par `meta.json` + `pruned_state_dict.safetensors` y la función `rebuild_from_meta` sirven para validar flujos de reconstrucción de arquitecturas variables por capa.
- Evaluación de degradación por capa: al tener anchuras heterogéneas, se puede analizar qué capas toleran más poda y correlacionarlo con métricas de calidad.
- Experimentos académicos de destilación o recuperación: el checkpoint puede usarse como inicialización para fine-tuning de recuperación tras poda, comparando contra el modelo base completo.
- Despliegue en entornos con restricciones de memoria: si se confirma la reducción efectiva de parámetros, podría caber en GPUs con menos VRAM que el 8B original, aunque no hay datos publicados de latencia ni de calidad que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el repo pesa 9,1 GB en safetensors, lo que sugiere que el checkpoint en precisión original (probablemente bf16/fp16) ronda ese tamaño; no se confirma el número exacto de parámetros tras la poda.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de checkpoint, cabría esperar ejecución en GPUs con 16-24 GB de VRAM en precisión reducida, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; el tamaño del repo (9,1 GB) es compatible con GPUs de 16 GB o más en cuantización de 8 bits, pero no se ha publicado ninguna cuantización.
- Opciones de despliegue: no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga requiere reconstruir la arquitectura con `meta.json` y la función `rebuild_from_meta` de GRASPrune antes de usar un loader estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-GRASPrune-50pct-20261212 | No disponible (50 % nominal) | No disponible | No disponible | Llama 3 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Meta-Llama-3-8B | 8 030 M | 8 192 tokens | Benchmarks públicos de Meta | Llama 3 | Hugging Face |
| Otros checkpoints podados de Llama 3 8B | Variable | Variable | Variable | Llama 3 | Hugging Face (no se dispone de datos concretos) |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; la única comparación fiable es con el modelo base, del que este checkpoint es una versión podada sin evaluación publicada.

## Limitaciones y advertencias

- No hay evaluación publicada de calidad tras la poda: se desconoce la degradación en perplejidad, razonamiento, código o matemáticas.
- La tasa del 50 % es nominal y puede no corresponder a la fracción real de parámetros eliminados, según advierte la propia model card.
- El checkpoint no es cargable con un loader estándar de Transformers: requiere reconstruir las dimensiones por capa desde `meta.json` con `rebuild_from_meta`.
- Licencia Llama 3 Community License: el uso comercial está sujeto a los términos de Meta, incluida la política de uso aceptable y los umbrales de usuarios mensuales activos.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación: no evaluado en este checkpoint; se hereda el del modelo base sin cuantificar el efecto de la poda.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia comunitaria de uso ni validación independiente.
- No se ofrecen cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-GRASPrune-50pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Archivos del repo: `meta.json`, `provenance.json`, `LICENSE`, `Notice`, `USE_POLICY.md` (referenciados en la model card, sin URL directa proporcionada)
