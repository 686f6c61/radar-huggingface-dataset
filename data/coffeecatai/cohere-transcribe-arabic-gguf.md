# coffeecatai/cohere-transcribe-arabic-gguf

## Resumen

Cohere Transcribe Arabic GGUF es una conversión al formato GGUF del modelo CohereLabs/cohere-transcribe-arabic-07-2026, un sistema de reconocimiento automático del habla (ASR) especializado en árabe y publicado originalmente por Cohere Labs. Esta versión, mantenida por el usuario coffeecatai, no introduce cambios en los pesos ni en el entrenamiento: se limita a empaquetar el modelo base en cuantizaciones GGUF para facilitar su ejecución en entornos con llama.cpp y herramientas compatibles, sin necesidad de infraestructura de GPU de datacenter.

La relevancia de esta ficha es doble. Por un lado, documenta una vía de despliegue ligera para un modelo ASR de dominio específico (árabe) que de otro modo requeriría el stack nativo de Cohere. Por otro lado, es un ejemplo de conversión comunitaria con muy poca información publicada: el repositorio no incluye pipeline declarado, no detalla idiomas soportados más allá del nombre del modelo y no aporta benchmarks propios. Cualquier evaluación de calidad debe remitirse al modelo base original.

El repositorio ocupa 7,1 GB e incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) comprimidas con zstd. La licencia declarada es Apache 2.0, heredada del modelo base, lo que permite uso comercial con las obligaciones habituales de atribución y conservación de avisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de Cohere Labs; arquitectura concreta no documentada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | árabe (deducido del nombre del modelo; no se detalla lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `.gguf.zst` comprimidos con zstd) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y la categoría del modelo (transcribe), se trata de un sistema de reconocimiento automático del habla orientado a árabe, pero no se detallan el tipo de encoder/decoder, el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de ajuste supervisado o preferencias.

La contribución de este repositorio es exclusivamente de empaquetado: conversión de los pesos originales a GGUF en cuatro niveles de cuantización y compresión zstd de los ficheros de más de 1 MB. No hay evidencia de fine-tuning adicional, destilación ni modificación de los pesos respecto al modelo base CohereLabs/cohere-transcribe-arabic-07-2026.

## Capacidades

- Transcripción de audio en árabe a texto (ASR), según la denominación y categoría del modelo base.
- Ejecución en formato GGUF, lo que permite inferencia con llama.cpp y runtimes compatibles.
- Cuatro niveles de cuantización para ajustar el equilibrio entre calidad y consumo de memoria.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del árabe.
- No se documentan modos especiales (thinking, visión, audio-video conjunto) en la información disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas en árabe: el modelo puede convertir grabaciones de audio en texto para actas y resúmenes posteriores, y su formato GGUF permite desplegarlo en servidores modestos sin GPU de datacenter.
- Subtitulado de contenido audiovisual en árabe: integrado en un pipeline de procesado por lotes, genera transcripciones que luego se alinean con marcas de tiempo mediante herramientas externas.
- Atención al cliente en árabe: transcripción de llamadas o notas de voz para su análisis, clasificación y archivado en sistemas CRM.
- Investigación lingüística y corpus: generación de transcripciones de entrevistas o grabaciones de campo en árabe para análisis cualitativo y construcción de corpus.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenido en árabe.
- Despliegue en edge o en local: al disponer de cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en equipos con recursos limitados usando llama.cpp, útil para entornos con requisitos de privacidad que impiden enviar audio a la nube.
- Prototipado rápido: evaluación de la calidad del modelo base antes de comprometerse con el stack nativo de Cohere, gracias a la licencia Apache 2.0 y a la disponibilidad de pesos en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no conocerse el número de parámetros. Como referencia orientativa, el repositorio completo ocupa 7,1 GB comprimido con zstd; el fichero Q4_K_M será el más ligero y el Q8_0 el más pesado de los cuatro.
- GPU recomendadas: no disponible. Para cuantizaciones Q4_K_M y Q5_K_M es plausible su ejecución en GPU de consumo con 8-16 GB de VRAM, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí en las cuantizaciones bajas, sin datos verificados.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, entre otros). Es necesario descomprimir los ficheros `.zst` antes de usarlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| coffeecatai/cohere-transcribe-arabic-gguf | no disponible | no disponible | árabe | Apache 2.0 | GGUF |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base) | no disponible | no disponible | árabe | Apache 2.0 | pesos originales |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio por ventana | multilingüe | MIT | safetensors, GGUF, etc. |
| MMS / SeamlessM4T (Meta) | variable | no disponible | multilingüe | variable (CC-BY-NC en algunos) | varios |

La comparación con Whisper large-v3 es la más informativa para un lector que evalúe alternativas de ASR: Whisper es multilingüe, tiene 1.550 millones de parámetros y licencia MIT, mientras que este modelo está especializado en árabe y no publica métricas comparativas. No se dispone de datos de rendimiento del modelo base en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible; la calidad debe validarse empíricamente antes de usarlo en producción.
- El modelo está especializado en árabe; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y errores de transcripción inherentes a los sistemas ASR, especialmente con audio ruidoso, acentos o vocabulario técnico.
- No se documentan sesgos conocidos; al ser un modelo de ASR, puede heredar sesgos de los datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar los avisos de licencia y atribución; conviene revisar el fichero NOTICE del repositorio.
- Los ficheros están comprimidos con zstd; hay que descomprimirlos antes de cargarlos en llama.cpp u otros runtimes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria.
- No se declara pipeline en Hugging Face, lo que puede complicar la integración automática con algunas herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/coffeecatai/cohere-transcribe-arabic-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- llama.cpp (runtime compatible con GGUF): https://github.com/ggerganov/llama.cpp
