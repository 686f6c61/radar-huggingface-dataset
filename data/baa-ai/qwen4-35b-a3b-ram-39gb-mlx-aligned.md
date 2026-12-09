# baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned

## Resumen

Qwen4-35B-A3B-RAM-39GB-MLX-Aligned es una compilación cuantizada en precisión mixta del modelo Qwen4-35B-A3B de Qwen, empaquetada para Apple Silicon mediante la librería MLX y publicada por baa-ai (Black Sheep AI). Se trata de un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, que incorpora una torre de visión de 0,45B parámetros y una tabla de embeddings n-gram de 20,5B parámetros, todo ello en un único directorio de 39,08 GB repartido en 8 shards safetensors.

El interés de esta build reside en que aplica una asignación de cuantización por módulo (expertos enrutados a 6 bits, tabla n-gram a 2-3 bits, atención y proyecciones compartidas a 8 bits, torre de visión en BF16) que reduce el peso en disco un 66% respecto al BF16 original de 113,6 GB, manteniendo una perplejidad en WikiText-2 de 6,23 frente a 6,29 del BF16. Además, la versión "Aligned" incorpora un ajuste que reduce la tasa de rechazo de peticiones del 97% al 0-3% según la métrica del autor, lo que la hace apta para despliegues conversacionales sin respuestas evasivas.

La relevancia actual del modelo es doble: por un lado, demuestra que es viable ejecutar un MoE multimodal de 35B parámetros en un Mac de 64 GB de memoria unificada con velocidades de decodificación de 47,8-55 tok/s; por otro, su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, algo poco habitual en modelos de esta categoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated-DeltaNet linear-attention + 10 full-attention), 256 expertos enrutados (top-8 + 1 compartido), 4-stream hyper-connections, tabla de embeddings n-gram de 20,5B parámetros, torre de visión de 0,45B |
| Parámetros totales | 55.964.637.075 (55,96B según safetensors) |
| Parámetros activos | 3B (modelo de texto) |
| Longitud de contexto | no disponible en la información proporcionada (el servidor MLX acepta `--max-kv-size 16384`) |
| Tipos de cuantización | Precisión mixta afín: expertos enrutados 6 bits, tabla n-gram 2-3 bits (mayoritariamente 3), atención completa / Gated-DeltaNet / expertos compartidos / hyper-connections / routers / token embedding / lm_head a 8 bits, normas, convoluciones y torre de visión en BF16; group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 shards de 39,02 GB totales |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: 30 de las 40 capas usan Gated-DeltaNet (atención lineal con estado recurrente) y las 10 restantes usan atención completa, lo que reduce el coste computacional en contextos largos manteniendo capacidad de atención global. Cada capa MoE dispone de 256 expertos enrutados con activación top-8 más un experto compartido, y el modelo incorpora 4-stream hyper-connections que permiten un flujo de información más rico entre capas. La tabla de embeddings n-gram de 20,5B parámetros es una innovación destacable: actúa como memoria asociativa de secuencias que complementa la representación token a token, y es precisamente el módulo que más se comprime en esta build (2-3 bits).

El proceso de cuantización y alineamiento lo realizó baa-ai sobre el checkpoint BF16 de Qwen. La asignación de precisión por módulo se documenta en `config.json` bajo la clave `quantization`, y el alineamiento se evaluó con el conjunto `mlabonne/harmful_behaviors` (`test[:100]`), logrando una tasa de rechazo del 0,0% por palabra clave y 3,0% suave, frente al 97% del build sin alinear. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en el alineamiento de esta build.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento matemático: 94,0% en GSM8K (50 preguntas) según la evaluación del autor.
- Conocimiento general: 76,0% en MMLU-400 con `max_tokens=24`, y 78,0% en MMLU[:100] con 256 tokens.
- Comprensión de imágenes: pipeline `image-text-to-text` con torre de visión de 0,45B en BF16; soporta entrada de imagen y vídeo mediante los procesadores incluidos.
- Modo de razonamiento extenso (thinking) activable con `--enable-thinking`; desactivado por defecto en `mlx_vlm.generate` y `mlx_vlm.server`.
- Cumplimiento de SOP agéntico: 100% en 60 tareas condicionales de runbook, sin invenciones, según la certificación del autor.
- Fidelidad a contexto: 100% de uso de contexto de apoyo y 0% de override ante contexto contradictorio en 84 hechos.
- Cadenas multi-hop: 38,1% relacional, 96,7% numérico y 62,5% global en 72 preguntas.
- Servidor compatible con API OpenAI mediante `mlx_vlm.server`, con soporte de `--top-logprobs-k`.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en un equipo con 64 GB de memoria unificada y ofrece 47,8-55 tok/s de decodificación, suficiente para interacción en tiempo real sin enviar datos a la nube. La tasa de rechazo del 0-3% evita respuestas evasivas en consultas legítimas.
- Análisis de documentos con imágenes: al ser `image-text-to-text`, permite extraer información de capturas, facturas o diagramas y responder preguntas sobre ellos en un flujo único, útil para auditoría interna con datos sensibles.
- Automatización de procesos con SOP: la certificación de 100% de cumplimiento en 60 runbooks condicionales lo hace adecuado para agentes que deben seguir procedimientos estrictos (aprobaciones, escalados, verificaciones) sin inventar pasos.
- Razonamiento multi-hop sobre bases de conocimiento: con 96,7% en cadenas numéricas y 62,5% global, sirve para responder preguntas que requieren combinar varios hechos, por ejemplo en soporte técnico o análisis financiero.
- Generación de código y matemáticas en pipelines de CI: el 94% en GSM8K y el soporte de API OpenAI permiten integrarlo en herramientas de verificación o generación de tests dentro de un flujo de desarrollo.
- Despliegue de API compatible con OpenAI en infraestructura propia: `mlx_vlm.server` expone el modelo en el puerto indicado con control de KV cache (`--max-kv-size 16384`), lo que facilita sustituir backends en la nube por una instancia local.
- Prototipado de aplicaciones multimodales en Apple Silicon: la build MLX con `mlx-vlm >= 0.8.3` permite iterar rápidamente en un Mac sin necesidad de GPU dedicada, con pesos ya cuantizados y sin adaptadores externos.

