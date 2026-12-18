# debdut/omniasr-ctc-3b-fp16

## Resumen

omniasr-ctc-3b-fp16 es una conversión no cuantizada en FP16 al formato MLX del modelo de reconocimiento automático del habla facebook/omniASR-CTC-3B, publicada por el usuario debdut. Se trata de un modelo CTC (Connectionist Temporal Classification) de aproximadamente 3.000 millones de parámetros orientado a transcripción multilingüe, con cobertura declarada de más de 1.600 idiomas mediante un vocabulario SentencePiece de 9.812 tokens que abarca escrituras latina, devanagari, bengalí, tamil, telugu, malayo, canarés, CJK, cirílica y árabe, entre otras.

La relevancia de esta conversión concreta reside en que permite ejecutar el modelo en hardware Apple Silicon mediante MLX, con un peso en disco de 6.161 MB y un pico de memoria Metal de 6.712,6 MB, lo que lo sitúa en el rango de equipos Mac con 16 GB de memoria unificada o superiores. El modelo original está pensado para ASR de largo alcance con chunking de audio, streaming por fragmentos y marcas de tiempo a nivel de frame CTC (paso de 20 ms), características que la conversión preserva en su interfaz de línea de comandos y en la API de Python.

Al tratarse de una conversión de pesos y no de un entrenamiento nuevo, las capacidades, sesgos y limitaciones del modelo son las del checkpoint original de Meta (facebook/omniASR-CTC-3B), del que esta ficha no dispone de model card detallada en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (omniASR-CTC); detalles internos no disponibles |
| Parámetros totales | ~3.000 millones (según el nombre del checkpoint) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible; soporta audio largo mediante chunking (`--chunk-sec`, `--overlap-sec`) y streaming por fragmentos (`--stream`) |
| Tipos de cuantización | FP16 no cuantizado (16,00 bits medios); no se declaran otras variantes |
| Idiomas soportados | Más de 1.600 idiomas (vocabulario SentencePiece de 9.812 tokens: latino, devanagari, bengalí, tamil, telugu, malayo, canarés, CJK, cirílico, árabe, etc.) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (`model.safetensors`, 6.161,0 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla de tipo CTC: la salida se decodifica mediante alineamiento monotónico sin necesidad de un decodificador autorregresivo, lo que permite transcripción rápida y marcas de tiempo a nivel de frame con un paso de 20 ms. El vocabulario SentencePiece de 9.812 tokens está diseñado para cubrir un conjunto muy amplio de escrituras, lo que explica su cobertura declarada de más de 1.600 idiomas. La información disponible no detalla la configuración interna del transformer (número de capas, dimensión, cabezas de atención) ni los datos de entrenamiento del checkpoint original.

Esta publicación concreta no incluye entrenamiento ni ajuste: es una conversión de los pesos de facebook/omniASR-CTC-3B a FP16 en el formato de MLX, con un tamaño en disco de 6.161,0 MB y un tiempo de carga medido de 0,91 s. La innovación técnica destacable de la conversión es la integración de chunking con solapamiento configurable y streaming fragmento a fragmento, que permiten procesar audio de duración arbitraria sin cargar la totalidad en memoria, además de la extracción de timestamps CTC por frame.

## Capacidades

- Transcripción de voz a texto multilingüe en más de 1.600 idiomas con un único modelo y vocabulario compartido.
- Decodificación CTC no autorregresiva, adecuada para transcripción de bajo coste computacional.
- Chunking de audio largo con solapamiento configurable (`--chunk-sec`, `--overlap-sec`) para procesar grabaciones de duración arbitraria.
- Streaming por fragmentos (`--stream`) para transcripción incremental.
- Marcas de tiempo a nivel de token CTC con paso de frame de 20 ms (`--timestamps`).
- Interfaz de línea de comandos (`infer_mlx.py`) y API de Python (`OmniAsrCTCMLX`) con método `transcribe(audio, return_timestamps=True)`.
- Ejecución nativa en Apple Silicon mediante MLX, con pico de memoria Metal medido de 6.712,6 MB.
- No se declaran capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en Mac: el modelo procesa audio largo mediante chunking con solapamiento y devuelve texto con timestamps de 20 ms, lo que permite generar actas con marcas temporales en equipos Apple Silicon sin depender de servicios en la nube.
- Subtitulado automático de vídeo: la salida con timestamps por token CTC facilita la alineación de subtítulos a nivel de fragmento, y el streaming permite generar subtítulos casi en tiempo real sobre la señal de audio.
- Atención al cliente multilingüe: con cobertura de más de 1.600 idiomas y un vocabulario que incluye escrituras índicas, CJK, cirílica y árabe, el modelo puede transcribir llamadas o mensajes de voz de usuarios en idiomas distintos dentro de un mismo flujo de atención.
- Archivado y búsqueda de grabaciones: transcripción por lotes de archivos de audio históricos con chunking para construir índices de texto buscables; el RTFx medido de 12,6x indica que el procesamiento es más rápido que el tiempo real en el hardware de la evaluación.
- Transcripción en el borde (edge) sin conexión: al ejecutarse en MLX sobre Apple Silicon con ~6,7 GB de pico de memoria, es viable en un portátil Mac para aplicaciones de dictado o notas de voz que requieren privacidad y funcionamiento offline.
- Evaluación comparativa de ASR en idiomas de bajos recursos: el modelo sirve como referencia multilingüe en experimentos de investigación, con métricas WER/CER por idioma ya publicadas para ocho lenguas en la model card.

## Benchmarks y rendimiento

La model card publica métricas de una evaluación de 64 muestras en 8 idiomas, ejecutada en MLX:

| Métrica | Valor |
|---|---|
| Tamaño en disco (`model.safetensors`) | 6.161,0 MB |
| Pico de memoria Metal | 6.712,6 MB |
| Tiempo de carga | 0,91 s |
| RTFx | 12,6x |
| WER global | 24,30 % |
| CER global | 7,65 % |

Desglose por idioma (WER % / CER %):

| `bn` | `en` | `hi` | `kn` | `ml` | `mr` | `ta` | `te` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 19,1 / 5,3 | 11,5 / 4,6 | 14,9 / 4,3 | 24,6 / 5,5 | 25,8 / 4,5 | 41,4 / 8,8 | 47,2 / 23,6 | 18,3 / 3,4 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco hay comparación con otros modelos ASR en la model card.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~6,7 GB de pico (medido en Metal) para el checkpoint FP16; el archivo en disco ocupa 6.161,0 MB.
- GPU recomendadas: hardware Apple Silicon con soporte Metal y MLX; el pico medido de 6.712,6 MB encaja en Mac con 16 GB de memoria unificada o más. No se proporcionan datos para GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en Mac de 16 GB o superior. Para GPU de consumo NVIDIA no hay información de despliegue en la model card.
- Opciones de despliegue: MLX mediante el script `infer_mlx.py` (CLI y Python) incluido en el repositorio; descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 12,6x en la evaluación de 64 muestras y 8 idiomas; tiempo de carga de 0,91 s. No se detalla el hardware exacto de la medición.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia de categoría, el modelo del que deriva es facebook/omniASR-CTC-3B, pero no se han publicado en la model card métricas de otros sistemas ASR (por ejemplo Whisper) que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| debdut/omniasr-ctc-3b-fp16 | ~3.000 M | no disponible (chunking y streaming) | no disponible | MLX safetensors FP16 | Hugging Face |
| facebook/omniASR-CTC-3B | ~3.000 M | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada en la información disponible: antes de usar el modelo en producción o con fines comerciales debe verificarse la licencia del checkpoint original facebook/omniASR-CTC-3B.
- Es una conversión de pesos de terceros (usuario debdut), no una publicación oficial de Meta; la reproducibilidad y el mantenimiento no están garantizados y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- El rendimiento es desigual entre idiomas: el WER va del 11,5 % en inglés al 47,2 % en tamil, con un CER de 23,6 % en tamil, lo que desaconseja asumir calidad uniforme en toda la cobertura declarada de 1.600 idiomas.
- La evaluación publicada es pequeña (64 muestras en 8 idiomas) y no representa el rendimiento en el resto del conjunto de idiomas; los números deben tratarse como indicativos.
- Riesgo de alucinación y errores de transcripción en audio ruidoso, con acentos marcados o vocabulario técnico; no se documentan mecanismos de mitigación.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni safetensors estándar para PyTorch en esta publicación.
- No se detalla la arquitectura interna, la longitud máxima de audio por fragmento ni los datos de entrenamiento, lo que dificulta evaluar sesgos y comportamiento en dominios específicos.
- El modelo es exclusivamente ASR: no admite instrucciones, tool calling ni generación de texto libre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/debdut/omniasr-ctc-3b-fp16
- Modelo original: https://huggingface.co/facebook/omniASR-CTC-3B
