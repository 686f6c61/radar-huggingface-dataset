# FashionFlora/ogg-tts

## Resumen

OGG TTS es un modelo de síntesis de voz (text-to-speech) zero-shot de 0,75 mil millones de parámetros desarrollado por FashionFlora, entrenado sobre aproximadamente 8.200 horas de audio de estudio en ocho idiomas. Su propuesta diferencial es el uso de **block diffusion**: en lugar de generar el audio de forma autorregresiva token a token, produce bloques de 0,74 segundos en paralelo mediante desenmascaramiento iterativo, lo que permite streaming inmediato desde el primer bloque.

El backbone se inicializa a partir de OmniVoice (Qwen3-0.6B con difusión discreta enmascarada) y se complementa con un decodificador acústico axial de predicción multi-token (MTP) de 110M parámetros que rellena los 9 codebooks residuales del códec Fish Audio a 44,1 kHz. El modelo está pensado para voz expresiva: infiere emoción del contexto por defecto y admite 24 etiquetas inline de emoción, entrega y eventos vocales.

Es relevante ahora porque ocupa un nicho poco poblado: TTS multilingüe con clonación de voz zero-shot, control expresivo fino y streaming de baja latencia en un tamaño (0,75B) que cabe en GPU de consumo. No obstante, se trata de una **preview release** (checkpoint 430k de un entrenamiento que terminó en 440k pasos) y su licencia es la Fish Audio Community License, no una licencia open source estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone OmniVoice/Qwen3-0.6B (28 capas, d=1024, difusión discreta enmascarada) + decodificador acústico axial MTP (110M) |
| Parámetros totales | 753.403.136 (~0,75B, códec excluido) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (block size de 16 frames / 0,74 s; longitud predicha por token de fin de habla) |
| Tipos de cuantización | no disponible (pesos en safetensors; repo de 12,5 GB) |
| Idiomas soportados | en, pl, es, de, ru, fr, pt, it |
| Licencia | fish-audio-community-license (etiquetada como "other") |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. El backbone es OmniVoice/Qwen3-0.6B con 28 capas y dimensión 1024, que aplica atención bidireccional dentro de cada bloque y causal entre bloques; los bloques anteriores se ven con los 10 codebooks completos. El decodificador acústico axial MTP (110M parámetros) opera sobre una rejilla (frame × codebook) con 6 capas, cada una con atención causal a través de los codebooks de un frame y a través de los frames de un codebook (prompt, bloques anteriores y bloque actual).

La decodificación usa 6 iteraciones de desenmascaramiento ordenadas por confianza por bloque con classifier-free guidance, seguidas de 9 pasos axiales MTP (uno por codebook residual), con KV cache. El códec es Fish Audio Drama 3 / S2 a 44,1 kHz, 21,5 frames/s, con 1 codebook semántico (4096) y 9 residuales (1024). El entrenamiento se realizó sobre ~8.200 horas de voz de estudio en 8 idiomas; las etiquetas de expresión provienen de un pase de un modelo audio-lenguaje sobre 502.668 frases con una lista cerrada de 24 etiquetas, de las cuales 57.016 frases (11 %) recibieron al menos una. Las etiquetas se eliminan de parte de las muestras de entrenamiento para mantenerlas opcionales en inferencia. No se especifica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz expresiva multilingüe en 8 idiomas (en, pl, es, de, ru, fr, pt, it).
- Clonación de voz zero-shot a partir de unos segundos de audio de referencia.
- Identidades de hablante integradas sin necesidad de prompt.
- Control inline mediante 24 etiquetas de emoción (`[angry]`, `[sad]`, `[excited]`...), entrega (`[whispering]`, `[singing]`, `[pause]`...) y eventos vocales (`[laughing]`, `[sighing]`, `[coughing]`...).
- Inferencia de emoción a partir del texto y su contexto cuando no se usan etiquetas.
- Entrega consciente del contexto: se pueden pasar líneas vecinas como contexto textual para ajustar el tono de una línea de diálogo o narración.
- Streaming: los bloques terminados no cambian y pueden reproducirse de inmediato.
- Longitud de audio predicha por el modelo mediante token de fin de habla.
- No se documentan en la información disponible capacidades de tool calling, agentes ni visión/audio de entrada.

## Casos de uso

