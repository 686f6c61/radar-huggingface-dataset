# Abol0pati/whisper-large-v3-turbo-persian-ct2

## Resumen

Whisper large-v3-turbo Persian CT2 es una conversión al formato CTranslate2 del modelo de reconocimiento automático del habla `givia/whisper-large-v3-turbo-persian` (release v5, con marcas de tiempo), optimizado para su uso con la librería faster-whisper. El autor de esta conversión es el usuario de Hugging Face Abol0pati, dentro del proyecto Sokhan, un motor de voz en persa. El modelo original parte de la arquitectura Whisper large-v3-turbo de OpenAI, afinada específicamente para persa (farsi) por givia.

El problema que resuelve es doble: por un lado, ofrece transcripción ASR de calidad para persa, un idioma con menos recursos que el inglés en el ecosistema Whisper; por otro, la conversión a CTranslate2 con cuantización int8 reduce el peso a aproximadamente la mitad del original en float16, lo que permite inferencia en CPU con latencia razonable y despliegue en entornos sin GPU dedicada.

Es relevante porque el repositorio no introduce cambios de entrenamiento: solo cambia el formato y la precisión de los pesos, documentando el proceso de conversión de forma reproducible (commit de origen, hashes SHA-256, versiones de librería). Esto lo convierte en una pieza de infraestructura lista para producción dentro de pipelines faster-whisper, más que en un modelo nuevo. El tamaño del repositorio es de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | no disponible (el modelo base large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | int8 (CPU); int8_float16 (GPU) |
| Idiomas soportados | fa (persa/farsi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con `tokenizer.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo, un transformer encoder-decoder para reconocimiento automático del habla. El modelo original fue afinado por givia para persa y esta conversión parte de su release v5, que incluye marcas de tiempo. La conversión se realizó con `ctranslate2.converters.TransformersConverter` usando CTranslate2 4.9.2, copiando `tokenizer.json` y `preprocessor_config.json` sin modificaciones y cuantizando los pesos a int8.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino supervisado en el modelo original; la model card remite a la ficha original de givia para esos datos. La innovación técnica de este repositorio es la reproducibilidad de la conversión: `conversion.json` registra el commit de origen, el SHA-256 de cada archivo de entrada y salida y las versiones exactas de las librerías, permitiendo repetir la conversión y compararla byte a byte. El SHA-256 de `model.bin` es `b3355f19307af031034397cc0e235549db1c1c2938c9f2917229c10285e8b77f`.

## Capacidades

- Transcripción de audio a texto en persa (farsi) con marcas de tiempo por segmento.
- Detección y filtrado de voz mediante VAD (`vad_filter=True`) en faster-whisper.
- Inferencia en CPU con cuantización int8 o en GPU con int8_float16.
- Integración directa con faster-whisper mediante `WhisperModel`.
- Uso como motor ASR configurable dentro del proyecto Sokhan (`WHISPER_MODEL_SIZE`).
- No se documentan en la información disponible capacidades de traducción, diarización de hablantes, tool calling ni modos de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en persa: el modelo procesa audio con marcas de tiempo por segmento, lo que facilita la generación de actas con referencias temporales y la sincronización con reproductores.
- Subtitulado automático de vídeo en persa: la salida con timestamps por segmento permite generar archivos de subtítulos alineados, útil para plataformas de contenido en farsi.
- Atención al cliente por voz en persa: integrado en un pipeline faster-whisper, transcribe llamadas en CPU sin necesidad de GPU, reduciendo el coste de infraestructura.
- Servicios de accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenido en persa, con despliegue local en int8.
- Archivado y búsqueda de audio: transcripción por lotes de archivos de audio históricos en persa para indexación y búsqueda textual posterior.
- Integración en el motor Sokhan: uso como motor ASR configurable mediante variables de entorno, con revisión fijada por commit para garantizar reproducibilidad en producción.
- Investigación en ASR de bajos recursos: punto de partida cuantizado para experimentar con decodificación y evaluación en persa sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación dentro del benchmark público de Sokhan (clips de Common Voice fa, sin puntuar puntuación, con intervalos bootstrap emparejados), pero no incluye cifras en el texto proporcionado; además advierte que varias frases de prueba aparecen en los splits de entrenamiento, por lo que Sokhan reporta el modelo solo sobre los clips reservados (held-out).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con int8_float16 en GPU el consumo es inferior al del original en float16, y el repositorio ocupa 0,8 GB en disco.
- GPU recomendadas: no especificadas en la información disponible; la cuantización int8_float16 está pensada para ejecución en GPU.
- CPU: el modo principal documentado es `device="cpu"` con `compute_type="int8"`, lo que permite ejecución sin GPU.
- ¿Cabe en GPU de consumo? No confirmado en la información proporcionada; el tamaño reducido en int8 sugiere que sí en tarjetas con memoria suficiente, pero no hay cifras verificables.
- Opciones de despliegue: faster-whisper (vía CTranslate2); también puede integrarse en Sokhan mediante `WHISPER_MODEL_SIZE` y `WHISPER_MODEL_REVISION`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Abol0pati/whisper-large-v3-turbo-persian-ct2 | no disponible | no disponible | fa | CC-BY-4.0 | CTranslate2 int8 | Conversión cuantizada del modelo de givia |
| givia/whisper-large-v3-turbo-persian | no disponible | no disponible | fa | CC-BY-4.0 (heredada) | Transformers (safetensors, presumiblemente) | Modelo original, release v5 con timestamps |
| openai/whisper-large-v3-turbo | no disponible | no disponible | multilingue | MIT (licencia de OpenAI, no confirmada en la informacion) | Transformers / CTranslate2 | Modelo base multilingue sin ajuste específico para persa |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta persa (fa); no se documenta cobertura multilingüe.
- Al ser una conversión de formato y precisión, hereda todas las limitaciones, sesgos y riesgos de alucinación del modelo original de givia; la model card remite explícitamente a la ficha original para esos detalles.
- La cuantización int8 puede introducir una degradación de precisión respecto al float16 original; no se documenta la magnitud de esa pérdida.
- Riesgo de contaminación en evaluación: varias frases de prueba aparecen en los splits de entrenamiento del modelo original, por lo que las métricas deben interpretarse solo sobre clips held-out.
- Restricciones de licencia: CC-BY-4.0 exige atribución a givia y al proyecto Sokhan por la conversión; es compatible con uso comercial siempre que se respete la atribución.
- La reproducibilidad depende de fijar una revisión concreta del repositorio (`WHISPER_MODEL_REVISION`); no fijarla puede provocar cambios inesperados.
- No se documentan garantías de latencia ni de throughput para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abol0pati/whisper-large-v3-turbo-persian-ct2
- Modelo base (givia): https://huggingface.co/givia/whisper-large-v3-turbo-persian/tree/3cec3f6a877694a08c3b0b53f3a04bba940c2e0a
- Proyecto Sokhan: https://github.com/Abolfazlrwm/sokhan
- Benchmark de Sokhan: https://github.com/Abolfazlrwm/sokhan/blob/main/benchmarks/README.md
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
