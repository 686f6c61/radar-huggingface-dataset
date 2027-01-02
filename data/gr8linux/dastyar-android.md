# gr8linux/Dastyar-Android

## Resumen

Dastyar for Android es una aplicación de asistente de voz en persa (y parcialmente en inglés) diseñada para funcionar de forma totalmente offline en teléfonos ARM64 con Android 8 o superior. Desarrollada por el usuario de Hugging Face gr8linux, la release distribuida es un APK firmado (build de prueba, versión 1.1, código 2) que empaqueta un pipeline local completo: reconocimiento de voz, detección de voz y de idioma, generación de respuestas mediante un LLM GGUF y síntesis de voz en persa.

El componente de reconocimiento usa TinyASR con TinyLID y Silero VAD; la inferencia del LLM se realiza con llama.cpp (build b6500) sobre pesos Q8_0 del modelo IbnSina 3B, descargados aparte (3,19 GB); y la síntesis en persa emplea sherpa-onnx v1.12.29 con la voz Piper persa Amir y datos de eSpeak NG. El repositorio en sí ocupa 0,1 GB (principalmente el APK de 65 MiB y adjuntos), no los pesos del modelo.

Es relevante ahora porque demuestra un caso real de asistente conversacional hands-free completamente local en un dispositivo móvil: tras la descarga inicial del modelo, reconocimiento, respuesta y TTS funcionan en modo avión. No obstante, el propio autor advierte que el pipeline nativo de voz se probó en Linux y que el rendimiento en teléfono, el comportamiento del micrófono y la autonomía aún no se han validado en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de red neuronal; pipeline de ASR (TinyASR + TinyLID + Silero VAD) + LLM GGUF sobre llama.cpp + TTS (sherpa-onnx, Piper Amir) |
| Parametros totales | No disponible para el conjunto; el LLM subyacente es IbnSina 3B (3.000 millones, según nombre e información del autor) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF del modelo IbnSina 3B) |
| Idiomas soportados | fa, en (un idioma por turno en la conversación) |
| Licencia | No disponible |
| Formato de pesos | GGUF (Q8_0) para el LLM; APK Android para la aplicación; modelos ONNX para TTS/ASR según sherpa-onnx y TinyASR |

## Arquitectura y entrenamiento

No se dispone de detalles de entrenamiento del LLM subyacente ni del motor ASR en la información proporcionada. A nivel de sistema, Dastyar es un pipeline local integrado en una app Android (`app.dastyar`): Silero VAD detecta actividad de voz, TinyLID identifica el idioma del turno, TinyASR transcribe (recorte exacto de la fuente del software), y llama.cpp b6500 ejecuta inferencia sobre pesos GGUF Q8_0 de IbnSina 3B para generar la respuesta, que luego se sintetiza en persa con sherpa-onnx usando la voz Piper persa Amir y datos de eSpeak NG.

Los pesos de IbnSina son obra de Sina Meraji y el proyecto IbnSina, y se descargan de forma separada durante la configuración inicial. El paquete se firma con el certificado SHA-256 `aea50064d12036a7277ff9ab354ce3389d1cdebe7d062a0774b336bc72a38fdd`; la verificación de integridad incluye checksum completo del modelo descargado.

## Capacidades

- Asistente de voz hands-free en persa e inglés (un idioma por turno), con respuestas habladas en persa.
- Reconocimiento de voz offline mediante TinyASR (con TinyLID y Silero VAD).
- Generación de respuestas mediante LLM local (IbnSina 3B Q8_0 sobre llama.cpp).
- Síntesis de voz en persa con sherpa-onnx v1.12.29 y la voz Piper Amir.
- Funcionamiento en modo avión tras la descarga inicial del modelo.
- Control de sesión por voz ("خداحافظ" o "goodbye") y parada manual.
- Modo de ahorro de batería que atenúa la pantalla, limita las respuestas y cierra la sesión tras un minuto de silencio.
- Importación de un GGUF Q8_0 original desde el teléfono como alternativa a la descarga integrada.

## Casos de uso

