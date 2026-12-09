# ghostwriter-app/moonshine-streaming-small-gguf

## Resumen

Moonshine Streaming Small es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder desarrollado por Useful Sensors, diseñado específicamente para transcripción en tiempo real sobre hardware de clase edge. Esta ficha cubre la conversión a formato GGUF publicada por ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ optimizada para inferencia local. El modelo base cuenta con 140.135.225 parámetros y está pensado para convertir audio de 16 kHz mono en transcripciones de inglés, sin capacidades de traducción ni detección de idioma.

La arquitectura combina un frontend de audio de 50 Hz con un encoder Transformer de ventana deslizante que emplea atención local acotada y prescinde de embeddings posicionales (encoder "ergódico"). Un adaptador inyecta la información posicional antes de un decoder autorregresivo estándar. El encoder tiene 10 capas con dimensión oculta de 620, y el decoder 10 capas con dimensión 512, lo que lo hace más profundo y ancho que su variante tiny.

Su relevancia actual radica en que ofrece streaming ASR de baja latencia con un peso muy reducido (199 MB en cuantización Q8_0) y una licencia MIT permisiva, lo que facilita su integración en aplicaciones de transcripción en vivo, dispositivos embebidos y pipelines de audio en producción sin dependencia de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer con encoder ergódico de atención local deslizante y frontend de audio a 50 Hz |
| Parámetros totales | 140.135.225 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante en el encoder; no se especifica longitud en tokens) |
| Tipos de cuantización | F32, F16, Q8_0 (Q6_K, Q5_K_M y Q4_K_M no se distribuyen para esta variante) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (para transcribe.cpp); pesos originales en safetensors vía Transformers |
| Frecuencia de muestreo de entrada | 16 kHz mono WAV |
| Tamaño del repo | 1.0 GB |
| Biblioteca | transcribe.cpp |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder procesa representaciones de audio a 50 Hz mediante atención local con ventana deslizante y sin embeddings posicionales explícitos, lo que permite procesar flujos de audio de duración variable con un coste computacional acotado. Un adaptador introduce la información posicional necesaria antes de pasar al decoder autorregresivo, que genera la transcripción token a token. Esta separación entre encoder ergódico y decoder posicional es la innovación técnica central que habilita el modo streaming.

La model card del repositorio GGUF no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa. La información disponible se limita a la arquitectura descrita y a los resultados de validación numérica frente a la referencia de Hugging Face Transformers v5.7.0.

## Capacidades

- Transcripción de voz a texto en inglés, tanto en modo one-shot (archivo completo) como en modo streaming.
- Procesamiento de audio de entrada en formato WAV de 16 kHz mono.
- Generación de transcripciones mediante decodificación greedy (num_beams=1, do_sample=False).
- Soporte de streaming en tiempo real gracias al encoder de ventana deslizante.
- No soporta traducción (translate: false).
- No soporta detección de idioma (lang_detect: false).
- No genera marcas de tiempo (timestamps: none).
- No soporta tool calling, function calling ni razonamiento multi-step (no es un modelo de lenguaje general).
- No dispone de capacidades multilingües ni de visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción en vivo de reuniones y videoconferencias: el modo streaming y el frontend de 50 Hz permiten generar texto conforme se habla, con latencia baja y sin necesidad de esperar al final del audio.
- Subtitulado automático de contenido en inglés: la transcripción one-shot sobre archivos WAV de 16 kHz encaja en pipelines de postproducción donde se requiere texto alineado al audio.
- Asistentes de voz en dispositivos embebidos: con 199 MB en Q8_0 y soporte de CPU y Metal, el modelo cabe en hardware de clase edge como Raspberry Pi o portátiles sin GPU dedicada.
- Dictado y notas de voz en aplicaciones de escritorio: la integración con transcribe.cpp permite distribuir una herramienta de dictado local sin enviar audio a servidores externos.
- Análisis de llamadas de atención al cliente: la transcripción local de grabaciones permite extraer texto para análisis posterior sin exponer datos sensibles a servicios cloud.
- Accesibilidad para personas con discapacidad auditiva: la transcripción en tiempo real puede alimentar interfaces de subtitulado en directo sobre hardware de bajo coste.
- Pipelines de procesamiento por lotes de audio: la CLI de transcribe.cpp permite procesar grandes volúmenes de archivos WAV en servidores CPU sin GPU.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| WER LibriSpeech test-clean | 2,53 % | 2,53 % | 2,54 % |
| WER FLEURS inglés | no disponible | no disponible | 8,55 % |

