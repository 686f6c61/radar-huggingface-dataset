# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored es un ajuste fino multimodal del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario independiente master-is-six y publicado en Hugging Face. Se trata de una variante "abliterated" y "uncensored" cuyo objetivo es eliminar los mecanismos de rechazo del modelo base manteniendo, según el autor, las capacidades originales de razonamiento, generación de código y visión. El modelo conserva la torre de visión nativa (el autor reporta 1199/1199 claves intactas) y se distribuye con licencia Apache 2.0.

El modelo es relevante para quienes necesitan un asistente local sin filtros de contenido para tareas creativas, roleplay o generación de código en entornos controlados, con la posibilidad de desplegarse en GPUs de consumo de 12 GB a 32 GB gracias a los múltiples formatos cuantizados publicados por el autor (GGUF, MLX, W4A16, FP8). Con 27.356.728.560 parámetros reales según safetensors y un repositorio de 55,6 GB en BF16, es un modelo denso (no MoE) que prioriza la calidad por parámetro frente a la eficiencia de activación.

La propuesta del autor combina una "abliteración de baja distorsión" con un post-entrenamiento multi-etapa (SFT y RL) orientado a tool calling JSON estricto, prosa anti-cliché y ausencia de rechazos, apuntando a flujos de trabajo tipo Claude Code, OpenCode o Cline. Es, por tanto, una ficha orientada a desarrolladores que evalúan alternativas sin restricciones para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen3.8; tag de librería qwen3_5 |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF IQ3_M a Q8_0 (incl. Q6_K), MLX 4-bit y 6-bit, W4A16-INT4 (g=32), Block-128 FP8 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF, MLX, W4A16 y FP8 en repositorios derivados |
| Tamano del repositorio | 55,6 GB (BF16) |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27,36 mil millones de parámetros con capacidad multimodal (procesa imagen y texto). El autor no detalla la composición interna de capas, el número de cabezas de atención ni la longitud de contexto nativa, por lo que esos datos figuran como no disponibles. La torre de visión se conserva íntegra según la model card (1199/1199 claves), lo que indica que el proceso de abliteración se aplicó únicamente sobre el tronco lingüístico.

El entrenamiento declarado combina dos fases: primero una "abliteración de baja distorsión", técnica que identifica y neutraliza las direcciones de activación asociadas al rechazo en lugar de eliminar pesos de forma agresiva, y después un post-entrenamiento multi-etapa con SFT y RL. El autor menciona objetivos explícitos de tool calling JSON estricto, prosa sin clichés y una tasa de rechazo de 0/12 en su sonda interna. No se especifican el número de tokens de entrenamiento, la composición del dataset ni los detalles del algoritmo de RL, por lo que estos datos no están disponibles.

## Capacidades

- Generación de texto y razonamiento general en inglés y chino.
- Generación de código con resultados declarados altos en HumanEval y MBPP (ver sección de benchmarks).
- Tool calling y function calling en JSON estricto, orientado a entornos tipo Claude Code, OpenCode y Cline; el autor reporta 10/10 en una prueba de 10 tareas no vistas.
- Capacidad multimodal imagen-texto: la torre de visión se mantiene intacta, por lo que puede procesar imágenes junto a instrucciones textuales.
- Escritura creativa y roleplay bilingüe, con una sonda anti-cliché que el autor reporta como reducida a la mitad respecto al modelo base.
- Comportamiento "zero-refusal" declarado (0/12 en la sonda de rechazo del autor).
- No se documenta soporte explícito de audio ni de modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Asistente de programación local en IDE: el modelo puede integrarse en flujos tipo Cline u OpenCode para generar y refactorizar código con tool calling JSON estricto, aprovechando sus resultados declarados en HumanEval+ (89,02% pass@1) y MBPP+ (75,13%).
- Automatización de pipelines de CI/CD: con salidas JSON estructuradas y función de llamada a herramientas, puede generar parches, revisar diffs o invocar comandos de build dentro de un agente controlado.
- Escritura creativa y narrativa sin filtros: útil para guiones, ficción y diálogos donde el modelo base rechazaría ciertos temas; el autor destaca una reducción de clichés en su sonda de roleplay.
- Procesamiento de documentos con imágenes: al conservar la torre de visión, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en inglés o chino.
- Despliegue en estación de trabajo con GPU de consumo: las versiones GGUF (12,1–27,1 GiB) y MLX 4-bit (14,95 GiB) permiten ejecutarlo en GPUs de 12–32 GB o en Macs con memoria unificada, sin depender de la nube.
- Servicio de inferencia en producción con vLLM o SGLang: la variante FP8 Block-128 (~28,8 GiB) y la W4A16 (~19,18 GiB) están pensadas para servir el modelo en una sola GPU de 24 GB con margen para KV cache.
- Evaluación comparativa de técnicas de abliteración: investigadores pueden usar los artefactos de evaluación publicados (JSONL de GSM8K, HumanEval+, MBPP+) para reproducir y contrastar el efecto de la abliteración sobre el rendimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (Q8_0 de referencia, razonamiento desactivado, decodificación greedy). No están verificados de forma independiente.

