# Allinsama/handy-computer__silero-vad-v6.2-gguf

## Resumen

`Allinsama/handy-computer__silero-vad-v6.2-gguf` es una conversión a formato GGUF del detector de actividad de voz (VAD) Silero VAD v6.2, publicada por el usuario Allinsama a partir del trabajo del equipo Silero (snakers4). El modelo original está portado desde el commit `5cd7945` de `snakers4/silero-vad` (fijado el 2026-10-09) y validado frente a la referencia silero-vad 6.2.3 en TorchScript (CPU, F32) con el commit `2674b95d` de transcribe.cpp (2026-10-10).

No es un modelo de transcripción ni un modelo de lenguaje: su función es clasificar audio en tramos de voz y no voz, produciendo probabilidades de habla por frame (en modo offline o streaming) y segmentos de voz offline. Su relevancia radica en que permite integrar VAD ligero (309.633 parámetros, fichero de 1 MB en F32) en pipelines de transcripción con `transcribe.cpp` sin depender de PyTorch en tiempo de ejecución.

La ficha se publica en el Hub con 0 descargas y 0 likes, un tamaño de repo de 0.0 GB y licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para clasificacion de audio frame a frame; detalles de capas no incluidos en la informacion proporcionada) |
| Parametros totales | 309.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por frames; ventana de segmentacion no especificada) |
| Tipos de cuantizacion | F32 (unica cuantizacion publicada, ~1 MB) |
| Idiomas soportados | no disponible (deteccion de voz independiente de idioma; el modelo no realiza transcripcion) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del detector: solo indica que se trata de una conversión GGUF del modelo Silero VAD v6.2 y que el rol VAD de transcribe.cpp produce probabilidades de habla por frame (offline o streaming) y segmentos de voz offline. El número de parámetros reportado por los metadatos del Hub es de 309.633, y el único artefacto publicado es un GGUF en F32 de aproximadamente 1 MB.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o horas de audio empleadas, ni sobre si se aplicó ajuste fino con refuerzo o preferencias. La validación documentada consiste en la comparación contra la referencia TorchScript del upstream (silero-vad 6.2.3, CPU, F32), y la model card fija el backend CPU como referencia de fidelidad. El repositorio incluye un fichero `NOTICE` que registra cómo se derivaron los ficheros del modelo original.

## Capacidades

