# Hebrish/Sabich-Qwen3-ASR-1.7B

## Resumen

Sabich-Qwen3-ASR-1.7B es un ajuste fino (finetune) del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Alibaba Qwen, publicado por el usuario Hebrish en Hugging Face. El modelo parte de la arquitectura Qwen3-ASR y anade adaptacion a hablantes concretos, vocabulario tecnico y soporte de code-switching entre ingles y hebreo, segun los tags declarados en la model card. Cuenta con 2.038.052.480 parametros reales en safetensors y un repositorio de 4,1 GB.

El interes practico del modelo reside en su especializacion: frente al modelo base, el autor ha incorporado datasets como Read-Aloud-Voice-Sentences y LibriSpeech para reforzar el dictado y la transcripcion de frases leidas en voz alta. Los tags mencionan tambien irish-english y dictation, lo que sugiere un enfasis en transcripcion literal de dictado frente a ASR conversacional generico.

Se trata de un modelo con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de descargarlo, y con licencia Apache 2.0. Su ecosistema es transformers y expone endpoints compatibles. Dado su bajo numero de descargas (35) y ausencia de likes, debe considerarse un modelo experimental de nicho, no un estandar de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento del habla), segun modelo base |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, he (ingles y hebreo); tags adicionales: irish-english, code-switching |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 4,1 GB |
| Acceso | restringido (gated) |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Tarea | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-ASR-1.7B de Alibaba Qwen, un sistema de reconocimiento automatico del habla basado en transformers con pipeline `automatic-speech-recognition`. No se dispone de informacion detallada sobre la composicion interna del encoder o decoder en la informacion proporcionada, por lo que los detalles de capas, atencion y mecanismos concretos deben consultarse en la model card del modelo base.

El ajuste fino se ha realizado sobre el modelo base Qwen3-ASR-1.7B utilizando, segun los tags, los datasets `danielrosehill/Read-Aloud-Voice-Sentences` y `openslr/librispeech_asr`. El primero parece orientado a dictado de frases leidas en voz alta y el segundo es el corpus clasico LibriSpeech de habla inglesa leida. No se documenta el numero de tokens de audio, las horas de entrenamiento, ni si hubo etapas de RLHF o DPO. Los tags indican objetivos de adaptacion a hablante (speaker-adaptation), vocabulario tecnico (tech-vocabulary) y code-switching ingles-hebreo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y hebreo.
- Transcripcion de dictado y frases leidas en voz alta, gracias al ajuste sobre Read-Aloud-Voice-Sentences.
- Code-switching entre ingles y hebreo dentro de una misma locucion, segun los tags del modelo.
- Adaptacion a hablantes concretos (speaker-adaptation), orientada a mejorar la transcripcion de voces especificas.
- Manejo de vocabulario tecnico (tech-vocabulary) en la transcripcion.
- Soporte de irish-english segun los tags, aunque sin documentacion adicional.
- Compatibilidad con endpoints de inferencia de Hugging Face.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado tecnico en ingles: el modelo puede transcribir notas de voz de desarrolladores con terminologia tecnica, aprovechando el ajuste sobre vocabulario tecnico declarado en los tags.
- Transcripcion de reuniones bilingues ingles-hebreo: el soporte de code-switching permite procesar conversaciones donde los hablantes alternan ambos idiomas sin segmentar manualmente por idioma.
- Subtitulado de contenido leido en voz alta: el entrenamiento sobre Read-Aloud-Voice-Sentences lo hace adecuado para audiolibros, podcasts narrados o videos con locucion clara.
- Adaptacion a un hablante concreto: en entornos de accesibilidad o asistentes personales, el ajuste de speaker-adaptation puede mejorar la precision sobre la voz del usuario.
- Investigacion en ASR multilingue: sirve como punto de partida para experimentos de fine-tuning sobre Qwen3-ASR con mezcla de idiomas.
- Prototipado de pipelines de transcripcion con transformers: al ser compatible con la libreria transformers y endpoints, se puede integrar rapidamente en demos y pruebas de concepto.
- Evaluacion comparativa de modelos ASR pequenos (2B) frente a alternativas mayores en tareas de dictado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4-5 GB solo para pesos (2,04B parametros), mas memoria para activaciones y buffers de audio; en la practica se recomienda al menos 8 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 2-3 GB de pesos, viable en GPUs consumer de 6-8 GB.
- En cuantizacion de 4 bits: alrededor de 1-1,5 GB de pesos, aunque el repo no publica versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para baja latencia; A100 o H100 para despliegues por lotes de alto throughput.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en fp16, y en GPUs de 6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), endpoints de Hugging Face; vLLM, llama.cpp u Ollama no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| Sabich-Qwen3-ASR-1.7B | 2,04B | no disponible | en, he | apache-2.0 | gated | Finetune especializado en dictado, speaker-adaptation y code-switching |
| Qwen/Qwen3-ASR-1.7B (base) | ~1,7B (nominal) | no disponible | no disponible | no disponible en esta ficha | no disponible | Modelo base de Alibaba Qwen; sin especializacion hebrea |
| Whisper large-v3 (OpenAI) | ~1,55B | 30 s de audio por ventana | multilingue amplio | MIT | abierto | Referencia ASR multilingue; no adaptado a hebreo-ingles code-switching |
| Whisper small (OpenAI) | ~244M | 30 s de audio | multilingue | MIT | abierto | Alternativa ligera para dictado en ingles; menor precision en idiomas de bajos recursos |

La comparacion con Whisper se ofrece como referencia de categoria ASR; no se dispone de metricas comparativas publicadas para este finetune.

## Limitaciones y advertencias

- Modelo experimental con solo 35 descargas y 0 likes: no hay evidencia de validacion independiente ni de uso en produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatizacion de pipelines.
- Idiomas limitados a ingles y hebreo; el rendimiento fuera de estos idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en la transcripcion: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, especialmente con ruido o acentos no vistos en entrenamiento.
- Sesgos potenciales derivados de los datasets de entrenamiento (LibriSpeech es habla leida en ingles con acentos limitados; Read-Aloud-Voice-Sentences depende de las voces recogidas).
- Sin datos publicados de benchmarks, WER ni evaluacion por subgrupos: no se puede estimar su calidad objetiva frente al modelo base.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de garantias del autor exigen validacion propia antes de integrarlo en produccion.
- El tag irish-english sugiere cobertura de acentos concretos sin documentacion que lo respalde; tratarlo como no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Hebrish/Sabich-Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset Read-Aloud-Voice-Sentences: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI: https://doi.org/10.57967/hf/11173
