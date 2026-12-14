# Blaite164/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF es una conversión a formato GGUF (cuantización Q8_0) del checkpoint ruso con control de acentuación siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf, que a su vez deriva del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base. Lo publica el usuario Blaite164 y su función es permitir la inferencia de un modelo de síntesis de voz (text-to-speech) especializado en ruso dentro del ecosistema llama.cpp, sin necesidad de infraestructura de GPU dedicada a frameworks de deep learning.

El modelo resuelve un problema concreto del ruso: la ambigüedad de acentuación léxica y de homógrafos (por ejemplo, zá mok frente a zamók). Para ello acepta marcas explícitas de acento mediante el acento agudo combinante Unicode (U+0301) insertado tras la vocal tónica, lo que permite al usuario o a un preprocesador desambiguar la pronunciación. El checkpoint tiene 1.733.157.888 parámetros y se distribuye como un único fichero GGUF de 1.847.874.496 bytes (aproximadamente 1,8 GB).

Es relevante porque empaqueta un TTS ruso con clonación de voz en un formato portable y de licencia Apache 2.0, integrable en aplicaciones de escritorio. El autor lo empaqueta además para su aplicación SilentVoice TTS (GPL-3.0), un micrófono virtual de Windows con resolución automática de acentos y homógrafos mediante RUAccent. La ventana de contexto y otros detalles de arquitectura interna no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en Qwen3-TTS 12Hz; detalles internos no documentados en la información proporcionada) |
| Parámetros totales | 1.733.157.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única variante publicada en este repo) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-Q8_0.gguf) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia Qwen3-TTS en su variante de 12 Hz y 1.7B de parámetros, derivada del checkpoint base Qwen/Qwen3-TTS-12Hz-1.7B-Base. Este repositorio es una conversión de pesos, no un reentrenamiento: se ha generado directamente a Q8_0 con el script oficial convert_hf_to_gguf.py y la ruta conversion/qwen3tts.py de ggml-org/llama.cpp, partiendo del checkpoint fusionado siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf.

El ajuste específico para ruso con control de estrés proviene del fine-tune de siriusfreak, del que no se documentan en esta ficha el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación funcional destacable es el control explícito de la acentuación mediante el carácter U+0301, que actúa como marcador de vocal tónica para resolver homógrafos. No se dispone de información sobre mecanismos de decodificación, atención u otras particularidades técnicas del modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso a partir de texto escrito.
- Control explícito de la acentuación léxica mediante el acento agudo combinante Unicode (U+0301) tras la vocal tónica, lo que permite distinguir homógrafos como zá mok y zamók.
- Clonación de voz: el uso requiere un fichero WAV de referencia de la voz (parámetro --tts-speaker-file) junto con el proyector de audio mmproj oficial.
- Inferencia en CPU o GPU a través de llama.cpp mediante la herramienta llama-tts.
- Integración con la aplicación SilentVoice TTS, que añade resolución automática de acentos y homógrafos con RUAccent, enrutado a micrófono virtual (Discord, juegos) y subtítulos con sincronización labial para OBS.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; se trata de un modelo generativo de audio, no de un LLM conversacional.

## Casos de uso

- Locución de contenido en ruso con pronunciación controlada: el usuario inserta marcas U+0301 en las vocales tónicas para garantizar la pronunciación correcta de palabras ambiguas en audiolibros, pódcast o vídeos narrados.
- Clonación de voz para doblaje: a partir de un clip WAV de referencia se genera voz sintética con el timbre del hablante original, útil para doblar material audiovisual al ruso.
- Micrófono virtual en tiempo real: integrado en SilentVoice TTS, permite usar una voz sintética clonada como entrada de micrófono en Discord, juegos u otras aplicaciones de Windows.
- Accesibilidad y lectura en voz alta: conversión de texto ruso a audio para usuarios con discapacidad visual o para consumo de documentos en formato hablado.
- Producción de subtítulos y sincronización labial: combinado con OBS en el flujo de SilentVoice TTS para generar subtítulos sincronizados con el audio sintetizado.
- Prototipado de asistentes de voz en ruso: al ejecutarse en llama.cpp, permite desplegar un TTS local sin dependencia de servicios en la nube, útil para entornos con requisitos de privacidad o sin conectividad.
- Investigación en fonética y prosodia rusa: el control fino del estrés léxico facilita experimentos sobre el efecto de la acentuación en la inteligibilidad y naturalidad de la síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 1.847.874.496 bytes (unos 1,8 GB); a ello hay que sumar el proyector de audio mmproj Q8_0 y el búfer de audio generado. No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño del fichero (inferior a 2 GB) es plausible su ejecución en GPU de consumo con suficiente memoria libre, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp mediante la herramienta llama-tts, con el modelo GGUF y el mmproj oficial de ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF. También se distribuye empaquetado para la aplicación SilentVoice TTS en Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Blaite164/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF (este) | 1,73B | no disponible | GGUF Q8_0 | Apache 2.0 | TTS ruso con control de estrés y clonación de voz, para llama.cpp |
| siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf | 1,73B | no disponible | safetensors (presumible, no confirmado) | Apache 2.0 | Checkpoint original del fine-tune ruso; requiere framework de deep learning |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,73B | no disponible | no disponible | Apache 2.0 | Modelo base multilingüe sin el ajuste específico de estrés ruso |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo entre estas variantes.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta ruso; no se ha validado para otros idiomas.
- La calidad de la pronunciación depende de que el texto incluya correctamente las marcas de acento U+0301; sin ellas, los homógrafos pueden pronunciarse de forma incorrecta.
- Requiere un clip WAV de referencia para la clonación de voz; sin él no se puede usar el flujo documentado.
- Es una conversión de cuantización: puede introducir una degradación mínima respecto al checkpoint original en safetensors, aunque no se cuantifica en la documentación.
- Riesgo de alucinación acústica y artefactos propios de los modelos TTS: posibles prosodias erráticas, ruidos o pronunciaciones inexactas en textos atípicos.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; conviene aplicar consentimiento explícito y controles de uso en producción.
- No se documentan sesgos específicos del modelo en la información disponible.
- La licencia del modelo es Apache 2.0, pero la aplicación SilentVoice TTS que lo empaqueta es GPL-3.0; conviene revisar la compatibilidad si se integra en productos derivados.
- Al ser un modelo de generación de audio, no ofrece tool calling, razonamiento multi-paso ni otras capacidades de LLM; no debe emplearse como sustituto de un modelo conversacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Blaite164/Qwen3-TTS-12Hz-1.7B-RU-Stress-CF-GGUF
- Checkpoint base del fine-tune: https://huggingface.co/siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Proyector de audio mmproj oficial: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF/blob/main/mmproj-Qwen3-TTS-12Hz-1.7B-Base-Q8_0.gguf
- Aplicación SilentVoice TTS (GitHub): https://github.com/blaite164/SilentVoice-TTS
- Espejo en GitLab: https://gitlab.com/blaite164/silentvoice-tts
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
