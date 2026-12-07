# CohereLabs/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Cohere y Cohere Labs, sucesor de `cohere-transcribe-03-2026`. Con 2.147 millones de parametros, resuelve la transcripcion multilingue de audio en 14 idiomas y anade capacidades que su predecesor no ofrecia: marcas de tiempo a nivel de palabra con resolucion de 10 ms, deteccion automatica del idioma hablado y la posibilidad de generar transcripciones literales (verbatim) o limpias. Ademas, funciona como alineador forzado.

La arquitectura es un encoder-decoder basado en Conformer: un encoder FastConformer con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm extrae representaciones acusticas, mientras que un decoder Transformer ligero con atencion de consultas agrupadas (GQA) genera los tokens. Dos cabezas auxiliares sobre el encoder se encargan de temporizar las palabras.

Es relevante ahora porque combina un tamano contenido (2B) con licencia Apache 2.0, lo que facilita su despliegue en produccion y su integracion en pipelines de transcripcion sin restricciones comerciales. Su hermano menor, Cohere Transcribe 2 Nano, ofrece 450M parametros con las mismas funcionalidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decoder Transformer) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio superior a 35 s se divide automaticamente en puntos de silencio y se reensambla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder Conformer. El encoder es un FastConformer que incorpora embeddings posicionales rotatorios, normalizacion QK, activaciones SwiGLU y RMSNorm para extraer representaciones acusticas de la entrada. La entrada es una forma de onda de audio convertida a espectrograma log-Mel, remuestreada a 16 kHz y promediada a mono si hay varios canales. El decoder es un Transformer ligero con atencion de consultas agrupadas (GQA) que genera los tokens de texto.

El entrenamiento se realizo desde cero con un objetivo de entropia cruzada supervisada sobre los tokens de salida. Las dos cabezas de marcas de tiempo se entrenan con CTC de riesgo bayesiano y entropia cruzada binaria. El modelo se entrena en 14 idiomas de las regiones europea, APAC y MENA. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino mandarin.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms, obtenidas en la misma pasada del encoder que la transcripcion.
- Deteccion automatica del idioma hablado, o seleccion manual del idioma.
- Dos modos de transcripcion: literal (verbatim, conserva muletillas y repeticiones) y limpia.
- Funcionalidad de alineador forzado (forced alignment).
- Procesamiento de audio largo: divide automaticamente audio superior a 35 s en puntos de silencio y lo reensambla mediante `audio_chunk_index`.
- Decodificacion greedy por defecto, con opcion de busqueda por haces (`num_beams`).
- Entrada flexible: ruta de archivo, URL o array mono a 16 kHz, o lista de ellos.

## Casos de uso

- Subtitulado automatico de video: el modelo genera transcripciones con marcas de tiempo a nivel de palabra, lo que permite crear subtitulos sincronizados en 14 idiomas sin necesidad de un alineador externo.
- Actas de reuniones y transcripcion de llamadas: con su modo de transcripcion limpia y la deteccion automatica de idioma, puede procesar conversaciones multilingues en entornos corporativos y generar actas legibles.
- Atencion al cliente y analitica de voz: la transcripcion literal permite conservar muletillas y repeticiones para analisis de sentimiento o calidad, mientras que el modo limpio sirve para resumenes posteriores.
- Generacion de datasets de voz para entrenamiento: al funcionar como alineador forzado, facilita la creacion de corpus con alineacion palabra-audio para modelos TTS o de reconocimiento.
- Accesibilidad: transcripcion en tiempo casi real de contenido audiovisual para personas con discapacidad auditiva, con soporte para espanol, ingles, frances y otros idiomas europeos.
- Localizacion de contenido: transcripcion en un idioma y posterior traduccion o adaptacion, aprovechando la deteccion automatica de idioma para contenidos multilingues.
- Cumplimiento y archivo legal: transcripcion de grabaciones con marcas de tiempo precisas para auditoria o documentacion regulatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2.147 millones de parametros, en FP16 requiere aproximadamente 4,3 GB de pesos, mas overhead de activaciones y cache. En cuantizacion de 8 bits o 4 bits (si esta disponible) el requisito baja considerablemente.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes de alta concurrencia; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en FP16, y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: `transformers` de forma nativa (soporte en la rama principal, incluido en la proxima release); la model card remite a una seccion de serving y alta concurrencia para despliegue online, aunque no se detallan en la informacion disponible los backends concretos (vLLM, TGI, etc.).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 | 2.147M | 14 | Si (10 ms) | Apache 2.0 | Segmentacion automatica >35 s |
| Cohere Transcribe 2.0 Nano | 450M | 14 | Si | Apache 2.0 | no disponible |
| Cohere Transcribe 03-2026 | no disponible | no disponible | No | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos por idioma, acento o variedad dialectal; el rendimiento puede variar entre los 14 idiomas soportados.
- Riesgo de alucinacion en audio con ruido, musica o habla solapada; la transcripcion puede inventar palabras en segmentos de baja calidad.
- La segmentacion automatica de audio superior a 35 s en puntos de silencio puede fallar en grabaciones continuas sin pausas claras.
- El modelo no cubre idiomas fuera de los 14 listados; para otros idiomas no hay soporte.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos de los datasets de entrenamiento (no detallados).
- El soporte en `transformers` esta en la rama principal y llegara en la proxima release; en produccion conviene fijar una version concreta.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre latencia en entornos de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo hermano Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
