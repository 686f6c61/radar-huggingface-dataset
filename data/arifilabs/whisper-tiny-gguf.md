# ArifiLabs/Whisper-Tiny-GGUF

## Resumen

Whisper-Tiny-GGUF es una conversion a formato GGUF del checkpoint openai/whisper-tiny, el modelo de reconocimiento automatico del habla (ASR) mas pequeno de la familia Whisper de OpenAI, con aproximadamente 37,8 millones de parametros. La publica ArifiLabs como parte de su coleccion de modelos de voz locales, empaquetados para su runtime nativo en C++20 llama-voice.cpp, con el objetivo de ofrecer transcripcion de audio sin dependencias de Python ni ffmpeg en maquinas muy limitadas.

El modelo resuelve el caso de uso de transcripcion de voz en dispositivos edge con 2 a 4 GB de RAM (SBCs, VMs pequenas, pruebas de humo en CI) donde no cabe un Whisper mediano o grande. Se distribuye en tres cuantizaciones (F16, Q8_0 y Q5_0), siendo la Q5_0 de 36,9 MiB la recomendada por el autor como opcion por defecto para equipos muy ajustados.

Es relevante ahora porque el ecosistema GGUF permite ejecutar modelos de voz en CPU con un binario unico, y esta ficha documenta una alternativa ultraligera para pipelines de transcripcion embebidos, aunque el propio autor advierte que para precision de produccion conviene subir a modelos mayores de la misma coleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | 37.776.720 (aprox. 37,8 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (Whisper opera sobre ventanas de audio de 30 s; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | F16, Q8_0, Q5_0 |
| Idiomas soportados | 99 idiomas segun la model card; el Hub lista en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru |
| Licencia | MIT (pesos originales); runtime y conversores bajo MITNC-1.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

Whisper-tiny es un transformer encoder-decoder de OpenAI disenado para reconocimiento automatico del habla multilingue, entrenado sobre datos de audio y transcripciones a gran escala (la model card de este repo no detalla el numero de tokens ni la composicion del dataset). El checkpoint original tiene 37,8 millones de parametros y procesa audio en ventanas de 30 segundos, generando transcripciones y traducciones.

ArifiLabs no reentrena el modelo: realiza una conversion a GGUF nativo para su runtime C++20 llama-voice.cpp (implementacion en src/models/whisper_stt.cpp) y aplica recetas de cuantizacion propias para producir las variantes F16, Q8_0 y Q5_0. No se documenta en la informacion disponible si hubo ajuste fino, RLHF o DPO; se trata de una cuantizacion del checkpoint upstream sin cambios de arquitectura declarados.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue: transcripcion de audio a texto en 99 idiomas segun la model card, con 12 idiomas listados explicitamente en el Hub (en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru).
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper; no se detalla en la model card de este repo).
- Ejecucion en CPU sin Python ni ffmpeg mediante el binario llama-voice-cli.
- Descarga verificada de pesos con checksums SHA-256 publicados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Transcripcion en dispositivos edge con 2 a 4 GB de RAM: el modelo Q5_0 ocupa 36,9 MiB y se ejecuta en CPU mediante llama-voice-cli, lo que permite transcribir audio en SBCs, Raspberry Pi o VMs pequenas sin instalar Python ni ffmpeg.
- Pruebas de humo en pipelines de CI: al pesar menos de 40 MiB, el modelo se puede incluir en imagenes de contenedor o artefactos de test para validar extremo a extremo la cadena de audio a texto antes de desplegar modelos mayores.
- Prototipado rapido de aplicaciones de voz: permite validar la integracion de un flujo ASR (captura de audio, transcripcion, post-procesado) con un binario unico antes de escalar a Whisper-Large-v3-Turbo o Cohere-Transcribe-2.0-Nano.
- Transcripcion de notas de voz en aplicaciones locales de escritorio: el tamano reducido permite empaquetar el modelo dentro de la propia aplicacion sin descargas adicionales ni dependencias de red.
- Subtitulado o dictado offline en entornos sin conexion: el modelo funciona completamente en local, lo que encaja en escenarios con requisitos de privacidad donde el audio no puede salir del dispositivo.
- Evaluacion comparativa de cuantizaciones: al ofrecer F16, Q8_0 y Q5_0 del mismo checkpoint, sirve para medir el impacto de la cuantizacion en calidad de transcripcion y latencia antes de aplicar la misma receta a modelos mayores de la coleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni comparativas numericas; solo indica que para precision de produccion conviene usar modelos mayores de la misma coleccion (Cohere-Transcribe-2.0-Nano-GGUF de 273 MiB o Whisper-Large-v3-Turbo-GGUF de 582 MiB).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 100 MiB para F16 (75,4 MiB de pesos), 42,8 MiB para Q8_0 y 36,9 MiB para Q5_0, mas el overhead del runtime y del buffer de audio.
- GPU recomendadas: no se especifican; el runtime llama-voice.cpp esta orientado a ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque el caso de uso declarado es CPU en equipos de 2 a 4 GB.
- Opciones de despliegue: llama-voice-cli (runtime nativo C++20 de ArifiLabs). No se documenta soporte en la informacion disponible para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Whisper-Tiny-GGUF (Q5_0) | 37,8 M | 36,9 MiB | Ventanas de 30 s (heredado de Whisper) | MIT (pesos) / MITNC-1.0 (runtime) | Hugging Face, runtime llama-voice.cpp |
| Cohere-Transcribe-2.0-Nano-GGUF | No disponible | 273 MiB | No disponible | No disponible | Coleccion ArifiLabs |
| Whisper-Large-v3-Turbo-GGUF | No disponible | 582 MiB | No disponible | No disponible | Coleccion ArifiLabs |
| openai/whisper-tiny (original) | 37,8 M | No disponible en la informacion | Ventanas de 30 s | MIT | Hugging Face, requiere Python |

## Limitaciones y advertencias

- Precision limitada: al ser el checkpoint mas pequeno de Whisper y estar cuantizado (especialmente en Q5_0), la tasa de error en transcripcion sera mayor que en modelos medianos o grandes; el propio autor recomienda subir a modelos mayores para produccion.
- Riesgo de alucinacion en audio: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad; no se documenta mitigacion especifica en esta conversion.
- Cobertura de idiomas: aunque la model card declara 99 idiomas, el Hub solo lista 12; el rendimiento en idiomas distintos del ingles es notablemente inferior en el checkpoint tiny.
- Restricciones de licencia: los pesos mantienen la licencia MIT de OpenAI, pero el runtime, conversores y documentacion de ArifiLabs usan MITNC-1.0 (MIT con exclusion para Anthropic/Claude); equipos con escaneres de cumplimiento que marquen LicenseRef-MITNC-1.0 deben solicitar confirmacion por escrito al autor.
- Dependencia del runtime: el modelo esta empaquetado para llama-voice.cpp; no se documenta compatibilidad con otros runtimes GGUF habituales.
- Sin datos de benchmarks ni de latencia: no hay evidencia publicada en la informacion disponible para dimensionar su rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Implementacion Whisper STT: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/src/models/whisper_stt.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Coleccion completa de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
