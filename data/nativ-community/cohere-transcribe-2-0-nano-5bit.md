# nativ-community/cohere-transcribe-2.0-nano-5bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por CohereLabs, distribuido aquí como conversión cuantizada a 5 bits para MLX por parte de la comunidad nativ-community (Neywa Labs Inc.). El modelo resuelve el problema de transcripción de audio a texto en local sobre Apple Silicon, con soporte para modo verbatim o texto limpio, selección automática de idioma y marcas de tiempo a nivel de palabra. Es relevante porque permite ejecutar ASR multilingüe de calidad en hardware de consumo Mac, sin depender de servicios en la nube.

La arquitectura subyacente es Cohere ASR v2, implementada en Transformers, con 455.985.527 parámetros totales (0,45B). Esta versión concreta aplica cuantización afín de 5 bits con tamaño de grupo 64 a los pesos lineales y de embedding elegibles, mientras que el resto de pesos principales permanecen en BF16 y las dos cabezas de alineamiento se mantienen en FP32 y excluidas de la cuantización. El resultado es un repositorio de 0,4 GB (415.038.942 bytes en pesos) frente al checkpoint original.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. La inferencia es greedy y secuencial, con segmentación de audio largo en ventanas de 35 segundos cerca de puntos de silencio. No implementa decodificación por lotes, beam search ni API de alineamiento forzado independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer encoder-decoder para ASR, según implementación de Transformers) |
| Parámetros totales | 455.985.527 (0,45B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio segmentado en ventanas de 35 s) |
| Tipos de cuantización | 5-bit affine, group size 64 en pesos lineales y embeddings elegibles; resto en BF16; cabezas de alineamiento en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Frecuencia de muestreo de entrada | 16 kHz (remuestreo automático) |
| Tamaño de pesos | 415.038.942 bytes (~0,415 GB) |
| Librería | mlx |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura corresponde a Cohere ASR v2, un modelo de reconocimiento del habla implementado en la librería Transformers de Hugging Face, que sirve como referencia para este port. El modelo original tiene 0,45B parámetros y está diseñado para transcripción con marcas de tiempo a nivel de palabra, lo que implica cabezas de alineamiento específicas que en esta conversión se preservan en FP32 para no degradar la precisión temporal.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del port indica que la validación realizada consiste en comprobaciones funcionales (recarga con `strict=True`, transcripción verbatim y clean en inglés, una muestra más larga y selección automática de español, todas con marcas de tiempo), así como verificación de integridad de shards e índices y preservación exacta de los tensores FP32 de alineamiento. Se trata de pruebas de humo, no de un benchmark de precisión completo.

La innovación técnica destacable de este port es la cuantización afín de 5 bits con group size 64 aplicada selectivamente, manteniendo las cabezas de alineamiento en FP32. La inferencia es greedy y secuencial, sin decodificación especulativa ni atención lineal. El audio largo se divide en ventanas de 35 segundos cerca de puntos de baja energía.

## Capacidades

- Transcripción de audio a texto con dos modos: `verbatim` (texto literal) y `clean` (elimina muletillas y repeticiones).
- Selección automática de idioma (`language="auto"`) o forzado mediante código ISO (`"en"`, `"es"`, etc.).
- Marcas de tiempo a nivel de palabra (`word_timestamps=True`), con tiempos en segundos relativos a la grabación original.
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Procesamiento de audio largo mediante segmentación automática en ventanas de 35 segundos.
- Entrada de audio a 16 kHz con remuestreo automático de archivos.
- Interfaz Python (`mlx_audio.stt.load` + `generate`) y CLI (`python -m mlx_audio.stt.generate`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa audio largo dividiéndolo en ventanas de 35 segundos y devuelve marcas de tiempo por palabra, lo que permite generar actas sincronizadas sin enviar audio a la nube.
- Subtitulado automático de vídeo: las marcas de tiempo a nivel de palabra facilitan la alineación de subtítulos en herramientas de edición, con modo `clean` para eliminar muletillas del texto mostrado.
- Dictado y notas de voz en Mac: al ejecutarse sobre Apple Silicon con MLX y ocupar ~0,4 GB de pesos, cabe en portátiles con memoria unificada modesta y permite dictado offline con selección automática de idioma.
- Atención al cliente y análisis de llamadas: transcripción verbatim de conversaciones telefónicas en varios idiomas para su posterior indexación o análisis, manteniendo la privacidad al no salir el audio del equipo.
- Investigación cualitativa y periodismo: transcripción de entrevistas en español, inglés, francés u otros idiomas soportados con marcas temporales para citas verificables y búsqueda por segmento.
- Accesibilidad: generación de transcripciones en tiempo casi real de contenido hablado para personas con discapacidad auditiva, en local y sin coste por minuto de API.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la CLI permite automatizar la transcripción a JSON de colecciones de audios, aunque sin decodificación por lotes nativa (secuencial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del port solo reporta comprobaciones funcionales (transcripción verbatim y clean en inglés, una muestra más larga y selección automática de español, todas con marcas de tiempo) y verificación de integridad de pesos, sin métricas de precisión como WER ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan ~0,415 GB; la memoria pico de inferencia no se documenta y la model card advierte explícitamente que el tamaño del archivo de pesos no es una estimación de memoria pico.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni para CPU convencional mediante este port.
- Cabe en Mac de consumo: sí, por el reducido tamaño de pesos; se recomienda un Mac con memoria unificada suficiente para el modelo más los buffers de audio (no cuantificado en la información disponible).
- Despliegue: MLX con `mlx-audio` (revisión validada `972abd575e6ac0e52026c4ced37bca1624ca50c7` y `mlx==0.32.4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este port.
- Latencia y throughput: no disponibles. La inferencia es greedy y secuencial, sin decodificación por lotes ni beam search.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto/segmentación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-5bit (este) | 0,45B | 14 | Ventanas de 35 s | Apache 2.0 | MLX, safetensors |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 0,45B | 14 | Ventanas de 35 s | Apache 2.0 | Transformers |
| Otras variantes de la colección Nativ | No disponible | No disponible | No disponible | Apache 2.0 (según colección) | MLX |

No se dispone en la información proporcionada de datos de rendimiento (WER) ni de especificaciones de modelos competidores de la misma categoría, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La validación realizada son pruebas de humo funcionales, no un benchmark de precisión; no se garantiza que las salidas cuantizadas igualen al modelo original.
- Inferencia greedy y secuencial: sin decodificación por lotes ni beam search, lo que limita el throughput en producción.
- La selección automática de idioma no devuelve la etiqueta del idioma detectado.
- No existe API de alineamiento forzado independiente en este port.
- El audio largo se segmenta en ventanas de 35 segundos cerca de puntos de silencio, lo que puede introducir cortes en frases si no hay pausas claras.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso, con acentos marcados o con solapamiento de hablantes.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo original para usos previstos y limitaciones adicionales.
- Dependencia de una revisión concreta de `mlx-audio` (PR #1281) y de `mlx==0.32.4`; otras versiones pueden no ser compatibles.
- El tamaño del archivo de pesos no es una estimación de memoria pico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-nano-5bit
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Colección de variantes Cohere Transcribe 2: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio: https://github.com/Neywa-Labs/mlx-audio
- PR de soporte Cohere ASR v2 en MLX Audio: https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia Cohere ASR v2 en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
