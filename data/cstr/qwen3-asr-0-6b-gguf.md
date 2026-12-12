# cstr/qwen3-asr-0.6b-GGUF

## Resumen

Qwen3-ASR 0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Alibaba, construido como un speech-LLM: combina un codificador de audio de estilo Whisper con un LLM Qwen3 de 0.6B parámetros que genera la transcripción de forma autorregresiva. El repositorio `cstr/qwen3-asr-0.6b-GGUF` es una conversión a formato GGUF/ggml realizada por el usuario cstr, pensada para ejecutarse con la CLI `qwen3-asr-main` del proyecto CrispASR, lo que permite desplegar el modelo en CPU sin necesidad de GPU.

El modelo cubre 30 idiomas y 22 dialectos chinos con detección automática de idioma, y reporta un WER medio del 6,42 % en el Open ASR Leaderboard de Hugging Face. Su licencia Apache-2.0 lo hace apto para uso comercial sin restricciones adicionales. La conversión GGUF incluye varias cuantizaciones (F16, Q8_0, Q4_K, Q3_K e imatrix) con un tamaño mínimo de 585 MB, lo que lo sitúa en el rango de modelos desplegables en hardware de consumo.

Este repositorio es relevante ahora porque demuestra que un modelo ASR de calidad competitiva puede ejecutarse en CPU con velocidad superior al tiempo real (variante Q4_K en 4 núcleos), abriendo la transcripción local a entornos sin GPU. La versión Q4_K fue recalibrada en diciembre de 2026 para mejorar la precisión en tensores sensibles y evitar transcripciones vacías.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Speech-LLM: codificador de audio (subsampler 2D-conv + 18 capas Transformer + proyector 896→1024) + LLM Qwen3 0.6B (28 capas, GQA 16/8, head_dim=128, Q-norm/K-norm, SwiGLU, RoPE θ=1e6) |
| Parámetros totales | 938.034.704 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, Q8_0, Q4_K, Q4_K con importance matrix, Q3_K con importance matrix |
| Idiomas soportados | 30 idiomas (ar, cs, da, de, el, en, es, fa, fi, fil, fr, hi, hu, id, it, ja, ko, mk, ms, nl, pl, pt, ro, ru, sv, th, tr, vi, yue, zh) + 22 dialectos chinos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura speech-LLM en la que un codificador de audio de estilo Whisper procesa la señal: un subsampler de convolución 2D reduce la secuencia, seguido de 18 capas Transformer y una cabeza proyectora que transforma las representaciones de 896 a 1024 dimensiones. Los frames resultantes se insertan mediante empalme de embeddings en las posiciones del token `<|audio_pad|>` dentro de un prompt ChatML, y un LLM Qwen3 de 0.6B (28 capas, atención GQA con 16 cabezas de consulta y 8 de clave/valor, head_dim=128, Q-norm y K-norm, activación SwiGLU, RoPE con θ=1e6) genera la transcripción de forma autorregresiva.

El runtime de Qwen3-ASR incluye una caché KV persistente, de modo que la decodificación por token es O(1) respecto al tamaño de la caché en lugar de requerir re-forward completos O(N). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión GGUF no modifica los pesos más allá de la cuantización; las variantes con importance matrix se calibraron con estadísticas de activación obtenidas al pasar audio real por el modelo F16, usando una muestra CC0 de Mozilla Common Voice en inglés y alemán.

## Capacidades

- Reconocimiento automático del habla con generación de transcripciones autorregresivas.
- Detección automática de idioma entre 30 idiomas y 22 dialectos chinos.
- Transcripción multilingüe en una sola pasada sin especificar el idioma de antemano.
- Manejo de audio de larga duración: un clip de 145 segundos se transcribe limpiamente en una pasada con la torre de audio en Q8_0.
- Procesamiento en CPU con velocidad superior al tiempo real en la variante Q4_K sobre 4 núcleos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada más allá de la transcripción.

## Casos de uso

