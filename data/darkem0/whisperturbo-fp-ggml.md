# darkem0/whisperturbo-fp-ggml

## Resumen

WhisperTurbo-FP V48-MB es una conversión al formato GGML del modelo de reconocimiento automático del habla (ASR) WhisperTurbo-FP, desarrollado por el usuario darkem0. El modelo está orientado específicamente al turco (`language: tr`) y deriva de un ajuste fino del checkpoint base `darkem0/whisperturbo-fp`, que a su vez parte de la familia Whisper de OpenAI. Su propósito es ofrecer transcripción de voz en turco ejecutable localmente mediante `whisper.cpp`, lo que permite desplegarlo en entornos sin GPU dedicada o en dispositivos móviles.

La relevancia de esta ficha radica en que se trata de una exportación de formato, no de un modelo nuevo: la página de Hugging Face actúa como puntero a los binarios alojados en el repositorio canónico. La model card indica explícitamente que el paquete de exportación móvil contiene encoder, decoder con KV-cache fusionada, assets del tokenizador, metadatos de exportación y checksums, pero que la prueba de humo publicada corresponde a un único clip y no constituye una medición de WER ni un benchmark de dispositivo.

El modelo se publica bajo licencia Apache 2.0, con fecha de creación en diciembre de 2026 y sin descargas ni likes registrados en el momento de la consulta. No se dispone de datos públicos sobre arquitectura exacta, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR); detalles concretos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGML; variantes concretas no especificadas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-model.bin`), para whisper.cpp |

## Arquitectura y entrenamiento

El modelo base `darkem0/whisperturbo-fp` es un ajuste fino de la familia Whisper, una arquitectura encoder-decoder de tipo transformer diseñada para reconocimiento automático del habla. La exportación GGML conserva el encoder y un decoder con KV-cache fusionada, junto con los assets del tokenizador y metadatos de exportación. Esta estructura es la habitual en las builds de `whisper.cpp`, que requieren un único fichero binario con los pesos convertidos y el tokenizador embebido.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia conversión a GGML y la fusión de la KV-cache en el decoder para la exportación móvil. La model card advierte que la prueba de humo publicada se limita a un clip de muestra y no debe interpretarse como una evaluación de WER ni como un benchmark de rendimiento en teléfono.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco, con salida de transcripción de texto.
- Ejecución local mediante `whisper.cpp`, lo que permite inferencia en CPU y en dispositivos móviles.
- Exportación móvil con encoder, decoder con KV-cache fusionada y tokenizador incluidos en el paquete.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modo de razonamiento.
- Capacidad multilingüe limitada al turco según el campo `language: tr`; no se indica soporte para otros idiomas.

## Casos de uso

- Transcripción de audio en turco en entornos sin GPU: el formato GGML permite ejecutar el modelo con `whisper.cpp` en CPU, lo que resulta adecuado para servidores modestos o estaciones de trabajo sin acelerador dedicado.
- Aplicaciones móviles de dictado o notas de voz en turco: la exportación móvil incluye encoder, decoder con KV-cache fusionada y tokenizador, pensada para integrarse en apps que transcriben audio localmente sin enviar datos a la nube.
- Subtitulado offline de contenido en turco: el modelo puede procesar ficheros de audio y generar transcripciones que después se sincronizan como subtítulos en pipelines de postproducción.
- Procesamiento por lotes de grabaciones en turco: al ser un binario GGML ligero, se puede encadenar en scripts que transcriban carpetas completas de audio en entornos con recursos limitados.
- Integración en sistemas de atención al cliente con grabaciones en turco: el modelo puede transcribir llamadas o mensajes de voz para su posterior análisis o indexación, siempre que se valide el WER en el dominio concreto.
- Prototipado de asistentes de voz en turco: al ejecutarse localmente, facilita iterar sobre pipelines de ASR sin depender de APIs externas ni de conectividad.
- Investigación en ASR para turco: sirve como punto de partida reproducible para comparar ajustes finos o conversiones de formato frente al checkpoint canónico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la prueba de humo de un clip de muestra no constituye un resultado de WER ni un benchmark de teléfono.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una build GGML para `whisper.cpp`, la inferencia puede ejecutarse en CPU sin VRAM dedicada.
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la documentación.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el formato GGML está diseñado para ejecutarse en CPU y en hardware modesto.
- Opciones de despliegue: `whisper.cpp` (formato nativo GGML); otras herramientas como vLLM, Ollama o TGI no están documentadas para este formato.
- Latencia y throughput estimados: no disponibles; la model card advierte que la prueba de humo de un clip no es una medición de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WhisperTurbo-FP V48-MB (GGML) | no disponible | no disponible | turco | Apache 2.0 | GGML |
| Whisper base de OpenAI | no disponible en esta ficha | no disponible | multilingüe | MIT (según versión) | PyTorch / GGML |
| Whisper large-v3 de OpenAI | no disponible en esta ficha | no disponible | multilingüe | MIT (según versión) | PyTorch / GGML |

La comparación cuantitativa no está disponible porque la información proporcionada no incluye parámetros, contexto ni resultados de benchmarks de este modelo ni de las alternativas. La diferencia principal documentada es el enfoque exclusivo en turco y la exportación GGML para `whisper.cpp`.

## Limitaciones y advertencias

- La model card advierte que la prueba de humo publicada corresponde a un único clip y no es un resultado de WER ni un benchmark de dispositivo; no debe usarse como evidencia de calidad.
- El modelo está orientado únicamente al turco (`language: tr`); no se documenta soporte para otros idiomas.
- No se dispone de datos sobre sesgos, tasa de alucinación ni comportamiento en dominios específicos (ruido, acentos, jerga).
- La página de Hugging Face es un puntero a los binarios del repositorio canónico; los pesos y checksums se mantienen en `darkem0/whisperturbo-fp`, por lo que la integridad y actualización dependen de ese repositorio.
- Aunque la licencia es Apache 2.0, no se documentan restricciones adicionales ni condiciones de uso comercial más allá de las de dicha licencia.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp-ggml
- Repositorio canónico del checkpoint y benchmarks: https://huggingface.co/darkem0/whisperturbo-fp
- Ficheros GGML del repositorio canónico: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/ggml
