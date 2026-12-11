# cstr/qwen3-asr-1.7b-GGUF

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Alibaba Qwen, publicado originalmente en Hugging Face como `Qwen/Qwen3-ASR-1.7B`. Este repositorio concreto, `cstr/qwen3-asr-1.7b-GGUF`, es una conversión a formato GGUF realizada por el usuario cstr para su uso con el motor CrispASR, e incluye varias cuantizaciones optimizadas para inferencia en CPU y GPU de consumo. El modelo soporta 30 idiomas y 22 dialectos chinos, además de voz cantada y canciones con música de fondo, con entradas de audio de hasta 5 minutos.

La arquitectura combina un codificador de audio de estilo Whisper (24 capas, dimensión 1024, 16 cabezas, activación GELU) con un proyector MLP de 2 capas y un decodificador LLM basado en Qwen3 (28 capas, dimensión 2048, 16 cabezas de consulta y 8 de clave/valor, SwiGLU, vocabulario de 151.936 tokens). Aunque la etiqueta del repositorio indica "1.7B", los pesos en safetensors suman 2.349.243.536 parámetros totales, lo que refleja el cómputo conjunto del codificador de audio, el proyector y el decodificador.

Su relevancia actual radica en que ofrece un ASR multilingüe de alta calidad en un paquete que cabe en hardware modesto: la cuantización Q4_K ocupa unos 1,6 GB y funciona a 0,2x tiempo real en CPU con 4 hilos, con transcripción perfecta en la muestra JFK. La licencia Apache 2.0 facilita su adopción comercial, y el trabajo de cuantización documentado (re-cuantización de tensores sensibles, matrices de importancia, encoder de audio a Q8_0) lo convierte en una opción práctica para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio estilo Whisper (24 capas, d=1024, 16 cabezas, GELU) + proyector MLP de 2 capas (1024 → GELU → 2048) + decodificador LLM Qwen3 (28 capas, d=2048, 16 cabezas Q / 8 KV, head_dim=128, SwiGLU) |
| Parametros totales | 2.349.243.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entradas de audio de hasta 5 minutos) |
| Tipos de cuantizacion | Q4_K, Q4_K + imatrix, Q8_0, F16, matriz de importancia (imatrix) |
| Idiomas soportados | 30 idiomas (incluye en, zh, ja, ko, de, fr, es, pt, ru, it, ar) + 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR híbrido que combina un codificador de audio de 24 capas inspirado en Whisper (dimensión 1024, 16 cabezas de atención, activación GELU) con un proyector MLP de dos capas que transforma las representaciones de audio (1024 → GELU → 2048) antes de pasarlas a un decodificador LLM basado en Qwen3. Este decodificador tiene 28 capas, dimensión 2048, 16 cabezas de consulta y 8 de clave/valor, head_dim de 128, activación SwiGLU y un vocabulario de 151.936 tokens con tokenizador GPT-2 BPE. El RoPE theta es de 1.000.000, lo que permite manejar secuencias largas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del repositorio GGUF no incluye estos datos; únicamente documenta el proceso de conversión y cuantización. La innovación técnica destacable de esta conversión es el tratamiento diferenciado de tensores: las matrices `attn_v` y `ffn_down` del LLM se cuantizan a Q6_K en lugar de Q4_K, y las proyecciones de entrada y salida del codificador de audio (`audio.conv_out`, `proj1`, `proj2`) se mantienen en F16, lo que reduce el error medio de 0,103 a 0,091 frente a la cuantización Q4_K anterior. Además, el codificador de audio se mantiene a Q8_0 en la versión re-cuantizada de 2026-07 para evitar transcripciones vacías o repetidas, con una similitud coseno frente a F16 que pasa de 0,9632 a 0,9989 en el mínimo.

## Capacidades

- Reconocimiento automático del habla multilingüe en 30 idiomas y 22 dialectos chinos, incluyendo mandarín, cantonés, japonés, coreano, francés, español, ruso, árabe, inglés y alemán, entre otros.
- Transcripción de voz cantada y canciones con música de fondo, una capacidad poco habitual en modelos ASR convencionales.
- Procesamiento de audio de hasta 5 minutos de duración en una sola pasada.
- Detección automática del idioma del audio, sin necesidad de especificar el idioma de entrada.
- Modo de traducción: transcribe audio en un idioma y lo traduce a otro idioma objetivo (por ejemplo, `--translate --target-lang en`).
- Soporte de indicación explícita de idioma mediante el parámetro `-l` para mejorar la precisión cuando se conoce el idioma de origen.
- Integración con el motor CrispASR para inferencia en CPU y GPU, con backend específico `qwen3`.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo puede procesar audio de hasta 5 minutos por pasada y detectar automáticamente el idioma, lo que lo hace adecuado para equipos multilingües que necesitan actas o resúmenes a partir de grabaciones. Su cuantización Q4_K de 1,6 GB permite ejecutarlo en servidores sin GPU dedicada.
- Subtitulado automático de vídeo multilingüe: con soporte para 30 idiomas y modo de traducción, se puede generar una pista de subtítulos en inglés a partir de audio en español, japonés o árabe, integrándolo en pipelines de postproducción.
- Atención al cliente por voz: la transcripción en tiempo casi real (0,2x tiempo real en CPU con 4 hilos) permite alimentar sistemas de análisis de llamadas o chatbots telefónicos, con la ventaja de que el modelo cabe en un contenedor ligero.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de podcasts, entrevistas o archivos de radio para indexación y búsqueda full-text, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Investigación lingüística y dialectología: el soporte de 22 dialectos chinos y la capacidad de transcribir voz cantada lo hacen útil para estudios de variación dialectal o análisis de corpus musical.
- Transcripción de notas de voz en aplicaciones móviles o de escritorio: la cuantización Q4_K (1,6 GB) y el rendimiento en CPU permiten desplegar el modelo localmente en equipos de consumo, preservando la privacidad del audio del usuario.
- Generación de actas para personas con discapacidad auditiva: la combinación de detección automática de idioma y traducción facilita la accesibilidad en entornos educativos o institucionales multilingües.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se centran en el error de transcripción (CER para chino, cantonés y japonés; WER para el resto) medido sobre 42 clips: los primeros 4 archivos de FLEURS test en cada uno de 10 idiomas, la muestra `jfk.wav` y una grabación de 3 minutos en inglés, con detección automática de idioma.

