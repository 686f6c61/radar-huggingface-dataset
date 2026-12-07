# cguldogan/cohere-transcribe-2.0-nano-MLX-6bit

## Resumen

Cohere Transcribe 2.0 Nano MLX 6-bit es una conversión cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado por Cohere y Cohere Labs, publicada por el usuario cguldogan. El modelo original es un sistema ASR de 0,45 mil millones de parámetros (455.985.527 exactamente) que combina un codificador Conformer con un decodificador Transformer, orientado a transcripción multilingüe con marcas de tiempo a nivel de palabra.

Esta versión concreta adapta los pesos al ecosistema MLX de Apple Silicon mediante la librería mlx-audio, aplicando cuantización afín de 6 bits con tamaño de grupo 64 sobre las capas del codificador y del decodificador, mientras que las dos cabezas de temporización de palabras se mantienen en float32. El resultado ocupa 0,46 GB en disco y alcanza velocidades de 117 veces el tiempo real en un chip M4 Pro con las marcas de tiempo activadas.

La relevancia de esta ficha radica en que permite ejecutar un ASR multilingüe de 14 idiomas (incluido el castellano) en hardware de consumo Mac, con una fidelidad de transcripción muy alta respecto a la referencia de transformers (51 de 56 transcripciones idénticas y un error medio de caracteres del 0,05%). Es una opción práctica para pipelines de transcripción local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer + decodificador Transformer |
| Parametros totales | 455.985.527 (0,45B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentación de audio a partir de 35 segundos en puntos de silencio) |
| Tipos de cuantizacion | Cuantización afín de 6 bits, grupo 64 (codificador y decodificador); cabezas de temporización en float32 |
| Idiomas soportados | Árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | 0,46 GB |
| Memoria pico | 0,6 GB |
| Libreria | mlx-audio |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (revision 5c711e6) |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura híbrida típica en ASR moderno: un codificador Conformer, que combina convoluciones con auto-atención para capturar dependencias locales y globales en la señal acústica, seguido de un decodificador Transformer autorregresivo que genera la secuencia de tokens de texto. Sobre el codificador se montan dos cabezas pequeñas dedicadas a la temporización de palabras, que en esta conversión se conservan en float32 para preservar la precisión temporal.

La conversión a MLX se realizó con `mlx_audio.convert`, partiendo del checkpoint en bfloat16 y aplicando cuantización de 6 bits con grupo 64. Se excluyó el fichero `fp8_scales.safetensors` del repositorio original, que contiene datos de calibración para vLLM y otros runtimes de GPU y que mlx-audio no utiliza. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Transcripción automática de voz en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática del idioma mediante `language="auto"` (aunque no informa de qué idioma ha detectado).
- Dos modos de transcripción: `verbatim` (conserva muletillas y repeticiones) y `clean` (transcripción limpia).
- Marcas de tiempo a nivel de palabra mediante dos cabezas dedicadas sobre el codificador.
- Segmentación automática de audio superior a 35 segundos en puntos de silencio, con tiempos relativos a la grabación completa.
- Decodificación voraz secuencial (greedy).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones y entrevistas: el modelo procesa audio largo dividiéndolo en puntos de silencio y devuelve marcas de tiempo por palabra, lo que facilita la generación de actas y la búsqueda dentro del texto transcrito sin enviar datos a la nube.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra permiten alinear subtítulos con precisión (diferencia media de 1,4 ms respecto a la referencia) en flujos de postproducción.
- Investigación cualitativa y análisis de entrevistas: el modo `verbatim` conserva muletillas y repeticiones, útil para estudios lingüísticos o de análisis del discurso donde la fidelidad literal importa.
- Atención al cliente y análisis de llamadas: la transcripción multilingüe con detección automática permite procesar grabaciones de soporte en varios idiomas y extraer texto indexable para análisis de calidad.
- Aplicaciones de accesibilidad en macOS: al ejecutarse sobre MLX con 0,6 GB de memoria pico, puede integrarse en herramientas de dictado o subtitulado en tiempo real en equipos Apple Silicon.
- Pipelines de datos para entrenamiento de modelos: la velocidad de 117x tiempo real en M4 Pro permite transcribir grandes volúmenes de audio de forma económica para construir corpus etiquetados.
- Archivado y digitalización de contenido audiovisual multilingüe: la cobertura de 14 idiomas y la licencia Apache 2.0 facilitan su despliegue en proyectos de digitalización de archivos sin restricciones comerciales.

