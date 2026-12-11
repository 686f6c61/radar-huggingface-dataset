# KTrox/Rumble-2-Flash-a8t8-mlx

## Resumen

Rumble-2-Flash-a8t8-mlx es un checkpoint de reconocimiento automático del habla (ASR) multilingüe y en streaming, optimizado para Apple Silicon mediante cuantización mixta de 8 bits (encoder de audio y decoder de texto). Lo publica el usuario KTrox sobre el trabajo previo de TypeWhisper (conversión a MLX) y Reson8 (poda y fine-tuning multilingüe), que a su vez parte de la arquitectura Qwen3-ASR-0.6B de Alibaba. El modelo resuelve el problema de desplegar ASR de calidad cercana a modelos de 1.7B en equipos con 8 o 16 GB de memoria unificada, manteniendo latencia de streaming por debajo de 100 ms.

La aportación concreta de esta ficha es la cuantización afín de 8 bits (group_size=64) de las capas lineales del `audio_tower`, que reduce el peso en disco a 545 MB y el pico de RAM a 1.23-1.61 GB, con una tasa de error media del 5.80% en 12 idiomas no chinos sobre FLEURS-50. Con 508.631.552 parámetros reales en safetensors, se posiciona como una alternativa de bajo consumo que casi iguala la precisión de Qwen3-1.7B-4bit (5.86%) con menos de la mitad de memoria.

