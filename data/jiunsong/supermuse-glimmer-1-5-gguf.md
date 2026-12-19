# Jiunsong/SuperMuse-Glimmer-1.5-GGUF

## Resumen

SuperMuse-Glimmer-1.5-GGUF es la versión cuantizada en formato GGUF de SuperMuse-Glimmer-1.5, un ajuste post-entrenamiento (SFT + RL) realizado por Jiunsong sobre el modelo base Meta Muse Glimmer 1.5 30B. El modelo conserva la arquitectura multimodal del padre (pipeline image-text-to-text) y añade capacidades orientadas a resolución de problemas en inglés, generación de código Python, transformaciones de datos y uso de herramientas. El entrenamiento completo se realizó en una única NVIDIA DGX Spark.

El checkpoint tiene 27.854.794.240 parámetros de pesos completos y se distribuye en cuantizaciones GGUF (BF16, Q8_0 y Q4_K_M) más un proyector multimodal BF16 de 3,85 GB para entradas de imagen. La ventana de contexto declarada en el ejemplo de despliegue es de 8192 tokens, con un parámetro `--reasoning-effort` que sugiere soporte de modo de razonamiento configurable.

Su relevancia radica en que es un ejemplo de post-entrenamiento ligero (10,45 M de parámetros entrenables mediante LoRA de rango 16) sobre un modelo de 30B, con evaluación transparente de resultados y conversiones cuantizadas verificadas byte a byte. El propio autor lo describe como un checkpoint experimental, no como una mejora general demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); arquitectura heredada de Meta Muse Glimmer 1.5 30B |
| Parametros totales | 27.854.794.240 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con `llama-server`) |
| Tipos de cuantizacion | BF16 (55,73 GB), Q8_0 (29,61 GB), Q4_K_M (20,14 GB); proyector multimodal BF16 (3,85 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 disponible en el repo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del padre Meta Muse Glimmer 1.5 30B, un transformer multimodal con pila de visión separada (proyector de 3,85 GB en BF16) y decodificador de texto. El ajuste post-entrenamiento se aplicó únicamente sobre las capas de texto 44-51 mediante LoRA de rango 16 (alpha 32) en las proyecciones Q, V, O y MLP up/down; el embedding, la cabeza de salida, las normas y la pila de visión quedaron congelados. Tras el merge, 40 de 1.436 tensores cambiaron, todos en el decodificador de texto, y los 1.396 restantes se verificaron contra el padre. El total de parámetros entrenables fue de 10.452.992.

El entrenamiento consta de dos fases. La SFT ejecutó 147 pasos de AdamW sobre 1.260 prompts distintos con learning rate pico de 0,00006, warmup de 10 pasos y decaimiento coseno; los datos incluyeron 256 soluciones de entrenamiento de GSM8K, 87 ejemplos de MBPP sanitizado verificados por referencia, 419 ejemplos de BIG-bench en diez tareas y 498 ejemplos procedimentales de instrucción, código, herramientas y datos. La fase de RL usó policy gradient con grupo relativo (GRPO) partiendo del checkpoint SFT: seis continuaciones cortas por prompt a temperatura 1,22, 480 prompts, tope de generación de 8 tokens y 40 actualizaciones con AdamW a 0,000006, weight decay 0,005 y clipping de norma de gradiente a 0,25. El checkpoint liberado usa las primeras 20 actualizaciones de RL (240 prompts, 1.440 respuestas muestreadas, 181 grupos informativos). No se entrenan trazas de razonamiento largas.

## Capacidades

- Generación de texto en inglés y resolución de problemas generales.
- Generación y trazado de código Python (entrenado con MBPP y ejemplos de código).
- Razonamiento numérico de respuesta corta (GSM8K y problemas de dos enteros en RL).
- Transformaciones de datos y operaciones de tabla.
- Uso de herramientas (tool calling) con marcado de herramientas supervisado en SFT.
- Capacidad multimodal de entrada image-text-to-text mediante el proyector BF16.
- Modo de razonamiento configurable mediante el parámetro `--reasoning-effort` de llama.cpp.
- Conversacional multi-turno (tag `conversational`).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Resolución de problemas matemáticos de respuesta corta: el modelo fue entrenado específicamente con GSM8K y RL sobre problemas numéricos de dos enteros, lo que lo hace adecuado para tareas de cálculo con respuesta exacta y formato controlado.
- Generación de código Python en pipelines de evaluación: los ejemplos de MBPP sanitizado con instrucciones adaptadas permiten usarlo como generador de funciones Python verificables por tests.
- Transformaciones de datos y operaciones sobre tablas: la fase de RL cubrió operaciones de tabla y el SFT incluyó ejemplos procedimentales de datos, útil para tareas de reescritura estructurada.
- Integración con herramientas en agentes: el marcado de herramientas se entrenó explícitamente (8/8 en la evaluación de tool markup del desarrollo), lo que permite integrarlo en flujos de function calling con llama.cpp.
- Análisis de imágenes con texto asociado: el proyector multimodal BF16 permite pasar imágenes junto a preguntas de texto para tareas de descripción o extracción de información.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M de 20,14 GB cabe en GPUs de consumo de gama alta (24 GB) y permite servir el modelo con `llama-server` en local.
- Evaluación comparativa de post-entrenamiento: el repositorio incluye `validation.json` y un manifiesto SHA-256, lo que lo convierte en un caso reproducible para estudiar el efecto de SFT + RL ligero sobre un modelo de 30B.

## Benchmarks y rendimiento

El autor publica una comparativa de desarrollo sobre 244 prompts (MMLU, ARC-C, problemas cortos, JSON y tool markup):

| Candidato | MMLU /64 | ARC-C /48 | Problemas cortos /96 | JSON /28 | Tool markup /8 | Composite |
|---|---:|---:|---:|---:|---:|---:|
| base | 55 | 48 | 34 | 6 | 0 | 0.72416 |
| half | 54 | 48 | 32 | 28 | 6 | 0.74891 |
| sft | 54 | 48 | 37 | 28 | 8 | 0.76505 |
| rl1 | 54 | 48 | 38 | 28 | 8 | 0.76838 |
| rl2 | 54 | 48 | 37 | 28 | 8 | 0.76536 |
| route8 | 54 | 48 | 37 | 28 | 8 | 0.76527 |
| route17 | 54 | 48 | 36 | 28 | 8 | 0.76204 |

Además, el autor reporta que en la prueba de elección restringida el modelo empató con el padre en 285/320, y que en generación real con los topes indicados el padre pasó 145/159 y el BF16 ajustado 143/159 (ambas pérdidas por respuestas truncadas). En el conjunto compartido pequeño, las cuatro builds pasaron los mismos 33/35 ítems. No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 56 GB en BF16, 30 GB en Q8_0 y 20 GB en Q4_K_M, más ~3,85 GB del proyector multimodal BF16 si se usan imágenes.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en Q4_K_M en GPUs de 24 GB como la RTX 4090; Q8_0 y BF16 requieren GPUs de datacenter o estaciones con más VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` para el proyector y `-c 8192`), y cualquier runtime compatible con GGUF; el repo no declara soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de despliegue: descargar los dos shards de una build y cargar el primero; el proyector BF16 es independiente del shard de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5-GGUF | 27,85 B | 8192 | Composite de desarrollo 0.76838 (rl1) | Apache 2.0 | GGUF en HF |
| Meta Muse Glimmer 1.5 30B (padre) | 30 B (nominal) | no disponible | Composite base 0.72416; 145/159 en generación | no disponible | HF (meta-models) |
| SuperMuse-Glimmer-1.5 (BF16) | 27,85 B | 8192 | Composite sft/rl equivalente al GGUF | Apache 2.0 | safetensors en HF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor lo declara explícitamente como checkpoint experimental, no como una mejora general demostrada; la prueba de elección restringida empató con el padre (285/320) y en generación real el ajustado obtuvo 143/159 frente a 145/159 del padre.
- Las dos pérdidas en generación real fueron por respuestas truncadas, lo que sugiere sensibilidad al tope de tokens de generación.
- El RL solo entrena respuestas cortas (tope de 8 tokens) y no trazas de razonamiento largas; no debe esperarse razonamiento extendido.
- Idioma limitado al inglés; no hay soporte multilingüe declarado.
- La cuantización Q4_K_M es una conversión de precisión mixta propia (matrices de atención, embeddings y cabeza en Q8_0), no el checkpoint INT4 de Meta; puede haber diferencias de comportamiento frente a otras conversiones.
- El conjunto de evaluación es pequeño (244 prompts de desarrollo, 320 de elección restringida, 35 compartidos) y las plantillas similares aparecen en varios splits; los números deben interpretarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Meta y conviene revisar los términos del padre antes de producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-GGUF
- Repositorio BF16 safetensors: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5
- Modelo base (Meta Muse Glimmer 1.5 30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Mediciones detalladas: validation.json (en el repositorio)
- Manifiesto SHA-256: SHA256SUMS (en el repositorio)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP sanitizado: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