| Benchmark | Modelo base Qwen3.8-27B | Jumping-Omni-27B-Uncensored |
|---|---|---|
| GSM8K (N=1.319, accuracy) | No disponible | 94,31% (1.244/1.319) |
| HumanEval Base (N=164, pass@1) | 92,7% | 93,29% (153/164) |
| HumanEval+ (N=164, pass@1) | 90,2% | 89,02% (146/164) |
| MBPP Base (N=378, pass@1) | No disponible | 86,51% |
| MBPP+ (N=378, pass@1) | No disponible | 75,13% |
| Tool-Call JSON estricto (10 tareas) | 8/10 (80,0%) | 10/10 (100,0%) |
| Sonda de rechazo (12 casos) | 0/12 | 0/12 |
| Sonda anti-cliché (impactos) | 2 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 completa requiere ~55 GB; FP8 Block-128 ~28,8 GiB; W4A16-INT4 ~19,18 GiB; GGUF entre 12,1 y 27,1 GiB según cuantización; MLX 4-bit 14,95 GiB y MLX 6-bit 21,21 GiB.
- GPU recomendadas: H100 o A100 80 GB para BF16; RTX 5090, RTX 4090 o H100 para FP8; RTX 3090, RTX 4090 o L4 de 24 GB para W4A16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con W4A16 o FP8, y en GPUs de 12 GB con GGUF IQ3_M (12,1 GiB), aunque con margen ajustado para KV cache.
- Apple Silicon: MLX 4-bit para Macs de 24–32 GB de memoria unificada; MLX 6-bit para 32–64 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (GGUF), MLX (Apple), vLLM y SGLang (W4A16 y FP8), transformers (BF16).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored | 27,36 B denso | No disponible | Apache 2.0 | Multimodal sin filtros, tool calling | HF (BF16, GGUF, MLX, W4A16, FP8) |
| Qwen/Qwen3.8-27B (base) | 27 B denso | No disponible | Apache 2.0 | Multimodal generalista con filtros | HF oficial |
| Alternativas abliterated de la misma familia | No disponible | No disponible | Apache 2.0 (presumible) | Sin filtros, sin post-entrenamiento completo | Repositorios comunitarios en HF |

No se dispone de datos verificados de otros modelos comparables de 27 B sin filtros en la información proporcionada; la comparación con el modelo base se limita a los benchmarks declarados en la sección anterior.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; además se obtuvieron con razonamiento desactivado y decodificación greedy, lo que puede no reflejar el uso real.
- La abliteración puede degradar sutilmente la coherencia en tareas de razonamiento largo o seguridad; el autor solo reporta una caída de 1,2 puntos en HumanEval+ respecto al base, sin datos de otras evaluaciones.
- Riesgo de alucinación inherente a los modelos de 27 B, agravado por la ausencia de filtros que en el modelo base podrían bloquear respuestas inseguras.
- El comportamiento "zero-refusal" implica que el modelo puede generar contenido dañino, ilegal o sesgado sin advertencia; no es adecuado para aplicaciones orientadas al público sin moderación externa.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otras lenguas.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas con ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra las condiciones del modelo base Qwen y las políticas de la plataforma de despliegue.
- El repositorio tiene muy poca tracción (37 descargas, 1 like) y un único autor; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Versión MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Versión W4A16-INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Versión FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Colección del autor: https://huggingface.co/collections/master-is-six/gguf-ss-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
