# ghostwriter-app/whisper-base.en-gguf

## Resumen

whisper-base.en-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla openai/whisper-base.en, empaquetada por el usuario ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ del pipeline de Whisper. El modelo original lo desarrolló OpenAI y se presentó en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Resuelve la transcripción de audio en inglés sin necesidad de ajuste fino, gracias a un entrenamiento con 680.000 horas de audio etiquetado mediante supervisión débil.

La arquitectura es un transformer encoder-decoder de tipo secuencia a secuencia que procesa ventanas de 30 segundos y permite decodificación por fragmentos para audio largo. Con 72,6 millones de parámetros, es la variante "base" en su versión monolingüe inglesa, lo que la hace más rápida que el modelo multilingüe del mismo tamaño. El repositorio ocupa 0,7 GB e incluye seis cuantizaciones (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 292 MB a 59 MB.

Su relevancia actual radica en que ofrece una vía de despliegue ligera y portable: al estar en GGUF y orientado a transcribe.cpp, puede ejecutarse en CPU y en aceleradores Metal o Vulkan sin depender de PyTorch. La licencia Apache-2.0, heredada del modelo base, facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) |
| Parametros totales | 72.609.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos con decodificación por fragmentos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder entrenado por OpenAI con 680.000 horas de audio etiquetado mediante supervisión débil a gran escala. La variante base.en se entrenó exclusivamente con datos en inglés y para la tarea de reconocimiento del habla, no de traducción. El encoder procesa espectrogramas de ventanas de 30 segundos y el decoder genera la transcripción de forma autorregresiva; para audio más largo se aplica decodificación por fragmentos.

Esta conversión concreta se generó a partir del commit 911407f del modelo original, fijado el 2026-04-25, y se validó frente a la referencia de transformers en el commit 0a26478 de transcribe.cpp el 2026-09-13. No se documentan en la información disponible procesos de RLHF, DPO ni innovaciones adicionales de decodificación más allá de la decodificación por fragmentos propia de Whisper. La conversión a GGUF aplica cuantizaciones de bloque (Q4_K_M a Q8_0) manteniendo una calidad de transcripción muy estable, con variaciones de WER inferiores a 0,2 puntos porcentuales entre F16 y Q5_K_M.

## Capacidades

- Transcripción de voz a texto en inglés sobre audio de 16 kHz mono.
- Procesamiento de audio largo mediante decodificación por fragmentos sobre ventanas de 30 segundos.
- Generación de marcas de tiempo a nivel de segmento (timestamps: segment).
- Ejecución en CPU, Metal y Vulkan a través de transcribe.cpp.
- No soporta streaming (streaming: false).
- No soporta traducción de voz (translate: false).
- No realiza detección de idioma (lang_detect: false).
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en inglés a texto con marcas de tiempo por segmento, lo que permite generar actas indexadas y navegables sin infraestructura de GPU dedicada.
- Subtitulado de vídeo en inglés: la salida con timestamps de segmento se puede transformar en ficheros de subtítulos para plataformas de contenido, procesando el audio por fragmentos de 30 segundos.
- Dictado en aplicaciones de escritorio: al ejecutarse en CPU con cuantización Q8_0 (85 MB) o Q4_K_M (59 MB), cabe en aplicaciones locales que transcriben pulsaciones de voz sin enviar audio a la nube.
- Búsqueda sobre archivos de audio: transcribir un archivo histórico de grabaciones en inglés para habilitar búsqueda por texto completo sobre el contenido hablado.
- Análisis de llamadas de atención al cliente: transcripción por lotes de conversaciones en inglés para extraer métricas y detectar temas recurrentes, con throughput alto gracias al RTF medido en CPU.
- Prototipado y validación de pipelines ASR: al ser una conversión fiel del modelo original con WER validado frente a transformers, sirve como referencia ligera para comparar implementaciones y cuantizaciones antes de escalar a modelos mayores.
- Transcripción en dispositivos con aceleración gráfica integrada: el soporte de Metal y Vulkan permite aprovechar la GPU en equipos Apple y portátiles con gráficos integrados, con un RTF de 201,59 en Metal sobre M4 Max.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| WER LibriSpeech test-clean (%) | 4,30 | 4,13 | 4,16 | 4,15 | 4,16 | 4,29 |
| Tamano (MB) | 292 | 151 | 85 | 68 | 64 | 59 |

