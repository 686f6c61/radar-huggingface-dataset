# eliehabib/cohere-transcribe-2.0-localscribe-pro

## Resumen

Local Scribe Pro es un paquete de pesos cuantizados y empaquetados para Apple Silicon (Metal) derivado del modelo ASR `CohereLabs/cohere-transcribe-03-2026`, publicado por el usuario `eliehabib` bajo licencia Apache 2.0. Está orientado a reconocimiento de voz (speech-to-text) con marcas de tiempo a nivel de palabra, mediante una cabeza de alineación forzada CTC incluida en el repositorio.

El modelo base es un transformer encoder-decoder de aproximadamente 2,15 mil millones de parámetros (según el título de la model card: "Cohere Transcribe 2.15B"). Este paquete aplica una cuantización mixta denominada `proQ3`, sin capas de 2 bits: el encoder usa `Q3_K64_u8s` (con las 186 capas FFN promovidas de 2 a 3 bits) y el decoder usa `Q4_G32_u8s`, descrito por el autor como sin pérdida frente a FP16.

Su relevancia radica en ofrecer una alternativa local y ligera (menos de 1 GB de pesos) para transcripción en equipos Apple Silicon, con marcas de tiempo de palabra y métricas declaradas de 3,52 % WER en FLEURS de 14 idiomas y 210,4x RTFx. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR) con cabeza de alineación CTC forzada |
| Parámetros totales | ~2,15B en el modelo base (tamaño exacto tras cuantización no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `proQ3`: encoder `Q3_K64_u8s` (186 capas FFN a 3 bits), decoder `Q4_G32_u8s`; sin capas de 2 bits |
| Idiomas soportados | 14 idiomas según la evaluación FLEURS del autor (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (formato binario propio del bundle Metal, no safetensors ni GGUF) |
| Tamaño total | 919,4 MB (`weights.bin`: 909,6 MB; `align/weights.bin`: 9,7 MB) |
| Repo en Hugging Face | 1,7 GB |
| Modelo base | `CohereLabs/cohere-transcribe-03-2026` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla con arquitectura transformer encoder-decoder. El paquete de `eliehabib` no reentrena el modelo, sino que redistribuye pesos cuantizados para ejecución en Metal (Apple Silicon), con una cuantización mixta específica: el encoder se cuantiza a 3 bits en formato `Q3_K64_u8s` (promoviendo las 186 capas FFN que originalmente estaban a 2 bits) y el decoder a 4 bits en formato `Q4_G32_u8s`, que el autor describe como sin pérdida frente a FP16.

Además de los pesos principales, el bundle incluye una cabeza de alineación CTC forzada (`align/weights.bin`, 9,7 MB) que permite obtener marcas de tiempo a nivel de palabra. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste supervisado o preferencias (RLHF/DPO) en el modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Marcas de tiempo a nivel de palabra mediante la cabeza de alineación CTC forzada incluida en el bundle.
- Cobertura multilingüe: 14 idiomas evaluados en FLEURS (lista completa no disponible).
- Ejecución local en Apple Silicon mediante Metal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica / no disponible.
- Modo de razonamiento (thinking): no disponible.
- Capacidades de visión o audio más allá de ASR: no disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el bundle permite procesar audio en un Mac sin enviar datos a servicios externos, con marcas de tiempo de palabra para segmentar intervenciones y generar actas navegables.
- Subtitulado y generación de SRT: la cabeza de alineación CTC forzada proporciona timestamps por palabra, lo que facilita construir subtítulos sincronizados a partir de la transcripción.
- Indexación y búsqueda de archivos de audio: transcribir un archivo de audio y almacenar el texto con timestamps permite búsquedas por fragmentos y saltar al instante exacto en la grabación.
- Anotación de datasets de voz: investigadores que necesitan transcripciones preliminares con alineación temporal pueden usarlo como paso previo a revisión humana, reduciendo el coste de etiquetado manual.
- Transcripción de notas de voz y podcasts: el tamaño reducido (menos de 1 GB) y el throughput declarado (210,4x RTFx) lo hacen adecuado para procesar lotes de audio en un portátil Apple Silicon.
- Dictado en aplicaciones de escritorio: integrable como motor ASR local en herramientas de productividad para macOS, evitando dependencias de red y preservando la privacidad del usuario.
- Análisis de llamadas de atención al cliente: transcripción por lotes con timestamps para extraer métricas (tiempos de espera, palabras clave) en un entorno on-premise.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS WER (14 idiomas) | 3,52 % | Declarado por el autor en Apple Silicon Metal |
| FLEURS WER (árabe) | 2,63 % | Declarado por el autor |
| FLEURS WER (inglés) | 2,36 % | Declarado por el autor |
| RTFx (throughput) | 210,4x | Declarado por el autor en Apple Silicon Metal |

No se han publicado resultados de benchmarks adicionales (por ejemplo, LibriSpeech, Common Voice o comparativas con otros modelos ASR) en la información disponible. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 919,4 MB; con overhead de runtime y buffers de audio, se estima un consumo de memoria unificado en torno a 1,5-2,5 GB, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: exclusivamente Apple Silicon con soporte Metal (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M; el tamaño del bundle es inferior a 1 GB.
- Opciones de despliegue: el bundle está empaquetado para Local Scribe Pro sobre Metal; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 210,4x RTFx según el autor en Apple Silicon Metal (es decir, procesa aproximadamente 210 segundos de audio por segundo de cómputo en el hardware de referencia, no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Pro (este) | ~2,15B (base) | no disponible | 3,52 % WER FLEURS (14 idiomas), 210,4x RTFx | Apache 2.0 | Hugging Face, bundle Metal |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s por ventana | no disponible en esta ficha | MIT | Hugging Face, ampliamente soportado |
| Cohere Transcribe 03-2026 (base) | ~2,15B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (CohereLabs) |
| Whisper large-v3-turbo | 809M | 30 s por ventana | no disponible en esta ficha | MIT | Hugging Face |

Los datos de los modelos comparativos no provienen de la información proporcionada en esta consulta y se incluyen solo como referencia de categoría; no se dispone de una comparativa directa verificada con este bundle.

## Limitaciones y advertencias

- Artefacto sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; los benchmarks son declarados por el autor y no han sido replicados de forma independiente.
- Formato propietario: los pesos están en `weights.bin` con un esquema de cuantización propio (`Q3_K64_u8s`, `Q4_G32_u8s`), por lo que no son directamente utilizables con herramientas estándar como llama.cpp, vLLM o transformers sin conversión.
- Dependencia de plataforma: el bundle está orientado a Metal y Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Idiomas: se mencionan 14 idiomas evaluados en FLEURS, pero la lista completa no está disponible; el rendimiento fuera de esos idiomas es desconocido.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible en segmentos con ruido, silencios o audio de baja calidad; no se documentan mecanismos de detección de alucinaciones.
- Longitud de contexto no documentada: se desconoce la duración máxima de audio procesable por ventana y si existe segmentación automática.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-03-2026` y de la herramienta Local Scribe Pro que consume el bundle.
- Sin información sobre sesgos: no se documentan sesgos por acento, género, edad o variante dialectal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
