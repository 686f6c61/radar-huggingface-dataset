# BuilderHelm/indic-transcribe-flex-coreml

## Resumen

Indic-Transcribe Flex · Core ML es la conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Indic-Transcribe Flex, desarrollado originalmente por Bodhan AI / AI4Bharat y exportado por BuilderHelm para su ejecución local en Apple Silicon. El modelo resuelve la transcripción de voz a texto multilingüe para 27 lenguas del subcontinente indio más inglés indio y Hinglish, sin conexión a red, dentro de la aplicación de dictado ZenVoice y mediante el runtime open source BuilderHelmAudio.

La relevancia de esta conversión es doble: por un lado lleva un ASR entrenado específicamente para lenguas indias a un formato que corre íntegramente en hardware de consumo Apple (encoder y decoder en FP16, frontend en FP32), y por otro publica el pipeline de conversión con checksums y manifiesto de ficheros, lo que permite verificar la integridad de los pesos descargados. El repositorio ocupa 2,4 GB e incluye tres paquetes Core ML (`frontend.mlpackage`, `encoder.mlpackage`, `decoder_cached.mlpackage`) más el tokenizador original y la licencia.

La arquitectura interna del modelo base no se detalla en la información disponible; la model card describe únicamente el proceso de exportación (extracción de features de audio mono a 16 kHz, encoder acústico y decoder con caché de atención con estado). No se publican parámetros totales, longitud de contexto ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR (detalle de capas y atención no disponible); exportado a Core ML con decoder de caché de atención con estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible; cada petición acepta hasta 30 segundos de audio a 16 kHz mono |
| Tipos de cuantizacion | FP16 (encoder y decoder), FP32 (frontend de extracción de features) |
| Idiomas soportados | 27: asamés, bengalí, bhili, bhojpuri, bodo, chhattisgarhi, dogri, guyaratí, haryanvi, hindi, inglés indio, canarés, cachemir, konkani, maithili, malabar, manipuri, maratí, nepalí, odia, punyabí, sánscrito, santali, sindhi, tamil, telugu y urdu |
| Licencia | Indic Open Model License (licencia propia, categoría "other") |
| Formato de pesos | Core ML `.mlpackage` (tres paquetes) + `tokenizer.json` + `manifest.json` con checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo base Indic-Transcribe Flex es un sistema ASR de tipo encoder-decoder entrenado por Bodhan AI / AI4Bharat para lenguas indias, con soporte de prompts de idioma y de modo de salida (nativo o romanizado). La conversión de BuilderHelm mantiene el tokenizador y los prompts de idioma originales y divide el modelo en tres etapas: un frontend FP32 que extrae features de audio mono a 16 kHz, un encoder acústico FP16 y un decoder FP16 con caché de atención con estado (`decoder_cached.mlpackage`) que reutiliza el estado de atención durante la generación token a token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación más allá de la caché de atención del decoder. La model card tampoco documenta la arquitectura interna del transformer original (número de capas, dimensión oculta, cabezas de atención). El proceso de conversión se limita a exportar el checkpoint publicado de Bodhan a Core ML y a verificar la concordancia de transcripciones contra la referencia nativa del modelo original.

## Capacidades

- Transcripción de voz a texto multilingüe en 27 lenguas del subcontinente indio más inglés indio.
- Soporte de Hinglish con salida en escritura latina mediante el modo romanizado (`mode: .romanized`).
- Detección automática de idioma cuando se omite el código de idioma en la llamada.
- Salida en escritura nativa del idioma seleccionado (devanagari para hindi, etc.).
- Modo de salida mixto expuesto por el SDK BuilderHelmAudio.
- Ejecución totalmente offline en Apple Silicon, sin llamadas a servicios externos.
- Dictado en tiempo real y transcripción de ficheros de audio.
- Integración nativa en Swift mediante el paquete BuilderHelmAudio (macOS 15 o superior).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado offline en macOS: la aplicación ZenVoice usa el modelo para convertir voz en texto sin enviar audio a la nube, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Transcripción de reuniones y notas de voz en hindi o inglés indio: el modelo acepta ficheros de audio de hasta 30 segundos por petición, por lo que se trocearía el audio en segmentos y se encadenarían las transcripciones.
- Subtitulado de contenido en lenguas indias: con 27 idiomas soportados y salida en escritura nativa, sirve para generar subtítulos de vídeos dirigidos a audiencias regionales.
- Atención al cliente en centros de contacto: transcripción local de llamadas en hindi, tamil, telugu o bengalí para su posterior análisis, sin exponer datos personales a terceros.
- Aplicaciones de accesibilidad: dictado por voz para usuarios que prefieren hablar en su lengua materna en lugar de escribir, ejecutado en el propio Mac.
- Investigación lingüística de campo: recogida y transcripción de corpus orales en lenguas minoritarias como santali, bodo o manipuri directamente en un portátil Apple, sin infraestructura de servidores.
- Prototipado de asistentes de voz para el mercado indio: el runtime Swift permite integrar el reconocedor en apps macOS con una API de tres líneas y modo de detección automática de idioma.

