# BuilderHelm/Indic-Transcribe-Flex-CoreML

## Resumen

Indic-Transcribe-Flex-CoreML es la conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Indic-Transcribe Flex, desarrollado originalmente por Bodhan AI y AI4Bharat. La conversión la firma BuilderHelm, que la publica como parte de su motor de dictado y transcripción ZenVoice para macOS. El modelo resuelve la transcripción de voz multilingüe en 27 lenguas del subcontinente indio más inglés indio, con la particularidad de que toda la inferencia se ejecuta en local sobre Apple Silicon, sin conexión a red.

El paquete se distribuye como tres modelos Core ML: un frontend FP32 de extracción de características, un encoder acústico FP16 y un decoder FP16 con caché de atención con estado. El repositorio ocupa 2,4 GB y mantiene el tokenizer y los prompts de idioma originales del checkpoint de Bodhan, de modo que el comportamiento lingüístico es el del modelo base, no una reimplementación. La licencia es la Indic Open Model License, heredada del modelo original.

Su relevancia es doble: por un lado, lleva un ASR de 27 idiomas a inferencia completamente offline en hardware de consumo Apple; por otro, documenta con transparencia los límites de la conversión (comparaciones de transcripciones exactas, no WER de corpus completo), algo poco habitual en exports de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (arquitectura del modelo base no detallada en la información disponible); exportado como frontend + encoder + decoder con caché de atención |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; cada petición acepta hasta 30 segundos de audio a 16 kHz |
| Tipos de cuantizacion | FP16 en encoder y decoder, FP32 en el frontend de extracción de características |
| Idiomas soportados | 27: asamés, bengalí, bhili, bhojpuri, bodo, chhattisgarhi, dogri, guyaratí, haryanvi, hindi, inglés indio, canarés, cachemir, konkani, maithili, malabar, manipuri, maratí, nepalí, odia, punyabí, sánscrito, santali, sindhi, tamil, telugu y urdu |
| Licencia | Indic Open Model License |
| Formato de pesos | Core ML (.mlpackage) con tokenizer.json y manifest.json con checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo es una exportación, no un entrenamiento nuevo. BuilderHelm tomó el checkpoint publicado por Bodhan AI / AI4Bharat (Indic-Transcribe Flex) y lo descompuso en tres paquetes Core ML: un frontend que extrae características de audio mono a 16 kHz, un encoder acústico en FP16 y un decoder en FP16 con una caché de atención con estado que reutiliza el estado durante la generación token a token. El tokenizer original, los tokens de idioma y los prompts de modo de salida se conservan intactos.

La innovación práctica de esta versión no está en el entrenamiento sino en el empaquetado: la caché de atención con estado del decoder reduce el coste de decodificación autoregresiva en Core ML, y el frontend separado permite fijar en FP32 la extracción de características, más sensible a la precisión, mientras el resto del grafo va en FP16. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en 27 lenguas, con salida en el alfabeto nativo de cada una (devanagari para hindi, etc.).
- Modo romanizado para hinglish: entrada de audio en hindi con salida en alfabeto latino.
- Inglés indio como idioma propio, no como fallback del inglés estándar.
- Detección automática de idioma cuando se omite el código de lengua.
- Modo de salida mixta expuesto por el SDK, además de nativo y romanizado.
- Transcripción de archivos de audio y dictado en tiempo real vía el runtime BuilderHelmAudio.
- Ejecución 100 % offline sobre Apple Silicon, sin llamadas a servicios externos.
- Idiomas que requieren selección explícita: bhili y haryanvi no se activan por detección automática.
- No se documentan tool calling, function calling, capacidades de agente ni visión.

## Casos de uso

- Dictado offline en macOS: la app ZenVoice usa el modelo para transcribir voz a texto sin conexión, con selección de idioma nativo o hinglish romanizado; encaja porque toda la inferencia corre en el dispositivo y no hay latencia de red.
- Transcripción de reuniones y notas de voz en hindi, tamil o bengalí: el modelo acepta archivos de hasta 30 segundos por petición, de modo que un pipeline de troceado por VAD y concatenación permite procesar grabaciones largas en local.
- Subtitulado de contenido audiovisual en lenguas indias: el modo de salida nativa genera texto en el alfabeto correcto para cada lengua, lo que simplifica la revisión por hablantes nativos.
- Atención al cliente en centros de contacto con clientes indios: la detección automática de idioma permite enrutar llamadas transcritas al agente adecuado sin configuración manual por llamada.
- Investigación lingüística de campo: la ejecución offline en un portátil Apple permite transcribir entrevistas en zonas sin conectividad, incluidas lenguas de bajos recursos como santali, bodo o manipuri.
- Aplicaciones de accesibilidad para hablantes de lenguas indias: dictado por voz en el idioma materno del usuario con salida en su alfabeto, integrado en apps macOS mediante el runtime Swift.
- Transcripción de material educativo en sánscrito o nepalí: el soporte explícito de estas lenguas permite digitalizar clases y conferencias sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU u otros) en la información disponible. La model card sí incluye comparaciones de coincidencia exacta de transcripciones entre la conversión Core ML y las referencias del modelo original:

