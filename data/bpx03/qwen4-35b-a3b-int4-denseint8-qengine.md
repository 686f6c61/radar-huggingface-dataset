# bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bpx03. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos pensada para ejecutarse exclusivamente en QEngine, un motor de inferencia propio del mismo autor. El modelo base es un transformer de arquitectura MoE (mezcla de expertos) con cabezas de atención y proyecciones Gated DeltaNet, del que se conservan 24.922.597.779 parámetros reales en safetensors pese a la denominación comercial "35B".

La relevancia de este checkpoint es práctica: permite ejecutar un modelo de gran tamaño en hardware de consumo. Según la model card, funciona en una única GPU de 24 GB (por ejemplo, una RTX 3090) o en dos tarjetas sin necesidad de P2P, y también en modo de VRAM reducida en tarjetas de 8-16 GB. La cuantización combina INT4 con group size 128 en las capas de expertos (incluido el experto compartido y los embeddings por capa) y INT8 en las capas densas (atención y proyecciones Gated DeltaNet), aplicando GPTQ con realimentación de error contra las activaciones del propio modelo.

El checkpoint está pensado para QEngine 1.7.0-1.7.2; el propio autor recomienda, para versiones 1.7.3 o posteriores, migrar al checkpoint A-KF, que ofrece una fidelidad algo mayor (KL 0.072 frente a 0.088) con un tamaño y velocidad similares. Su formato de pesos es propietario y no carga en llama.cpp, vLLM ni otros motores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas densas de atención y proyecciones Gated DeltaNet, cabeza MTP |
| Parámetros totales | 24.922.597.779 (según safetensors del repo) |
| Parámetros activos | no disponible (el modelo base se denomina A3B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de hasta 90K tokens) |
| Tipos de cuantización | Expertos, experto compartido y embeddings por capa: INT4, group size 128, GPTQ; capas densas: INT8 |
| Idiomas soportados | no disponible (el dataset de calibración incluye código, prosa en varios idiomas, tool calls, datos estructurados y matemáticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato propietario de QEngine (no compatible con llama.cpp, vLLM ni otros motores) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capas densas de atención y proyecciones Gated DeltaNet, además de una cabeza MTP (multi-token prediction) que el checkpoint conserva tal como la publica el modelo original. El checkpoint incluye también los ficheros que emplea el motor para borradores (drafts) y búsqueda en el prompt, y una torre de visión que solo se activa con el flag `--vision 1`.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Lo que sí se documenta es el proceso de cuantización: los expertos, el experto compartido y los embeddings por capa se cuantizan a INT4 con group size 128 mediante GPTQ, con realimentación de error calculada contra las activaciones del propio modelo sobre texto público (código, prosa en varios idiomas, tool calls, datos estructurados y respuestas matemáticas desarrolladas). Las capas densas se mantienen en INT8. El resultado es una divergencia de KL frente al modelo BF16 de 0,088 en el siguiente token, con una coincidencia top-1 del 88,9 % (NLL 1,8314 frente a 1,8224 del BF16). Opcionalmente se puede añadir el drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) para acelerar la decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código, con soporte de decodificación especulativa acelerada mediante el drafter DFlash2 (hasta +29 % en decodificación de código según el autor).
- Razonamiento matemático, incluyendo respuestas matemáticas desarrolladas en el conjunto de calibración.
- Tool calling y function calling, presentes en el dataset de calibración del cuantizador.
- Capacidades de visión a través de la torre de visión incluida, activable con `--vision 1`.
- Cabeza MTP (multi-token prediction) para decodificación especulativa nativa.
- Capacidades multilingües: no se detalla la lista de idiomas, aunque la calibración incluye prosa en varios idiomas.
- No se documenta un modo de razonamiento extendido (thinking) ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue local de un modelo MoE grande en una sola GPU de 24 GB: el checkpoint está diseñado para ejecutarse en una RTX 3090 o similar, lo que permite disponer de un modelo de ~25.000 millones de parámetros en hardware de consumo sin infraestructura de centro de datos.
- Asistente de código en estación de trabajo: con el drafter DFlash2 se alcanzan 452 tok/s en decodificación de código en una tarjeta y 593 tok/s en dos, adecuado para autocompletado y generación de código interactiva.
- Procesamiento de prompts largos: la prefill de un prompt de 90K tokens tarda 9,33 s en una tarjeta y 4,71-5,20 s en dos, lo que lo hace viable para análisis de documentos extensos o repositorios completos.
- Servicio multiusuario ligero: con 4 u 8 conversaciones simultáneas se obtienen 547-783 tok/s en una tarjeta y 861-1.099 tok/s en dos, suficiente para un pequeño equipo interno.
- Automatización con tool calling: la calibración incluye tool calls y datos estructurados, por lo que el modelo es adecuado para pipelines de agentes que invocan APIs y generan JSON estructurado.
- Análisis de imágenes con la torre de visión: activando `--vision 1` se puede usar para tareas de comprensión de imágenes dentro del mismo motor.
- Experimentación en modo de VRAM reducida: en tarjetas de 8-16 GB permite probar el modelo con contextos o lotes más pequeños antes de escalar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de calidad y rendimiento aportados por el autor son los siguientes.

