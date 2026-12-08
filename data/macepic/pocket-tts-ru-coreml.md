# MacEpic/pocket-tts-ru-coreml

## Resumen

Pocket TTS Russian (Shtorm) for Core ML es una conversión al formato Core ML del modelo de síntesis de voz en ruso Shtorm-PocketTTS-RU, desarrollado por ArtShtorm a partir de la arquitectura Pocket TTS de Kyutai. La conversión la firma MacEpic y su propósito es permitir la inferencia nativa en el ecosistema Apple (macOS, iOS, iPadOS) sin depender de frameworks de Python, manteniendo los pesos originales sin modificar más allá del proceso de exportación.

El modelo resuelve el problema de la síntesis de voz (text-to-speech) en ruso sobre hardware Apple, un nicho con pocas alternativas ligeras y bien licenciadas. Se distribuye como un paquete Core ML con pesos en safetensors y un tokenizador BPE de SentencePiece convertido a `tokenizer.json`, acompañado de un manifiesto `bundle.json` que verifica la integridad de los 15 archivos del paquete (398.732.561 bytes en total, aproximadamente 0,2 GB de repositorio).

Es relevante ahora porque la arquitectura Pocket TTS de Kyutai está diseñada para ser compacta y eficiente, lo que la hace apta para ejecución local en dispositivos de consumo, y porque el modelo base es comunitario y está publicado bajo licencia CC BY 4.0, lo que facilita su uso comercial con atribución. No se dispone de información sobre el número de parámetros ni la longitud de contexto en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), convertida a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se menciona la variante "fast" del modelo base) |
| Idiomas soportados | ruso (ru) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML, con pesos en safetensors (`model_fast.safetensors`) y `tokenizer.json`; manifiesto `bundle.json` con SHA-256 de 15 archivos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, una propuesta de síntesis de voz orientada a la eficiencia y a la ejecución local. La conversión a Core ML se realizó con el ejemplo `export_coreml` de la herramienta xn-ptts 0.6.0 (licencia Apache 2.0 / MIT), que también puede leer el paquete resultante. Los pesos corresponden a la variante "fast" de Shtorm-PocketTTS-RU v2 (revisión `33f6c328`), sin modificaciones más allá de la conversión de formato. El tokenizador es el modelo BPE de SentencePiece del modelo original, convertido a `tokenizer.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base es un modelo comunitario de ArtShtorm, no un lanzamiento oficial de Kyutai, y la model card no detalla el proceso de entrenamiento. Las voces incluidas en `voices/` se generaron con el codificador de voz propio de Shtorm a partir de grabaciones de `kyutai/tts-voices`, recortadas de silencio y con el token `bos_before_voice` antepuesto en formato `emb` de xn-ptts.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso a partir de texto escrito.
- Pronunciación más precisa cuando el texto de entrada incluye marcas de acentuación (stress marks).
- Cuatro voces predefinidas: estelle, alba, anna y bill, cada una con su licencia de origen documentada.
- Ejecución nativa en el ecosistema Apple mediante Core ML.
- Empaquetado verificable: `bundle.json` incluye tamaño y SHA-256 de cada archivo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de textos en ruso en aplicaciones iOS y macOS: el paquete Core ML permite integrar la síntesis de voz directamente en apps nativas sin servidor, usando las voces incluidas y el tokenizador ya convertido.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o apps de lectura que necesiten una voz rusa local y de baja latencia en dispositivos Apple.
- Generación de audiolibros y pódcast en ruso: la posibilidad de marcar acentos en el texto de entrada mejora la pronunciación de nombres propios y palabras ambiguas, útil para producciones largas por lotes.
- Asistentes de voz locales con privacidad: al ejecutarse en el dispositivo mediante Core ML, el texto no sale del terminal, lo que encaja en escenarios con requisitos de privacidad.
- Prototipado de interfaces conversacionales en ruso: desarrolladores que necesiten una voz sintética para probar flujos de diálogo sin depender de APIs en la nube.
- Localización de contenido audiovisual: generación de pistas de voz en ruso para vídeos o tutoriales, con la ventaja de que el modelo es ligero (repositorio de 0,2 GB) y se puede distribuir junto con la app.
- Investigación en TTS: al ser una conversión de un modelo comunitario con licencia permisiva, sirve como base para experimentos de síntesis en ruso sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y los pesos se distribuyen en safetensors, pero no se indica el consumo en memoria durante la ejecución.
- GPU recomendadas: no disponible; al ser Core ML, el destino son los chips Apple (series M y A) con Neural Engine o GPU integrada.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD; el formato Core ML está orientado a hardware Apple.
- Opciones de despliegue: Core ML en macOS/iOS/iPadOS; la herramienta xn-ptts 0.6.0 puede leer el paquete. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MacEpic/pocket-tts-ru-coreml | TTS (Pocket TTS) | Ruso | CC BY 4.0 | Core ML | Hugging Face |
| ArtShtorm/Shtorm-PocketTTS-RU | TTS (Pocket TTS) | Ruso | CC BY 4.0 | safetensors | Hugging Face |
| Modelos TTS de Kyutai (Pocket TTS original) | TTS | No disponible | No disponible en la información | No disponible | No disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a tipo, idioma, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ruso; no se documentan otros idiomas.
- No se han publicado métricas de calidad (MOS, WER) ni benchmarks, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y errores de pronunciación en palabras sin marcas de acentuación; la model card recomienda usar texto con stress marks para mayor precisión.
- Las voces incluidas provienen de grabaciones de terceros con licencias CC0 y CC BY 4.0; es obligatorio atribuir a ArtShtorm, a Kyutai y a las fuentes de las voces indicadas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero no se detallan restricciones adicionales del modelo base.
- Al ser una conversión Core ML, no es directamente portable a otros ecosistemas sin reconversión.
- No se documentan sesgos conocidos ni limitaciones de contexto; no hay información al respecto.
- El modelo base es comunitario y no oficial de Kyutai, lo que implica un nivel de soporte y mantenimiento incierto.

## Enlaces

- Hugging Face: https://huggingface.co/MacEpic/pocket-tts-ru-coreml
- Modelo base: https://huggingface.co/ArtShtorm/Shtorm-PocketTTS-RU
- Arquitectura Pocket TTS de Kyutai: https://kyutai.org/blog/2026-01-13-pocket-tts
- Kyutai: https://kyutai.org
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Herramienta xn-ptts: https://github.com/gradium-ai/xn-ptts
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero: https://github.com/OwenTyme/voice-zero
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
