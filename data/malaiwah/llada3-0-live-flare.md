# malaiwah/LLaDA3.0-Live-FLARE

## Resumen

LLaDA3.0-Live-FLARE es un paquete de kernels de ejecución firmados para la GPU NVIDIA Blackwell (`SM120`) que permiten servir el modelo `inclusionAI/LLaDA3.0-Live`, un sistema de voz a voz full-duplex con razonamiento, mediante el binario `flare` de `NVIDIA/hyperflare-inference`. El repositorio lo publica el usuario `malaiwah` bajo licencia Apache-2.0 y ofrece cuatro "cores" precompilados que cubren los dos componentes del sistema: un Thinker (`LLaDA3.0-Live`, 7,9B parámetros totales y ~1,4B activos, MoE híbrido con encoder de audio Whisper a 16 kHz) y un Talker (`LLaDA3.0-Live-Talker`, sintetizador neuronal de voz de 24 kHz con predicción multi-token temporal).

La relevancia del artefacto es de despliegue: los cores están cuantizados a MXFP8 con bloques escalados (`b12x`) y empaquetados para caber en una RTX 5090 de 32 GB, donde Thinker y Talker coexisten en 14,58 GiB de VRAM pico medidos, frente a los 17,43 GiB y 6,26 GiB que requiere la variante BF16 para RTX PRO 6000. El paquete incluye además un gateway WebSocket full-duplex de 400 ms por chunk que traduce el protocolo de diálogo del Thinker (`<silence>`, `<listen>`, `<backchannel>`, `<response>`) a tokens del Talker para streaming PCM a 24 kHz.

Nota: el repositorio publica datos de cualificación de inferencia (velocidad y STFT), no benchmarks de razonamiento o de calidad de voz estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 18 capas BiKDA de atención lineal con regla delta (estado recurrente `FLOAT32_MATRIX_128` y convolución de 32) intercaladas 3:1 con 6 capas MLA densas (KV cache latente de 576), más 23 bloques MoE con 128 expertos enrutados Top-8 + 1 experto compartido; encoder de audio Whisper a 16 kHz; Talker de 28 capas causales con MTP y `Code2Wav` causal |
| Parámetros totales | 7,9B en el Thinker (Talker: no disponible) |
| Parámetros activos | ~1,4B en el Thinker |
| Longitud de contexto | No disponible de forma explícita; la configuración de ejemplo limita el KV cache a 8192 en el Thinker y 4096 en el Talker |
| Tipos de cuantización | BF16 con routers MoE en FP32 (`gb202`) y MXFP8 con bloques escalados `b12x` (`gb202-compact`); Code2Wav siempre en FP32 |
| Idiomas soportados | No disponibles en la metadata; la model card describe control de idioma `zh`/`en` en el Talker |
| Licencia | Apache-2.0 |
| Formato de pesos | Cores de runtime `flare` (repo de 8,3 GB, ramas `gb202`, `gb202-compact`, `gb202-talker`, `gb202-talker-compact`) |

## Arquitectura y entrenamiento

El Thinker combina dos mecanismos de atención: 18 capas BiKDA con regla delta lineal, que mantienen un estado recurrente en FP32 de dimensión `[16, 128, 128]` más un historial de convolución de 32, y 6 capas MLA con KV cache comprimido de 576 dimensiones, en proporción 3:1. A esto se añaden 23 bloques MoE con 128 expertos enrutados (Top-8) más un experto compartido, lo que da los ~1,4B parámetros activos sobre 7,9B totales. La entrada de audio se inyecta como soft-tokens mediante `AUDIO_ENCODE` a 16 kHz sin cuFFT, con encoder Whisper. El Talker es un transformer causal de 28 capas con una cabeza acústica de predicción multi-token (MTP), un `FeedbackRouter` y un `Code2Wav` FP32 causal que emite 1.920 muestras (80 ms) por paso a 24.000 Hz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) del modelo base en esta ficha. El repositorio es un trabajo de cuantización y compilación de kernels sobre los pesos publicados por inclusionAI (commit `b7a2ee16`), no un reentrenamiento. Las innovaciones destacables son el empaquetado MXFP8 con escalado por bloques para expertos MoE y capas lineales, la compilación con CUDA graphs y el gateway full-duplex que ejecuta el bucle de conversación sin consumo de VRAM.

## Capacidades

- Razónamiento de voz a voz full-duplex: recepción de chunks de 16 kHz cada 400 ms y emisión de respuestas con el protocolo de diálogo (`<silence>`, `<listen>`, `<backchannel>`, `<response>`).
- Síntesis neuronal de voz en streaming a 24 kHz mediante `POST /v1/audio/speech`, con salida PCM/WAV.
- Control de idioma (`zh`/`en`) y 25 instrucciones paralingüísticas de emoción y dialecto en el Talker.
- Procesamiento de entrada de audio y texto en `/v1/chat/completions` con `input_audio`.
- Etiquetas think de razonamiento en el modelo base (mencionadas en la nomenclatura del repositorio).
- Traducción de tokens Live-to-Qwen mediante `router/mapping.json` para conectar Thinker y Talker.
- Capacidad de coexistencia en una sola GPU de 32 GB con KV cache limitado.

## Casos de uso