Es relevante ahora porque cubre el hueco de dictado multilingüe local en Macs modestos (8 GB), con 14 idiomas soportados, RTF de 0.0110 y 54 ms de latencia de finalización, sin depender de servicios en la nube. La licencia Apache-2.0 heredada facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ASR (Qwen3-ASR-0.6B podado y fine-tuneado; audio_tower + decoder de texto) |
| Parametros totales | 508.631.552 (0.51B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine en audio_tower (group_size=64) + 8-bit en decoder de texto (a8t8); upstream disponible en BF16-audio 8-bit y variante a8t4 |
| Idiomas soportados | ja, ko, es, fr, de, pt, ru, it, vi, th, id, tr, en, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 0.5 GB |

## Arquitectura y entrenamiento

El modelo es un ASR basado en la arquitectura Qwen3-ASR-0.6B, podada y sometida a fine-tuning multilingüe por Reson8, y posteriormente convertida a MLX por TypeWhisper. La variante aquí descrita añade cuantización afín de 8 bits (group_size=64) sobre las capas lineales del `audio_tower`, manteniendo el decoder de texto también en 8 bits. El resultado es un checkpoint mixto a8t8 que conserva la precisión del upstream BF16-audio (5.71% frente a 5.80% en 12 idiomas no chinos) con una reducción del 23.9% en disco y del 35.0% en pico de RAM.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La model card indica que el modelo está pensado para streaming ASR y que la poda del arquitectura Rumble-2-Flash degrada el prompting con hotwords de contexto, por lo que la inyección de términos personalizados debe permanecer desactivada. La innovación técnica principal es la cuantización selectiva del encoder de audio, que permite ejecutar el modelo en Macs de 8 GB con RTF de 0.0110 y 54 ms de latencia stop-to-final en streaming nativo Swift Release.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming y en modo por lotes.
- Transcripción multilingüe en 14 idiomas: japonés, coreano, español, francés, alemán, portugués, ruso, italiano, vietnamita, tailandés, indonesio, turco, inglés y chino.
- Detección automática de idioma cuando no se especifica `language`; selección explícita para dictado monolingüe.
- Salida de texto con marcas de tiempo gestionadas por el runtime `mlx_audio.stt`.
- Baja latencia de finalización (54 ms stop-to-final) apta para dictado en tiempo real.
- Ejecución local en Apple Silicon sin conexión a red.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta inyección de hotwords personalizados (degradación documentada de la arquitectura podada).
- No compatible con el drafter DFlash 1.7B (solo aplicable a la arquitectura de 1.7B).

## Casos de uso

- Dictado por voz en Macs de 8 GB: el modelo cabe en 1.23-1.61 GB de pico de RAM y ofrece 54 ms de finalización, por lo que puede integrarse en apps de notas o editores de texto como motor de dictado local sin conexión.
- Transcripción de reuniones multilingües: con 14 idiomas y detección automática, permite procesar audio de participantes que mezclan japonés, español o inglés en la misma sesión, dejando `language` vacío para autodetección.
- Subtitulado en streaming de vídeo: el RTF de 0.0110 (unas 90 veces más rápido que tiempo real en M5 Max) permite generar subtítulos en directo en retransmisiones o videollamadas con latencia baja.
- Asistentes de voz para atención al cliente en idiomas europeos y asiáticos: la cobertura de es, fr, de, it, pt, ru, ja, ko, vi, th, id y tr cubre mercados donde los modelos ASR pequeños suelen fallar, con error medio del 5.80%.
- Transcripción de podcasts y material audiovisual en lote: el bajo consumo de memoria permite ejecutar varias instancias en paralelo en un mismo Mac sin agotar la RAM unificada.
- Aplicaciones de accesibilidad en dispositivos Apple: integración en apps de macOS/iOS mediante MLX para convertir voz en texto en tiempo real en equipos de gama base.
- Procesamiento de audio en entornos con restricciones de privacidad: al ejecutarse 100% en local con licencia Apache-2.0, es apto para sectores sanitarios o legales que no pueden enviar audio a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple M5 Max (128 GB, macOS 27.2.1) sobre FLEURS-50 (16 idiomas, 800 utterances):

| Metrica | Upstream Rumble-2-Flash-8bit (BF16 audio) | Qwen3-0.6B-a8t4 | Rumble-a8t8 (este modelo) |
|---|---:|---:|---:|
| Tamano en disco | 715 MB | 538 MB | 545 MB |
| Pico de memoria FLEURS-50 | 2.476 MB | 1.623 MB | 1.609 MB |
| Memoria mediana FLEURS-50 | 1.954 MB | 1.000 MB | 1.133 MB |
| RTF (menor es mejor) | 0.0151 | 0.0154 | 0.0110 |
| Error medio 12 idiomas no-ZH | 5.71% | 11.93% | 5.80% |
| Error medio 16 idiomas | 6.79% | 13.05% | 6.89% |
| WER inglés / CER chino | 5.20% / 8.60% | 5.93% / 7.29% | 5.38% / 8.55% |

Datos adicionales por idioma citados en la model card: árabe 13.24% y hindi 13.55% en FLEURS-50 (por detrás de Qwen3-1.7B-TermFT-a8t8, con 8.47% y 12.48% respectivamente). No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje general.

## Requisitos de hardware

- RAM: pico de 1.23-1.61 GB en streaming nativo Swift Release; mediana de 1.13 GB en FLEURS-50.
- Disco: 545 MB para los pesos en safetensors.
- GPU: Apple Silicon (serie M1 en adelante); probado en M5 Max de 128 GB. Cabe en Macs de 8 GB y 16 GB.
- No está pensado para GPU NVIDIA ni CUDA; requiere runtime MLX.
- Despliegue: `mlx_audio.stt` (Python) y runtime MLX nativo en Swift; no compatible con vLLM, llama.cpp, Ollama ni TGI por ser un modelo ASR específico.
- Latencia: 54 ms stop-to-final; RTF de 0.0110 sobre FLEURS-50 en M5 Max.
- Requisito de runtime: debe honrar las entradas de cuantización por capa del `audio_tower`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error medio (16 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2-Flash-a8t8-mlx | 0.51B | no disponible | 6.89% | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-0.6B-a8t4 | ~0.6B | no disponible | 13.05% | Apache-2.0 (upstream) | Hugging Face (MLX) |
| Qwen3-1.7B-TermFT-a8t8 | ~1.7B | no disponible | no disponible (mejor en árabe/hindi/chino) | Apache-2.0 (upstream) | Hugging Face (MLX) |
| Qwen3-ASR-0.6B (base) | ~0.6B | no disponible | no disponible | Apache-2.0 | Hugging Face |

Frente a Qwen3-0.6B-a8t4, este modelo reduce el error medio a menos de la mitad (6.89% frente a 13.05%) con un consumo de memoria similar. Frente a Qwen3-1.7B-TermFT-a8t8, pierde en chino, árabe e hindi, pero ofrece un pico de RAM muy inferior y no requiere GPU de gama alta.

## Limitaciones y advertencias

- Sin inyección de hotwords personalizados: la arquitectura podada se degrada con prompting de contexto; para terminología específica hay que usar Qwen3-ASR-0.6B-a8t4-mlx o Qwen3-ASR-1.7B-TermFT-a8t8-mlx.
- Precisión en chino inferior a Qwen3 (CER 8.55% frente a 7.29% en Qwen3-0.6B-a8t4 y 6.43% en Qwen3-1.7B-TermFT-a8t8).
- Árabe (13.24%) e hindi (13.55%) más débiles que en el modelo de 1.7B.
- No compatible con el drafter DFlash 1.7B.
- Requiere un runtime MLX que respete la cuantización por capa del `audio_tower`; versiones antiguas pueden fallar al cargar.
- Riesgo de alucinación en audio con ruido, música o solapamiento de hablantes; no se documentan mitigaciones específicas.
- Solo Apple Silicon; no hay soporte CUDA ni CPU genérica.
- Sesgos lingüísticos: el rendimiento está optimizado para los 12 idiomas no chinos; otros idiomas no listados no están soportados.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del upstream (Qwen3-ASR-0.6B, Reson8, TypeWhisper); conviene revisar los avisos de cada repositorio base.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Upstream MLX: https://huggingface.co/TypeWhisper/Rumble-2-Flash-8bit
- Upstream podado y fine-tuneado: https://huggingface.co/Reson8/Rumble-2-Flash
- Arquitectura base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Alternativa con hotwords: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Alternativa 1.7B con terminología: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- ASR chino de bajo consumo: https://huggingface.co/KTrox/VoxNexus-ASR-zh-28M-v1-mnn
