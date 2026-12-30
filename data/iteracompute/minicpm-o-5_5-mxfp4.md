# IteraCompute/MiniCPM-o-5_5-MXFP4

## Resumen

MiniCPM-o-5_5-MXFP4 es la cuantización en formato OCP MXFP4 (mediante `compressed-tensors`) del modelo openbmb/MiniCPM-o-5_5, un modelo omni-modal de arquitectura MoE con 35B parámetros totales y 3B activos, desarrollado por OpenBMB y cuantizado por IteraCompute. El modelo original está orientado a tareas de agente omni-modal en tiempo real, con capacidad de procesamiento de vídeo, audio y texto, y modo full-duplex para interacción conversacional simultánea.

El problema que resuelve esta versión cuantizada es la reducción drástica de requisitos de memoria: comprime el artefacto BF16 original de 66,95 GiB (16 shards) a 21,14 GiB (5 shards), una reducción del 68,4%, permitiendo el despliegue en una sola GPU de 32-48 GB (RTX 5090, RTX 6000 Ada o GPUs AMD ROCm) en lugar de requerir dos GPUs de 48-80 GB.

La relevancia de esta ficha es doble: por un lado, el modelo base introduce una arquitectura MoE con capas DeltaNet y soporte full-duplex para agentes multimodales; por otro, la cuantización MXFP4 de IteraCompute aplica protección selectiva en BF16 a módulos críticos (visión `vpm.*`, audio `apm.*`, TTS `tts.*`, routers MoE, gates de expertos compartidos, gates recurrentes DeltaNet, embeddings, `lm_head` y normalizaciones), manteniendo estos módulos sin cuantizar mientras comprime 20.610 matrices lineales del LLM/MoE a FP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet (modelo base MiniCPM-o-5_5); cuantización OCP MXFP4 vía compressed-tensors |
| Parámetros totales | 35B (modelo base, según descripción del autor de la cuantización) |
| Parámetros activos | 3B (modelo base 35B-A3B, según descripción del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | OCP MXFP4 (E2M1, grupo 32, escala E8M0 en uint8 con búsqueda MSE de 3 candidatos); módulos selectos protegidos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 21,14 GiB / 22,70 GB |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM-o-5_5 es un modelo omni-modal de arquitectura MoE con 35B parámetros totales y 3B activos, diseñado como agente multimodal full-duplex. Incorpora componentes especializados para visión (`vpm.*`), audio (`apm.*`), síntesis de voz (`tts.*`), un resampler y una capa `audio_projection_layer`, además de capas recurrentes DeltaNet con gates de estado. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La cuantización MXFP4 realizada por IteraCompute es la innovación técnica destacada de esta versión. Se cuantizaron 20.610 matrices lineales del LLM/MoE a OCP MXFP4 (16,57 GiB empaquetados), con escalas E8M0 de grupo 32 y búsqueda MSE de 3 candidatos. Se protegieron en BF16 nativo 4,57 GiB de módulos, incluyendo los codificadores visuales y de audio, el módulo TTS, el resampler, la proyección de audio, los routers MoE (`mlp.gate`), el gate de expertos compartidos, los gates recurrentes DeltaNet, las embeddings, `lm_head` y las normalizaciones. La fidelidad de reconstrucción de pesos medida es de 18,988 dB de SQNR (media, mínimo 17,49 dB, equivalente a un RMSE del 11,23%), evaluada sobre 1.931 tensores contra el modelo base fijado en el commit `b2edea78`. La integridad se verificó con `SHA256SUMS` y comprobación de ausencia de NaN/Inf.

## Capacidades

- Generación de texto, razonamiento y código.
- Procesamiento de imagen y vídeo mediante el módulo visual (`vpm.*`).
- Procesamiento de audio mediante el módulo de audio (`apm.*`).
- Síntesis de voz mediante el módulo TTS (`tts.*`).
- Modo full-duplex para interacción conversacional simultánea (entrada y salida concurrentes).
- Soporte de agente omni-modal (etiqueta `omni-agent`).
- Capacidad any-to-any (pipeline `any-to-any`).
- Razonamiento multi-paso y soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés (en) y chino (zh).

## Casos de uso

- Asistente de voz en tiempo real: el modelo puede gestionar conversaciones habladas bidireccionales gracias al modo full-duplex y a los módulos de audio y TTS integrados, lo que permite integrarlo en agentes conversacionales con latencia reducida en una sola GPU de 32-48 GB.
- Análisis de vídeo y audio conjunto: la combinación de `vpm.*` y `apm.*` permite procesar entradas audiovisuales en tareas de descripción de contenido, moderación o extracción de información estructurada a partir de material multimedia.
- Agentes de escritorio locales: con 21,14 GiB de pesos en MXFP4, el modelo puede ejecutarse en estaciones de trabajo con una RTX 5090 o RTX 6000 Ada para asistencia de escritorio con privacidad local, sin llamadas a APIs externas.
- Despliegue en servidores con vLLM: el formato `compressed-tensors` con soporte para vLLM y la cuantización MXFP4 facilitan el serving minimizando el uso de VRAM por instancia y permitiendo mayor paralelismo en GPUs de 48 GB.
- Atención al cliente con comprensión de imagen y audio: el modelo puede recibir capturas de pantalla o mensajes de voz de usuarios en inglés o chino y responder con texto o audio sintetizado mediante el módulo TTS.
- Investigación en agentes omni-modales: la disponibilidad de una versión cuantizada y un formato abierto permite reproducir experimentos de agentes full-duplex en entornos con un único acelerador, facilitando la iteración sobre el modelo.
- Integración en pipelines de documentación multimodal: el modelo puede procesar vídeo tutorial, audio de conferencias y texto para generar transcripciones, resúmenes o descripciones estructuradas, manteniendo los codificadores visual y de audio sin pérdida significativa al estar protegidos en BF16.

## Benchmarks y rendimientos

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la fidelidad de reconstrucción de pesos: SQNR medio de 18,988 dB (mínimo 17,49 dB, RMSE equivalente del 11,23%) sobre 1.931 tensores.

| Métrica | Valor |
|---|---|
| SQNR medio (reconstrucción de pesos) | 18,988 dB |
| SQNR mínimo | 17,49 dB |
| RMSE equivalente | 11,23% |
| Tensores evaluados | 1.931 |
| Reducción de tamaño respecto a BF16 | -68,4% (66,95 GiB → 21,14 GiB) |
| Matrices lineales cuantizadas | 20.610 (16,57 GiB empaquetados) |
| Módulos protegidos en BF16 | 4,57 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos mide 21,14 GiB / 22,70 GB; el modelo base MoE 35B-A3B solo activa 3B por token, lo que reduce la memoria de activaciones y KV cache respecto a un modelo denso del mismo tamaño.
- GPU recomendadas: RTX 5090 (32 GB) o RTX 6000 Ada (48 GB) como objetivo mínimo según el autor de la cuantización; también soportado en GPUs AMD ROCm. El modelo base sin cuantizar requería dos GPUs de 48-80 GB.
- Caben en GPU de consumo: sí, en una RTX 5090 o cualquier GPU con 32 GB o más de VRAM. En GPUs de 24 GB la viabilidad depende de la sobrecarga de activaciones, el KV cache y la longitud de contexto, que no están cuantificados en la información disponible.
- Opciones de despliegue: vLLM (formato `compressed-tensors` con soporte explícito), transformers (librería declarada). No se mencionan opciones como llama.cpp o Ollama para este formato de cuantización.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM-o-5_5-MXFP4 | 35B totales / 3B activos | no disponible | OCP MXFP4 + BF16 selectivo | Apache 2.0 | Hugging Face (este repo) |
| openbmb/MiniCPM-o-5_5 (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/MiniCPM-o-5_5-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face |

Alternativas de otros fabricantes con arquitectura MoE y capacidades omni-modales: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano u otros idiomas.
- La fidelidad de la cuantización se ha medido a nivel de reconstrucción de pesos (SQNR de 18,99 dB), no sobre métricas de tarea; el autor advierte explícitamente de que los benchmarks reales de agente full-duplex de audio y vídeo deben validarse en el runtime de serving objetivo (transformers o vLLM).
- Riesgo de alucinación: no evaluado ni documentado en la información disponible; aplican los riesgos habituales de los modelos de lenguaje en tareas de generación abierta.
- Sesgos conocidos: no documentados en la información disponible; aplican los sesgos potenciales de los datos de entrenamiento en inglés y chino del modelo base.
- Longitud de contexto: no disponible, lo que impide evaluar límites para tareas de contexto largo.
- Licencia Apache 2.0 heredada del modelo base, permite uso comercial con las obligaciones de atribución de la licencia.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación de la comunidad; conviene verificar la integridad con `SHA256SUMS` antes de desplegar en producción.
- La cuantización protege los codificadores visual y de audio en BF16, pero no compensa errores de cuantización en las 20.610 matrices del LLM/MoE; para aplicaciones sensibles a precisión numérica se recomienda comparar contra la versión BF16 del modelo base.

## Enlaces

- [Repositorio Hugging Face: IteraCompute/MiniCPM-o-5_5-MXFP4](https://huggingface.co/IteraCompute/MiniCPM-o-5_5-MXFP4)
- [Modelo base: openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [Edición NVFP4: IteraCompute/MiniCPM-o-5_5-NVFP4](https://huggingface.co/IteraCompute/MiniCPM-o-5_5-NVFP4)
- [Repositorio compressed-tensors de vLLM](https://github.com/vllm-project/compressed-tensors)
- [Colección de cuantizaciones FP4, MXFP4 y FP8 de IteraCompute](https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775)
- [Plataforma API de IteraCompute](https://iteracompute.com/models/)
- [IteraBot Desktop](https://iteracompute.com/harness/)
- [IteraBot en Microsoft Store](https://apps.microsoft.com/detail/9MT45W3LQC6N)
- [Web de IteraCompute](https://iteracompute.com/)
