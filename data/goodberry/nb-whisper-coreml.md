# goodberry/nb-whisper-coreml

## Resumen

`goodberry/nb-whisper-coreml` es una conversión a Core ML de un modelo de la familia Whisper, publicada por el usuario goodberry en Hugging Face bajo licencia Apache 2.0. Whisper es la arquitectura de reconocimiento automático del habla (ASR) de OpenAI, basada en un transformer encoder-decoder entrenado sobre audio etiquetado a gran escala; el sufijo "coreml" indica que los pesos se han empaquetado en el formato de Apple Core ML para ejecución optimizada en hardware Apple (Apple Silicon y Neural Engine).

El repositorio ocupa 2,2 GB, un tamaño coherente con pesos de Whisper en precisión reducida o en un tamaño intermedio (entre `small` y `medium`), aunque la model card no especifica la variante exacta ni el formato de cuantización. El pipeline declarado está vacío y no se listan idiomas soportados, por lo que no hay metadatos que confirmen la configuración concreta.

La relevancia de este tipo de publicación es práctica: permite ejecutar transcripción de voz local y sin conexión en macOS e iOS, aprovechando la aceleración nativa de Core ML, algo útil para aplicaciones de dictado, subtitulado o asistentes de voz que no pueden depender de servicios en la nube. Al no existir documentación técnica en la model card, los datos de arquitectura, entrenamiento y rendimiento deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), convertido a Core ML; variante concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s por defecto; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodel` / `.mlpackage`); no se confirma si incluye safetensors o GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el proceso de entrenamiento. Por la denominación del repositorio, se trata de un modelo Whisper de OpenAI convertido a Core ML, lo que implica una arquitectura transformer encoder-decoder con entrada de audio (espectrograma log-Mel) y salida de tokens de texto. Whisper se entrena originalmente con pares audio-transcripción multilingües y multitarea (transcripción, traducción, detección de idioma), pero el tamaño exacto, el número de tokens de entrenamiento y si hubo ajuste fino posterior no están disponibles en la información proporcionada.

Tampoco se indica la herramienta de conversión (por ejemplo, `coremltools`), el tipo de precisión numérica (FP16, INT8, paletización) ni si se ha aplicado alguna optimización específica como cuantización de pesos o fusión de operaciones. Cualquier afirmación sobre estas características sería especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) orientado a ejecución local en dispositivos Apple, según se deduce del formato Core ML.
- Transcripción de audio a texto; no se confirma si conserva las capacidades multitarea originales de Whisper (traducción, detección de idioma, marcas de tiempo).
- Idiomas soportados: no disponibles en los metadatos.
- Soporte de tool calling, function calling o agentes: no disponible y no esperable en un modelo ASR.
- Capacidades multimodales más allá del audio: no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Dictado en aplicaciones macOS e iOS: el modelo puede integrarse mediante Core ML para convertir voz en texto sin conexión, aprovechando el Neural Engine y evitando enviar audio a servidores externos.
- Subtitulado local de vídeo o reuniones: transcripción de pistas de audio en el propio dispositivo, útil para privacidad y para escenarios sin conectividad.
- Asistentes de voz embebidos: alimentar un pipeline de comandos por voz en apps nativas de Apple, donde la latencia de inferencia local es crítica.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones de escritorio o móviles.
- Procesado por lotes de grabaciones en un Mac: transcripción de archivos de audio almacenados localmente sin coste por API.
- Prototipado de pipelines ASR en Swift: validación de la integración Core ML antes de decidir una variante mayor o menor de Whisper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible; el repositorio pesa 2,2 GB, por lo que se necesita al menos ese espacio en disco y una cantidad de memoria comparable para cargar los pesos, aunque la model card no lo confirma.
- GPU recomendadas: hardware Apple con soporte Core ML (Apple Silicon M1/M2/M3/M4 y Neural Engine); no hay datos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: orientado a Apple Silicon; no se indica soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Core ML / Core ML Tools en macOS e iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodberry/nb-whisper-coreml | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Whisper oficial de OpenAI (variantes small/medium/large) | 244M / 769M / 1550M | ventanas de audio de 30 s | benchmarks públicos de WER en diversos idiomas | MIT (código) / pesos con licencia propia | Hugging Face, OpenAI |
| whisper.cpp (ggerganov) | mismas variantes que Whisper | ventanas de 30 s | equivalente a Whisper en GGUF | MIT | GitHub |
| faster-whisper (SYSTRAN) | mismas variantes que Whisper | ventanas de 30 s | equivalente con CTranslate2 | MIT | GitHub / Hugging Face |

La comparación con las variantes oficiales de Whisper es cualitativa: este repositorio es una conversión de formato, no un modelo nuevo, y no publica métricas propias. Los datos de parámetros y contexto de las alternativas corresponden a las variantes conocidas de Whisper y no a mediciones de este repositorio.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay información sobre variante de Whisper, cuantización, idiomas ni métricas, lo que dificulta evaluar su idoneidad en producción.
- Al ser una conversión de terceros, no hay garantía de que el proceso de conversión a Core ML preserve la precisión del modelo original.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o voces superpuestas; no hay datos específicos para esta conversión.
- Sesgos heredados del modelo base de Whisper (variación de WER según idioma, acento y dominio), no documentados aquí.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los pesos originales de Whisper si la conversión los redistribuye.
- Con 0 descargas y 0 likes, el repositorio no tiene validación comunitaria; se recomienda probarlo en un entorno controlado antes de adoptarlo.
- No se indica compatibilidad con versiones concretas de macOS/iOS ni con herramientas de conversión, lo que puede afectar al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/goodberry/nb-whisper-coreml
- Whisper (OpenAI, repositorio oficial): https://github.com/openai/whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Core ML Tools (Apple): https://github.com/apple/coremltools