| Metrica adicional | Valor |
|---|---|
| WER Fleurs en (Q8_0) | 7,6 % |
| RTF en CPU (M4 Max) | 73,38 |
| RTF en Metal (M4 Max) | 201,59 |
| RTF en CPU (Ryzen 4750U) | 20,6 |
| RTF en Vulkan (Ryzen 4750U) | 32,02 |

El WER de referencia publicado por OpenAI para el mismo split es del 4,25 %. Las cifras son de una sola ejecución y el autor advierte que las reducciones en GPU pueden desplazar el WER del corpus alrededor de 0,1 puntos porcentuales entre ejecuciones, principalmente por resultados de alucinación en clips cortos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; la más exigente, F32, ocupa 292 MB de pesos.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, y en GPUs integradas con soporte Vulkan.
- Funciona en CPU sin GPU: el RTF medido en un Ryzen 4750U es de 20,6 en CPU y 32,02 en Vulkan.
- En Apple Silicon, el RTF en CPU sobre M4 Max es de 73,38 y en Metal de 201,59.
- Despliegue mediante transcribe.cpp, compilado desde fuente con CMake; el binario transcribe-cli acepta el fichero GGUF y un WAV de 16 kHz mono.
- El audio de entrada debe convertirse previamente a 16 kHz mono WAV, por ejemplo con ffmpeg.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ya que el formato está orientado específicamente a transcribe.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| whisper-base.en (este, GGUF) | 72,6 M | ingles | ventanas de 30 s | 4,13-4,30 % segun cuantizacion | Apache-2.0 | GGUF |
| openai/whisper-base (multilingue) | 72,6 M | multilingue | ventanas de 30 s | no disponible en la informacion | Apache-2.0 | safetensors, GGUF |
| openai/whisper-small.en | no disponible en la informacion | ingles | ventanas de 30 s | no disponible en la informacion | Apache-2.0 | safetensors, GGUF |

La comparación con whisper-base multilingüe se apoya en la propia model card, que indica que la variante inglesa es más rápida que la multilingüe del mismo tamaño. No se dispone de cifras de WER de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa inglés; no transcribe ni traduce otros idiomas.
- No soporta streaming, por lo que no es adecuado para transcripción en tiempo real continua.
- No realiza detección automática de idioma ni traducción de voz.
- Riesgo de alucinación en clips cortos o con ruido de fondo, que puede alterar el WER del corpus en torno a 0,1 puntos porcentuales entre ejecuciones.
- El WER en Fleurs en (7,6 % con Q8_0) es notablemente superior al de LibriSpeech, lo que indica degradación en audio menos limpio o con acentos diversos.
- El modelo base tiene 72,6 millones de parámetros, por lo que su precisión es inferior a la de variantes medium o large de Whisper en dominios difíciles.
- Requiere audio de entrada en 16 kHz mono WAV; otro formato necesita conversión previa.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el modelo base original y el fichero NOTICE del repositorio para conocer la procedencia de los ficheros derivados.
- El repositorio tiene cero descargas y cero likes, por lo que no cuenta con validación de la comunidad más allá de la del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/whisper-base.en-gguf
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Commit del modelo base: https://huggingface.co/openai/whisper-base.en/commit/911407f
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/whisper-base.en.md
- Artículo de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Licencia del repositorio: https://huggingface.co/handy-computer/whisper-base.en-gguf/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/handy-computer/whisper-base.en-gguf/blob/main/NOTICE
