# Eureka-COM/Transformer-134M-BabiStories

## Resumen

Transformer-134M-BabiStories es un modelo de lenguaje de tipo transformer causal entrenado desde cero por Eureka-COM como línea base de investigación para comparar arquitecturas. Concretamente, sirve de referencia frente a Memory Mosaics v2 (149M), el modelo emparejado del mismo autor: ambos comparten anchura, profundidad, datos, tokenizador y script de entrenamiento, de modo que la única variable que cambia es la arquitectura. No deriva de ningún modelo preentrenado (no usa pesos de Qwen, Llama ni Mistral); solo reutiliza el tokenizador de Mistral-7B-v0.1.

El modelo tiene 134.105.856 parámetros, 12 capas, anchura 768 y una ventana de contexto de 512 tokens. Se entrenó sobre BabiStories, un corpus de historias infantiles sintéticas generadas con Mixtral 8x7B y distribuidas por facebookresearch, con un total de 127 millones de tokens vistos en 15.502 pasos. Su relevancia es puramente metodológica: permite aislar el efecto de las capas Memory Mosaics frente a la autoatención causal estándar en un régimen de escala pequeña y controlado.

No es un modelo de propósito general ni está ajustado por instrucciones: es una línea base de investigación para estudiar memoria de largo alcance y comparar arquitecturas bajo condiciones idénticas. La licencia Apache-2.0 y el pequeño tamaño (0,5 GB de repositorio) facilitan su reproducción y su uso como referencia en experimentos académicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (autoatención, sin capas Memory Mosaics) |
| Parametros totales | 134.105.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer causal convencional de 12 capas con anchura 768. Cada capa sigue el esquema RMSNorm → autoatención causal (6 cabezas × 128, con RoPE) → residual → RMSNorm → FFN SwiGLU (dimensión 2048) → residual. Las matrices de embedding y de salida no están atadas (49,2M de parámetros en total por ambas). Por capa, la atención aporta 2,36M de parámetros y la FFN 4,72M. El vocabulario es de 32.000 tokens, tomado del tokenizador de Mistral-7B-v0.1.

El entrenamiento se realizó sobre BabiStories, tokenizado con el tokenizador de Mistral y con enmascaramiento documental (cada historia es un documento independiente, sin lectura cruzada entre historias). Se ejecutaron 15.502 pasos de 8.192 tokens (16 × 512), es decir, 127M de tokens, con AdamW (β 0,9/0,95, weight decay 0,1), learning rate 3e-4 con 5% de warmup y decaimiento coseno hasta el 1%, precisión bf16 y semilla 42. Se entrenó en una única RTX 5090; la misma ejecución en una A100 de Colab reprodujo las pérdidas con una diferencia inferior a 0,003. Tanto este modelo como Memory Mosaics v2 se entrenaron con el mismo orden de datos y el mismo script.

## Capacidades

- Generación de texto autoregresiva básica en inglés, limitada a historias infantiles sintéticas del corpus BabiStories.
- Modelado de lenguaje causal con enmascaramiento documental: no mezcla contexto entre documentos distintos.
- Capacidad de recuperación de nombres de personajes dentro de contexto (recall a corto plazo), medida en el rango de 1 a 128 tokens de distancia a la mención previa.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado al inglés; no se documentan capacidades en otros idiomas.
- No está ajustado por instrucciones (modelo base).

## Casos de uso

- Línea base en experimentos de comparación de arquitecturas: sirve para aislar el efecto de capas Memory Mosaics frente a autoatención estándar bajo datos, script y escala idénticos, tal como hace el propio autor con Memory Mosaics v2.
- Reproducción de resultados de investigación: con 127M de tokens, 15.502 pasos y semilla fijada (42), permite replicar el entrenamiento en una sola GPU consumer (RTX 5090) en unos 26 minutos, incluyendo evaluaciones.
- Estudio de recuperación en contexto a corto plazo: el modelo permite medir la precisión de recuperación de nombres de personajes en ventanas de 1 a 128 tokens, con protocolos de prueba publicados (183.315 menciones en 21.541 historias).
- Docencia y formación en entrenamiento desde cero: su tamaño reducido (0,5 GB de repositorio, 7,4 GB de memoria GPU en pico con batch 16 × 512) lo hace adecuado para demostrar el ciclo completo de entrenamiento de un transformer con RoPE y SwiGLU.
- Evaluación de tokenizadores: al reutilizar el tokenizador de Mistral-7B-v0.1 sobre un corpus sintético, permite estudiar el comportamiento del vocabulario de 32.000 tokens en dominios alejados del texto natural.
- Referencia para pruebas de infraestructura: con 102.883 tokens/s en una RTX 5090, sirve para validar pipelines de entrenamiento y comparar el rendimiento de kernels de atención frente a alternativas arquitectónicas.
- Análisis de curvas de aprendizaje: las pérdidas documentadas en los puntos 10%, 25%, 50%, 75% y 100% del entrenamiento permiten comparar dinámicas de convergencia entre arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas de pérdida en validación y de recuperación de nombres de personajes.