## Benchmarks y rendimiento

La model card no publica métricas estándar de ASR (WER, CER) sobre corpus. Solo incluye comprobaciones de concordancia de transcripción contra la referencia del modelo original:

| Comparacion | Coincidencias exactas |
|---|---:|
| Core ML frente a la referencia de salida nativa de Bodhan | 26 / 27 |
| Core ML frente a la referencia romanizada de Hinglish de Bodhan | 3 / 3 |
| ZenVoice en macOS 27 con encoder en CPU frente a la referencia Core ML anterior | 28 / 33 |

La diferencia en la primera comparación fue una vocal sindhi. En macOS 27 se completaron las 33 pruebas, incluidas las tres de Hinglish; las cinco diferencias restantes correspondieron a haryanvi, bhili, bodo y dos filas de la misma vocal sindhi. El autor indica explícitamente que no dispone de una tasa de error de palabras (WER) a nivel de corpus.

## Requisitos de hardware

- Almacenamiento: 2,4 GB para los tres paquetes Core ML, el tokenizador y el manifiesto.
- Memoria: no se publica una cifra de VRAM o memoria unificada; el modelo está pensado para ejecutarse en Apple Silicon con memoria unificada.
- GPU: no aplica en el sentido convencional; requiere un Mac con Apple Silicon. En macOS 27 el encoder se ejecuta en CPU para evitar una aserción de la GPU de Core ML.
- Compatibilidad con GPU de consumo: no está soportado en GPUs NVIDIA o AMD; la conversión es específica para Core ML y Apple Silicon.
- Despliegue: runtime BuilderHelmAudio (Swift, macOS 15 o superior); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el decoder con caché reutiliza el estado de atención durante la generación.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para enfrentar este modelo con alternativas de ASR multilingüe (por ejemplo Whisper u otros sistemas de AI4Bharat). La model card solo referencia el modelo base del que deriva:

| Modelo | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Indic-Transcribe Flex · Core ML (este) | Core ML FP16/FP32 | 27 | Indic Open Model License | Hugging Face, 2,4 GB |
| Indic-Transcribe Flex (bodhan-ai) | Pesos originales (formato no especificado) | 27 | Indic Open Model License | Hugging Face |

## Limitaciones y advertencias

- Duración de audio: cada petición admite como máximo 30 segundos de audio a 16 kHz mono; los audios más largos deben segmentarse.
- Plataforma: solo Apple Silicon; no hay soporte para GPUs NVIDIA, AMD ni despliegue en servidores Linux estándar.
- En macOS 27 el encoder se ejecuta en CPU por una aserción de la GPU de Core ML, lo que puede reducir el rendimiento frente a la ejecución en GPU.
- No se publica WER a nivel de corpus; las comprobaciones de concordancia se limitan a 27-33 fixtures y no garantizan calidad en dominios o acentos no cubiertos.
- Bhili y haryanvi requieren selección explícita del idioma; la detección automática no los identifica.
- La licencia Indic Open Model License es una licencia propia con condiciones específicas; debe revisarse `LICENSE.md` antes de uso comercial.
- Riesgo de alucinación y errores en nombres propios, cifras y términos técnicos, habitual en sistemas ASR; no se documentan sesgos específicos.
- El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.
- El modelo no está pensado para inferencia en el Hub (`inference: false`); requiere descarga y ejecución local.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/BuilderHelm/indic-transcribe-flex-coreml)
- [Modelo base: bodhan-ai/indic-transcribe-flex](https://huggingface.co/bodhan-ai/indic-transcribe-flex)
- [Perfil de BuilderHelm en Hugging Face](https://huggingface.co/BuilderHelm)
- [Repositorio BuilderHelmAudio en GitHub](https://github.com/BuilderHelm/BuilderHelmAudio)
- [Pull request del runtime BuilderHelmAudio](https://github.com/BuilderHelm/BuilderHelmAudio/pull/9)
- [ZenVoice: página principal](https://getzenvoice.com)
- [ZenVoice: descarga para Mac](https://getzenvoice.com/download)
- [Licencia Indic Open Model License](LICENSE.md)
