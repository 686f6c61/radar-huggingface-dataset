# cavi-ai/Audio8-ASR-Infinite-MLX-4bit

## Resumen

Audio8-ASR-Infinite-MLX-4bit es una conversión cuantizada a 4 bits del modelo de reconocimiento automático del habla Edge0/Audio8-ASR-Infinite, realizada por CAVI AI para su ejecución nativa en Apple Silicon mediante el framework MLX. El modelo original lo desarrolla Edge0 y está diseñado para transcripción de voz en streaming con latencia controlada y ventana deslizante para audio largo, una combinación poco habitual en el ecosistema ASR abierto. Esta variante concreta no altera la arquitectura: solo comprime el decodificador de texto a 4 bits afines con grupo de 64, manteniendo en bf16 la torre de audio, el proyector multimodal y las cabezas de detección de actividad de voz.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un ASR de streaming de 4.086 millones de parámetros en un Mac con Apple Silicon, con un pico de memoria medido de 4,2 GB para un clip de 6 segundos. Por otro, documenta el coste real de la cuantización: el WER sube del 7,30 % en bf16 al 8,35 % en 4 bits sobre el subconjunto de validación de LibriSpeech. Es, por tanto, una opción práctica para prototipado y despliegue local en macOS, no para entornos de servidor con GPU NVIDIA.

El modelo soporta únicamente inglés y chino mandarín, exige indicar el idioma de forma explícita y decodifica de forma voraz en streaming un token de texto cada 80 ms. Su licencia Apache-2.0 en pesos y MIT en el código de port lo hace apto para uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR híbrido: torre de audio Voxtral Realtime + proyector multimodal + decodificador de texto transformer con embeddings atados; cabezas de VAD semántico y MLP `ada_rms_norm` |
| Parametros totales | 4.086.290.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de decodificador de 30 s para audio largo; streaming con un token de texto por paso de 80 ms |
| Tipos de cuantizacion | 4 bits afines (affine), group size 64, solo en el decodificador de texto; resto de componentes en bf16; existe variante de 8 bits |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (pesos y configuración); MIT (código del port MLX) |
| Formato de pesos | safetensors (MLX), 3,74 GB / 3,48 GiB |

## Arquitectura y entrenamiento

El modelo combina una torre de audio basada en Voxtral Realtime con un proyector multimodal que inyecta las representaciones acústicas en un decodificador de texto de tipo transformer con embeddings atados. Sobre esa base se añaden componentes específicos para streaming: un embedding de longitud de trama, cabezas de VAD semántico y MLPs con `ada_rms_norm`. La decodificación es voraz en streaming, emitiendo un token de texto cada 80 ms y empleando una ventana deslizante de 30 segundos para grabaciones largas. El parámetro `transcription_delay_ms` (múltiplo positivo de 80, por defecto 480) controla el retardo de transcripción.

En esta conversión, solo el decodificador de texto (`language_model.*`, incluido el embedding de tokens atado) se cuantiza a 4 bits; la torre de audio, el proyector, el embedding de longitud de trama, las cabezas de VAD y los MLP `ada_rms_norm` permanecen en bf16. La conversión parte de la revisión `7476824bc222e4ad509d286e8cae8b8d3f371129` del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla en streaming con baja latencia, un token de texto cada 80 ms.
- Transcripción de audio largo mediante ventana deslizante de decodificador de 30 s.
- Detección de actividad de voz (VAD) semántica integrada.
- Control del retardo de transcripción mediante `transcription_delay_ms`.
- Soporte de inglés y chino mandarín, con selección obligatoria de idioma en la llamada.
- Entrada de audio como ruta de fichero o array mono a 16 kHz.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en directo en macOS: integración en aplicaciones nativas de Apple Silicon para subtitulado de reuniones o notas de voz, aprovechando el streaming con retardo configurable y el pico de 4,2 GB medido.
- Procesado por lotes de grabaciones largas: la ventana deslizante de 30 s permite transcribir entrevistas o clases de duración arbitraria sin segmentar manualmente el audio.
- Asistentes de voz locales: la VAD semántica integrada permite detectar turnos de habla y activar la transcripción solo cuando hay voz, reduciendo cómputo en dispositivos.
- Prototipado e investigación en ASR: el port MLX reproduce transcripciones idénticas a una referencia PyTorch fp32 en 4 clips, lo que facilita validar experimentos en hardware Apple sin GPU dedicada.
- Aplicaciones de accesibilidad: subtitulado en tiempo real de conversaciones presenciales en inglés o chino sobre un portátil Mac, sin dependencia de servicios en la nube.
- Cumplimiento y privacidad de datos: al ejecutarse localmente, permite transcribir audio sensible (sanitario, legal) sin enviarlo a APIs externas.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones en inglés o chino para extracción posterior de métricas, con la ventaja de no requerir infraestructura GPU.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M5 Max:

| Prueba | 4 bits (este repo) | bf16, mismo código MLX |
|---|---|---|
| LibriSpeech validation-clean (`hf-internal-testing/librispeech_asr_dummy`, 73 enunciados, 1.150 palabras), WER | 8,35 % | 7,30 % |
| Grabación en inglés de 96 s, WER | 7,11 % (decodificada en 23,4 s) | no disponible |
| Grabación en mandarín, transcripción | exacta | no disponible |
| Memoria pico, clip de 6 s | 4,2 GB | no disponible |

Metodología del WER: texto en mayúsculas, puntuación eliminada salvo apóstrofos, sin normalización de números ni ortografía. La comprobación del port frente a una referencia PyTorch fp32 construida con clases de `transformers` produjo transcripciones idénticas en 4 clips.

## Requisitos de hardware

- Hardware obligatorio: Mac con Apple Silicon; el modelo no funciona en GPU NVIDIA ni en CPU x86 con esta librería.
- VRAM/memoria unificada: pico medido de 4,2 GB para un clip de 6 s en 4 bits; el repositorio ocupa 3,7 GB.
- GPU recomendadas: cualquier chip de la familia M de Apple; el autor reporta mediciones en M5 Max. No hay datos para M1, M2, M3 o M4.
- Cabe en equipos de consumo: sí, en Mac con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB para margen.
- Despliegue: `mlx-audio==0.5.7` con Python 3.12; es necesario registrar manualmente el módulo `audio8_asr_infinite` porque la librería no incluye esta arquitectura. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,4 s para decodificar 96 s de audio en inglés (aproximadamente 4,1x tiempo real) en M5 Max; no hay más datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8-ASR-Infinite-MLX-4bit | 4,09 B | Ventana deslizante de 30 s, streaming | en, zh | Apache-2.0 (pesos), MIT (código) | MLX, Apple Silicon |
| Edge0/Audio8-ASR-Infinite (base) | 4,09 B | Ventana deslizante de 30 s, streaming | en, zh | Apache-2.0 | Pesos originales, sin cuantizar |
| cavi-ai/Audio8-ASR-Infinite-MLX-8bit | 4,09 B | Ventana deslizante de 30 s, streaming | en, zh | Apache-2.0 (pesos), MIT (código) | MLX, Apple Silicon |
| Whisper large-v3 | no disponible en la información | Ventana de 30 s por segmento | multilingüe | MIT | Amplia (PyTorch, GGUF, etc.) |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés y chino; el parámetro `language` es obligatorio y no hay detección automática documentada.
- La cuantización a 4 bits degrada el WER en aproximadamente un punto porcentual frente a bf16 (8,35 % frente a 7,30 % en LibriSpeech clean).
- Dependencia estricta de Apple Silicon y MLX: no es desplegable en servidores con GPU NVIDIA ni en pipelines estándar de PyTorch.
- Requiere registrar manualmente el módulo de arquitectura porque `mlx-audio 0.5.7` no lo incluye; actualizaciones de la librería pueden romper la integración.
- Riesgo de alucinación en audio con ruido, música o habla solapada; no se documentan evaluaciones en condiciones adversas.
- El modelo no está afiliado ni respaldado por Edge0; el soporte y las actualizaciones dependen de CAVI AI.
- No hay información sobre sesgos demográficos, acentos o variedades dialectales dentro del inglés y el chino.
- El WER reportado usa una metodología sin normalización de números ni ortografía, lo que puede no ser comparable con cifras de otros modelos que aplican normalización estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cavi-ai/Audio8-ASR-Infinite-MLX-4bit
- Variante de 8 bits: https://huggingface.co/cavi-ai/Audio8-ASR-Infinite-MLX-8bit
- Modelo base: https://huggingface.co/Edge0/Audio8-ASR-Infinite
- Código upstream: https://github.com/Edge0-AI/Audio8-ASR-Infinite
- Código del port MLX: https://github.com/cavi-ai/mlx-agent
- Sitio del autor de la conversión: https://cavi-ai.xyz