- Asistentes conversacionales de baja latencia: el bucle full-duplex con chunks de 400 ms y streaming a 24 kHz permite conversaciones naturales por voz, con un Thinker que decide cuándo escuchar y cuándo responder.
- Atención al cliente por teléfono en producción: el Talker admite instrucciones de emoción y dialecto, lo que permite ajustar el tono de la respuesta por segmento o campaña sin reentrenar.
- Agentes de voz que razonan: la combinación de audio Whisper y 7,9B parámetros totales con ~1,4B activos permite respuestas con razonamiento intermedio en un solo servidor de 32 GB.
- Despliegue en infraestructura de una sola RTX 5090: el pico combinado de 14,58 GiB deja espacio para otros servicios en la misma GPU, útil para prototipos y equipos sin servidores A100/H100.
- Evaluación de transcodificación y calidad de voz: las comparativas frente a PyTorch oficial y la inteligibilidad ida y vuelta con `whisper-large-v3-turbo` sirven para validar cambios de cuantización MXFP8 antes de producción.
- Integración como backend compatible con la API OpenAI: al exponer `/v1/chat/completions` y `/v1/audio/speech`, se puede sustituir por un proxy a un cliente existente sin reescribir el código de aplicación.
- Síntesis bilingüe con control prosódico: casos de narración o doblaje en chino e inglés donde las instrucciones de tono y velocidad son requisito de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son de cualificación del Talker frente a la implementación PyTorch oficial:

| Carga de trabajo | PyTorch BF16 | Flare BF16 | Flare MXFP8 | Similitud coseno log-STFT (BF16 / MXFP8) |
|---|---:|---:|---:|---|
| Intro en streaming 24 kHz (`en`) | 4,21 s | 2,61 s (1,61x) | 2,45 s (1,71x) | 0,4910 / 0,4592 |
| Chino, estilo suave (`温柔、安慰`) | 3,21 s | 3,04 s (1,06x) | 2,45 s (1,31x) | 0,3091 / 0,4780 |
| Chino, tono alto y rápido | 2,62 s | 2,14 s (1,23x) | 1,95 s (1,34x) | 0,3586 / 0,3536 |

La inteligibilidad ida y vuelta con `openai/whisper-large-v3-turbo` transmite la frase de apertura correctamente en BF16 para el caso en inglés; el resultado de MXFP8 quedó truncado en la información disponible.

## Requisitos de hardware

- GPU objetivo exclusiva: NVIDIA Blackwell `SM120` (RTX PRO 6000 de 96 GB y RTX 5090 de 32 GB).
- Thinker BF16: 15,98 GiB de core y 17,43 GiB pico de servicio.
- Thinker MXFP8 (`gb202-compact`): 8,57 GiB de core y 9,93 GiB pico.
- Talker BF16: 4,64 GiB de core y 6,26 GiB pico.
- Talker MXFP8 (`gb202-talker-compact`): 3,04 GiB de core y 4,66 GiB pico.
- Co-residencia Thinker MXFP8 + Talker MXFP8 en una RTX 5090: 14,58 GiB pico combinados, con más de 17 GiB libres.
- Despliegue: binario oficial `flare` (commit `457614a1`) de `NVIDIA/hyperflare-inference`, ejecutado con `flare run` y puertos separados para Thinker y Talker; gateway WebSocket adicional en Python sin VRAM.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput: RTF de 2,63x a 2,84x en el Talker y tiempos por carga de trabajo de la tabla anterior; el bucle de gateway se describe con chunks de 400 ms.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| LLaDA3.0-Live-FLARE (Thinker + Talker) | MoE híbrido BiKDA + MLA, audio a audio | 7,9B totales / ~1,4B activos | No disponible | Apache-2.0 | `flare` en SM120 |
| inclusionAI/LLaDA3.0-Live (base) | Misma arquitectura | 7,9B totales / ~1,4B activos | No disponible | Apache-2.0 | PyTorch |
| `inclusionAI/LLaDA3.0-Live` Talker oficial | Transformer causal 28 capas + MTP | No disponible | No disponible | Apache-2.0 | PyTorch BF16 |
| Alternativas independientes de voz a voz | No disponibles en la información proporcionada | — | — | — | — |

La única comparativa documentada es de rendimiento entre el paquete FLARE y la implementación PyTorch oficial del mismo modelo, no con terceros.

## Limitaciones y advertencias

- Exclusividad de hardware: los cores exigen `SM120` (Blackwell); no funcionan en Ampere ni Hopper.
- Dependencia de un binario de terceros (`flare` 457614a1) y de claves firmadas por el editor del repositorio; el mantenimiento y la revisión de seguridad quedan fuera del control del usuario.
- La similitud coseno log-STFT frente a PyTorch cae por debajo de 0,5 en todos los casos y hasta 0,3091 en BF16 para el estilo suave en chino, lo que implica diferencias audibles apreciables en la síntesis.
- El resultado de inteligibilidad MXFP8 está truncado en la información disponible y no puede validarse completamente.
- Los idiomas solo se documentan como `zh` y `en` en el Talker; el soporte multilingüe real del Thinker no está indicado.
- Los pesos MXFP8 usan escalado por bloques; sin calibración específica, la degradación de calidad frente a BF16 no está cuantificada más allá del STFT.
- El gateway full-duplex tiene KV cache limitado (8192 en Thinker, 4096 en Talker), lo que restringe la duración de las sesiones largas.
- Riesgo de alucinación y sesgos del modelo base: no hay evaluación de seguridad ni de alucinación publicada en esta información.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo día de la ficha: no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/malaiwah/LLaDA3.0-Live-FLARE
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Gateway full-duplex de ejemplo: https://huggingface.co/malaiwah/LLaDA3.0-Live-FLARE/blob/main/examples/llada3_live_duplex_gateway.py
- Clave del editor: https://huggingface.co/malaiwah/LLaDA3.0-Live-FLARE/raw/gb202/publisher.json
- Runtime `flare`: `NVIDIA/hyperflare-inference` (commit `457614a1`), sin URL pública incluida en la información disponible
- Paper, blog y demo: no disponibles en la información proporcionada
