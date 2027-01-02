# luxfi/zen-tts-0.6b

## Resumen

Zen TTS 0.6B (repositorio `luxfi/zen-tts-0.6b`) es un modelo compacto de síntesis de voz (text-to-speech) multilingüe de pesos abiertos, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite Zen LM. Resuelve la generación de audio hablado de baja latencia a partir de texto en inglés y chino, con un diseño orientado a entornos de borde y despliegue ligero.

Esta variante, denominada Lux Network Edition, deriva del modelo maestro `zenlm/zen-tts-0.6b` mediante un fine-tuning y está pensada para nodos L0/L1 de Lux Network con atestación post-cuántica e inferencia verificable on-chain. El repositorio tiene un tamaño de 2,5 GB y los metadatos del Hub registran 914.643.008 parámetros de pesos completos.

Su relevancia actual radica en ofrecer una alternativa TTS de licencia Apache-2.0, integrable vía `transformers` y con endpoints compatibles, que cubre un hueco de modelos de voz compactos y de baja latencia con soporte multilingüe en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_tts (según metadatos del Hub); detalles internos no disponibles |
| Parametros totales | 914.643.008 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del Hub es `qwen3_tts`, lo que indica un modelo de la familia Qwen3 orientado a síntesis de voz. La model card no detalla la composición interna de capas (transformer, decoder de audio, codec vocabulario, etc.) ni el mecanismo de generación de audio, por lo que estos datos no están disponibles en la información proporcionada.

En cuanto al entrenamiento, se trata de un fine-tuning del modelo base `zenlm/zen-tts-0.6b`. La model card no especifica el número de tokens, la composición del dataset ni el uso de técnicas como RLHF o DPO. Los tags destacan el diseño de baja latencia y una tasa de 12 Hz, aunque no se detalla el procedimiento técnico asociado.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés y chino.
- Diseño orientado a baja latencia y despliegue en el borde ("edge").
- Generación de audio a una tasa indicada de 12 Hz según los tags del repositorio.
- Compatibilidad con la librería `transformers` y con endpoints compatibles.
- Integración con el ecosistema Lux Network para atestación post-cuántica e inferencia verificable on-chain.
- Soporte de múltiples idiomas limitado a inglés y chino.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz integrados en aplicaciones de escritorio o móviles: el modelo sintetiza respuestas en inglés y chino con baja latencia, adecuado para interfaces conversacionales en tiempo real.
- Sistemas de lectura automática de texto (accesibilidad): conversión de contenido escrito a audio para usuarios con discapacidad visual, aprovechando el tamaño compacto para ejecución local.
- Atención al cliente telefónica automatizada: generación de respuestas habladas en inglés y chino dentro de flujos de IVR o asistentes virtuales, con despliegue en servidores de gama media.
- Dispositivos IoT y de borde: el tamaño de 0,6B parámetros permite ejecutar la síntesis en hardware con recursos limitados, útil para altavoces inteligentes o terminales embebidos.
- Contenido educativo y audioguías: generación de narraciones en dos idiomas para material formativo o visitas guiadas, con licencia Apache-2.0 que facilita la redistribución.
- Nodos de inferencia verificable en Lux Network: la edición Lux está pensada para nodos L0/L1 con atestación post-cuántica, permitiendo servicios de voz cuya ejecución se puede auditar on-chain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 914.643.008 parámetros en safetensors y un repo de 2,5 GB, la inferencia en precisión completa requeriría del orden de varios gigabytes, aunque no se detalla el consumo exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño compacto sugiere que podría ejecutarse en GPUs de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; los tags indican diseño de baja latencia y tasa de 12 Hz sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen TTS 0.6B (Lux Edition) | 914.643.008 | no disponible | en, zh | Apache-2.0 | Hugging Face (`luxfi/zen-tts-0.6b`) |
| Zen TTS 1.7B | no disponible | no disponible | no disponible | no disponible | Hugging Face (`zenlm/zen-tts-1.7b`) |
| Zen Custom Voice | no disponible | no disponible | no disponible | no disponible | Hugging Face (`zenlm/zen-custom-voice`) |
| Zen Voice Design | no disponible | no disponible | no disponible | no disponible | Hugging Face (`zenlm/zen-voice-design`) |

No se han encontrado en la información proporcionada datos de rendimiento comparativos entre estos modelos.

## Limitaciones y advertencias

- Idiomas limitados: solo inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación y artefactos de audio: no se documentan evaluaciones de calidad o fidelidad de la síntesis.
- Sesgos conocidos: no se informa de sesgos de pronunciación, acento o género.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y notificación; deben revisarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Ausencia de datos técnicos: la model card no detalla arquitectura interna, contexto, cuantizaciones ni benchmarks, lo que dificulta la evaluación en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- Naturaleza de la edición Lux: es un fine-tuning específico para nodos de Lux Network; su comportamiento puede diferir del modelo maestro y no se documentan los cambios introducidos.

## Enlaces

- [Hugging Face: luxfi/zen-tts-0.6b](https://huggingface.co/luxfi/zen-tts-0.6b)
- [Modelo base: zenlm/zen-tts-0.6b](https://huggingface.co/zenlm/zen-tts-0.6b)
- [Zen LM](https://zenlm.io)
- [Documentación de Zen LM](https://docs.zenlm.io)
- [Blog de Zen LM](https://blog.zenlm.io)
- [Papers de Zen LM](https://papers.zenlm.io)
- [Hanzo AI](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [Lux Network](https://lux.network)
- [Colección Zen TTS](https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design)
- [Zen TTS 1.7B](https://huggingface.co/zenlm/zen-tts-1.7b)
- [Zen Custom Voice](https://huggingface.co/zenlm/zen-custom-voice)
- [Zen Voice Design](https://huggingface.co/zenlm/zen-voice-design)
