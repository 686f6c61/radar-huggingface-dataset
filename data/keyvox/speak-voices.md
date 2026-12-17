# keyvox/speak-voices

## Resumen

KeyVox Speak Voices es un repositorio de recursos de voz para el sistema de síntesis de voz (TTS) Pocket TTS de Kyutai, publicado por KeyVox. No es un modelo generativo completo, sino un conjunto de ficheros de condicionamiento de voz (voice prompts) derivados de grabaciones reales, destinados a la función on-device KeyVox Speak de la aplicación KeyVox. El repositorio contiene dos voces: Keaton y Violet.

Cada voice prompt es la representación codificada de una grabación de referencia corta (aproximadamente 8 segundos) que condiciona al modelo Pocket TTS sobre la identidad del hablante. Los ficheros se generan con el codificador `mimi_encoder.mlmodelc` del proyecto FluidInference/pocket-tts-coreml y solo funcionan con la revisión concreta de ese modelo para la que fueron codificados.

El valor del repositorio es la reproducibilidad: se publican tanto los prompts binarios como las grabaciones fuente y los pasos exactos de procesado (cortes, ecualización, normalización de sonoridad y remuestreo), de modo que cualquier desarrollador puede regenerar los prompts byte a byte y verificar su integridad mediante SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de voice prompts para el modelo TTS Pocket TTS de Kyutai; no contiene pesos del modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (prompts de hasta 250 frames de 80 ms, es decir, 20 s máximos de audio de referencia) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | Binario raw de floats little-endian de 32 bits, sin cabecera; forma `[frames, 1024]`, un frame por cada 80 ms de audio a 24 kHz |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino artefactos de condicionamiento de hablante. Cada voice prompt se obtiene pasando una grabación de referencia (24 kHz, mono, WAV de 32 bits float, con silencio inicial recortado y terminada en una pausa breve) por el codificador `mimi_encoder.mlmodelc` de FluidInference/pocket-tts-coreml en CPU, con la entrada `audio` de forma `[1, 1, samples]` y extrayendo la salida `conditioning` de forma `[1, frames, 1024]`. El resultado se escribe como floats little-endian de 32 bits en orden row-major. Los prompts están limitados a 250 frames como máximo.

Las grabaciones fuente provienen de sesiones de estudio a 44,1 kHz, mono, 32 bits float, y se procesaron con ajustes específicos para alinear el timbre y la sonoridad con el resto de voces de Speak. Para Keaton se aplicó un corte de 22,23 s a 30,50 s, fade-out de 20 ms, 80 ms de silencio, remuestreo a 24 kHz, ecualización (+3 dB high shelf a 4 kHz con Q 0,7; −6 dB peak a 700 Hz con Q 1; +1 dB peak a 175 Hz con Q 1; −2 dB peak a 7 kHz con Q 2) y normalización a −19 LUFS integrados. Para Violet se cortó de 6,71 s a 15,30 s excluyendo el tramo 7,80–8,42 s, se subió el nivel 16,6 dB, se aplicó fade-out y 80 ms de silencio, ecualización (+5 dB high shelf a 5 kHz con Q 0,7; +1 dB low shelf a 200 Hz con Q 0,7) y remuestreo a 24 kHz con `AVAudioConverter` de Apple en calidad máxima. La revisión de referencia del modelo base es `b51c4854305532b182026259092cc53e4b600f49`.

## Capacidades

- Condicionamiento de voz para síntesis de habla: cada prompt define la identidad vocal del hablante en Pocket TTS.
- Reproducibilidad byte a byte: los pasos de generación están documentados y verificables con SHA-256.
- Dos voces publicadas: Keaton (105 frames, 8,4 s, 430.080 bytes, SHA-256 `8488524de6eccf5f76b768e77bd3dc9f724ff0bd7c7158feec8266a263cd898a`) y Violet (101 frames, 8,1 s, 413.696 bytes, SHA-256 `a6ff587fc34a396aa28a79f42e74ad5d13d5cfca4d8905aea97d47c9d2d9954a`).
- Integración con la función on-device KeyVox Speak.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente; el repositorio es exclusivamente un conjunto de prompts de voz.

