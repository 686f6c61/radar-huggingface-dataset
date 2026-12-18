# ArifiLabs/Whisper-Tiny-GGUF

## Resumen

Whisper-Tiny-GGUF es la conversion a formato GGUF del checkpoint whisper-tiny de OpenAI, el modelo de reconocimiento automatico del habla (ASR) mas pequeno de la familia Whisper, con 37,7 millones de parametros. Lo publica ArifiLabs como parte de su coleccion de modelos de voz locales para su runtime nativo en C++20, llama-voice.cpp, orientado a ejecucion en dispositivos de borde sin dependencias de Python.

El modelo resuelve la transcripcion de audio a texto en entornos con recursos muy limitados (SBC de 2 a 4 GB, VMs y pruebas de humo en CI). Su relevancia radica en que ofrece tres cuantizaciones listas para usar (Q5_0 de 36,9 MiB, Q8_0 de 42,8 MiB y F16 de 75,4 MiB) que caben en cualquier dispositivo, permitiendo transcripcion multilingue en CPU con un binario nativo y sin ffmpeg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 37.776.720 (aprox. 37,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 |
| Idiomas soportados | 99 idiomas segun la model card; metadatos del Hub listan en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint original openai/whisper-tiny, un transformer encoder-decoder disenado para reconocimiento automatico del habla. No se ha realizado reentrenamiento ni ajuste fino por parte de ArifiLabs: la model card indica explicitamente `base_model_relation: quantized`, por lo que las capacidades y el comportamiento derivan integramente del modelo base de OpenAI.

La aportacion tecnica del repositorio es la conversion a GGUF con cuantizaciones nativas (Q5_0, Q8_0 y F16) compatibles con el runtime C++20 llama-voice.cpp, que incluye una implementacion especifica de Whisper (`src/models/whisper_stt.cpp`). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 99 idiomas segun la model card.
- Procesamiento de audio de hasta 30 segundos por ventana, segun el diseno estandar de Whisper.
- Ejecucion en CPU sin Python ni ffmpeg mediante el CLI de llama-voice.cpp.
- Descarga integrada mediante `--download whisper-tiny-q5_0` dentro del flujo `starter-pack`.
- Verificacion de integridad mediante checksums SHA-256 publicados en el repositorio.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo Q5_0 de 36,9 MiB cabe en SBC de 2 a 4 GB y permite transcribir audio localmente sin conexion ni dependencias de Python, ideal para asistentes de voz embebidos.
- Pruebas de humo en CI/CD: el peso reducido y la ausencia de Python permiten validar pipelines de audio en contenedores ligeros con tiempos de arranque minimos.
- Subtitulado rapido de audio en multiples idiomas: el soporte de 99 idiomas permite generar transcripciones preliminares en 12 idiomas listados en los metadatos del Hub sin infraestructura GPU.
- Prototipado de aplicaciones de voz en VMs: al ejecutarse en CPU con el binario nativo, es adecuado para entornos de desarrollo con recursos compartidos.
- Filtrado y clasificacion de audio en pipelines de datos: transcripciones rapidas para indexar o etiquetar grabaciones antes de pasar a modelos mayores como Whisper-Large-v3-Turbo-GGUF.
- Demostraciones y evaluaciones de runtime: sirve como punto de entrada para validar el funcionamiento de llama-voice.cpp antes de desplegar modelos de mayor tamano como Cohere-Transcribe-2.0-Nano-GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo Q5_0 ocupa 36,9 MiB de pesos y puede ejecutarse en CPU con poca RAM adicional.
- GPU recomendadas: no aplica; el runtime llama-voice.cpp esta orientado a CPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en SBC de 2 a 4 GB.
- Opciones de despliegue: llama-voice.cpp (CLI nativo `llama-voice-cli`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Tiny-GGUF (este) | 37,7 M | no disponible (audio 30 s) | no disponible | MIT | Hugging Face, 908 descargas |
| Cohere-Transcribe-2.0-Nano-GGUF | no disponible | no disponible | no disponible | no disponible | mencionado en la model card (273 MiB) |
| Whisper-Large-v3-Turbo-GGUF | no disponible | no disponible | no disponible | no disponible | mencionado en la model card (582 MiB) |
| openai/whisper-tiny (original) | 37,7 M | no disponible (audio 30 s) | no disponible | MIT | Hugging Face (modelo base) |

La model card recomienda este modelo para maquinas de 2 a 4 GB o pruebas iniciales, y sugiere escalar a Cohere-Transcribe-2.0-Nano-GGUF o Whisper-Large-v3-Turbo-GGUF para precision de produccion.

## Limitaciones y advertencias

- Al ser una cuantizacion de whisper-tiny, la precision de transcripcion es la del modelo base mas pequeno de la familia Whisper; la propia model card lo desaconseja para produccion real.
- Riesgo de alucinacion en audio con ruido, silencios o acentos no representados en el entrenamiento original.
- La ventana de audio de Whisper limita el procesamiento a segmentos de 30 segundos; audios mas largos requieren segmentacion externa.
- La model card menciona 99 idiomas, pero los metadatos del Hub solo listan 12; la cobertura real por idioma no esta documentada en el repositorio.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se documentan garantias ni soporte.
- No se documenta compatibilidad con runtimes distintos de llama-voice.cpp, lo que limita su portabilidad.
- El repositorio tiene 0 likes y 908 descargas, con creacion en diciembre de 2026; es un proyecto reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Runtime C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de modelos de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