- Detección de actividad de voz (VAD) por frame, con probabilidades de habla en modo offline y en modo streaming.
- Generación de segmentos de voz offline mediante la API `transcribe_vad_run`.
- Procesamiento en vivo con `transcribe_vad_stream_feed` a través de la API C de transcribe.cpp (`include/transcribe/vad.h`).
- Compatibilidad con el CLI de transcribe.cpp (`transcribe-cli -m silero-vad-v6.2-F32.gguf input.wav`) sobre WAV mono a la frecuencia de muestreo del modelo.
- No realiza transcripción, traducción ni detección de idioma: la propia model card marca `translate: false` y `lang_detect: false`.
- No proporciona marcas de tiempo (`timestamps: none`).
- No soporta tool calling, razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Segmentación previa a transcripción: ejecutar el VAD sobre un WAV mono para obtener segmentos de voz offline y pasarlos después a un modelo ASR, reduciendo el audio a procesar y evitando transcribir silencios o ruido de fondo.
- Detección de voz en tiempo real: usar `transcribe_vad_stream_feed` para obtener probabilidades por frame en una aplicación de captura de micrófono, activando la grabación o el reconocimiento solo cuando hay habla.
- Filtrado de audio en pipelines de datos: descartar ficheros o tramos sin voz en un corpus antes de enviarlos a un motor de transcripción, con el coste reducido de un modelo de ~309.633 parámetros.
- Integración en herramientas de subtitulado: combinar los segmentos de voz con un ASR para alinear cortes de subtítulos en grabaciones largas, dado que el VAD aísla las regiones con habla.
- Despliegue en entornos sin GPU: el backend CPU es el predeterminado y la ficha declara un RTF (rtf_m4, CPU) de 1630.87, lo que permite ejecutar la detección en servidores modestos o dispositivos embebidos.
- Evaluación y sustitución de dependencias: transcribe.cpp también carga los ficheros `ggml-silero-v5.1.2.bin` y `v6.2.0.bin` de whisper.cpp, por lo que este GGUF sirve para validar la ruta nativa de transcribe.cpp frente a esa alternativa.
- Detección de actividad de voz en herramientas de voz a texto con streaming: el soporte `streaming: true` permite alimentar el detector con audio incremental y decidir cuándo abrir o cerrar un turno de conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta un dato de rendimiento declarado en los metadatos: `transcribe_cpp.rtf_m4.cpu: 1630.87`. No se especifica la métrica exacta ni el hardware sobre el que se midió, por lo que no se puede comparar de forma fiable con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU y el fichero F32 ocupa aproximadamente 1 MB, por lo que su huella en memoria es mínima.
- GPU recomendadas: no disponible; la model card indica que CPU es el backend por defecto para fidelidad de referencia. Cualquier GPU que soporte transcribe.cpp podría usarse, pero no se documentan requisitos.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración, dado el tamaño de 309.633 parámetros.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y API C con `transcribe_vad_run` y `transcribe_vad_stream_feed`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; el único dato es el RTF declarado de 1630.87 en CPU (`rtf_m4`), sin definición de la métrica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silero-vad-v6.2 GGUF (este) | 309.633 | no aplica (audio por frames) | RTF CPU declarado 1630.87 (metrica rtf_m4) | MIT | GGUF en Hugging Face, integrado en transcribe.cpp |
| silero-vad 6.2.3 upstream (snakers4) | no disponible en la informacion | no aplica | referencia TorchScript CPU F32 usada para validar la conversion | MIT | Repositorio y releases del proyecto Silero |
| ggml-silero-v5.1.2.bin (whisper.cpp) | no disponible | no aplica | no disponible | no disponible | Compatible con transcribe.cpp y whisper.cpp |
| ggml-silero-v6.2.0.bin (whisper.cpp) | no disponible | no aplica | no disponible | no disponible | Compatible con transcribe.cpp y whisper.cpp |

## Limitaciones y advertencias

- No es un modelo de transcripción: produce probabilidades de voz y segmentos, no texto. No incluye detección de idioma ni traducción.
- No genera marcas de tiempo (`timestamps: none`), lo que limita su uso directo en tareas de alineación temporal fina.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un clasificador de audio, el riesgo relevante es de falsos positivos y falsos negativos en la detección de voz, sin tasas documentadas.
- Rendimiento dependiente del backend: la model card establece CPU como referencia de fidelidad; el comportamiento en otras rutas o backends no está validado en la documentación.
- Requisito de entrada: el ejemplo de uso indica un WAV mono a la frecuencia de muestreo del modelo; no se indica gestión automática de remuestreo.
- Licencia MIT heredada del modelo base: permite uso comercial, pero es necesario conservar el texto de la licencia y el `NOTICE` del repositorio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de uso en producción y la validación documentada se limita a la comparación con la referencia del upstream.
- El nombre del repositorio (`Allinsama/handy-computer__silero-vad-v6.2-gguf`) difiere del origen citado en la model card (`handy-computer/silero-vad-v6.2-gguf`); conviene verificar la procedencia de los artefactos antes de desplegarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Allinsama/handy-computer__silero-vad-v6.2-gguf
- Descarga del GGUF F32 (enlace citado en la model card): https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/resolve/main/silero-vad-v6.2-F32.gguf
- Repositorio del modelo base Silero VAD: https://github.com/snakers4/silero-vad
- Commit upstream referenciado: https://github.com/snakers4/silero-vad/commit/5cd7945
- Proyecto transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de transcribe.cpp usado para la validación: https://github.com/handy-computer/transcribe.cpp/tree/2674b95d
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/silero-vad-v6.2.md
- Guía de uso de VAD en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/vad.md
- Fichero LICENSE del repositorio: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/blob/main/LICENSE
- Fichero NOTICE del repositorio: https://huggingface.co/handy-computer/silero-vad-v6.2-gguf/blob/main/NOTICE
