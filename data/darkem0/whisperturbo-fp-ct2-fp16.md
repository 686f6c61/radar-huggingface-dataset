# darkem0/whisperturbo-fp-ct2-fp16

## Resumen

WhisperTurbo-FP V48-MB en formato CTranslate2 FP16 es una exportación del modelo de reconocimiento automático del habla (ASR) `darkem0/whisperturbo-fp`, afinado específicamente para turco. Lo publica el usuario `darkem0` como página de formato: no aloja binarios propios, sino que apunta a los ficheros descargables dentro del repositorio canónico (`formats/ct2-fp16`), evitando duplicar pesos grandes.

El modelo se basa en la familia Whisper de OpenAI (arquitectura encoder-decoder transformer con atención, orientada a transcripción de audio) y está empaquetado en CTranslate2 en precisión FP16 para su uso con `faster-whisper`. La build se identifica como "V48-MB" y está pensada tanto para inferencia en servidor como para una exportación móvil que incluye encoder, decoder con KV-cache fusionada, tokenizer y metadatos de exportación.

Su relevancia es práctica: ofrece una vía lista para producción de transcripción en turco con menor huella de memoria y mayor velocidad que los pesos originales, aunque la información pública disponible es mínima (0 descargas, 0 likes, sin resultados de benchmarks publicados en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) exportado a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (CTranslate2) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (FP16); exportación móvil con encoder, decoder KV-cache fusionada y tokenizer |

## Arquitectura y entrenamiento

El modelo deriva de Whisper, un transformer encoder-decoder entrenado para transcripción y traducción de voz. La variante publicada aquí es una conversión a CTranslate2 en FP16 del checkpoint `darkem0/whisperturbo-fp` (build V48-MB), orientada a `faster-whisper`. La exportación móvil incluye el encoder, un decoder con KV-cache fusionada, los activos del tokenizer, metadatos de exportación y checksums.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF/DPO o ajuste fino supervisado más allá de la indicación de que es un fine-tune del modelo base `darkem0/whisperturbo-fp`. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La model card advierte explícitamente que el smoke test con una muestra liberada es un único clip y no constituye un resultado de WER ni un benchmark de teléfono.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Compatible con `faster-whisper` gracias al formato CTranslate2.
- Exportación móvil con encoder, decoder KV-cache fusionada y tokenizer incluidos.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo convierte audio a texto en un pipeline ASR estándar, adecuado para actas automáticas y búsqueda sobre grabaciones.
- Subtitulado de vídeo en turco: integrado en un pipeline de post-procesado que segmenta audio y genera subtítulos con marcas de tiempo.
- Atención al cliente con voz: transcripción de llamadas entrantes para clasificación y enrutamiento, usando `faster-whisper` para latencia baja.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un archivo histórico para habilitar búsqueda por texto.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en contenidos en turco.
- Despliegue en dispositivo: la exportación móvil (encoder + decoder KV-cache fusionada + tokenizer) permite ejecutar transcripción local sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el smoke test con una muestra liberada es un único clip y no debe interpretarse como WER ni como benchmark de teléfono.

## Requisitos de hardware

- VRAM estimada: no disponible (no se especifica el número de parámetros del checkpoint).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `faster-whisper` (CTranslate2); exportación móvil incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperTurbo-FP V48-MB (ct2-fp16) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (página de formato) |
| Whisper large-v3 (OpenAI) | no disponible en esta ficha | no disponible | benchmarks públicos de Whisper | MIT | Hugging Face / OpenAI |
| Whisper medium (OpenAI) | no disponible en esta ficha | no disponible | benchmarks públicos de Whisper | MIT | Hugging Face / OpenAI |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; la tabla refleja únicamente lo documentado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no documentado; en ASR de Whisper es un riesgo conocido en audio con ruido o silencios, pero no se aportan datos específicos de esta build.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente a turco (`tr`); no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución correspondientes.
- Caveats para producción: la model card advierte que el smoke test de una muestra no es un resultado de WER ni un benchmark de teléfono; no hay benchmarks publicados que validen el rendimiento real.
- Esta página es un puntero de formato: los binarios y checksums residen en el repositorio canónico `darkem0/whisperturbo-fp`, por lo que la integridad y las revisiones dependen de ese repositorio.

## Enlaces

- Página del modelo: https://huggingface.co/darkem0/whisperturbo-fp-ct2-fp16
- Repositorio canónico: https://huggingface.co/darkem0/whisperturbo-fp
- Ficheros del formato: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/ct2-fp16