| Métrica | Valor |
|---|---|
| KL de siguiente token frente a BF16 | 0,088 |
| Coincidencia top-1 | 88,9 % |
| NLL del checkpoint | 1,8314 |
| NLL del BF16 | 1,8224 |

| Rendimiento (RTX 3090, valores por defecto) | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Stream único, narrativa / código (tok/s, QEngine 1.7.2 con DFlash2) | 305 / 452 | 400 / 593 |
| 4 / 8 conversaciones (tok/s) | 547 / 783 | 861 / 1.099 |
| Prefill de prompt de 10K tokens (tiempo al primer token) | 0,95 s | 0,54-0,62 s |
| Prefill de prompt de 90K tokens (tiempo al primer token) | 9,33 s | 4,71-5,20 s |

## Requisitos de hardware

- VRAM: una GPU de 24 GB es suficiente; también funciona en dos tarjetas sin necesidad de P2P. En modo de VRAM reducida puede ejecutarse en una tarjeta de 8-16 GB.
- GPU recomendadas: GeForce RTX 3000, 4000 y 5000 series según el autor; las pruebas de velocidad se realizaron en RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y en tarjetas de 8-16 GB con el modo de VRAM reducida.
- Opciones de despliegue: exclusivamente QEngine 1.7.0 o posterior (Linux con Docker o Windows con instalador de un clic). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: prefill de 17.000-18.300 tok/s en dos RTX 3090 para prompts de 10K-90K tokens; decodificación de 305-452 tok/s en una tarjeta y 400-593 tok/s en dos en stream único con el drafter DFlash2.

## Comparativa con modelos similares

El autor publica una comparativa entre los distintos checkpoints QEngine del mismo modelo base.

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---:|---|---|---|
| A-KF (recomendado) | 4 bits, rejilla kf | 0,072 | similar | 1 o 2 | 1.7.3+ |
| A-INT6 | 6 bits | 0,041 | 2 tarjetas: -8 a -10 % en una conversación, -25 % con 4 simultáneas | 2 | 1.7.3+ |
| A (este checkpoint) | INT4 | 0,088 | referencia | 1 o 2 | 1.7.0+ |
| B | INT4, densas INT4 | 0,131 | más rápido que A | 1 o 2 | 1.7.0+ |

No se dispone de datos para comparar con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato de pesos propietario: solo funciona en QEngine; no carga en llama.cpp, vLLM ni otros motores, lo que limita la portabilidad y obliga a depender de un proyecto mantenido por un único autor.
- El propio autor recomienda el checkpoint A-KF para QEngine 1.7.3 o posterior; este checkpoint queda como compatibilidad con 1.7.0-1.7.2.
- Pérdida de fidelidad respecto al BF16: KL de 0,088 y coincidencia top-1 del 88,9 %, con degradación esperable en tareas sensibles a la precisión numérica.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse en el modelo base Qwen/Qwen4-35B-A3B antes de usarlo en producción.
- Idiomas soportados no documentados; el rendimiento en idiomas distintos de los usados en la calibración puede ser inferior.
- Longitud de contexto máxima no especificada; las pruebas llegan a 90K tokens, pero no se garantiza ese límite como contexto nativo.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados en la información disponible.
- El rendimiento medido corresponde a RTX 3090 con la configuración por defecto; en otras GPU o configuraciones los números pueden variar.
- La torre de visión requiere activación explícita y no se detalla su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint recomendado A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint B: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor QEngine: https://github.com/bpx03/QEngine
- Instalador para Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Documentación del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