| Metrica | Transformer 134M | Memory Mosaics v2 149M |
|---|---|---|
| Perdida en validacion (BabiStories, 2M tokens) | 1,7824 | 1,8113 |
| Perdida al 10% del entrenamiento | 2,5464 | no disponible |
| Perdida al 25% del entrenamiento | 2,1532 | no disponible |
| Perdida al 50% del entrenamiento | 1,9452 | no disponible |
| Perdida al 75% del entrenamiento | 1,8237 | no disponible |
| Recall de nombre de personaje (argmax, 183.315 menciones) | 65,0% | 64,5% |
| Recall a 1-32 tokens de distancia (124.186 preguntas) | 64,8% | 64,5% |
| Recall a 33-128 tokens de distancia (58.440 preguntas) | 65,6% | 64,9% |
| Recall a 129-256 tokens de distancia (677 preguntas) | 37,7% | 35,9% |
| Recall a 257+ tokens de distancia (12 preguntas) | 25% | 0% |
| Recall en historias de entrenamiento (2.000 menciones, 229 historias) | 66,25% | 65,75% |
| Tiempo de entrenamiento en una RTX 5090 | 26 min | 54 min |
| Velocidad de entrenamiento | 102.883 tokens/s | 51.122 tokens/s |
| Memoria GPU en pico (PyTorch, batch 16 × 512) | 7,4 GB | 13,4 GB |
| Tiempo de una evaluacion (2M tokens + sondas) | 1,2 min | 2,7 min |
| Tiempo en A100 80GB (ambas ejecuciones compartiendo GPU) | 69 min | 152 min |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta 7,4 GB de memoria GPU en pico durante el entrenamiento con batch 16 × 512 en PyTorch. Para inferencia en bf16, un modelo de 134M de parámetros requiere aproximadamente 0,27 GB solo para pesos, más el estado de activaciones y caché KV.
- GPU recomendadas: RTX 5090 (usada por el autor para el entrenamiento), A100 80GB (reproducción con pérdidas equivalentes). Cualquier GPU consumer con al menos 8 GB de VRAM debería poder ejecutar inferencia.
- Cabe en GPU consumer: sí, con holgura; el entrenamiento completo cabe en una RTX 5090 con 7,4 GB de pico.
- Opciones de despliegue: el repositorio incluye `load_and_generate.py`, que construye el modelo con el código oficial de facebookresearch/MemoryMosaics en el commit c2ca0e8 y carga `model.safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan métricas de inferencia; solo se documenta la velocidad de entrenamiento (102.883 tokens/s en RTX 5090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida en validacion (BabiStories) | Recall de nombres | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Transformer-134M-BabiStories (este) | 134.105.856 | 512 | 1,7824 | 65,0% | Apache-2.0 | Hugging Face |
| MemoryMosaics-v2-149M-BabiStories | 148.594.128 | 512 | 1,8113 | 64,5% | Apache-2.0 | Hugging Face |
| Otros transformers de escala similar en BabiStories | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente con el modelo emparejado Memory Mosaics v2, entrenado con los mismos datos, script y orden de datos. No se conocen otras líneas base públicas sobre BabiStories con las que comparar en la información proporcionada.

## Limitaciones y advertencias

- Una sola ejecución por modelo (semilla 42): no se midió la variación entre semillas, aunque una segunda ejecución en una GPU distinta (A100 frente a RTX 5090) dio pérdidas dentro de 0,003.
- El learning rate (3e-4, valor por defecto del código original) no se ajustó para ninguno de los dos modelos; la tasa óptima podría diferir entre arquitecturas.
- Escala pequeña: 12 capas y 127M de tokens de entrenamiento.
- Solo textos cortos; la memoria de largo alcance no está evaluada. El contexto es de 512 tokens con enmascaramiento documental, y las historias de BabiStories son breves (mediana de 225 tokens en validación, percentil 90 de 289, máximo de 507). Solo el 3,9% de las posiciones quedan a más de 256 tokens dentro de una historia, por lo que los resultados dicen poco sobre memoria de largo alcance.
- Las entradas `recall` de `evals.jsonl` provienen de una sonda genérica (repetir un código de acceso de 5 dígitos) cuyo formato no aparece en BabiStories; ambos modelos obtienen 0/20, por lo que no compara sus capacidades.
- Es un modelo base entrenado con historias infantiles, no ajustado por instrucciones; está pensado solo para comparaciones de investigación.
- Riesgo de alucinación no cuantificado; al ser un modelo base sin ajuste, no debe usarse en producción para tareas de usuario final.
- Idioma limitado al inglés y dominio restringido a historias sintéticas; el vocabulario de Mistral puede no representar óptimamente el corpus.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no está diseñado ni validado para ello.

## Enlaces

- Hugging Face: https://huggingface.co/Eureka-COM/Transformer-134M-BabiStories
- Modelo emparejado Memory Mosaics v2: https://huggingface.co/Eureka-COM/MemoryMosaics-v2-149M-BabiStories
- Repositorio oficial de Memory Mosaics: https://github.com/facebookresearch/MemoryMosaics
- Paper (arXiv:2507.03285): https://arxiv.org/abs/2507.03285
- Corpus BabiStories (facebookresearch/MemoryMosaics, Apache-2.0): https://github.com/facebookresearch/MemoryMosaics
