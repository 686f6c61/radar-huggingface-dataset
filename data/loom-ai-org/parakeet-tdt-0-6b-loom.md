# loom-ai-org/parakeet-tdt-0.6b-loom

## Resumen

Parakeet-TDT 0.6B v3 en formato loom es una exportación del modelo de reconocimiento automático del habla (ASR) multilingüe de NVIDIA NeMo, empaquetado por loom-ai-org para su ejecución con el motor loom.cpp. No se trata de un modelo nuevo: los pesos son idénticos a los del modelo base `nvidia/parakeet-tdt-0.6b-v3`, pero se distribuyen como un único fichero GGUF autocontenido que incluye las topologías de grafo, el tokenizador y el script de control necesarios para la inferencia.

El modelo resuelve transcripción de voz a texto en 25 idiomas europeos, con 637,25 millones de parámetros y arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores RNN que predice de forma conjunta tokens y duraciones. Su relevancia actual radica en que permite desplegar un ASR multilingüe de calidad en entornos donde no se dispone del stack completo de NeMo, usando un runtime ligero basado en GGUF.

La exportación corre a cargo de loom-exporter y se ejecuta mediante la librería `loom-py-rt` (paquete `loom-py-rt` en PyPI), que ofrece una API de alto nivel `speech2text` con soporte de streaming. El repositorio ocupa 25,5 GB, lo que refleja que incluye múltiples precisiones y artefactos además del GGUF principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), familia Parakeet de NVIDIA NeMo |
| Parametros totales | 637.252.119 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye un GGUF; no se detallan variantes) |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk (25) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (`parakeet-tdt-0.6b.gguf`), empaquetado con loom-exporter |

## Arquitectura y entrenamiento

El modelo base es un transductor TDT de NVIDIA NeMo: un codificador acústico combinado con un predictor y un joint network que emiten simultáneamente el token y su duración, lo que reduce el número de pasos de decodificación frente a un transductor convencional y mejora el rendimiento en streaming. Los detalles concretos de composición del dataset, número de tokens de entrenamiento y si hubo ajuste por RLHF no están disponibles en la información proporcionada.

La contribución de esta ficha no es el entrenamiento sino el empaquetado: loom.cpp exporta el grafo, el tokenizador y un driver de inferencia dentro del propio GGUF, de modo que el modelo es autocontenido y no depende del framework original. El modelo decodifica en un único idioma por ejecución y no acepta un argumento `language=`; si se pasa, se ignora con un aviso. Tampoco emite tokens de marca temporal: `segments` devuelve un único tramo que cubre todo el audio y `result.timestamped` es `False`.

## Capacidades

- Transcripción de voz a texto multilingüe en 25 idiomas europeos (eslavos, bálticos, nórdicos, románicos, germánicos, griego y maltés).
- Inferencia en streaming: `model.speech2text.stream()` acepta audio por fragmentos y devuelve actualizaciones incrementales con el texto acumulado; `update.revised` indica si se ha reescrito texto previo.
- Entrada de audio mono en coma flotante a 16 kHz.
- API de alto nivel `speech2text.infer(audio, timestamps=True)` y acceso al driver subyacente mediante `model.infer(...)` y `model.driver_source`.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente ASR.
- No soporta visión ni audio más allá de la transcripción; no hay modo de razonamiento.
- No acepta selección de idioma en tiempo de inferencia.

## Casos de uso

- Subtitulado automático de vídeo multilingüe: el modelo transcribe audio de 25 idiomas europeos y permite generar pistas de subtítulos para contenido de plataformas educativas o corporativas sin depender del stack NeMo.
- Transcripción de reuniones en tiempo real: mediante `speech2text.stream()` se puede empujar audio de micrófono en bloques de un segundo y mostrar la transcripción conforme crece, con `revised` para corregir texto previo.
- Generación de actas y notas de voz: procesado por lotes de grabaciones mono a 16 kHz con `infer()`, adecuado para pipelines internos de documentación.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo de podcasts o grabaciones de atención al cliente para alimentar un motor de búsqueda textual.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o web que integren `loom-py-rt`.
- Preprocesado para pipelines de NLP: transcripción de entrevistas o encuestas de voz antes de pasarlas a un modelo de lenguaje para análisis de sentimiento o extracción de entidades.
- Despliegue en entornos sin GPU dedicada: al ser un GGUF de 0,6 B de parámetros, puede ejecutarse en CPU con el runtime de loom.cpp, lo que facilita prototipos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 637 M de parámetros, un GGUF en FP16 rondaría 1,3 GB y en cuantizaciones de 8 bits o 4 bits sería inferior a 1 GB, aunque el repositorio no detalla las variantes incluidas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con 2 GB o más de VRAM debería poder alojarlo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: `loom-py-rt` (PyPI) con el runtime loom.cpp; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-loom (esta ficha) | 637 M | no disponible | 25 europeos | cc-by-4.0 | GGUF (loom.cpp) |
| nvidia/parakeet-tdt-0.6b-v3 | 637 M (mismos pesos) | no disponible | 25 europeos | cc-by-4.0 | NeMo |
| Whisper large-v3 | no disponible en la información | no disponible | multilingüe amplio | no disponible en la información | safetensors, GGUF, etc. |

La comparación con Whisper u otros ASR no puede cuantificarse porque no se han proporcionado resultados de benchmarks ni especificaciones de esos modelos en la información disponible.

## Limitaciones y advertencias

- No emite marcas temporales: `result.timestamped` es `False` y `segments` devuelve un único tramo que cubre todo el audio; no debe interpretarse como una frontera elegida por el modelo.
- No acepta selección de idioma en inferencia; pasar `language=` genera un aviso y se ignora, por lo que la cobertura multilingüe depende del comportamiento interno del modelo.
- Es un modelo exclusivamente ASR: no razona, no genera código ni soporta tool calling; no debe emplearse para tareas de NLP generativo.
- Riesgo de alucinación en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; no hay datos publicados sobre tasas de error por idioma.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene revisar los términos del modelo base de NVIDIA y de los datasets de entrenamiento originales.
- El repositorio ocupa 25,5 GB, lo que sugiere artefactos adicionales no documentados; verificar el contenido antes de descargarlo completo.
- Dependencia de `loom-py-rt` y del ecosistema loom.cpp, con menos adopción que otros runtimes; la API puede cambiar entre versiones.
- Solo se ha validado con audio mono a 16 kHz en coma flotante; otras frecuencias o canales requieren remuestreo previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/parakeet-tdt-0.6b-loom
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
