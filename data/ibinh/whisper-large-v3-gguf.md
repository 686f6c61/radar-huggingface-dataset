# iBinh/whisper-large-v3-GGUF

## Resumen

`iBinh/whisper-large-v3-GGUF` es una conversión a formato GGUF/GGML del modelo de reconocimiento automático del habla `openai/whisper-large-v3`, publicada por el usuario iBinh para su uso con la librería whisper.cpp. Se trata de una réplica (mirror) empaquetada en precisión f16, con un tamaño de repositorio de 3,1 GB, destinada a la ejecución local de transcripción de audio sin necesidad de GPU dedicada. El autor indica explícitamente que no ha entrenado ni comprimido el modelo: los ficheros proceden de repositorios públicos de Hugging Face y se emplean internamente en un bot denominado FEIT.

El modelo subyacente, Whisper large-v3, es un transformer encoder-decoder de OpenAI orientado a transcripción y traducción de voz, con soporte multilingüe amplio y una ventana de audio de 30 segundos por segmento. La relevancia de esta publicación concreta reside en su formato: al estar en GGUF f16, puede cargarse en whisper.cpp, Ollama u otras herramientas compatibles con GGML, lo que facilita el despliegue en entornos con CPU o con GPUs de consumo moderado.

La ficha se basa en los metadatos y la model card disponibles en el repositorio; no se han encontrado resultados de benchmarks ni detalles adicionales de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | Aproximadamente 1.550 millones (modelo base original; no confirmado en la informacion del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | f16 (forma parte del nombre del repositorio y de los tags) |
| Idiomas soportados | No disponible en los metadatos del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF / GGML (libreria whisper.cpp) |

## Arquitectura y entrenamiento

El modelo base es `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para tareas de speech-to-text y traducción de voz. Esta publicación no modifica la arquitectura: se limita a convertir los pesos al formato GGML/GGUF en precisión f16 para su carga con whisper.cpp. El autor declara que no ha entrenado ni comprimido el modelo; los pesos provienen de repositorios públicos.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, procesos de RLHF/DPO ni otras innovaciones técnicas en la información proporcionada. Para esos detalles habría que consultar la documentación del modelo base `openai/whisper-large-v3`.

## Capacidades

- Reconocimiento automático del habla (automatic-speech-recognition): transcripción de audio a texto.
- Ejecución local mediante la librería whisper.cpp en formato GGUF/GGML.
- Uso en precisión f16, apto para entornos con memoria suficiente para ~3 GB de pesos.
- Compatibilidad con herramientas de la familia GGML (whisper.cpp, y posiblemente Ollama según su soporte de whisper).
- Capacidades multilingües: los tags no detallan idiomas y los metadatos indican "no disponibles"; el modelo base Whisper large-v3 es multilingüe, pero los idiomas concretos de esta conversión no se documentan aquí.
- No se describen capacidades adicionales como vision, audio-visual, tool calling ni agentes.

## Casos de uso

- Transcripción local de reuniones y entrevistas: cargando el fichero GGUF en whisper.cpp, se pueden transcribir notas de voz o grabaciones sin enviar audio a servicios en la nube, útil en entornos con requisitos de privacidad.
- Subtitulado de vídeo en pipelines offline: integrar el modelo en scripts que generen ficheros SRT/VTT a partir de pistas de audio.
- Atención al cliente con grabaciones: transcribir llamadas o mensajes de voz para su posterior análisis o búsqueda en un sistema de ticketing.
- Bots de语音 a texto integrados en aplicaciones de mensajería (el propio autor indica uso en un bot, FEIT Bot): transcripción de mensajes de voz recibidos por un bot antes de procesarlos con un LLM.
- Análisis de contenido en research: generación de corpus transcriptos para estudios lingüísticos o de accesibilidad, ejecutándose en CPU o GPU de gama media.
- Despliegue en dispositivos con recursos limitados: al usar f16 GGUF y ser ejecutable con whisper.cpp, permite transcripción en máquinas sin GPUs dedicadas o con VRAM reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB para los pesos en f16 (el repo ocupa 3,1 GB), más overhead de runtime; no se proporcionan cifras oficiales de memoria total requerida.
- GPU recomendadas: no disponibles en la documentación; por el formato GGUF/whisper.cpp suele ser viable en GPUs de consumo con al menos ~4 GB de VRAM, aunque no está confirmado por el autor.
- Cabida en GPU de consumo: probablemente sí en modelos con 4-8 GB de VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: whisper.cpp (librería declarada), herramientas compatibles con GGML/GGUF; Ollama es una posibilidad según su soporte de modelos whisper, pero no se cita en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iBinh/whisper-large-v3-GGUF` | ~1,55B (base) | No disponible | GGUF/GGML f16 | Apache-2.0 | Hugging Face (repo del autor) |
| `openai/whisper-large-v3` | ~1,55B | No disponible | safetensors / PyTorch | Apache-2.0 | Hugging Face (repo oficial) |
| Otras conversiones GGUF de whisper-large-v3 | No disponible | No disponible | GGUF/GGML | Apache-2.0 | Hugging Face (varios autores) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una réplica no oficial del modelo original; la calidad de la conversión a GGUF no está verificada por el autor más allá de su uso interno en un bot.
- No hay información sobre idiomas soportados en los metadatos, aunque el modelo base sea multilingüe; conviene validar el comportamiento en el idioma objetivo antes de usarlo en producción.
- No se han publicado benchmarks en el repositorio; cualquier evaluación de precisión debe realizarse por el usuario.
- El propio autor declara que no ha entrenado ni comprimido el modelo y que los pesos proceden de repositorios públicos: la trazabilidad de la conversión no está garantizada.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE incluido y las condiciones del modelo base.
- Riesgo de alucinación típico de modelos ASR: posible introducción de texto inexistente en segmentos con ruido o silencio; no está cuantificado en esta ficha.
- No se dispone de detalles sobre cuantizaciones adicionales (q4, q5, q8) en este repositorio concreto.

## Enlaces

- Hugging Face: https://huggingface.co/iBinh/whisper-large-v3-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3
