# akabhinav32/thewhisper-large-v3-turbo-ggml-q5_0

## Resumen

TheWhisper Large V3 Turbo GGML Q5_0 es una conversión cuantizada e independiente del checkpoint TheStageAI/thewhisper-large-v3-turbo, distribuida en formato GGML para su uso con whisper.cpp en inferencia local. El modelo base es un ajuste fino de OpenAI Whisper Large V3 Turbo, un modelo de reconocimiento automático del habla (ASR) de arquitectura encoder-decoder transformer orientado a transcripción multilingüe. Esta derivación ha sido producida por el usuario akabhinav32 mediante la herramienta oficial de conversión de whisper.cpp y la cuantización Q5_0.

La relevancia de esta ficha radica en que ofrece un artefacto compacto (0,6 GB) para transcripción en entornos sin GPU de gama alta, ejecutable en CPU y en hardware de consumo mediante whisper.cpp. La conversión preserva el vocabulario revisado del checkpoint original (582 entradas BPE revisadas) y los 587 tensores mapeados, pero introduce pérdida numérica por la cuantización Q5_0, por lo que no es equivalente bit a bit al modelo FP32 original.

No se trata de una publicación oficial de TheStage AI y no implica su respaldo. La licencia es CC BY 4.0, heredada del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (familia Whisper Large V3 Turbo) |
| Parametros totales | no disponible (el tamaño del artefacto cuantizado es de 574.040.862 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Q5_0 (GGML); checkpoint intermedio F16 |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); lista concreta no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGML (archivo `thewhisper-turbo-q5_0.ggml`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Whisper Large V3 Turbo de OpenAI, consistente en un encoder de audio y un decoder de texto basados en transformer, con el objetivo de traducir espectrogramas mel en secuencias de tokens BPE. El checkpoint fuente es un ajuste fino de TheStage AI sobre la revisión `6990767a4b1c15bd7d3a77ba6953236bc8acdb1d`, que conserva un vocabulario revisado con 582 entradas BPE modificadas respecto al original.

La conversión se realizó a partir de los pesos safetensors públicos mediante el inventario de tensores validado y los filtros mel comunes de la referencia fijada de whisper.cpp (revisión `96ec4d9823e9d0211944172da35f9f29134af990`). Se comprobaron 1.609 identificadores especiales/añadidos compatibles y 587 tensores mapeados; ningún tensor de peso de la referencia original fue reutilizado. El checkpoint F16 resultante se cuantizó con Q5_0, un proceso con pérdida que debe asumirse como tal. No se dispone de información sobre el corpus de entrenamiento del modelo base, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en múltiples idiomas, con identificación automática del idioma.
- Transcripción en el idioma hablado (no traducción); el autor recomienda usar esta modalidad cuando se quiera preservar la lengua original.
- Compatibilidad con whisper.cpp para ejecución local en CPU y en GPUs de consumo.
- Modelo compatible con cuantización Q5_0, lo que reduce el tamaño en disco a ~574 MB.
- No es un modelo de diarización de hablantes.
- No incluye capacidades de visión, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el archivo GGML se carga en whisper.cpp y se procesa audio de 30 s por ventana, útil para equipos que requieren privacidad y no quieren enviar grabaciones a servicios externos.
- Subtitulado de vídeo en idiomas múltiples: el modelo realiza identificación automática de idioma y transcripción, integrable en pipelines de postproducción en máquinas sin GPU dedicada.
- Procesamiento por lotes de grabaciones de atención al cliente: con cuantización Q5_0 cabe en CPU multinúcleo y permite transcribir cientos de horas sin infraestructura cloud.
- Investigación en ASR: sirve como punto de partida reproducible (hashes y provenance.json publicados) para comparar efectos de la cuantización sobre la precisión del reconocimiento.
- Transcripción en dispositivos con recursos limitados: el tamaño de ~0,6 GB hace viable su uso en portátiles y mini-PCs, aunque el autor no garantiza compatibilidad con móvil ni navegador.
- Generación de corpus de texto a partir de audio para entrenamiento de modelos downstream: se recomienda combinar con un detector VAD (por ejemplo, Silero 6.2.0 GGML) para filtrar silencios y evitar alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del artefacto: 574.040.862 bytes (~548 MiB), lo que permite cargarlo en memoria RAM modesta.
- Inferencia en CPU: viable gracias a whisper.cpp; el autor no proporciona cifras de latencia ni throughput.
- GPU de consumo: el formato GGML con Q5_0 puede ejecutarse en GPUs de gama media y en Apple Silicon mediante Metal en whisper.cpp; no se especifican modelos concretos.
- GPU de datacenter (A100, H100): no aplica como requisito; el modelo es lo bastante pequeño para ejecutarse en hardware mucho menor.
- Opciones de despliegue: whisper.cpp (revisión probada `96ec4d9823e9d0211944172da35f9f29134af990`), con posible integración en herramientas que consumen GGML como Ollama-style wrappers o scripts propios. No se menciona soporte para vLLM ni TGI.
- Verificación previa: comprobar el SHA-256 `fee6d43e3197c50f5561dd01fac580cf4636f22da77139cdfdc3abffa27d89d3` antes de cargar el archivo.
- Latencia y throughput: no disponibles; el autor indica que varían sustancialmente según idioma, audio y hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TheWhisper Large V3 Turbo GGML Q5_0 (este) | no disponible (0,6 GB en disco) | 30 s de audio por ventana | CC BY 4.0 | GGML | Derivación no oficial cuantizada |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | 30 s de audio por ventana | CC BY 4.0 | safetensors | Checkpoint fuente oficial |
| openai/whisper-large-v3-turbo | 809 M (según documentación pública de OpenAI) | 30 s de audio por ventana | MIT (según licencia original de OpenAI) | safetensors | Modelo original de OpenAI |
| whisper.cpp reference (ggml-large-v3-turbo) | ~809 M | 30 s de audio por ventana | MIT | GGML | Conversión oficial del modelo OpenAI |

Los datos de parámetros de los modelos fuente no se incluyen en la información proporcionada y se indican como referencia general de la familia Whisper; verifique en las fichas oficiales.

## Limitaciones y advertencias

- Cuantización con pérdida: el artefacto Q5_0 no es numéricamente idéntico al modelo FP32 original y puede degradar la precisión en idiomas o dominios difíciles.
- Alucinaciones sobre silencio o ruido: el autor recomienda explícitamente usar un detector VAD (por ejemplo, Silero 6.2.0 GGML) como puerta de voz separada.
- Code-switching: puede omitir o reconocer erróneamente frases con cambio de idioma.
- No es un modelo de diarización de hablantes; no identifica quién habla.
- Traducción: el autor recomienda usar el modo de transcripción y no el de traducción cuando se quiera preservar el idioma original.
- Sin garantías de precisión, aceleración por hardware, tiempo real ni compatibilidad con móvil o navegador.
- Advertencia de uso: no utilizar transcripciones sin revisión para decisiones críticas o de seguridad.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que mantener los avisos de atribución a TheStage AI y OpenAI.
- Es una derivación independiente y no oficial; no cuenta con respaldo de TheStage AI.
- Idiomas soportados: la etiqueta indica multilingüe, pero no se ofrece la lista concreta de idiomas ni métricas por idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akabhinav32/thewhisper-large-v3-turbo-ggml-q5_0
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Revisión fijada del modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo/tree/6990767a4b1c15bd7d3a77ba6953236bc8acdb1d
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- VAD opcional Silero 6.2.0 GGML: https://huggingface.co/ggml-org/whisper-vad/resolve/c5c26827b67dfd053856f92e824e14fdcc123daf/ggml-silero-v6.2.0.bin
