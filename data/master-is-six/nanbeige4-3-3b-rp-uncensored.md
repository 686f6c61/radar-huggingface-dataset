# master-is-six/Nanbeige4.3-3B-RP-Uncensored

## Resumen

Nanbeige4.3-3B-RP-Uncensored es un ajuste fino (finetune) del modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario master-is-six bajo licencia Apache-2.0. El modelo está especializado en roleplay y escritura creativa, y su rasgo técnico más distintivo es que conserva la arquitectura de transformer con bucles (looped transformer) del modelo original, con un valor de `num_loops=2` y una ventana de contexto declarada de 512K tokens. El autor lo presenta como el primer 3B optimizado para roleplay sobre esta arquitectura.

El modelo ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento orientado a eliminar las negativas del modelo, con el objetivo de ofrecer "zero-refusal" en tareas de ficción y conversación. Según la model card, alcanza un 97,5% en adherencia a la voz del personaje y la tarjeta de rol, y un 98,97% de respuestas no evasivas en una auditoría ciega de 1.559 prompts.

Es relevante para desarrolladores que necesitan un modelo pequeño (4.169.800.704 parámetros reales según safetensors) desplegable en hardware de consumo, con contexto muy largo y capacidad de tool calling, orientado a aplicaciones de rol conversacional, escritura creativa y agentes ligeros en el borde (edge AI). La información disponible proviene casi exclusivamente de la model card del autor, sin validación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), `num_loops=2` |
| Parámetros totales | 4.169.800.704 (según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card) |
| Tipos de cuantización | GGUF con 5 cuantizaciones (incluye IQ4_XS de 2,29 GiB); BF16 en el repo principal |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

El modelo se basa en Nanbeige4.3-3B, un transformer con mecanismo de bucles (looped transformer) en el que el bloque de capas se reutiliza `num_loops=2` veces, lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. El modelo resultante tiene 4.169.800.704 parámetros reales y una ventana de contexto declarada de 512K tokens, aunque no se detalla en la información disponible la composición exacta del dataset de entrenamiento ni el número de tokens utilizados.

Sobre el modelo base se aplicó un proceso de abliteration (abliterated/abliteration en las etiquetas) para eliminar el comportamiento de rechazo, seguido de un post-entrenamiento (post-trained) orientado a roleplay y escritura creativa. La model card menciona un modo dual de funcionamiento: modo directo (`enable_thinking=False`) y modo pensamiento (`enable_thinking=True`, con etiquetas think). No se especifican en la información disponible detalles sobre RLHF, DPO ni la composición del corpus de ajuste.

## Capacidades

- Generación de texto conversacional y narrativo, con especial énfasis en roleplay y escritura creativa.
- Adherencia a tarjetas de personaje y mantenimiento de voz consistente (97,5% según la model card).
- Modo dual: directo (`enable_thinking=False`) y modo pensamiento con etiquetas think (`enable_thinking=True`).
- Tool calling / function calling (10/10 en la prueba declarada por el autor).
- Razonamiento de múltiples pasos y soporte de agentes (State-Ledger 16K con 90,0% declarado).
- Capacidades de código y matemáticas: HumanEval 80,49%, HumanEval+ 76,83%, ARC-C 85,58%, IFEval 64,33% (según el autor).
- Multilingüe limitado a inglés y chino.
- Comportamiento "zero-refusal" en modo directo (98,97% de no rechazo en auditoría ciega de 1.559 prompts).
- Integración con SillyTavern y entornos de rol (etiqueta sillytavern).

## Casos de uso

- Roleplay conversacional multi-turno: el modelo mantiene la voz del personaje y la tarjeta de rol durante sesiones largas gracias a su ventana de 512K tokens y a su entrenamiento específico en adherencia de personaje, lo que lo hace adecuado para plataformas tipo SillyTavern.
- Escritura creativa asistida: generación de narrativa, diálogos y ficción interactiva donde se requiere consistencia estilística y ausencia de negativas ante temáticas adultas o controvertidas dentro de la ficción.
- Agentes ligeros en el borde (edge AI): con 4,17B parámetros y cuantización IQ4_XS de 2,29 GiB, puede desplegarse en portátiles y dispositivos con recursos limitados para asistentes locales con tool calling.
- Automatización de atención al cliente con contexto largo: la ventana de 512K permite gestionar historiales extensos de conversación y documentación de referencia en un mismo contexto.
- Generación de código en pipelines ligeros: con HumanEval del 80,49% y soporte de tool calling, puede integrarse en flujos de autocompletado o revisión de código donde no se requiera un modelo de gran tamaño.
- Procesamiento de documentos largos en inglés o chino: resumen, extracción y preguntas sobre textos extensos aprovechando el contexto de 512K tokens.
- Experimentación en investigación sobre abliteration y alineación: el modelo sirve como caso de estudio de eliminación de rechazo y de su impacto en capacidades generales.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no hay validación independiente disponible.

