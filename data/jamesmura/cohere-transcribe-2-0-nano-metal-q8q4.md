# jamesmura/cohere-transcribe-2.0-nano-metal-q8q4

## Resumen

Cohere Transcribe 2.0 Nano (Metal q8 encoder / q4 decoder) es una exportación cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario jamesmura. El artefacto está empaquetado específicamente para ejecución local en Apple Silicon (iOS y macOS) mediante el backend Metal, con el codificador en 8 bits y el decodificador en 4 bits, lo que reduce el bundle a aproximadamente 458 MB.

El modelo resuelve el problema de la transcripción de voz multilingüe en dispositivos sin conexión a la nube. Al derivar del modelo base de CohereLabs y mantener la licencia Apache-2.0, ofrece una vía práctica para integrar ASR en aplicaciones nativas de Apple con requisitos de privacidad y latencia estrictos.

Su relevancia radica en la combinación de un modelo de 14 idiomas con un formato de pesos optimizado para el hardware de Apple, algo poco habitual en el ecosistema ASR, donde la mayoría de las exportaciones cuantizadas se orientan a GGUF/llama.cpp o a GPUs de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automático del habla; exportación encoder/decoder cuantizada para Metal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder 8 bits (i8 con escalas FP32); decoder 4 bits (q4 zero-copy pre-packed) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Bundle Metal (~458 MB), exportado con cohere-metal; no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano: no se especifica si emplea un transformer encoder-decoder clásico, un esquema híbrido o variantes con atención lineal. Lo que sí se documenta es el proceso de exportación: la herramienta cohere-metal (`tools/export.py`) genera un bundle para Metal con el codificador cuantizado a 8 bits (enteros i8 con escalas en FP32) y el decodificador a 4 bits con empaquetado previo zero-copy, además de la opción `--skip-alignment`.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación sobre estos puntos sería especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución totalmente local en Apple Silicon mediante Metal, sin dependencia de servicios en la nube.
- Inferencia en dispositivo (on-device) orientada a iOS y macOS, con un bundle de ~458 MB que facilita su empaquetado en aplicaciones.
- El pipeline declarado es `automatic-speech-recognition`; no se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.
- No se indica soporte de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en macOS: una aplicación de escritorio puede procesar audio localmente con el bundle Metal, evitando enviar grabaciones confidenciales a servidores externos y aprovechando los 14 idiomas para equipos internacionales.
- Subtitulado de vídeo en iOS: editores móviles pueden generar subtítulos en el dispositivo antes de subir el contenido, reduciendo costes de ancho de banda y cumpliendo requisitos de privacidad.
- Notas de voz dictadas en apps de productividad: integración del decodificador q4 para transcripción en tiempo casi real en iPhone, con un consumo de memoria contenido gracias al bundle de 458 MB.
- Asistentes de accesibilidad: conversión de voz a texto para personas con dificultades auditivas en tiempo real, funcionando sin conexión en entornos con conectividad limitada.
- Análisis de llamadas de atención al cliente en local: despliegue en estaciones de trabajo Mac para transcribir y auditar conversaciones sin exponer datos personales a terceros.
- Investigación lingüística de campo: grabación y transcripción de corpus multilingües en portátiles Apple durante trabajo de campo sin acceso a red, cubriendo idiomas como árabe, griego o vietnamita.
- Prototipado rápido de pipelines ASR: uso del bundle Metal para validar flujos de transcripción antes de escalar a infraestructura de servidor con el modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle ocupa ~458 MB, por lo que la memoria unificada necesaria en Apple Silicon será del orden de varios cientos de MB más el overhead del runtime Metal.
- GPU recomendadas: hardware Apple Silicon (familias M1, M2, M3, M4 y posteriores) con soporte Metal; no está pensado para GPUs NVIDIA o AMD.
- Cabe en cualquier Mac o dispositivo iOS con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: backend Metal mediante cohere-metal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-metal-q8q4 (esta ficha) | no disponible | no disponible | 14 | apache-2.0 | Bundle Metal q8/q4 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | apache-2.0 | no disponible en esta ficha |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingüe | licencia variable según variante | safetensors, GGUF, etc. |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a aspectos de licencia, idiomas y formato de despliegue.

## Limitaciones y advertencias

- La cuantización agresiva (encoder i8, decoder q4) puede degradar la precisión de transcripción frente al modelo base; no se han publicado métricas de calidad (WER) para esta exportación.
- El artefacto está atado al ecosistema Apple Metal; no es portable a otras plataformas sin reexportación.
- Riesgo de alucinación en pasajes de audio con ruido, solapamiento de hablantes o idiomas no cubiertos.
- Solo 14 idiomas soportados; no se documenta el rendimiento por idioma ni posibles sesgos dialectales.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base CohereLabs antes de uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se documentan límites de longitud de audio, segmentación ni comportamiento con muestras largas.

## Enlaces

- Hugging Face: https://huggingface.co/jamesmura/cohere-transcribe-2.0-nano-metal-q8q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta de exportación: https://github.com/BradleyFarquharson/cohere-metal