| Métrica de velocidad | CPU | Metal | Vulkan |
|---|---:|---:|---:|
| RTF en Apple M4 Max | 56,33 | 93,98 | no disponible |
| RTF en Ryzen 4750U | 13,54 | no disponible | 21,77 |

El WER de referencia publicado por Useful Sensors en el Open ASR Leaderboard para LibriSpeech test-clean es del 2,49 %; la diferencia de +0,04 pp se atribuye a diferencias de normalización de texto en la evaluación, no a deriva numérica del port. Las cifras de RTF (real-time factor) indican la relación entre tiempo de procesamiento y duración del audio; valores más altos implican mayor velocidad relativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el modelo está diseñado para ejecución en CPU. En Q8_0 ocupa 199 MB, en F16 282 MB y en F32 562 MB.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está optimizado para CPU, Metal (Apple Silicon) y Vulkan.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada, dado su tamaño inferior a 600 MB.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), con soporte de CPU, Metal y Vulkan. También es compatible con Hugging Face Transformers mediante `MoonshineStreamingForConditionalGeneration`.
- Latencia y throughput: RTF de 56,33 en CPU sobre Apple M4 Max y 93,98 con Metal; RTF de 13,54 en CPU sobre Ryzen 4750U y 21,77 con Vulkan. Estos valores indican que el modelo procesa audio varias decenas de veces más rápido que tiempo real en el hardware probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | WER LibriSpeech test-clean |
|---|---|---:|---|---|---|---:|
| moonshine-streaming-small (este) | 140 M | en | ventana deslizante | MIT | GGUF, safetensors | 2,53 % (F32) |
| moonshine-streaming-tiny | no disponible en la información | en | ventana deslizante | MIT | GGUF, safetensors | no disponible |
| Whisper small | no disponible en la información | multilingüe | 30 s por segmento | MIT | múltiples | no disponible |

La información proporcionada solo permite comparar con la variante tiny de la misma familia, de la que se menciona que es menos profunda y estrecha (sin detallar parámetros ni WER). No se dispone de datos de benchmarks de otros modelos ASR en la información facilitada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no traduce ni detecta idioma automáticamente.
- No genera marcas de tiempo, lo que limita su uso en aplicaciones que requieran alineación temporal precisa.
- El modo streaming puede introducir errores en audio con ruido de fondo, solapamiento de hablantes o acentos no representados en el entrenamiento; no se detallan sesgos específicos en la model card.
- Riesgo de alucinación en pasajes de audio ininteligible o silencios largos, común en modelos seq2seq ASR.
- Requiere audio de entrada en WAV de 16 kHz mono; es necesario convertir otros formatos con ffmpeg u otra herramienta.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero se recomienda revisar el NOTICE y la model card upstream para conocer las condiciones exactas de derivación.
- Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M no están disponibles para esta variante, lo que limita la reducción de tamaño más allá de Q8_0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/moonshine-streaming-small-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-small
- Commit upstream: https://huggingface.co/UsefulSensors/moonshine-streaming-small/commit/2c03650
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine-streaming-small.md
- Paper de Moonshine Streaming: https://download.moonshine.ai/docs/moonshine_streaming_paper.pdf
- Licencia: https://huggingface.co/handy-computer/moonshine-streaming-small-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/moonshine-streaming-small-gguf/blob/main/NOTICE