- **Audiolibros y narración multilingüe**: el modelo puede narrar capítulos completos pasando líneas vecinas como contexto, de modo que cada frase de diálogo adopte el tono adecuado a la escena, con etiquetas de emoción puntuales donde el texto lo requiera.
- **Doblaje y localización**: al cubrir 8 idiomas y permitir clonación zero-shot, se puede generar una pista de voz en español, alemán o polaco manteniendo la identidad vocal del actor original a partir de unos segundos de referencia.
- **Asistentes de voz y atención al cliente**: el streaming por bloques de 0,74 s permite iniciar la reproducción antes de terminar la síntesis, reduciendo la latencia percibida en respuestas conversacionales.
- **Videojuegos y personajes interactivos**: las 24 etiquetas inline permiten dirigir emociones y eventos vocales (suspiros, risas, gritos) en el punto exacto del guion, lo que encaja con diálogos ramificados y regeneración dinámica.
- **Accesibilidad y lectura de pantalla**: la inferencia automática de emoción a partir del texto permite una lectura menos monótona de artículos y documentos sin necesidad de etiquetado manual.
- **Generación de contenido para pódcast y redes**: un único modelo de 0,75B puede producir voces expresivas en varios idiomas desde una GPU de consumo, útil para prototipado rápido de episodios o locuciones.
- **Investigación en TTS expresivo**: al ser una preview con arquitectura documentada (block diffusion + MTP axial) y puntos de control intermedios publicados, sirve como base para experimentos de decodificación paralela y control de emoción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~0,75B parámetros en safetensors, los pesos en fp32 rondan 3 GB y en fp16/bf16 unos 1,5 GB, a lo que hay que sumar el códec y las cachés KV (estimación propia, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo con suficiente VRAM, pero el autor no publica requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí (modelo de 0,75B), aunque no se confirma en la información disponible.
- Opciones de despliegue: el uso requiere el código de GitHub del proyecto, los pesos de OmniVoice (`k2-fsa/OmniVoice`) y el códec de Fish Audio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el diseño por bloques de 0,74 s con 6 iteraciones de desenmascaramiento y 9 pasos MTP por bloque está orientado a streaming, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Licencia | Contexto/streaming |
|---|---|---|---|---|---|
| OGG TTS (FashionFlora) | ~0,75B | 8 | Sí | Fish Audio Community License | Block diffusion, streaming por bloques de 0,74 s |
| OmniVoice (k2-fsa) | no disponible | no disponible | no disponible | no disponible | Modelo base del que se inicializa OGG TTS |
| Fish Audio (modelos base) | no disponible | no disponible | no disponible | Fish Audio Community License | Códec Drama 3 / S2 reutilizado por OGG TTS |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones completas de los modelos comparables, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- **Preview release**: es el checkpoint 430k de un entrenamiento que terminó en 440k pasos; el autor advierte que el control de etiquetas es todavía débil en checkpoints tempranos.
- **Etiquetas raras poco fiables**: `[singing]` (95 ejemplos), `[yawning]` (59) y `[sniffling]` (46) tienen muy pocos datos para un control consistente.
- **Riesgo de alucinación acústica**: como todo TTS generativo, puede producir prosodia o eventos vocales no solicitados, especialmente cuando infiere emoción sin etiquetas.
- **Licencia restrictiva**: la Fish Audio Community License no es una licencia open source estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- **Dependencias externas**: requiere código de GitHub, pesos de OmniVoice y el códec de Fish Audio, lo que complica el despliegue reproducible.
- **Cobertura lingüística limitada a 8 idiomas**: no se documenta soporte para otras lenguas ni calidad por idioma.
- **Sesgos**: no se documentan evaluaciones de sesgo demográfico, acento o género en la información disponible; la clonación de voz conlleva riesgos de suplantación y requiere consentimiento explícito de la voz de referencia.
- **Sin benchmarks publicados**: no hay métricas objetivas (MOS, WER, similitud de hablante) que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/FashionFlora/ogg-tts
- Playground (Space): https://huggingface.co/spaces/FashionFlora/ogg-tts
- GitHub: https://github.com/FashionFlora/ogg-tts
- Página del proyecto (muestras y arquitectura): https://fashionflora.github.io/ogg-tts/
- Licencia: https://huggingface.co/FashionFlora/ogg-tts/blob/main/LICENSE-FISH-AUDIO.md
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