## Casos de uso

- Integración de voces en KeyVox Speak: la aplicación descarga los ficheros `.bin` fijando un commit del repositorio y los pasa a Pocket TTS como condición de hablante para sintetizar voz on-device con la identidad de Keaton o Violet.
- Verificación de integridad en producción: los SHA-256 publicados permiten comprobar cada prompt tras la descarga y evitar que un fichero cambie bajo una app instalada.
- Replicación del pipeline de voz: los pasos con ffmpeg y `AVAudioConverter` permiten regenerar los prompts y validar que el resultado coincide byte a byte, útil para auditar el proceso de creación.
- Creación de voces propias siguiendo el mismo formato: un equipo puede grabar una referencia de 8 s, aplicar los mismos cortes y ecualizaciones y codificarla con `mimi_encoder.mlmodelc` para obtener un prompt compatible con la misma revisión de Pocket TTS.
- Evaluación de TTS on-device: los prompts sirven como banco de pruebas para medir latencia y calidad de Pocket TTS en dispositivos Apple con Core ML.
- Publicación de voces con atribución: el repositorio sirve de plantilla para distribuir voces bajo CC BY 4.0 con crédito a KeyVox y trazabilidad de la grabación fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos del modelo TTS, solo prompts de condicionamiento de aproximadamente 400 KB cada uno.
- GPU recomendadas: no disponible para el modelo base; la codificación de los prompts se realizó en CPU con `mimi_encoder.mlmodelc` (Core ML).
- Cabe en cualquier dispositivo: los ficheros de prompt ocupan menos de 0,5 MB cada uno.
- Opciones de despliegue: el modelo base Pocket TTS se distribuye como conversión Core ML (FluidInference/pocket-tts-coreml), orientada a ejecución on-device en plataformas Apple; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyvox/speak-voices | Voice prompts para Pocket TTS | No disponible (prompts de ~400 KB) | Hasta 250 frames (20 s de audio de referencia) | CC BY 4.0 | Hugging Face |
| FluidInference/pocket-tts-coreml | Conversión Core ML de Pocket TTS | No disponible | No disponible | No disponible | Hugging Face |
| kyutai/pocket-tts | Modelo TTS base | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los proyectos citados en la model card; no se dispone de datos de parámetros, contexto ni licencia de los modelos base en la información proporcionada.

## Limitaciones y advertencias

- Los voice prompts solo funcionan con la revisión concreta del modelo para la que fueron codificados (`b51c4854305532b182026259092cc53e4b600f49`); usarlos con otra revisión puede producir resultados incorrectos.
- El repositorio no contiene el modelo TTS, por lo que no es utilizable de forma autónoma sin Pocket TTS y su conversión Core ML.
- Los prompts están limitados a 250 frames (20 s de audio de referencia); grabaciones más largas deben recortarse.
- La licencia CC BY 4.0 exige atribución a KeyVox en cualquier uso o redistribución, con el formato indicado en la model card.
- No se documentan idiomas soportados ni sesgos conocidos de las voces.
- El tamaño del repo aparece como 0.0 GB en los metadatos, aunque los ficheros publicados suman aproximadamente 0,8 MB; conviene verificar las descargas con los SHA-256.
- La model card recomienda fijar las descargas a un commit concreto para evitar cambios inesperados bajo una aplicación instalada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keyvox/speak-voices
- Modelo base (Core ML): https://huggingface.co/FluidInference/pocket-tts-coreml
- Pocket TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Aplicación KeyVox Speak: https://keyvox.app/speak
- Repositorio KeyVox en GitHub: https://github.com/macmixing/keyvox
- Voice prompt Keaton: https://huggingface.co/keyvox/speak-voices/blob/main/voices/keaton_audio_prompt.bin
- Voice prompt Violet: https://huggingface.co/keyvox/speak-voices/blob/main/voices/violet_audio_prompt.bin
- Grabación fuente Keaton: https://huggingface.co/keyvox/speak-voices/blob/main/sources/keaton.wav
- Grabación fuente Violet: https://huggingface.co/keyvox/speak-voices/blob/main/sources/violet.wav
