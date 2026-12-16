# DictionLabs/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 2.147 millones de parámetros, desarrollado por Cohere y Cohere Labs. Es el sucesor de `cohere-transcribe-03-2026` y está diseñado para transcribir audio en 14 idiomas con detección automática del idioma hablado, marcas de tiempo a nivel de palabra y la capacidad de actuar como alineador forzado (forced aligner).

El modelo emplea una arquitectura Conformer encoder-decoder: un encoder FastConformer con embeddings posicionales rotatorios, normalización QK, SwiGLU y RMSNorm extrae representaciones acústicas, mientras que un decoder Transformer ligero con grouped-query attention genera los tokens. Dos cabezas pequeñas sobre el encoder predicen las marcas temporales de las palabras con una resolución de 10 ms.

Su relevancia radica en que ofrece una alternativa Apache 2.0 de tamaño contenido (2B parámetros, repo de 4,3 GB) para transcripción multilingüe con funcionalidades avanzadas (timestamps, detección de idioma, modo verbatim o limpio) que normalmente requieren modelos propietarios o de mayor tamaño. Existe además un hermano menor, Cohere Transcribe 2.0 Nano, con 450M parámetros y las mismas funcionalidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer + Transformer decoder) |
| Parametros totales | 2.147.302.279 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio >35 s se segmenta automáticamente en puntos silenciosos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer encoder-decoder. El encoder es un FastConformer con embeddings posicionales rotatorios (RoPE), normalización QK, activaciones SwiGLU y RMSNorm. El decoder es un Transformer ligero con grouped-query attention que genera los tokens de transcripción. Sobre el encoder se añaden dos cabezas pequeñas que predicen las marcas temporales a nivel de palabra con resolución de 10 ms, reutilizando la misma pasada del encoder que produce la transcripción.

El entrenamiento se realizó desde cero con objetivo de entropía cruzada supervisada sobre los tokens de salida. Las dos cabezas de timestamps se entrenan con Bayes-risk CTC y entropía cruzada binaria. La entrada es una forma de onda de audio convertida a espectrograma log-Mel; los archivos y URLs se re-muestrean a 16 kHz y el audio multicanal se promedia a mono. El audio de más de 35 segundos se divide automáticamente en puntos silenciosos y se recompone mediante `audio_chunk_index`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino mandarín.
- Detección automática del idioma hablado, o selección manual del idioma mediante código (`ar`, `de`, `el`, `en`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, obtenidas de la misma pasada del encoder que la transcripción.
- Alineación forzada (forced alignment) de transcripciones con el audio.
- Dos modos de transcripción: verbatim (conserva muletillas y repeticiones) y clean (transcripción limpia).
- Segmentación automática de audio largo (>35 s) en puntos silenciosos con recomposición mediante `audio_chunk_index`.
- Decodificación greedy por defecto, con soporte de beam search mediante `num_beams`.
- Entrada de audio como ruta de archivo, URL o array mono a 16 kHz, o lista de ellos.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Transcripción de reuniones y entrevistas multilingües: el modelo detecta automáticamente el idioma y produce transcripciones con marcas de tiempo por palabra, lo que facilita la generación de actas y la navegación por el audio.
- Subtitulado y accesibilidad: los timestamps a 10 ms permiten generar subtítulos sincronizados para vídeo en cualquiera de los 14 idiomas soportados.
- Análisis de llamadas de atención al cliente: el modo verbatim conserva muletillas y repeticiones, útil para análisis de calidad y cumplimiento, mientras que el modo clean sirve para resúmenes posteriores.
- Alineación forzada de guiones o transcripciones existentes: el modelo puede alinear texto conocido con el audio para verificar o sincronizar contenido, por ejemplo en doblaje o auditoría de medios.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps permite construir índices buscables sobre grandes volúmenes de audio en múltiples idiomas.
- Pipelines de ASR en producción: al ser compatible con Transformers (v5.27.0+, Python 3.11+) y con endpoints, puede desplegarse para inferencia por lotes de alto rendimiento o servicio online.
- Investigación en ASR: al ser de pesos abiertos y Apache 2.0, sirve como base para fine-tuning en dominios específicos o para evaluación en el leaderboard de ASR de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.147 millones de parámetros en precisión completa (fp32) se requerirían aproximadamente 8,6 GB solo para pesos, y en fp16/bf16 unos 4,3 GB, a lo que habría que sumar el overhead de activaciones y audio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; por tamaño de pesos, un modelo de 2B en fp16 podría caber en GPUs de consumo con 8 GB o más de VRAM, pero no se aporta confirmación oficial.
- Opciones de despliegue: Transformers nativo (v5.27.0+, Python 3.11+), con soporte para `device_map="auto"`; la model card menciona una sección de serving y high-throughput inference, pero no detalla las herramientas concretas (vLLM, TGI, llama.cpp, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 | ~2B | no disponible (segmenta >35 s) | 14 | Apache 2.0 | Timestamps, deteccion de idioma, forced alignment |
| Cohere Transcribe 2.0 Nano | 450M | no disponible | 14 (mismas funcionalidades) | Apache 2.0 | Hermano menor, mismas features |
| cohere-transcribe-03-2026 | no disponible | no disponible | no disponible | no disponible | Predecesor del modelo |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: solo cubre 14 idiomas; el audio superior a 35 segundos se segmenta automáticamente en puntos silenciosos, lo que puede afectar a audio con pocas pausas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: requiere Transformers v5.27.0 o superior y Python 3.11+; la entrada debe ser audio a 16 kHz mono (se re-muestrea y promedia automáticamente); no se han publicado benchmarks oficiales en la información disponible, por lo que la evaluación de calidad debe hacerse con datos propios.
- El repositorio de Hugging Face asociado a esta ficha (DictionLabs/cohere-transcribe-2.0) muestra 0 descargas y 0 likes en el momento de la consulta, y el autor listado no coincide con Cohere Labs; conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/cohere-transcribe-2.0
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Modelo hermano Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