- Asistente personal en movilidad sin conexión: conversaciones breves en persa o inglés sobre el terminal, aprovechando que el pipeline completo funciona en modo avión tras la descarga inicial del modelo.
- Uso en entornos de conectividad restringida o privacidad estricta: la inferencia es local, sin cuentas y sin tráfico de voz ni de respuestas hacia servidores externos después del setup.
- Pruebas de despliegue de LLM en móvil: evaluar un LLM de 3B en Q8_0 sobre llama.cpp en un SoC ARM64 de gama media-alta, mediante la app como referencia de integración.
- Evaluación de pipelines ASR + LLM + TTS en castellano de referencia para desarrolladores: medición de latencia extremo a extremo, consumo y calidad de transcripción/síntesis con hardware real.
- Terminal de accesibilidad hands-free: operación sin teclado para solicitar respuestas habladas en persa, con arranque y parada por voz.
- Base para futuros asistentes locales offline: reutilizar la combinación TinyASR + llama.cpp + sherpa-onnx como plantilla de arquitectura en proyectos que requieran TTS en persa con Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo: teléfono ARM64 con Android 8 o superior.
- Almacenamiento: APK de 65 MiB más unos 4 GB libres durante la configuración; el modelo IbnSina 3B Q8_0 ocupa 3,19 GB.
- VRAM/RAM de inferencia: no disponible; el modelo se ejecuta en CPU/móvil mediante llama.cpp.
- GPU recomendadas: no aplica; el diseño apunta a ejecución local en el propio dispositivo, no a servidores.
- Opciones de despliegue: APK Android de la propia app, con dependencias empaquetadas (llama.cpp b6500, sherpa-onnx v1.12.29, TinyASR, Silero VAD).
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en teléfono y el comportamiento del micrófono aún no se han probado en hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Dastyar for Android (gr8linux) | App Android + pipeline ASR/LLM/TTS | No disponible (LLM IbnSina 3B) | No disponible | No disponible | APK 65 MiB + descarga 3,19 GB | Asistente persa offline; build de prueba |
| IbnSina 3B | LLM GGUF | 3B (según el proyecto) | No disponible | No disponible | Hugging Face (ibnsina-llm/ibnsina-3b) | LLM subyacente usado por Dastyar |
| Alternativas de asistente offline en Android | Varían | Varían | Varían | Varían | Repositorios y tiendas | No disponible un comparable equivalente con pipeline persa completo |

## Limitaciones y advertencias

- Build de prueba firmado: el autor indica que el rendimiento en teléfono, el micrófono y la autonomía no se han validado en hardware; el pipeline nativo de voz solo se probó en Linux.
- El reconocimiento y las respuestas del modelo pueden ser imprecisos (advertencia explícita del autor).
- Un solo idioma por turno: las conversaciones conmezcla de persa e inglés no están soportadas.
- El primer uso requiere conexión a internet y unos 4 GB de espacio libre; sin la descarga de los pesos el asistente no funciona.
- La licencia no está indicada en la información disponible: conviene verificarla antes de uso comercial o redistribución.
- El modelo requiere descarga verificada por checksum; si se importa un GGUF Q8_0 alternativo, la responsabilidad de la integridad recae en el usuario.
- Modo de ahorro de batería limita respuestas y cierra la sesión tras un minuto de silencio, lo que puede cortar conversaciones largas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/gr8linux/Dastyar-Android
- APK Dastyar v1.1: https://huggingface.co/gr8linux/Dastyar-Android/resolve/main/Dastyar-v1.1.apk?download=true
- Modelo IbnSina 3B: https://huggingface.co/ibnsina-llm/ibnsina-3b
- TinyASR: https://github.com/dkaraush/tinyasr/tree/82df8aaa266baacd80f54f80459028dd24e55b31
- llama.cpp b6500: https://github.com/ggml-org/llama.cpp/tree/b6500
- sherpa-onnx v1.12.29: https://github.com/k2-fsa/sherpa-onnx/releases/tag/v1.12.29
- Voz Piper persa Amir: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
