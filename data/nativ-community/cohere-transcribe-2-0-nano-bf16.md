# nativ-community/cohere-transcribe-2.0-nano-bf16

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 455.985.527 parametros (aproximadamente 0,45B) desarrollado originalmente por CohereLabs. Esta ficha concreta, publicada por nativ-community, es una conversion a formato MLX en precision BF16 del checkpoint original, pensada para ejecutar la transcripcion de audio de forma local en ordenadores Apple Silicon. El modelo resuelve el problema de la transcripcion multilingue con marcas de tiempo a nivel de palabra y seleccion automatica de idioma, cubriendo 14 idiomas.

La relevancia actual de esta variante radica en que permite desplegar un sistema ASR de calidad en hardware de consumo Apple sin depender de servicios en la nube, manteniendo la licencia permisiva Apache 2.0. Frente al checkpoint original en Transformers, esta conversion aprovecha el framework MLX de Apple y la libreria mlx-audio, que anadio soporte para la arquitectura Cohere ASR v2 en el PR #1281.

El modelo ofrece dos modos de transcripcion (verbatim, que conserva muletillas y repeticiones, y clean, que las elimina), seleccion automatica o manual de idioma y marcas de tiempo por palabra. El tamano compacto del checkpoint (0,939 GB en BF16) lo hace adecuado para aplicaciones de escritorio y prototipado rapido en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (modelo de reconocimiento automatico del habla; detalles internos de capas no disponibles) |
| Parametros totales | 455.985.527 (aproximadamente 0,45B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio |
| Tipos de cuantizacion | BF16 para los pesos principales; las cabezas de alineamiento se mantienen en FP32 y se excluyen de la cuantizacion |
| Idiomas soportados | Arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX); tamano del repo 0,9 GB (938.978.215 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Cohere ASR v2, la implementacion de referencia publicada en Transformers. Esta conversion MLX reproduce esa arquitectura con los pesos principales en BF16 y mantiene las dos cabezas de alineamiento en FP32 para preservar la precision de las marcas de tiempo. La frecuencia de muestreo de entrada es de 16 kHz, con remuestreo automatico de los ficheros de audio. El modelo incorpora cabezas de alineamiento que permiten generar marcas de tiempo a nivel de palabra.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original (CohereLabs/cohere-transcribe-2.0-nano) es la fuente indicada para esos detalles. La inferencia en este port es voraz (greedy) y secuencial; el audio largo se segmenta en ventanas de 35 segundos cortadas cerca de puntos de bajo nivel sonoro. No se implementan decodificacion por lotes, busqueda por haces ni una API independiente de alineamiento forzado.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Dos modos de transcripcion: verbatim (texto literal con muletillas y repeticiones) y clean (texto editado que las elimina).
- Seleccion automatica de idioma o especificacion manual mediante codigo de idioma (por ejemplo, "en" o "es").
- Generacion de marcas de tiempo a nivel de palabra, en segundos relativos a la grabacion original.
- Segmentacion automatica de audio largo en ventanas de 35 segundos cerca de puntos de silencio.
- Remuestreo automatico de audio de entrada a 16 kHz.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en local: el modelo procesa audio largo mediante segmentacion en ventanas de 35 segundos y devuelve marcas de tiempo por palabra, lo que permite generar actas o subtitulos sincronizados sin enviar datos a la nube.
- Subtitulado de video en Mac: con las marcas de tiempo por palabra se pueden construir ficheros de subtitulos (SRT/VTT) directamente desde una aplicacion de escritorio en Apple Silicon.
- Dictado por voz en aplicaciones de escritorio: el tamano de 0,45B y el formato BF16 permiten inferencia local con latencia baja en un Mac, integrable en editores de texto o herramientas de productividad.
- Transcripcion multilingue de contenido: la seleccion automatica de idioma y el soporte de 14 lenguas facilitan procesar material audiovisual de origen diverso sin configuracion manual por fichero.
- Generacion de corpus etiquetados para NLP: el modo verbatim con marcas de tiempo por palabra resulta util para crear datasets de audio transcrito con alineamiento temporal para entrenamiento o evaluacion.
- Moderacion y analisis de contenido hablado: transcripcion local de grabaciones para busqueda por texto, indexacion o extraccion de citas, manteniendo la confidencialidad al no salir el audio del dispositivo.
- Prototipado e investigacion en ASR: al ser una conversion MLX con licencia Apache 2.0, sirve como base para experimentos de ajuste fino o comparativas en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas realizadas son comprobaciones funcionales (smoke checks) sobre transcripcion verbatim y clean en ingles, una muestra larga en ingles y seleccion automatica de espanol, todas con marcas de tiempo, y que no constituyen un benchmark completo de precision.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero de pesos ocupa 0,939 GB en BF16; la model card advierte que el tamano del fichero no es una estimacion de memoria pico. Se debe prever memoria adicional para activaciones y para las cabezas de alineamiento en FP32.
- Hardware objetivo: Apple Silicon (Mac con chip M-series), dado que el formato es MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este port, que esta orientado a MLX en Apple Silicon.
- Cabe en hardware de consumo Apple: si, por el tamano del checkpoint; se requiere una build de MLX Audio que incluya soporte Cohere ASR v2 (PR #1281).
- Opciones de despliegue: MLX con la libreria mlx-audio (version validada en el commit 972abd575e6ac0e52026c4ced37bca1624ca50c7) y mlx 0.32.4; interfaz Python (`mlx_audio.stt.load`) y CLI (`python -m mlx_audio.stt.generate`).
- Latencia y throughput: no disponibles. La inferencia es voraz y secuencial, sin decodificacion por lotes ni busqueda por haces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este port MLX) | 0,45B | Ventanas de 35 s | 14 | Apache 2.0 | Safetensors MLX (BF16) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | No disponible | 14 | Apache 2.0 | Transformers (no disponible el detalle de precision) |
| Otras variantes de Cohere Transcribe 2 | No disponible | No disponible | No disponible | Apache 2.0 (segun coleccion) | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparado con otros modelos ASR, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La seleccion automatica de idioma no devuelve una etiqueta con el idioma detectado.
- No se implementan decodificacion por lotes, busqueda por haces ni una API independiente de alineamiento forzado.
- La inferencia es voraz y secuencial, lo que puede limitar el throughput en cargas de trabajo masivas.
- El audio largo se procesa en ventanas de 35 segundos; la segmentacion cerca de puntos de silencio puede afectar a la continuidad en grabaciones con ruido de fondo constante.
- Las cabezas de alineamiento se mantienen en FP32 y se excluyen de la cuantizacion; cualquier cuantizacion adicional debe validarse, ya que la model card no garantiza que las salidas cuantizadas igualen a las originales.
- Las pruebas publicadas son comprobaciones funcionales, no un benchmark de precision; no hay garantia de exactitud medida sobre datasets estandar.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; se remite a la model card original para las limitaciones de uso previsto.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion a CohereLabs y a Neywa Labs Inc. segun la model card.
- Requiere una build especifica de MLX Audio (commit concreto) y mlx 0.32.4; versiones distintas pueden no cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-nano-bf16
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Coleccion de variantes Cohere Transcribe 2: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio (repositorio): https://github.com/Neywa-Labs/mlx-audio
- MLX Audio PR #1281 (soporte Cohere ASR v2): https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementacion de referencia Cohere ASR v2 en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
