# nativ-community/cohere-transcribe-2.0-6bit

## Resumen

Cohere Transcribe 2.0 6-bit es una conversión a MLX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por la comunidad nativ-community (mantenida por Neywa Labs). El modelo original lo desarrolla Cohere Labs y está pensado para transcripción de audio con marcas de tiempo a nivel de palabra, selección automática de idioma y dos modos de salida: verbatim (texto literal) y clean (texto editado que elimina muletillas y repeticiones).

La conversión está optimizada para Apple silicon mediante el framework MLX y la librería mlx-audio, lo que permite ejecutar la transcripción de forma local en un Mac sin depender de servicios en la nube. El checkpoint cuantizado ocupa 2,096 GB y cuenta con 2.147.268.983 parámetros, con pesos lineales y de embedding en cuantización afín de 6 bits (group size 64) y el resto de pesos principales en BF16.

Es relevante porque ofrece una alternativa ligera y de licencia Apache 2.0 para transcripción multilingüe (14 idiomas) en hardware de consumo Apple, con soporte de timestamps por palabra y entrada de audio a 16 kHz remuestreada automáticamente. La arquitectura subyacente es Cohere ASR v2, implementada en Transformers y portada a MLX Audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer encoder-decoder para speech-to-text) |
| Parámetros totales | 2.147.268.983 (2,15B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 35 segundos para audio largo) |
| Tipos de cuantización | 6-bit affine, group size 64; pesos principales en BF16; cabezas de alineamiento en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,096 GB (2.095.739.830 bytes) |

## Arquitectura y entrenamiento

El modelo base es Cohere ASR v2, una arquitectura transformer para reconocimiento automático del habla implementada en Transformers (módulo cohere_asr_v2). La conversión a MLX aplica cuantización afín de 6 bits con group size 64 a los pesos lineales y de embedding elegibles, mantiene el resto de pesos principales en BF16 y preserva ambas cabezas de alineamiento en FP32, excluidas de la cuantización, para no degradar las marcas de tiempo por palabra.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La inferencia es greedy y secuencial; el audio largo se divide cerca de puntos de silencio en ventanas de 35 segundos. La decodificación por lotes, la búsqueda por haz (beam search) y una API independiente de alineamiento forzado no están implementadas en este port.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dos modos de transcripción: verbatim (texto literal) y clean (texto editado que elimina muletillas y repeticiones).
- Marcas de tiempo a nivel de palabra, en segundos relativas a la grabación original.
- Selección automática de idioma mediante el valor "auto" (no devuelve etiqueta de idioma detectado).
- Entrada de audio a 16 kHz con remuestreo automático de archivos.
- Ejecución local en Apple silicon mediante MLX y mlx-audio, con CLI y API Python.
- No soporta tool calling, function calling, agentes ni visión; es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción local en Mac para desarrolladores que trabajan con material sensible: el modelo se ejecuta íntegramente en el dispositivo sin enviar audio a la nube, con licencia Apache 2.0.
- Generación de subtítulos con timestamps por palabra: la salida por palabra permite crear ficheros SRT/VTT sincronizados para vídeo o podcasts, usando el modo verbatim o clean según se necesite.
- Actas y notas de reuniones multilingües: la selección automática de idioma y el soporte de 14 lenguas permiten transcribir reuniones en español, inglés o mezclas sin configurar el idioma manualmente.
- Limpieza de transcripciones para publicación: el modo clean elimina muletillas y repeticiones, útil para entrevistas o clases que se van a publicar como texto.
- Indexación y búsqueda de archivos de audio: los timestamps por palabra facilitan alinear la transcripción con el audio para búsqueda, resaltado o recortes automáticos.
- Prototipado rápido en Apple silicon: la instalación con mlx-audio y la CLI permiten integrar transcripción en scripts y pipelines locales sin infraestructura GPU dedicada.
- Preprocesado de datasets de audio para investigación: transcripción por lotes (secuencial) con marcas de tiempo para anotar corpus en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las comprobaciones realizadas son smoke tests funcionales (transcripción verbatim y clean en inglés, una muestra larga en inglés y selección automática de español, todas con timestamps) y no un benchmark completo de precisión, ni una garantía de que las salidas cuantizadas igualen al original.

## Requisitos de hardware

- VRAM/ memoria unificada: el fichero de pesos ocupa 2,096 GB; el consumo pico de memoria no se indica en la model card (el tamaño del fichero no es estimación de memoria pico).
- Hardware objetivo: Apple silicon (Mac con chip M-series). El modelo está empaquetado para MLX, no para CUDA.
- GPU recomendadas: no disponible para CUDA; en Apple silicon se requiere un Mac compatible con MLX 0.32.4.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente (los pesos son de ~2,1 GB, más overhead de ejecución).
- Despliegue: mlx-audio (revisión validada del PR #1281), CLI `python -m mlx_audio.stt.generate`, API Python `mlx_audio.stt.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este port.
- Latencia y throughput: no disponibles; la inferencia es greedy y secuencial, sin decodificación por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| nativ-community/cohere-transcribe-2.0-6bit | 2,15B | ventanas de 35 s para audio largo | 14 | Apache 2.0 | MLX safetensors (Apple silicon) |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible en la información | no disponible | 14 | Apache 2.0 | Transformers (referencia) |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Las comprobaciones de validación son smoke tests funcionales, no un benchmark de precisión; no se garantiza que la salida cuantizada sea idéntica al modelo original.
- La inferencia es greedy y secuencial; no hay decodificación por lotes ni beam search en este port.
- El audio largo se divide en ventanas de 35 segundos cerca de puntos de silencio, lo que puede afectar a la continuidad en grabaciones con ruido o sin pausas claras.
- La selección automática de idioma no devuelve una etiqueta con el idioma detectado.
- No hay API independiente de alineamiento forzado.
- Riesgo de alucinación y errores de transcripción inherentes al modelo base; la model card remite a la del original para usos previstos y limitaciones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y del port.
- Dependencia de una revisión concreta de mlx-audio (PR #1281) y de MLX 0.32.4; la compatibilidad futura no está garantizada.
- Plataforma limitada a Apple silicon; no hay soporte CUDA en este port.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/cohere-transcribe-2.0-6bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Colección de variantes: https://huggingface.co/collections/nativ-community/cohere-transcribe-2-6b16d7aef6acfa8e2e3e6e85
- Nativ: https://runnativ.ai
- MLX Audio: https://github.com/Neywa-Labs/mlx-audio
- PR de MLX Audio con soporte Cohere ASR v2: https://github.com/Neywa-Labs/mlx-audio/pull/1281
- Implementación de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/cohere_asr_v2