- Transcripción local en CPU: la variante Q4_K (669 MB) se ejecuta más rápido que el tiempo real en un procesador de 4 núcleos, lo que permite transcribir reuniones o notas de voz en portátiles sin GPU.
- Subtitulado de vídeo multilingüe: la detección automática de idioma y la cobertura de 30 idiomas permiten generar subtítulos en lotes de contenido en varios idiomas sin configurar el idioma por archivo.
- Atención al cliente basada en voz: integrado en un pipeline de ASR previo a un LLM de respuesta, transcribe llamadas en tiempo real en hardware modesto gracias a su reducido tamaño.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones históricas para indexación y búsqueda textual, con la variante Q8_0 (961 MB) para mayor fidelidad.
- Investigación en ASR: el formato GGUF y las variantes imatrix permiten reproducir experimentos de cuantización y comparar precisión frente a F16 con el conjunto de calibración publicado.
- Despliegue en dispositivos edge: el tamaño de 585 MB de la variante Q3_K permite empaquetar el modelo en entornos con memoria limitada, aceptando una pérdida de precisión en árabe, coreano, ruso y alemán.
- Evaluación de calidad de transcripción: la matriz de importancia publicada (913 KB) permite recalibrar otras cuantizaciones y comparar el error medio frente a la referencia F16.

## Benchmarks y rendimiento

Datos de error medidos por el autor sobre 41 clips cortos (FLEURS test, primeros 4 archivos de 10 idiomas, `jfk.wav` y una grabación de 3 minutos en inglés), con CER para zh/yue/ja y WER para el resto, idioma detectado automáticamente:

| Variante | Error medio (41 clips) | Clip largo (3 min) | Transcripciones vacías |
|---|---:|---:|---:|
| F16 | 0,111–0,112 | 0,071 | 0 |
| Q4_K anterior | 0,137 | 0,071 | 0 |
| Q4_K actual | 0,121–0,129 | 0,076–0,084 | 0 |
| Q4_K imatrix anterior | 0,123 | 0,089 | — |
| Q4_K imatrix actual | 0,116 | 0,084 | — |
| Q3_K imatrix | 0,148 | — | 8 (versión previa) |

El WER medio reportado en el Open ASR Leaderboard de Hugging Face es del 6,42 %. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para inferencia en CPU mediante ggml.
- Tamaño en disco según cuantización: F16 1,88 GB, Q8_0 961 MB, Q4_K 669 MB, Q3_K 585 MB.
- GPU recomendadas: no se especifican; el runtime objetivo es CPU. Cualquier GPU con suficiente memoria podría alojar las variantes F16 o Q8_0, pero no se documenta soporte GPU específico.
- Cabe en hardware de consumo: sí, en CPU de 4 núcleos la variante Q4_K supera el tiempo real.
- Opciones de despliegue: CLI `qwen3-asr-main` del proyecto CrispASR (CrispStrobe/CrispASR). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: Q4_K más rápido que tiempo real en 4 núcleos de CPU; no se proporcionan cifras exactas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen3-ASR 0.6B (este, GGUF) | 938 M | 30 + 22 dialectos | Apache-2.0 | GGUF | Speech-LLM, CPU, WER 6,42 % en Open ASR Leaderboard |
| Whisper large-v3 | ~1.550 M | ~99 | MIT | Safetensors, GGUF | Encoder-decoder clásico, mayor tamaño |
| Whisper small | ~244 M | ~99 | MIT | Safetensors, GGUF | Menor precisión, menor tamaño |
| Qwen3-ASR 0.6B original | 938 M | 30 + 22 dialectos | Apache-2.0 | Safetensors | Pesos sin cuantizar, requiere runtime propio |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La variante Q3_K imatrix muestra un rendimiento notablemente inferior en árabe, coreano, ruso y alemán; una versión previa produjo 8 transcripciones vacías en el conjunto de prueba.
- Las cuantizaciones por debajo de Q8_0 en la torre de audio provocaban bucles de repetición en audio largo; las versiones actuales mantienen la torre en Q8_0 para evitarlo, pero las variantes Q4_K y Q3_K siguen siendo más débiles que F16.
- Riesgo de alucinación y de transcripciones vacías con detección automática de idioma en configuraciones de baja precisión, documentado en la recalibración de Q4_K.
- No se documentan sesgos específicos; como modelo entrenado con datos multilingües, puede heredar sesgos de sus corpus de entrenamiento.
- Longitud de contexto no disponible; el comportamiento en audios muy largos más allá de 145 segundos no está documentado.
- Licencia Apache-2.0 permite uso comercial, pero el runtime CrispASR y la CLI `qwen3-asr-main` deben evaluarse por separado.
- La información de entrenamiento (tokens, dataset, RLHF) no está disponible, lo que limita la evaluación de riesgos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/qwen3-asr-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Issue sobre bucles de repetición en audio largo: https://github.com/CrispStrobe/CrispASR/issues/218
- Conjunto de calibración imatrix: https://huggingface.co/datasets/cstr/crispasr-imatrix-calib
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Mozilla Common Voice: https://commonvoice.mozilla.org
