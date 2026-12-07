# mlx-community/cohere-transcribe-2.0-nano-6bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 455.985.527 parametros (aproximadamente 0,46B) desarrollado por Cohere y Cohere Labs. Combina un encoder Conformer con un decoder Transformer y resuelve la transcripcion multilingue de audio a texto en 14 idiomas, incluyendo espanol, ingles, aleman, frances, arabe, chino, japones y coreano, entre otros. Su relevancia radica en que ofrece transcripcion, deteccion automatica de idioma y marcas temporales a nivel de palabra en un modelo compacto que cabe en dispositivos Apple Silicon.

La ficha que nos ocupa es una conversion comunitaria del checkpoint original al formato MLX, publicada por mlx-community para su uso con la libreria mlx-audio. Los pesos se han cuantizado a 6 bits con cuantizacion afin y grupo de 64 tanto en el encoder como en el decoder, mientras que las dos cabezas de temporizacion de palabras se mantienen en float32. El resultado ocupa 0,46 GB en disco y alcanza 117x tiempo real en un chip M4 Pro con las marcas temporales activadas, con un pico de memoria de 0,6 GB.

Esta variante es relevante para desarrolladores que trabajan en el ecosistema Apple (MLX) y necesitan ASR local, de baja latencia y sin dependencia de servicios en la nube, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer |
| Parametros totales | 455.985.527 (aproximadamente 0,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el audio superior a 35 s se segmenta en puntos de silencio) |
| Tipos de cuantizacion | 6 bits afin, grupo de 64 (encoder y decoder); cabezas de temporizacion en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura clasica de ASR secuencial: un encoder Conformer, que combina convoluciones y auto-atencion para capturar dependencias locales y globales del audio, y un decoder Transformer autorregresivo que genera la transcripcion token a token. Sobre el encoder se anaden dos cabezas pequenas dedicadas a la temporizacion de palabras, lo que permite obtener marcas de inicio y fin por palabra sin un modelo de alineacion forzada independiente.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO. La model card original de CohereLabs es la referencia para esos datos. La conversion a MLX se realizo con `mlx_audio.convert` en modo bfloat16 con cuantizacion a 6 bits, partiendo de la revision `5c711e6` del repositorio original, y se excluyo el fichero `fp8_scales.safetensors` por ser calibracion para vLLM y otras runtimes de GPU. El port usa decodificacion greedy secuencial, sin batching ni beam search.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma (`language="auto"`), aunque no informa de cual ha detectado.
- Dos modos de transcripcion: `verbatim` (conserva muletillas y repeticiones) y `clean` (transcripcion limpia).
- Marcas temporales a nivel de palabra mediante dos cabezas sobre el encoder.
- Segmentacion automatica de audio superior a 35 segundos en puntos de silencio, con tiempos relativos a la grabacion completa.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de servicios externos.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo segmenta audio largo en puntos de silencio y devuelve marcas temporales por palabra, lo que permite generar actas con marcas de tiempo listas para indexar o sincronizar con el audio.
- Subtitulado automatico de video: las marcas de inicio y fin por palabra facilitan la generacion de ficheros de subtitulos (SRT/VTT) sin necesidad de un alineador forzado adicional.
- Dictado local en aplicaciones de escritorio para macOS: con 0,6 GB de pico de memoria y 117x tiempo real en M4 Pro, puede ejecutarse en segundo plano en un portatil sin GPU dedicada.
- Analisis de llamadas de atencion al cliente: la transcripcion verbatim conserva muletillas y repeticiones, util para analisis de calidad conversacional, mientras que el modo clean sirve para resumenes posteriores.
- Pipeline de accesibilidad: transcripcion en tiempo real de contenido audiovisual en 14 idiomas para generar subtitulos accesibles en aplicaciones educativas o de streaming.
- Investigacion linguistica y creacion de corpus: la combinacion de marcas temporales por palabra y modo verbatim permite construir corpus anotados temporalmente para estudios foneticos o de variacion dialectal.
- Procesamiento por lotes en local: al no requerir conexion, encaja en flujos de transcripcion masiva de archivos de audio en entornos con requisitos de privacidad (sanidad, legal, administracion publica).

## Benchmarks y rendimiento

La model card de esta conversion reporta una comprobacion de precision sobre 28 clips FLEURS (2 por idioma, 56 transcripciones con marcas temporales), comparando con la salida de referencia de transformers y con el checkpoint bf16 sin convertir ejecutado en mlx-audio:

| Metrica | Este modelo (6 bits) | Checkpoint bf16 en mlx-audio |
|---|---|---|
| Transcripciones identicas a la referencia de transformers | 51/56 | 54/56 |
| Tasa media de error de caracteres frente a la referencia | 0,05% | 0,03% |
| Diferencia media de tiempos por palabra (palabras coincidentes) | 1,4 ms | 0,7 ms |

Frente al checkpoint bf16 sin convertir en mlx-audio, 51/56 transcripciones son identicas y los tiempos difieren 0,9 ms de media. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER por idioma) para este modelo; deben consultarse en la model card original de CohereLabs.

## Requisitos de hardware

- VRAM/pico de memoria estimado: 0,6 GB en inferencia con marcas temporales activadas (dato medido en M4 Pro).
- Tamano en disco: 0,46 GB.
- Aceleracion: Apple Silicon mediante MLX (probado en M4 Pro a 117x tiempo real con marcas temporales).
- GPU dedicadas (NVIDIA/AMD): esta conversion es especifica de MLX; para GPU se debe usar el checkpoint original con vLLM u otras runtimes compatibles.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Despliegue: mlx-audio (instalacion desde GitHub, ya que el soporte se fusiono en el PR #1281 del 7 de diciembre de 2026 y aun no esta en PyPI).
- Throughput: 117x tiempo real en M4 Pro con marcas temporales activadas; sin dato para otros chips.
- Limitaciones de rendimiento del port: decodificacion greedy secuencial, sin batching ni beam search.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos comparables (por ejemplo, Whisper large-v3, Parakeet o Canary) que permitan una comparacion rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Es una conversion comunitaria, no oficial de Cohere; la precision puede diferir del checkpoint original (51/56 transcripciones identicas a la referencia frente a 54/56 del bf16).
- El port MLX usa decodificacion greedy secuencial: no hay batching, beam search ni API de alineacion forzada independiente, lo que limita el throughput en produccion masiva.
- `language="auto"` no informa del idioma detectado, lo que complica la trazabilidad en pipelines multilingues.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explicitamente.
- El audio superior a 35 segundos se segmenta en puntos de silencio; la segmentacion puede fallar en grabaciones sin pausas claras.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o WER por idioma en la documentacion de esta conversion; deben consultarse en la model card original.
- Requiere instalar mlx-audio desde GitHub hasta que se publique una version en PyPI.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-6bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte de Cohere Transcribe 2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversion usado: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
