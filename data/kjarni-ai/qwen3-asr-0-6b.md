# kjarni-ai/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros desarrollado originalmente por el equipo Qwen (Alibaba) y redistribuido por kjarni-ai en formato safetensors para su uso con la librería nativa Kjarni. El modelo transcribe voz a texto en 30 idiomas, detecta automáticamente el idioma hablado y funciona de forma completamente offline sin necesidad de Python, PyTorch, vLLM ni CUDA.

La relevancia de esta distribución radica en su enfoque de despliegue: Kjarni expone el modelo a través de una librería nativa con bindings para Python, Rust, C#, C++ y Go, y ejecuta la inferencia en CPU o en GPU mediante Vulkan, Metal o DirectX 12 (sin CUDA), lo que permite usarlo en hardware AMD, Intel y Apple además de NVIDIA. El repositorio ocupa aproximadamente 1,6 GB y se descarga en el primer uso.

El modelo está pensado para transcripción de audio en producción y aplicaciones locales, con soporte de segmentación de grabaciones largas en fragmentos de hasta un minuto y generación de subtítulos en formato SRT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en Qwen3-ASR; detalles de arquitectura interna no publicados en la información disponible) |
| Parámetros totales | 782.426.112 (aproximadamente 0,6B según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el audio se procesa en fragmentos de hasta un minuto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 30: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | kjarni |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-0.6B |
| Tamaño del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de encoder/decoder, mecanismo de atención o composición del dataset de entrenamiento). Se trata de una redistribución sin cambios del modelo Qwen/Qwen3-ASR-0.6B de Qwen, empaquetado para la librería Kjarni.

Los datos técnicos disponibles indican que el modelo procesa audio en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio, y que realiza detección automática del idioma además de la transcripción. No se especifican detalles sobre el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá del pipeline de inferencia de Kjarni.

## Capacidades

- Transcripción de voz a texto en 30 idiomas, con detección automática del idioma hablado.
- Fijación manual del idioma mediante el parámetro `language` (por ejemplo, `language="zh"` o `--language zh`).
- Lectura de formatos de audio WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Segmentación automática de grabaciones largas en fragmentos de hasta un minuto, cortados en los puntos de mayor silencio.
- Generación de subtítulos en formato SRT desde la línea de comandos.
- Alineación a nivel de palabra y marcas de hablante mediante el modelo auxiliar Qwen3-ForcedAligner-0.6B (descargado en el primer uso), disponible para chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso y español.
- Ejecución en CPU o GPU mediante Vulkan, Metal o DirectX 12, sin CUDA.
- Bindings nativos para Python, Rust, C#, C++23 y Go.
- No realiza traducción: transcribe en el idioma original.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo puede generar archivos SRT directamente desde la línea de comandos (`kjarni transcribe -m qwen3-asr-0.6b audio.wav --format srt`), lo que simplifica pipelines de postproducción y accesibilidad sin dependencias de Python ni CUDA.
- Transcripción local en entornos sin GPU NVIDIA: al ejecutarse sobre Vulkan, Metal o DirectX 12, es adecuado para equipos con GPU AMD, Intel o Apple, o para servidores solo con CPU, donde un clip de 15 segundos tarda unos 4 segundos en un Intel Core i7-13700.
- Aplicaciones de escritorio y movilidad offline: la librería nativa con bindings para C#, C++, Rust y Go permite integrar transcripción en aplicaciones cliente sin runtime de Python ni descarga de dependencias pesadas, con un modelo de 1,6 GB descargado en el primer uso.
- Procesamiento de reuniones y notas de voz multilingües: la detección automática de idioma entre 30 lenguas y la segmentación de audio largo en fragmentos de un minuto facilitan la transcripción de grabaciones extensas en entornos corporativos.
- Análisis de audio para investigación: la disponibilidad de alineación por palabra en nueve idiomas (vía Qwen3-ForcedAligner) permite construir corpus anotados a nivel de palabra para estudios lingüísticos o entrenamiento de modelos posteriores.
- Integración en pipelines de datos en servidores sin CUDA: al no requerir PyTorch ni vLLM, el modelo se puede desplegar en infraestructura heterogénea (AMD, Intel, Apple) con menor huella de dependencias que las alternativas basadas en Whisper con CUDA.
- Transcripción de contenido en idiomas minoritarios o de menor recursos: el soporte de 30 idiomas, incluidos filipino, macedonio, cantonés o persa, cubre casos que muchos modelos ASR populares no contemplan.

## Benchmarks y rendimiento

Word error rate (%) en FLEURS, 200 clips por idioma, con el idioma indicado al modelo y normalización de Whisper, todo ejecutado a través de Kjarni:

