# layhaktann/PISETH-SREYMOM-V2

## Resumen

PISETH-SREYMOM-V2 es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS de Coqui, publicado por el usuario layhaktann en Hugging Face. Se trata de un modelo offline con dos voces diferenciadas por identificador de hablante: Piseth (`km-KH-PisethNeural`) y Sreymom (`km-KH-SreymomNeural`), diseñado principalemente para khmer con soporte opcional de inglés según la exportación del checkpoint.

El paquete incluye los archivos `model.pth`, `config.json`, `info.json` y un motor de integración en Python (`tts_local.py`, `khnorm.py`) junto con manifiestos de exportación y utilidades de empaquetado. El objetivo es ofrecer una alternativa local y sin conexión a motores TTS en la nube como Edge TTS, reutilizando sus mismos identificadores de voz para facilitar la integración en aplicaciones existentes.

El modelo genera audio mono a 22.050 Hz y se distribuye en un repositorio de 0,2 GB. Su relevancia radica en cubrir el hueco de TTS offline para khmer con voces emparejadas y una API asíncrona con batching, aunque la licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`) |
| Idiomas soportados | km (khmer), en (inglés, según exportación) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pth`), con `config.json` e `info.json` |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Voces | 2 (`piseth`, `sreymom`) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS de Coqui TTS, un sistema end-to-end de texto a onda basado en un codificador de texto, un prior normalizador de flujo y un decodificador de audio (HiFi-GAN en las implementaciones habituales de VITS). El modelo es multi-hablante: un único conjunto de pesos sirve las dos voces identificadas por identificador de hablante.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no aplicable en TTS típicamente). Se menciona un proceso de entrenamiento con checkpoint de mejor pérdida de validación (`best_model.pth`) y checkpoints adicionales, gestionados por `EXPORT.bat`. Existe además una versión bilingüe (km + en) y una versión solo para khmer, controladas por el vocabulario del checkpoint exportado y verificables en `manifest.json`. El modelo es de base grafémica, por lo que nombres o palabras poco frecuentes pueden requerir transcripción fonética manual en khmer.

## Capacidades

- Síntesis de voz offline en khmer con dos voces (Piseth y Sreymom).
- Soporte opcional de inglés en checkpoints bilingües; los checkpoints solo-khmer lanzan `NoSpeakableText` ante texto en latín.
- Normalización de dígitos y símbolos numéricos khmer a palabras en khmer; en exportaciones bilingües se conservan dígitos y texto latino.
- API asíncrona (`synth_async`) con cola de peticiones y batching automático en GPU NVIDIA (hasta 8 por defecto, con reducción ante OOM).
- API síncrona bloqueante (`synth`) para integración directa.
- Salida en WAV a frecuencia nativa o MP3 mediante `ffmpeg`.
- Control de `rate`, `pitch` y `volume` (porcentaje o valores numéricos), con dependencia de `ffmpeg` para cambios de tono y volumen.
- Compatibilidad con los identificadores de voz de Edge TTS para facilitar el cambio de motor.

## Casos de uso

- Doblaje y traducción audiovisual: la API asíncrona con batching permite encolar líneas de guión y obtener duración por línea para alinear subtítulos y pistas de voz, con dos voces asignables a personajes distintos.
- Lectura de textos en aplicaciones khmer offline: integrable en apps de lectura o accesibilidad sin conexión, cargando el modelo una vez al inicio y reutilizando `LocalTTS` para cada línea.
- Sistemas de atención al cliente en khmer: respuestas de voz pregrabadas o generadas dinámicamente, con control de velocidad y volumen para ajustarse a guiones y perfiles de usuario.
- Pipelines de generación de audio para contenido educativo: creación de narraciones para cursos o lecciones en khmer con dos voces alternables para separar narrador y diálogo.
- Integración en aplicaciones que ya usan Edge TTS: sustitución del motor remoto por este motor local reutilizando los identificadores `km-KH-PisethNeural` y `km-KH-SreymomNeural` mediante un adaptador que invoque `synth_async`.
- Prototipado y evaluación en entornos de desarrollo sin GPU: inferencia en CPU con batch 1 y exportación rápida vía `EXPORT.bat` para validar el modelo antes de desplegar.
- Generación de avisos o mensajes de voz en sistemas embebidos o locales con recursos limitados: auge de voces offline en khmer con audio a 22 kHz y control de parámetros de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y el modelo es de tamaño reducido por su arquitectura VITS, pero no se especifica cuantización ni huella en VRAM.
- GPU recomendadas: la model card menciona explícitamente el uso de una NVIDIA RTX 2070 compartida con Whisper y Demucs, recomendando `max_batch=4` inicialmente y hasta 8 si queda memoria disponible.
- Uso en CPU: soportado mediante `device="cpu"`, con batch 1 e inferencia serial.
- Cabida en GPU de consumo: no hay datos concretos de VRAM mínima; el ejemplo de RTX 2070 sugiere que funciona en GPU de gama media, pero no se confirma.
- Opciones de despliegue: inferencia vía PyTorch y `tts_local.py`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Requisitos de software: Python 3.11 probado, `torch` y `torchaudio` compatibles con el host, `torchcodec` obligatorio si se usa PyTorch 2.9 o superior, `ffmpeg` para MP3 y cambios de tono/volumen.
- Latencia y throughput estimados: no disponibles; la model card indica batching hasta 8 en GPU con reducción automática ante CUDA out-of-memory.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones de modelos alternativos en la información disponible para realizar una comparativa rigurosa. Alternativas de la misma categoría son los modelos VITS multi-hablante de Coqui y los motores TTS comerciales tipo Edge TTS, pero no se dispone de sus cifras en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PISETH-SREYMOM-V2 | no disponible | no aplica | no disponible | Hugging Face (repo de 0,2 GB) |
| Alternativas VITS multi-hablante | no disponible | no aplica | no disponible | no disponible |
| Edge TTS (referencia de IDs de voz) | no disponible | no aplica | propietaria | servicio en la nube |

## Limitaciones y advertencias

- Licencia no indicada: no se puede confirmar si se permite uso comercial; hay que contactar con el autor o revisar el repositorio antes de producción.
- Riesgo de alucinación en TTS: no aplica en el sentido de generación de texto, pero el modelo es grafémico y puede pronunciar de forma incorrecta nombres propios, palabras raras o grafías poco habituales en khmer.
- El soporte de inglés depende del checkpoint exportado; un export solo-khmer rechaza texto latino mediante `NoSpeakableText`.
- No apto para texto en latín si la exportación es solo khmer.
- La calidad del audio depende de los datos y pasos de entrenamiento; no se incluyen clips de entrenamiento ni estado del optimizador en el paquete.
- El motor no se autoconfigura en otras aplicaciones: requiere un adaptador manual para sustituir Edge TTS u otro motor.
- En aplicaciones que reemplacen PyTorch, riesgo de romper otros modelos del proyecto; se recomienda entorno virtual separado.
- Sin garantía de compatibilidad con cualquier build de PyTorch del host, aunque `EXPORT.bat` valida el paquete en el entorno de exportación.
- El batching máximo de 8 es un valor por defecto no garantizado para cargas compartidas de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/layhaktann/PISETH-SREYMOM-V2
- Modelo relacionado de Coqui TTS (arquitectura VITS): no disponible en la información proporcionada.
- Repositorio de código del motor `tts_local.py` / `khnorm.py`: incluido en el propio repositorio de Hugging Face.
- Documentación de descarga con Hub CLI (`hf download`): incluida en la model card.
- No se han encontrado papers, blogs, demos ni repos externos en la información proporcionada.