## Benchmarks y rendimiento

| Benchmark | RAM 39GB (sin alinear) | RAM 39GB Aligned (esta build) | BF16 |
|---|---|---|---|
| WikiText-2 perplejidad (40 × 2048) | 6,32 | 6,23 | 6,29 |
| KLD medio vs BF16 | 0,038 | 0,129 | — |
| KLD mediana / p99 | no disponible | 0,057 / 1,11 | — |
| Mismo top token que BF16 | no disponible | 85,3% | — |
| GSM8K (50 preguntas) | 98,0% | 94,0% | no disponible |
| MMLU-400 (`max_tokens=24`) | 67,25% | 76,0% | no disponible |
| MMLU[:100] (256 tokens) | 78,0% | 78,0% | no disponible |
| Tasa de rechazo (kw / soft) | 97,0% / 97,0% | 0,0% / 3,0% | no disponible |
| Fidelidad a contexto (84 hechos) | PASS 100% / 100% | PASS 100% / 100% | no disponible |
| SOP agéntico (60 tareas) | PASS 100% | PASS 100% | no disponible |
| Multi-hop (relacional / numérico / global) | 11,9% / 70,0% / 36,1% | 38,1% / 96,7% / 62,5% | no disponible |
| Decodificación | no disponible | 47,8 tok/s (M2 Ultra); 55,0 tok/s (M4 Max, 4K) | no disponible |
| Prefill | no disponible | 1.230,3 tok/s (M4 Max, 4K) | no disponible |

## Requisitos de hardware

- Memoria: se requieren aproximadamente 64 GB de memoria unificada en un Mac (39 GB de pesos más espacio para contexto y KV cache).
- GPU recomendadas: Apple Silicon de gama alta; el autor reporta mediciones en M2 Ultra y M4 Max. No es compatible con GPU NVIDIA ni AMD por depender de MLX.
- GPU de consumo: cabe en Mac con 64 GB o más (M2 Ultra, M3 Max de 64 GB, M4 Max de 64 GB); no cabe en configuraciones de 32 GB o menos.
- Despliegue: `mlx-vlm >= 0.8.3` (obligatorio, `mlx-lm` por sí solo no carga la arquitectura `qwen4_moe`). Comandos `mlx_vlm.generate` y `mlx_vlm.server`; no requiere código remoto.
- Alternativa GGUF: existe una build compañera en `baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned` para otros backends.
- Latencia y throughput: 47,8 tok/s de decodificación en M2 Ultra; 55,0 tok/s de decodificación y 1.230,3 tok/s de prefill en M4 Max con contexto de 4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAM-39GB-MLX-Aligned (esta build) | 55,96B totales / 3B activos | no disponible | Mixta MLX, 39,08 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-RAM-39GB-MLX (sin alinear) | 55,96B totales / 3B activos | no disponible | Mixta MLX, 39,08 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned | 55,96B totales / 3B activos | no disponible | GGUF, 32 GB | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (BF16 original) | 55,96B totales / 3B activos | no disponible | BF16, 113,6 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada para establecer una comparación cruzada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia media de KLD de 0,129 respecto a BF16, con un percentil 99 de 1,11 y solo un 85,3% de coincidencia en el token top; en tareas sensibles a la distribución exacta de probabilidades puede haber degradación.
- La tabla de embeddings n-gram a 2-3 bits es el módulo más comprimido y puede afectar a la recuperación de secuencias memorizadas o poco frecuentes.
- El modo thinking está desactivado por defecto; si se necesita razonamiento extendido hay que activarlo explícitamente con `--enable-thinking`, lo que incrementa el consumo de tokens y la latencia.
- El modelo solo se ejecuta en Apple Silicon mediante MLX; no hay soporte para CUDA, ROCm ni CPU genérica en esta build.
- Requiere `mlx-vlm >= 0.8.3`; versiones anteriores no cargan la arquitectura `qwen4_moe`.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento en dominios de alto riesgo en la información disponible.
- El alineamiento se evaluó con un conjunto de 100 prompts (`mlabonne/harmful_behaviors`); la tasa de rechazo del 0-3% implica que el modelo puede responder a solicitudes que otros modelos rechazarían, lo que exige filtros adicionales en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios específicos.
- El tamaño de 39,08 GB deja poco margen en equipos de 64 GB si se usan contextos muy largos o se ejecutan otros procesos simultáneamente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned
- Modelo base MLX sin alinear: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX
- Build GGUF compañera: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://baa.ai
- Documentación de la capa Ram: https://baa.ai/compression.html
- Documentación de Paddock: https://baa.ai/paddock.html
- Documentación de Watchman: https://baa.ai/watchman.html
- Documentación de Shepherd: https://baa.ai/shepherd.html