| Idioma | Parakeet TDT 0.6B v3 | Qwen3-ASR 0.6B | Whisper large-v3-turbo | Whisper small |
|---|---|---|---|---|
| Inglés | 6,4 | 5,8 | 6,3 | 9,9 |
| Francés | 6,9 | 9,7 | 7,2 | 15,8 |
| Alemán | 7,6 | 9,0 | 6,9 | 13,1 |
| Español | 5,2 | 6,4 | 4,7 | 7,4 |
| Danés | 20,1 | 39,3 | 15,1 | 38,7 |
| Sueco | 17,7 | 36,7 | 11,0 | 25,5 |
| Noruego | — | — | 10,6 | 26,9 |
| Finés | 15,5 | 50,7 | 10,8 | 29,8 |
| Islandés (45 clips) | — | — | 23,0 | 79,3 |
| Checo | 14,5 | 47,3 | 14,5 | 44,2 |

Una celda vacía indica un idioma que el modelo no admite. El modelo destaca en inglés (5,8 % WER, el mejor de la tabla) y compite en español (6,4 %) y francés (9,7 %), pero queda claramente por detrás en lenguas nórdicas y checo, donde Whisper large-v3-turbo obtiene errores sustancialmente menores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 782 millones de parámetros y pesos en safetensors de 1,6 GB, la inferencia en GPU requiere del orden de 2 GB de memoria, aunque no se publica una cifra oficial.
- GPU recomendadas: el modelo funciona en cualquier GPU compatible con Vulkan, Metal o DirectX 12, incluidas AMD, Intel, Apple y NVIDIA, sin necesidad de CUDA.
- Rendimiento de referencia: en una NVIDIA RTX A2000, un clip de 15 segundos tarda aproximadamente 1 segundo; en un Intel Core i7-13700 en CPU, unos 4 segundos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (1,6 GB) y la ausencia de requisito de CUDA; no se especifican modelos concretos de GPU de consumo validados.
- Opciones de despliegue: librería Kjarni con CLI (`kjarni transcribe`), Python (`Transcriber`), Rust, C#, C++23 y Go. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se publica el dato de latencia del clip de 15 segundos (1 s en RTX A2000, 4 s en i7-13700); no hay cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | WER inglés (FLEURS) | WER español (FLEURS) | Despliegue |
|---|---|---|---|---|---|---|
| Qwen3-ASR 0.6B (esta distribución) | 0,6B | 30 | Apache 2.0 | 5,8 | 6,4 | Kjarni (CPU, Vulkan, Metal, DirectX 12) |
| Parakeet TDT 0.6B v3 | 0,6B | no disponible | no disponible | 6,4 | 5,2 | no disponible en la información |
| Whisper large-v3-turbo | no disponible | no disponible | no disponible | 6,3 | 4,7 | no disponible en la información |
| Whisper small | no disponible | no disponible | no disponible | 9,9 | 7,4 | no disponible en la información |

Qwen3-ASR 0.6B obtiene el mejor WER en inglés de la comparativa, pero Whisper large-v3-turbo y Parakeet TDT 0.6B v3 son mejores en español, francés, alemán, danés, sueco, finés y checo. La ventaja diferencial de esta distribución es el ecosistema de despliegue sin CUDA ni Python y el soporte de 30 idiomas.

## Limitaciones y advertencias

- El modelo no traduce: solo transcribe en el idioma original del audio.
- Rendimiento notablemente inferior a Whisper large-v3-turbo en lenguas nórdicas (danés 39,3 % frente a 15,1 %; sueco 36,7 % frente a 11,0 %; finés 50,7 % frente a 10,8 %) y en checo (47,3 % frente a 14,5 %).
- No admite noruego ni islandés, según la tabla de benchmarks.
- La alineación a nivel de palabra y las marcas de hablante solo están disponibles para chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso y español; en el resto de idiomas los segmentos no tienen palabras.
- El modelo requiere la librería Kjarni para su ejecución; no se documenta compatibilidad con ecosistemas estándar como transformers, vLLM o llama.cpp.
- No se publican datos sobre sesgos, riesgo de alucinación en transcripción, ni detalles de la arquitectura interna o del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la información disponible no detalla restricciones adicionales del modelo base Qwen.
- El repositorio tiene pocas descargas (118) y ningún like en el momento de la consulta, lo que indica una distribución reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo de alineación: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Guía de uso: https://kjarni.ai/blog/qwen3-asr-python-cpu/
- Documentación de Kjarni: https://kjarni.ai
- Comparativa Whisper vs Parakeet vs Qwen3-ASR: https://kjarni.ai/blog/whisper-vs-parakeet/
- Metodología de benchmarks: https://github.com/kjarni-ai/kjarni/blob/main/bench/SPEECH_WER.md
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Clip de muestra: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
