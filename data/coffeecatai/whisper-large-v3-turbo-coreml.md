# coffeecatai/whisper-large-v3-turbo-coreml

## Resumen

whisper-large-v3-turbo-coreml es una conversión a Core ML del codificador de audio del modelo Whisper large-v3-turbo de OpenAI, publicada por el usuario coffeecatai. No se trata de un modelo de reconocimiento de voz completo, sino únicamente del componente encoder: recibe características log-mel y produce embeddings de audio que después deben alimentar un decodificador de texto que no se incluye en este repositorio.

El paquete está pensado para su ejecución en el ecosistema Apple (iOS 16 o macOS 13 en adelante), empaquetado como `AudioEncoder.mlmodelc` con pesos en fp16 y paletizados a 4 bits. El repositorio ocupa 0,3 GB y los ficheros de más de 1 MB se distribuyen comprimidos con zstd, por lo que requieren descompresión antes de su uso.

Su relevancia es acotada: sirve como pieza para pipelines de transcripción en dispositivos Apple, pero al carecer de decoder, tokenizer y pipeline de inferencia completo, no es directamente utilizable como sistema de ASR de extremo a extremo. La licencia es MIT y el modelo base es openai/whisper-large-v3-turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (componente de audio de Whisper large-v3-turbo), compilado a Core ML |
| Parametros totales | no disponible (solo se publica el encoder, no el modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio de entrada (3000 frames log-mel) |
| Tipos de cuantizacion | fp16 con pesos paletizados a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` compilado (ficheros `.zst` comprimidos con zstd) |
| Entrada | `melspectrogram_features` [1, 128, 1, 3000] float16 |
| Salida | `encoder_output_embeds` [1, 1280, 1, 1500] float16 |
| Requisito de sistema | iOS 16 / macOS 13 o posterior |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es la conversión del encoder de Whisper large-v3-turbo a formato Core ML. Whisper emplea una arquitectura transformer encoder-decoder; este repositorio contiene exclusivamente el encoder, que transforma 30 segundos de espectrograma log-mel (128 bandas, 3000 frames) en una secuencia de embeddings de 1500 posiciones con dimensión 1280. La salida es la representación latente que un decoder consumiría para generar tokens de transcripción.

No se dispone de información sobre el proceso de entrenamiento original más allá de que el modelo base es openai/whisper-large-v3-turbo. La conversión aplica cuantización fp16 y paletización de pesos a 4 bits para reducir el tamaño y facilitar la ejecución en hardware Apple (Neural Engine y GPU integrada). No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Extracción de características de audio: convierte 30 s de log-mel en embeddings de 1280 dimensiones.
- Ejecución en dispositivos Apple mediante Core ML (iOS 16 / macOS 13 o posterior).
- Inferencia en fp16 con pesos paletizados a 4 bits, orientada a eficiencia en memoria.
- No incluye decoder: no genera texto por sí mismo.
- No incluye tokenizer ni pipeline de ASR completo.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un encoder de audio).
- Capacidades multilingües: no disponibles (dependen del decoder ausente y de la configuración del pipeline).

## Casos de uso

- Transcripción en aplicaciones iOS/macOS: integrar el encoder en una app que combine este componente con un decoder Whisper compatible para transcribir audio en el dispositivo, aprovechando Core ML y el Neural Engine.
- Procesamiento de audio offline en macOS: usar el encoder para generar embeddings de audio en herramientas de escritorio que requieran privacidad y no dependan de la nube.
- Pipelines de subtitulado local: alimentar un decoder con los embeddings producidos para generar subtítulos en tiempo casi real en equipos Apple.
- Investigación en eficiencia de ASR: evaluar el impacto de la cuantización a 4 bits y fp16 en la calidad de los embeddings frente al encoder original.
- Prototipado de sistemas de búsqueda por voz: extraer representaciones de audio para indexación o comparación semántica en aplicaciones nativas Apple.
- Integración en frameworks de audio: usar el encoder como bloque dentro de un sistema mayor de diarización o clasificación de audio que consuma los embeddings de 1280 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB y la cuantización a 4 bits reduce la huella de memoria, pero no se documenta el consumo en ejecución.
- GPU recomendadas: hardware Apple con soporte Core ML (chips A-series desde iOS 16 y chips M-series en macOS 13 o posterior).
- Cabe en GPU de consumo: sí, en equipos Apple compatibles; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML (`.mlmodelc`); requiere descomprimir los ficheros `.zst` antes de su uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| coffeecatai/whisper-large-v3-turbo-coreml | Encoder Core ML (fp16, 4 bits) | 30 s de audio | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | Modelo completo (encoder-decoder) | 30 s de audio | MIT | Hugging Face |
| openai/whisper-large-v3 | Modelo completo (encoder-decoder) | 30 s de audio | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el encoder; no es un sistema de ASR completo y no puede transcribir audio por sí solo.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- La cuantización a 4 bits puede degradar la calidad de los embeddings frente al modelo original en fp16 o fp32; no se aportan métricas al respecto.
- Los ficheros de más de 1 MB están comprimidos con zstd y deben descomprimirse antes de usarse.
- Requiere iOS 16 o macOS 13 o posterior; no es portable a otros entornos sin conversión adicional.
- Riesgo de alucinación y sesgos: no evaluable a partir de la información disponible, al no incluir decoder.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/coffeecatai/whisper-large-v3-turbo-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