| Comparacion | Coincidencias exactas |
|---|---:|
| Core ML frente a la referencia nativa de Bodhan | 26 / 27 |
| Core ML frente a la referencia hinglish romanizada de Bodhan | 3 / 3 |
| ZenVoice en macOS 27 con encoder en CPU frente a la referencia Core ML anterior | 28 / 33 |

La única diferencia en la primera comparación fue una vocal sindhi. En la tercera, las cinco diferencias se repartieron entre haryanvi, bhili, bodo y dos filas de la misma vocal sindhi. El autor advierte explícitamente de que estas pruebas miden acuerdo entre transcripciones, no WER sobre corpus completo, que no está disponible.

## Requisitos de hardware

- Espacio en disco: 2,4 GB para los tres paquetes Core ML, el tokenizer y el manifiesto.
- Hardware objetivo: Apple Silicon (se probó en macOS 27); no hay soporte documentado para GPU NVIDIA ni CPU x86.
- VRAM: no aplica; el modelo usa memoria unificada del SoC Apple. No se publica el consumo de memoria en ejecución.
- En macOS 27, BuilderHelmAudio ejecuta el encoder en CPU para evitar una aserción de GPU de Core ML, lo que condiciona el rendimiento real.
- Despliegue: runtime BuilderHelmAudio (Swift, macOS 15 o posterior); no hay soporte de vLLM, llama.cpp, Ollama ni TGI, al ser un modelo Core ML de ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Despliegue |
|---|---|---|---|---|---|
| Indic-Transcribe-Flex-CoreML | ASR encoder-decoder, Core ML | 27 lenguas indias + inglés indio | 30 s por petición | Indic Open Model License | Apple Silicon, offline |
| Indic-Transcribe Flex (Bodhan AI / AI4Bharat) | ASR, checkpoint original | 27 lenguas indias + inglés indio | no disponible | Indic Open Model License | Framework original, no Core ML |
| Whisper large-v3 | ASR encoder-decoder | ~99 idiomas | 30 s por ventana | MIT | CPU, GPU, Core ML, ONNX |
| Whisper small | ASR encoder-decoder | ~99 idiomas | 30 s por ventana | MIT | CPU, GPU, Core ML, ONNX |

La comparación con Whisper es la más relevante en despliegue: Whisper ofrece cobertura de idiomas mucho mayor y licencia MIT, pero su precisión en lenguas indias de bajos recursos suele ser inferior a la de un modelo especializado. Indic-Transcribe Flex cubre 27 lenguas con prompts de idioma explícitos y modo romanizado para hinglish, que Whisper no ofrece de forma nativa. No hay datos de WER comparativos en la información disponible.

## Limitaciones y advertencias

- Longitud de audio: cada petición acepta como máximo 30 segundos de audio a 16 kHz; no se documenta el manejo de audio más largo dentro del modelo.
- Solo Apple Silicon: la conversión está atada a Core ML y al runtime BuilderHelmAudio; no es portable a otros backends sin reconversión.
- En macOS 27 el encoder corre en CPU por una aserción de GPU de Core ML, lo que puede reducir el rendimiento frente a lo esperado.
- La validación se hizo con 27 y 33 clips de prueba, no con un corpus completo; no hay WER publicado.
- Bhili y haryanvi requieren selección explícita de idioma; la detección automática no los cubre.
- Licencia Indic Open Model License: conviene revisar el texto completo antes de uso comercial, ya que no es una licencia OSI estándar y puede imponer condiciones adicionales.
- Riesgo de alucinación en audio ruidoso o con cambio de código frecuente entre lenguas; el modo mixto del SDK no está cuantificado en la model card.
- No se documentan sesgos por lengua ni evaluación de equidad entre los 27 idiomas.
- El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML
- Modelo base (Bodhan AI / AI4Bharat): https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Perfil del autor en Hugging Face: https://huggingface.co/BuilderHelm
- Runtime Swift BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Pull request del runtime con soporte del modelo: https://github.com/BuilderHelm/BuilderHelmAudio/pull/9
- ZenVoice, página principal: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia Indic Open Model License: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML/blob/main/LICENSE.md
