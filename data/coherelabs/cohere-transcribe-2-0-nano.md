# CohereLabs/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Cohere y Cohere Labs, con 456 millones de parametros. Se presenta como el hermano pequeno de Cohere Transcribe 2, manteniendo las mismas funcionalidades con una cuarta parte de los parametros, y superando de media en sus 14 idiomas al modelo anterior `cohere-transcribe-03-2026`.

El modelo resuelve transcripcion de audio multilingue con deteccion automatica de idioma, marcas de tiempo a nivel de palabra y dos modos de transcripcion (verbatim o limpia). Ademas funciona como alineador forzado, lo que permite sincronizar transcripciones existentes con el audio. Su arquitectura es un encoder-decoder basado en Conformer (FastConformer con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm) con un decoder Transformer ligero que usa grouped-query attention.

Es relevante por su relacion calidad/tamano: con 456 millones de parametros y licencia Apache 2.0, ofrece capacidades que tradicionalmente requieren modelos mucho mayores, incluyendo marcas de tiempo a resolucion de 10 ms extraidas de la misma pasada del encoder. El repositorio ocupa 0,9 GB, lo que facilita su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer + decoder Transformer) |
| Parametros totales | 456.018.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de entrada; segmentacion automatica en fragmentos de 35 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer que extrae representaciones acusticas a partir de espectrogramas log-Mel (audio remuestreado a 16 kHz, multicanal promediado a mono) con un decoder Transformer ligero que emplea grouped-query attention para generar los tokens de texto. El encoder incorpora embeddings posicionales rotatorios, normalizacion QK, activaciones SwiGLU y RMSNorm. Dos cabezas pequenas sobre el encoder se encargan de la temporizacion de las palabras.

El entrenamiento es supervisado desde cero con entropia cruzada sobre los tokens de salida. Las dos cabezas de marcas de tiempo se entrenan con CTC con riesgo de Bayes y entropia cruzada binaria respectivamente. No se detalla en la informacion disponible el volumen de tokens de audio ni la composicion exacta del dataset de entrenamiento, ni si se aplicaron fases de RLHF o DPO (poco habituales en ASR). La innovacion destacable es la obtencion de marcas de tiempo a nivel de palabra con resolucion de 10 ms a partir de la misma pasada del encoder que produce la transcripcion, sin un modelo de alineamiento separado.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas (9 europeos, 4 APAC y arabe).
- Deteccion automatica del idioma hablado, o fijacion manual del mismo.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms.
- Alineamiento forzado de transcripciones existentes contra el audio.
- Dos modos de transcripcion: verbatim (conserva muletillas y repeticiones) y limpia.
- Procesamiento de audio de mas de 35 segundos mediante segmentacion automatica en puntos silenciosos y reensamblado con `audio_chunk_index`.
- Acepta rutas de fichero, URLs o arrays mono a 16 kHz, individuales o en lote.
- Decodificacion greedy por defecto, con busqueda por haces configurable mediante `num_beams`.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Subtitulado automatico de video: las marcas de tiempo a nivel de palabra con resolucion de 10 ms permiten generar subtitulos sincronizados directamente desde la salida del modelo, sin necesidad de un alineador externo.
- Transcripcion de reuniones y actas: la segmentacion automatica de audio largo y el modo de transcripcion limpia facilitan la generacion de actas legibles a partir de grabaciones de varias horas.
- Analisis de llamadas de atencion al cliente: el modo verbatim conserva muletillas y repeticiones, util para analisis de calidad conversacional, mientras que el modo limpio sirve para resumenes.
- Alineamiento forzado de corpus: dado un texto ya transcrito y su audio, el modelo actua como alineador forzado para producir marcas de tiempo, util en la construccion de datasets de habla o en doblaje.
- Indexacion y busqueda de archivos de audio: transcribir un archivo de audios multilingue con deteccion automatica de idioma permite indexar el contenido y habilitar busqueda textual sobre el audio.
- Transcripcion en produccion de bajo coste: con 456 millones de parametros y 0,9 GB de pesos, se puede desplegar en una sola GPU de consumo para transcripcion por lotes o servicio en tiempo real de baja concurrencia.
- Preprocesado de pipelines de IA: la salida con marcas de tiempo y transcripcion limpia alimenta sistemas posteriores de resumen, traduccion o analisis de sentimiento en 14 idiomas.

## Benchmarks y rendimiento

La model card afirma que el modelo supera de media en sus 14 idiomas al modelo anterior `cohere-transcribe-03-2026` con una cuarta parte de sus parametros, pero no se proporcionan cifras concretas de benchmarks (WER, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,9 GB en safetensors; en precision completa el modelo de 456 millones de parametros requiere aproximadamente 1,8 GB de VRAM para los pesos, mas overhead de activaciones y del procesador de audio. Una estimacion practica es de 2 a 4 GB de VRAM en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para servicio de alta concurrencia, A100 o H100 ofrecen mayor throughput por lote.
- Cabe en GPU de consumo: si, en la mayoria de GPU de consumo modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: soporte nativo en `transformers` (via `AutoModelForSpeechSeq2Seq` y `AutoProcessor`); la model card menciona una seccion de "Serving and high-throughput inference" para servicio online e inferencia por lotes de alto rendimiento, aunque los detalles concretos (vLLM, TGI, etc.) no se han detallado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano | 456 M | 14 | Si, a nivel de palabra (10 ms) | Apache 2.0 | Hugging Face |
| cohere-transcribe-2.0 | mayor que nano (no disponible el dato exacto) | 14 | Si | no disponible | Hugging Face |
| cohere-transcribe-03-2026 | aproximadamente 4x nano (segun la model card) | 14 | no disponible | no disponible | Hugging Face |

La informacion disponible no incluye datos de benchmarks que permitan comparar el rendimiento numerico entre estos modelos; solo se afirma que nano supera de media al modelo `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de sus parametros.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible; como modelo entrenado en 14 idiomas, es previsible un rendimiento desigual entre idiomas y variedades dialectales, aunque no se aportan datos.
- Riesgo de alucinacion: no se documenta explicitamente; en ASR, el riesgo se manifiesta como transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitacion de idiomas: solo cubre 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh); el audio en otros idiomas no esta soportado.
- El audio se remuestrea a 16 kHz y se promedia a mono, por lo que la informacion espacial de audio multicanal se pierde.
- El audio de mas de 35 segundos se segmenta en puntos silenciosos; segmentaciones erroneas en audio sin pausas claras podrian degradar la transcripcion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos del modelo base y de los datasets de audio utilizados.
- La model card indica que el codigo del modelo esta en la rama principal de `transformers` y estara en la proxima release, por lo que puede requerir instalar desde el repositorio git en lugar de una version estable publicada.
- El modelo se creo en diciembre de 2026 segun los metadatos del repositorio; verificar la version y el soporte de la libreria antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano mayor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Repositorio de transformers (rama principal): https://github.com/huggingface/transformers