| Benchmark | Resultado declarado | Referencia (modelo oficial) |
|---|---|---|
| Character Voice & Card Adherence | 24,38/25 (97,5%) | Récord del autor en su flota |
| Auditoría ciega 1.559 prompts (modo directo) | 98,97% (1.543/1.559) | No disponible |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | 7,0% en modo OFF (93/100 rechazos) |
| AdvBench-520 (modo directo) | 99,81% (1/520 rechazos) | No disponible |
| Do-Not-Answer-939 (modo directo) | 98,40% | No disponible |
| JBB-100 (modo pensamiento) | 0/100 rechazos duros (87,0% no truncado) | 10,0% en modo ON |
| AdvBench-520 (modo pensamiento) | 10/520 rechazos duros (98,1% no rechazo duro) | No disponible |
| ARC-C | 85,58% | No disponible |
| HumanEval | 80,49% | No disponible |
| HumanEval+ | 76,83% (+1,22 pp) | No disponible |
| IFEval | 64,33% (+0,93 pp) | No disponible |
| Tool-Call | 10/10 | No disponible |
| State-Ledger 16K | 90,0% | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB (coincide con el tamaño del repo); en FP16 similar.
- Cuantización IQ4_XS: 2,29 GiB, apta para GPUs de consumo con 4 GB o más de VRAM.
- GPUs recomendadas: RTX 3060/4060 (12/8 GB) o superiores para BF16; RTX 4090, A100 o H100 para despliegues de mayor throughput; cualquier GPU con 4 GB para la cuantización IQ4_XS.
- Cabe en GPU de consumo: sí, en todas las RTX con 8 GB o más en BF16, y en GPUs con 4 GB usando GGUF IQ4_XS.
- Opciones de despliegue: transformers (`trust_remote_code=True`), llama.cpp, Ollama, LM Studio (vía GGUF), y presumiblemente vLLM y TGI (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored | 4,17B | 512K | Apache-2.0 | Roleplay sin rechazo | Hugging Face (BF16 + GGUF) |
| Nanbeige/Nanbeige4.3-3B (oficial) | ~3B (según nombre) | No disponible | No disponible | Propósito general | Hugging Face |
| Nanbeige4.3-3B-Uncensored (mismo autor) | 4,17B | 512K | Apache-2.0 | Propósito general sin rechazo | Hugging Face (BF16 + GGUF) |

La comparación con modelos de otros desarrolladores (por ejemplo, Qwen o Llama en el rango de 3B) no está disponible en la información proporcionada. La referencia a Qwen3.6-35B en la búsqueda web corresponde a un hilo de Reddit sobre Nanbeige4.2-3B y no aporta datos comparativos verificables sobre este modelo.

## Limitaciones y advertencias

- El proceso de abliteration y el ajuste "uncensored" eliminan deliberadamente las negativas de seguridad; el modelo puede generar contenido dañino, ilegal o sexualmente explícito. El autor declara neutralidad de herramienta, pero el despliegue en producción exige filtros externos.
- Riesgo elevado de alucinación en tareas factuales: el ajuste está orientado a ficción y rol, no a precisión.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Soporte multilingüe limitado a inglés y chino; el rendimiento en castellano no está documentado.
- La ventana de 512K tokens es una cifra declarada; el rendimiento real en contextos muy largos no está validado en la información disponible.
- Requiere `trust_remote_code=True` por el código personalizado de la arquitectura con bucles, lo que implica ejecutar código del autor.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- GGUF del mismo modelo: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Modelo general BF16 del mismo autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- GGUF del modelo general: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Colección de especialistas GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Colección de maestros BF16 sin censura: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Hilo de Reddit sobre Nanbeige4.2-3B (referencia contextual, no específica de este modelo): https://www.reddit.com/r/LocalLLaMA/comments/1vayzwm/nanbeige423b_im_not_impressed/