| Metrica | F16 | Q4_K anterior | Q4_K actual | Q4_K + imatrix |
|---|---|---|---|---|
| Error medio, 41 clips cortos | 0,080 | 0,103 | 0,091 | 0,0889 |
| Grabación de 3 minutos | 0,202 | 0,177 | 0,160 | 0,165 |
| Transcripciones vacías | 0 | 0 | 0 | 0 |
| Coreano (4 clips) | 0,238 | 0,273 | 0,273 | 0,304 |
| Cantonés (4 clips) | 0,144 | 0,162 | 0,162 | 0,153 |

En la muestra JFK (11 segundos, inglés), la cuantización Q4_K funciona a 0,2x tiempo real en CPU con 4 hilos y logra transcripción perfecta. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, ya que se trata de un modelo especializado en ASR y no en tareas de lenguaje general.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q4_K ~1,6 GB; Q8_0 ~2,5 GB; F16 ~4,7 GB (necesita ~5 GB de RAM).
- GPU recomendadas: no se especifican en la información disponible; el modelo está optimizado para CPU a través de CrispASR, y por su tamaño cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs con 6 GB o más de VRAM; la Q4_K cabe incluso en iGPU y sistemas con 2 GB de RAM libre.
- Opciones de despliegue: CrispASR (motor principal documentado, con backend `qwen3`), y al ser GGUF es compatible con llama.cpp y ecosistemas derivados; no se documenta soporte explícito para vLLM o TGI en la información disponible.
- Latencia y throughput: 0,2x tiempo real en CPU con 4 hilos para Q4_K en la muestra JFK; no se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (este, GGUF) | 2.349.243.536 | Hasta 5 min | 30 + 22 dialectos | Apache 2.0 | GGUF |
| Whisper large-v3 | ~1.550 M | 30 s por ventana | ~99 idiomas | MIT | Safetensors, GGUF, etc. |
| Whisper large-v3-turbo | ~809 M | 30 s por ventana | ~99 idiomas | MIT | Safetensors, GGUF, etc. |

La comparación con Whisper es la más directa por categoría (ASR multilingüe open source). Whisper large-v3 soporta más idiomas (~99 frente a 30) y tiene licencia MIT, pero procesa audio en ventanas de 30 segundos, mientras que Qwen3-ASR-1.7B maneja hasta 5 minutos por pasada y añade soporte de voz cantada y dialectos chinos. No se dispone de datos de benchmarks comparativos directos entre ambos modelos en la información proporcionada, por lo que no se pueden establecer conclusiones cuantitativas sobre precisión relativa.

## Limitaciones y advertencias

- La cuantización Q4_K introduce un incremento del error medio frente a F16 (0,091 frente a 0,080 en clips cortos), aunque sigue dentro de los umbrales aceptables del proceso de cuantización de CrispASR.
- El rendimiento en coreano empeora con la cuantización Q4_K + imatrix (0,304 frente a 0,273 del Q4_K simple), por lo que la matriz de importancia no mejora de forma uniforme en todos los idiomas.
- El codificador de audio debe mantenerse a Q8_0 o superior; versiones anteriores con el encoder a Q4_K producían transcripciones vacías o frases repetidas en audio largo (documentado en CrispASR issues #218 y #240).
- El modelo está especializado exclusivamente en ASR; no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto general.
- Aunque la licencia es Apache 2.0, el modelo base es de Alibaba Qwen y se debe verificar el cumplimiento de las condiciones de uso de Qwen en despliegues comerciales.
- No se documentan sesgos específicos del modelo en la información disponible; como todo sistema ASR, puede presentar diferencias de precisión entre idiomas, acentos y condiciones acústicas.
- La información sobre el entrenamiento (datos, tokens, RLHF/DPO) no está disponible, lo que limita la evaluación de riesgos de alucinación o sesgo.
- El repositorio GGUF depende de CrispASR como motor principal; otros motores compatibles con GGUF pueden no soportar la arquitectura híbrida audio-LLM sin adaptaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/qwen3-asr-1.7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante HF del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
- Dataset de calibración imatrix: https://huggingface.co/datasets/cstr/crispasr-imatrix-calib
- Issue CrispASR #218: https://github.com/CrispStrobe/CrispASR/issues/218
- Issue CrispASR #240: https://github.com/CrispStrobe/CrispASR/issues/240
- Run de cuantización Q4_K: https://github.com/CrispStrobe/CrispASR/actions/runs/48053581417
- Run de cuantización Q4_K + imatrix: https://github.com/CrispStrobe/CrispASR/actions/runs/48611592083
