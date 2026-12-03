# KhanUmirzakoff/rubaistt-v2-medium-gguf

## Resumen

rubaistt-v2-medium-gguf es una conversión a formato GGUF del modelo de reconocimiento automático del habla islomov/rubaistt_v2_medium, un fine-tune de Whisper medium especializado en uzbeko. Lo publica el usuario KhanUmirzakoff y su propósito es permitir la inferencia con transcribe.cpp, el motor de transcripción ligero que utiliza la aplicación de dictado Shivir. No se trata de un modelo nuevo: los pesos, el entrenamiento y el crédito corresponden a los autores originales, y esta versión solo cambia el contenedor y la cuantización.

El modelo parte de la arquitectura encoder-decoder de Whisper medium, con 763.874.400 parámetros totales, y se distribuye cuantizado en Q8_0 en un único fichero de aproximadamente 831 MB. Está pensado para transcripción de audio en uzbeko y su relevancia actual radica en que ofrece una vía de despliegue local y ligera para una lengua con pocos recursos, sin necesidad de infraestructura de GPU de gran tamaño.

La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.874.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper medium: 30 s por segmento) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (rubaistt-v2-medium-Q8_0.gguf, 831.538.240 bytes) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de openai/whisper-medium, es decir, un transformer encoder-decoder con atención estándar diseñado para tareas de secuencia a secuencia sobre espectrogramas de audio. Los detalles concretos de entrenamiento del fine-tune original (número de horas de audio, composición del dataset, uso de RLHF o ajustes específicos) no están incluidos en la información proporcionada y deben consultarse en la model card de islomov/rubaistt_v2_medium.

La innovación de esta publicación es puramente de empaquetado: conversión de safetensors a GGUF mediante convert-whisper.py de transcribe.cpp y cuantización a Q8_0 con transcribe-quantize. Los ficheros tokenizer.json, preprocessor_config.json y generation_config.json que el fine-tune no incluía se tomaron de openai/whisper-medium. La model card advierte de que la decodificación debe forzar el idioma uzbeko (uz), porque la detección automática no es fiable, y de que conviene evitar los tokens de timestamp: en FLEURS uz dev, la decodificación con timestamps llegó a costar hasta 16 puntos de WER en algunos de estos fine-tunes.

## Capacidades

- Transcripción de voz a texto en uzbeko (automatic-speech-recognition).
- Procesamiento de audio en segmentos de hasta 30 segundos, propio de Whisper medium.
- Decodificación con idioma forzado a uz para evitar errores de detección.
- Ejecución local mediante transcribe.cpp, orientada a aplicaciones de dictado.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en uzbeko: integración en la aplicación Shivir para convertir voz en texto en tiempo real o diferido, aprovechando el motor transcribe.cpp y el tamaño reducido del fichero Q8_0.
- Transcripción de reuniones: procesar grabaciones por segmentos de 30 segundos y concatenar resultados, con el idioma fijado a uz para mantener la precisión.
- Subtitulado de contenido audiovisual en uzbeko: generar borradores de subtítulos que después se revisan manualmente, dado el riesgo de errores en nombres propios y cifras.
- Atención al cliente con voz: convertir llamadas o mensajes de voz en uzbeko a texto para su análisis posterior o enrutamiento, en despliegues locales sin dependencia de la nube.
- Archivado y búsqueda de audio: transcribir entrevistas o archivos sonoros para indexarlos y permitir búsquedas textuales en uzbeko.
- Investigación lingüística: obtener transcripciones de corpus orales en uzbeko para análisis fonético o léxico, con la advertencia de revisar manualmente los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia numérica es cualitativa: en FLEURS uz dev, la decodificación con tokens de timestamp llegó a degradar el WER hasta 16 puntos en algunos fine-tunes de esta familia, motivo por el que la model card recomienda desactivarlos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con Q8_0 y unos 764 M de parámetros, el fichero ocupa unos 831 MB, por lo que la huella en memoria es moderada.
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo es apto para GPU de consumo, aunque no se confirma compatibilidad concreta.
- Cabe en GPU de consumo: probablemente sí, al tratarse de un modelo de menos de 1 GB en Q8_0, aunque no hay validación publicada.
- Opciones de despliegue: transcribe.cpp (motor para el que se convirtió); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rubaistt-v2-medium-gguf | 763.874.400 | no disponible | uz | Apache-2.0 | GGUF Q8_0 |
| openai/whisper-medium | no disponible en la información | no disponible | multilingüe | Apache-2.0 | safetensors |
| islomov/rubaistt_v2_medium | no disponible en la información | no disponible | uz | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La detección automática de idioma no es fiable: es necesario forzar uz en la decodificación.
- El uso de tokens de timestamp puede degradar notablemente el WER (hasta 16 puntos en FLEURS uz dev según la model card).
- Es un modelo especializado en uzbeko; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y errores en nombres propios, cifras y audio con ruido, habitual en modelos ASR de este tamaño.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones de atribución correspondientes; conviene revisar la model card original para conocer los términos exactos.
- Es una conversión de terceros: para producción, conviene validar la equivalencia con el modelo original en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/KhanUmirzakoff/rubaistt-v2-medium-gguf
- Modelo base: https://huggingface.co/islomov/rubaistt_v2_medium
- Modelo original de Whisper medium: https://huggingface.co/openai/whisper-medium
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
