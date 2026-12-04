# kjarni-ai/whisper-large-v3

## Resumen

kjarni-ai/whisper-large-v3 es una república sin modificar de los pesos de OpenAI Whisper large-v3, publicada por kjarni-ai para su uso con la librería nativa Kjarni. El modelo resuelve transcripción de voz a texto y traducción de voz a inglés en 99 idiomas, y su relevancia radica en que permite ejecutar inferencia local sin Python, PyTorch, ffmpeg ni CUDA, lo que simplifica el despliegue en entornos de producción y en hardware heterogéneo.

Se trata de un transformer encoder-decoder de 1.543.490.560 parámetros (aproximadamente 1,55 mil millones), con 128 bins mel y un token específico para cantonés. El contexto de audio se procesa en ventanas de 30 segundos, y las grabaciones de cualquier duración se transcriben por segmentación sucesiva de esas ventanas.

La ficha es relevante ahora porque el ecosistema de ASR local gana una vía de despliegue adicional: los ficheros safetensors, config.json, generation_config.json, tokenizer y vocabulario son idénticos byte a byte a los de openai/whisper-large-v3 en la revisión 06f233fe06e710322aca913c1bc4249a0d71fce1, pero se eliminan las copias PyTorch, TensorFlow y Flax para dejar solo el formato que consume Kjarni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico formato incluido; sin copias PyTorch, TensorFlow ni Flax) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con 128 bins mel en la entrada y un token adicional para cantonés respecto a versiones anteriores. El modelo recibe audio muestreado y lo procesa en ventanas de 30 segundos, generando la transcripción de forma autorregresiva con detección automática de idioma a partir de los primeros 30 segundos, salvo que se fije manualmente.

Los datos de entrenamiento, la composición del corpus y el proceso de ajuste (incluido si hubo RLHF o DPO) no se detallan en la información proporcionada; la model card remite a la model card de OpenAI, al repositorio de Whisper y al paper arXiv:2212.04356 para esos detalles. La innovación destacable de esta publicación no está en el modelo, sino en el empaquetado: se conservan los ficheros safetensors y de tokenización idénticos al original y se eliminan las copias en otros frameworks, de modo que Kjarni puede leer directamente el safetensors sin dependencias de Python, PyTorch, ffmpeg ni CUDA.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma en los primeros 30 segundos.
- Traducción de voz a inglés desde cualquiera de los idiomas soportados mediante la opción de traducción.
- Procesamiento de grabaciones de cualquier duración mediante segmentación en ventanas de 30 segundos.
- Lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin ffmpeg.
- Marcas de tiempo a nivel de palabra cuando se activa la opción correspondiente en las librerías.
- Diarización de hablantes (etiquetado de quién habla en cada segmento y palabra) mediante la integración con Nemotron 3 Diarization.
- Generación de subtítulos en formato SRT y WebVTT.
- Ejecución en GPU mediante Vulkan, Metal o DirectX 12, lo que cubre GPU de NVIDIA, AMD, Intel y Apple sin CUDA.
- API disponible en línea de comandos, Python, Rust, C#, C++ y Go.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera SRT y WebVTT directamente desde la línea de comandos o desde las librerías, con marcas de tiempo por palabra, lo que encaja en flujos de publicación de contenido donde se necesita sincronización fina de subtítulos.
- Transcripción de reuniones y actas: al procesar grabaciones de cualquier duración en ventanas de 30 segundos y admitir diarización de hablantes, permite separar intervenciones y producir actas con atribución de voz.
- Atención al cliente y análisis de llamadas: la transcripción local de audio en 99 idiomas permite indexar y analizar conversaciones sin enviar datos a servicios externos, algo relevante por privacidad y cumplimiento.
- Traducción de contenido audiovisual al inglés: la opción de traducción convierte discurso en cualquiera de los idiomas soportados a texto en inglés, útil para localización de pódcast, entrevistas o material formativo.
- Accesibilidad: generación de transcripciones y subtítulos para vídeos y directos, con soporte de idiomas como español, catalán, gallego, euskera y una lista amplia de lenguas minoritarias.
- Despliegue en hardware heterogéneo: al usar Vulkan, Metal o DirectX 12 en lugar de CUDA, el modelo puede ejecutarse en equipos con GPU AMD, Intel o Apple, lo que facilita su uso en estaciones de trabajo no NVIDIA.
- Integración en aplicaciones nativas: las APIs de Rust, C#, C++ y Go permiten incorporar transcripción en aplicaciones de escritorio o servicios sin arrastrar un runtime de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de OpenAI, al repositorio de Whisper y al paper arXiv:2212.04356 para los datos de evaluación del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 3,1 GB y los pesos safetensors suman 1.543.490.560 parámetros.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la ejecución en GPU usa Vulkan, Metal o DirectX 12, por lo que funcionan GPU de NVIDIA, AMD, Intel y Apple sin CUDA.
- Cabe en GPU de consumo: no se confirma en la información disponible; dado el tamaño de los pesos (3,1 GB en safetensors), es plausible en GPU de consumo con memoria suficiente, pero no se aportan cifras de VRAM.
- Opciones de despliegue: librería Kjarni con APIs en línea de comandos, Python, Rust, C#, C++ y Go; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/whisper-large-v3 | 1.543.490.560 | ventanas de 30 s | 99 | Apache 2.0 | Hugging Face, librería Kjarni |
| openai/whisper-large-v3 | 1.543.490.560 | ventanas de 30 s | 99 | Apache 2.0 | Hugging Face, PyTorch/TensorFlow/Flax |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con openai/whisper-large-v3 es la más relevante: los pesos y ficheros de configuración son idénticos byte a byte, y la diferencia está en el empaquetado (solo safetensors, sin copias en otros frameworks) y en la vía de ejecución (Kjarni frente a PyTorch). No se dispone de datos de benchmarks propios ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; la model card remite a la documentación de OpenAI para el uso previsto y las limitaciones del modelo original.
- Riesgo de alucinación: no se cuantifica en la información disponible; es un riesgo inherente a los modelos generativos de ASR y debe evaluarse en el dominio concreto de despliegue.
- Limitaciones de contexto o idioma: el procesamiento se realiza en ventanas de 30 segundos, y la detección automática de idioma se basa en los primeros 30 segundos, lo que puede fallar en audios con cambios de idioma o ruido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de la librería Kjarni y de la diarización Nemotron 3, que son componentes separados.
- Caveat para producción: no se aportan cifras de VRAM, latencia ni throughput, por lo que el dimensionamiento debe hacerse con pruebas propias; además, la publicación tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir validación comunitaria.
- Dependencia del ecosistema Kjarni: la vía de ejecución descrita requiere instalar Kjarni; no se documenta compatibilidad con otros runners en esta model card.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/whisper-large-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2212.04356
- Repositorio de Whisper: https://github.com/openai/whisper
- Documentación de Kjarni: https://kjarni.ai
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de voz a texto: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Diarización Nemotron 3: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Muestra jfk.wav de whisper.cpp: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
