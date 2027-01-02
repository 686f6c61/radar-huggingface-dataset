# Gr00t/whisper-large-v3-turbo-german-coreml

## Resumen

`Gr00t/whisper-large-v3-turbo-german-coreml` es una conversión a Core ML del modelo de reconocimiento automático del habla `primeline/whisper-large-v3-turbo-german` (revisión `9e7012d`), un fine-tuning al alemán de Whisper large-v3-turbo de OpenAI. El modelo está empaquetado en la librería WhisperKit de Argmax para su ejecución nativa en el ecosistema Apple (Swift, Core ML), lo que permite inferencia local en dispositivos macOS e iOS sin dependencias de Python.

La conversión se realizó con `whisperkittools`: los pesos se han comprimido a 8 bits (cuantización lineal y simétrica) y el grafo se ha compilado. El espectrograma mel y los ajustes de decodificación provienen de `argmaxinc/whisperkit-coreml`, mientras que el tokenizador procede de `openai/whisper-large-v3-turbo`. El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que cubre la transcripción de alemán en aplicaciones Apple con un modelo de calidad cercana a Whisper large-v3-turbo, pero con un formato listo para producción en Swift. El autor reporta una tasa de error de palabras del 2,9 % en FLEURS alemán (55 frases) en un M2 Pro virtual, con un deterioro marcado (42 %) en condiciones de solapamiento de voces a −10 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) convertido a Core ML |
| Parametros totales | no disponible (repo de 0,8 GB en pesos de 8 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | 8 bits, lineal y simetrica |
| Idiomas soportados | aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc` / paquete WhisperKit) |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3-turbo, es decir, un transformer encoder-decoder con decoder reducido respecto a large-v3 (menos capas de decoder para acelerar la inferencia). Sobre esa base, `primeline` realizó un fine-tuning al alemán y `Gr00t` aplicó la conversión a Core ML mediante `whisperkittools`, comprimiendo los pesos a 8 bits lineales simétricos y compilando el modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el fine-tuning original. Los componentes auxiliares (espectrograma mel, ajustes de decodificación y tokenizador) se tomaron de repositorios de terceros: `argmaxinc/whisperkit-coreml` (MIT) y `openai/whisper-large-v3-turbo` (MIT). El autor advierte explícitamente de que el modelo no está respaldado ni fabricado por primeline, OpenAI ni Argmax.

## Capacidades

- Reconocimiento automático del habla en alemán con salida de texto.
- Transcripción de audio de hasta 30 segundos por ventana, con segmentación para audios más largos.
- Decodificación configurable por idioma mediante `DecodingOptions(language: "de")`.
- Integración nativa en Swift a través de WhisperKit (`WhisperKitConfig`, `transcribe`).
- Ejecución local en dispositivos Apple con el runtime de Core ML.
- No incluye traducción, diarización de hablantes ni detección de actividad de voz integrada (el propio autor recomienda anteponer un VAD).
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones en macOS: integración en una app Swift que capture audio del sistema y llame a `WhisperKit.transcribe` con `language: "de"`, aprovechando la ejecución local y la ausencia de envío de datos a la nube.
- Subtitulado de vídeo en alemán: generación de subtítulos en un pipeline de edición en Apple Silicon, segmentando el audio en ventanas de 30 s y concatenando resultados.
- Dictado por voz en aplicaciones iOS/macOS: entrada de texto por voz en alemán dentro de una app nativa, con el modelo empaquetado en el bundle y sin conexión.
- Archivado y búsqueda de grabaciones: transcripción batch de grabaciones de atención telefónica o entrevistas en alemán para indexarlas y hacerlas buscables.
- Asistentes de accesibilidad: subtitulado en tiempo real de conversaciones presenciales en alemán en un iPhone o Mac.
- Preprocesado para pipelines de análisis: conversión de audio a texto antes de aplicar resúmenes o clasificación con un LLM, usando el modelo como etapa ASR local.

## Benchmarks y rendimiento

El autor reporta únicamente métricas de error de palabras (WER) en FLEURS alemán, medidas en un M2 Pro virtual:

| Condicion | WER |
|---|---|
| FLEURS aleman, 55 frases, habla limpia | 2,9 % |
| FLEURS aleman, con dos voces adicionales a −10 dB | 42 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- Repositorio de 0,8 GB en pesos de 8 bits; el modelo cabe holgadamente en la memoria unificada de cualquier Apple Silicon.
- Ejecución prevista en Mac con chip M1 o superior y en dispositivos iOS compatibles con Core ML; el autor midió en un M2 Pro virtual.
- No está pensado para GPU NVIDIA ni para CUDA; para ese entorno habría que usar el modelo base `primeline/whisper-large-v3-turbo-german` en formato PyTorch/safetensors.
- Despliegue mediante WhisperKit (Swift) y el runtime de Core ML; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se conoce el WER reportado en M2 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gr00t/whisper-large-v3-turbo-german-coreml | no disponible (0,8 GB en 8 bits) | 30 s por ventana | de | Apache 2.0 | Core ML |
| primeline/whisper-large-v3-turbo-german | no disponible | 30 s por ventana | de | no disponible | no disponible |
| openai/whisper-large-v3-turbo | 809 M (aproximado, no confirmado en la informacion) | 30 s por ventana | multilingue | MIT | safetensors |
| argmaxinc/whisperkit-coreml | variable por modelo | 30 s por ventana | multilingue | MIT | Core ML |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado datos de rendimiento comparativos publicados para este fine-tuning frente a alternativas.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en alemán (`de`); no debe usarse para otros idiomas.
- El autor advierte de que, como todos los Whisper, inventa texto en segmentos sin voz; es necesario anteponer un detector de actividad de voz (VAD).
- El rendimiento se degrada severamente con solapamiento de voces: el WER pasa de 2,9 % a 42 % con dos voces a −10 dB.
- La cuantización a 8 bits introduce una pérdida de precisión respecto al modelo original en punto flotante.
- El modelo no está respaldado ni fabricado por primeline, OpenAI ni Argmax; la responsabilidad de la conversión recae en el autor del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `primeline/whisper-large-v3-turbo-german`, no disponible en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes, sin historial de validación por la comunidad.
- Al estar en formato Core ML, no es portable a entornos Linux/Windows con GPU NVIDIA sin reconvertir.

## Enlaces

- Hugging Face: https://huggingface.co/Gr00t/whisper-large-v3-turbo-german-coreml
- Modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german
- WhisperKit (Argmax): https://github.com/argmaxinc/argmax-oss-swift
- whisperkittools: https://github.com/argmaxinc/whisperkittools
- Modelos Core ML de Argmax: https://huggingface.co/argmaxinc/whisperkit-coreml
- Whisper large-v3-turbo de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