## Benchmarks y rendimiento

La model card de esta conversión incluye una comprobación de fidelidad sobre 28 clips FLEURS (2 por idioma, 56 transcripciones con marcas de tiempo) comparando con la salida de referencia de transformers:

| Metrica | Este modelo (6-bit MLX) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones idénticas a la referencia de transformers | 51/56 | 54/56 |
| Error medio de caracteres frente a la referencia | 0,05% | 0,03% |
| Diferencia media de tiempo por palabra (palabras coincidentes) | 1,4 ms | 0,7 ms |

Frente al checkpoint bf16 sin convertir ejecutado en mlx-audio, 51 de 56 transcripciones son idénticas y los tiempos de palabra difieren una media de 0,9 ms. No se han publicado en la información disponible resultados de benchmarks estándar (WER sobre LibriSpeech, Common Voice, etc.) para el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 0,6 GB de memoria pico en inferencia, según la model card.
- GPU recomendadas: chips Apple Silicon (la model card cita un M4 Pro con 117x tiempo real). No está pensado para GPU NVIDIA, ya que usa MLX.
- Cabe en cualquier Mac con Apple Silicon; el tamaño en disco es de 0,46 GB.
- Opciones de despliegue: mlx-audio (instalación desde GitHub, ya que el soporte no está en una release de PyPI), con API Python (`mlx_audio.stt.load`) y CLI (`python -m mlx_audio.stt.generate`).
- Latencia y throughput: 117x tiempo real en M4 Pro con marcas de tiempo activadas; decodificación voraz secuencial sin batching ni beam search.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano MLX 6-bit (esta ficha) | 0,45B | Segmentación a partir de 35 s | 14 | Apache 2.0 | Hugging Face (MLX) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | No disponible | 14 | Apache 2.0 | Hugging Face (transformers, vLLM) |
| Whisper large-v3 | No disponible en la información | No disponible | ~99 | No disponible en la información | No disponible en la información |
| Whisper small | No disponible en la información | No disponible | ~99 | No disponible en la información | No disponible en la información |

No se dispone en la información proporcionada de datos de benchmarks comparativos con alternativas como Whisper, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El port a mlx-audio usa decodificación voraz secuencial: no hay batching, beam search ni API independiente de alineación forzada, lo que limita el throughput en producción a gran escala.
- `language="auto"` detecta el idioma pero no lo reporta, lo que complica la trazabilidad en pipelines multilingües.
- Se recomienda pasar `language` explícitamente en clips de menos de 4 segundos para evitar errores de detección.
- El audio superior a 35 segundos se divide en puntos de silencio; una segmentación incorrecta puede afectar a la coherencia de la transcripción.
- Ligera pérdida de fidelidad frente al checkpoint bf16: 51/56 transcripciones idénticas frente a 54/56, y mayor diferencia temporal (1,4 ms frente a 0,7 ms).
- No se dispone de información sobre sesgos conocidos ni tasas de alucinación del modelo base en la documentación proporcionada.
- Requiere instalar mlx-audio desde GitHub (PR #1281), ya que el soporte no está en una release de PyPI; esto implica dependencia de una versión no estable.
- Dependencia del ecosistema Apple Silicon: no es desplegable en GPU NVIDIA sin recurrir al modelo original.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/cohere-transcribe-2.0-nano-MLX-6bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Pull request de soporte a Cohere Transcribe 2: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversión: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
