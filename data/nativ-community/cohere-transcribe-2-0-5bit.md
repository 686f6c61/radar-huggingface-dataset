# nativ-community/cohere-transcribe-2.0-5bit

## Resumen

Cohere Transcribe 2.0 en versión 5-bit para MLX es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0, publicada por la comunidad nativ-community y mantenida por Neywa Labs a través del runtime MLX Audio. El modelo original lo desarrolla CohereLabs y esta versión está pensada para ejecutar transcripción de audio localmente en Apple silicon, sin depender de servicios en la nube.

El modelo resuelve el problema de la transcripción multilingüe con marcas de tiempo a nivel de palabra y dos modos de salida: verbatim (transcripción literal con muletillas y repeticiones) y clean (texto editado que las elimina). Cubre catorce idiomas, entre ellos el español, y selecciona el idioma automáticamente cuando se le indica `auto`. La arquitectura es un transformer específico de ASR (cohere_asr_v2) con 2.147.268.983 parámetros totales, de los cuales la mayor parte se mantiene en BF16 y solo los pesos lineales y de embedding elegibles se cuantizan a 5 bits afines con grupo de 64.

La relevancia de esta ficha radica en que permite desplegar un modelo ASR de 2,15B en un Mac con un fichero de pesos de 1,86 GB, algo inviable con el checkpoint original en BF16. La licencia Apache 2.0 facilita el uso comercial, y el soporte de marcas de tiempo por palabra lo hace útil para subtitulado, análisis de llamadas o pipelines de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de ASR (cohere_asr_v2) |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 segundos con división en puntos de silencio; longitud de contexto en tokens no disponible |
| Tipos de cuantizacion | 5-bit affine con group size 64; pesos principales en BF16; cabezas de alineamiento en FP32 |
| Idiomas soportados | Arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), fichero de 1.860 GB (1.859.777.134 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer de reconocimiento automático del habla identificado como `cohere_asr_v2`, implementado en la librería Transformers de Hugging Face y portado a MLX por Neywa Labs. La conversión cuantiza a 5 bits afines (group size 64) los pesos lineales y de embedding elegibles, mantiene el resto de pesos principales en BF16 y deja ambas cabezas de alineamiento en FP32, excluidas de la cuantización. Esa decisión preserva la precisión de las marcas de tiempo, que dependen de las cabezas de alineamiento.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La inferencia es greedy y secuencial; el audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio. El puerto MLX no implementa decodificación por lotes, beam search ni una API independiente de alineamiento forzado. La validación realizada por el autor consiste en pruebas funcionales de humo (recarga con `strict=True`, transcripción en inglés verbatim y clean, una muestra larga en inglés y selección automática de español), no en un benchmark completo de precisión.

## Capacidades

- Transcripción de voz a texto en catorce idiomas, incluido el español.
- Dos modos de transcripción: `verbatim` (literal, conserva muletillas y repeticiones) y `clean` (texto editado que las elimina).
- Marcas de tiempo a nivel de palabra, en segundos relativos a la grabación original.
- Selección automática de idioma mediante `language="auto"`; también admite códigos explícitos como `"en"` o `"es"`.
- Remuestreo automático de la entrada a 16 kHz.
- Procesamiento de audio largo mediante segmentación en ventanas de 35 segundos cerca de puntos de silencio.
- Ejecución local en Apple silicon a través de MLX Audio, sin llamadas a servicios externos.
- Interfaz de línea de comandos (`python -m mlx_audio.stt.generate`) con salida en JSON y otros formatos.
- No soporta tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo: las marcas de tiempo por palabra permiten generar subtítulos SRT o VTT sincronizados sin alineamiento posterior, adecuado para contenido en cualquiera de los catorce idiomas soportados.
- Actas y notas de reuniones: el modo `clean` elimina muletillas y repeticiones, produciendo texto legible para documentación interna; el modo `verbatim` sirve cuando se necesita fidelidad literal para transcripción legal.
- Análisis de llamadas de atención al cliente: la transcripción local en un Mac evita enviar audio sensible a terceros y cumple con requisitos de privacidad; las marcas de tiempo facilitan la revisión de fragmentos concretos.
- Accesibilidad: generación de transcripciones en directo o diferidas para personas con discapacidad auditiva, con selección automática de idioma para contenido multilingüe.
- Investigación lingüística y corpus: extracción de transcripciones verbatim con tiempos por palabra para estudios de habla, análisis de pausas y medición de velocidad de habla.
- Indexación y búsqueda de archivos de audio: convertir grandes volúmenes de grabaciones a texto con marcas temporales para permitir búsqueda por palabra clave y salto al instante exacto del audio.
- Preprocesado para pipelines de NLP: transcripción local previa a resumen, clasificación o traducción, manteniendo los datos en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas son comprobaciones funcionales de humo y no un benchmark completo de precisión, y que no se afirma que las salidas cuantizadas sean idénticas a las del modelo original.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero de pesos ocupa 1,86 GB, pero el autor advierte que el tamaño del fichero no es una estimación de memoria pico; con activaciones y cabezas en FP32, conviene reservar al menos 3-4 GB de memoria unificada.
- Hardware objetivo: Apple silicon (chips M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX.
- No está pensado para GPU NVIDIA ni AMD; el runtime es específico de MLX.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para procesar audio largo con holgura.
- Despliegue: MLX Audio (versión validada en el commit `972abd575e6ac0e52026c4ced37bca1624ca50c7`), con `mlx==0.32.4`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia es greedy y secuencial, sin decodificación por lotes, lo que limita el throughput en comparación con implementaciones batched.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 5-bit (esta ficha) | 2,15B | Ventanas de 35 s | 14 | Apache 2.0 | MLX (Apple silicon) |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15B | Ventanas de 35 s | 14 | Apache 2.0 | Transformers (GPU/CPU) |
| Whisper large-v3 | 1,55B | Ventanas de 30 s | ~99 | MIT | Multiplataforma (vLLM, llama.cpp, etc.) |

El modelo original en BF16 ofrece la misma funcionalidad pero requiere más memoria y no está optimizado para Apple silicon. Whisper large-v3 cubre más idiomas y tiene un ecosistema de despliegue más amplio, pero no ofrece de serie los modos verbatim y clean ni la misma integración con MLX. No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar precisión entre estos modelos.

## Limitaciones y advertencias

- La validación es funcional, no un benchmark de precisión; no hay garantía de que la salida cuantizada sea idéntica a la del modelo original en BF16.
- La inferencia es greedy y secuencial: no hay decodificación por lotes ni beam search, lo que reduce el throughput en producción.
- La selección automática de idioma no devuelve una etiqueta del idioma detectado, solo la transcripción.
- No existe una API independiente de alineamiento forzado; las marcas de tiempo dependen de las cabezas de alineamiento en FP32.
- El audio largo se divide en ventanas de 35 segundos; la segmentación cerca de puntos de silencio puede cortar palabras en grabaciones con ruido continuo o sin pausas.
- Riesgo de alucinación en audio con ruido, música o habla solapada, inherente a los modelos ASR; no se han publicado tasas de error específicas.
- Sesgos no documentados en la información disponible; al cubrir catorce idiomas, el rendimiento puede variar entre ellos y no se han publicado métricas por idioma.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la model card original para los usos previstos y las limitaciones del modelo base.
- Requiere una versión concreta de MLX Audio y `mlx==0.32.4`; otras versiones pueden no cargar el modelo correctamente.
- Exclusivo de Apple silicon; no utilizable en GPU NVIDIA, AMD ni en servidores Linux convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-5bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Colección de variantes: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio (repositorio): https://github.com/Neywa-Labs/mlx-audio
- Pull request de soporte Cohere ASR v2: https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
