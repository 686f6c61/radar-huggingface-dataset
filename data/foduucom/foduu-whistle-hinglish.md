# foduucom/foduu-whistle-hinglish

## Resumen

Whistle-Hinglish-CQ4 es un modelo de reconocimiento automático de voz (ASR) compacto y cuantizado a 4 bits, desarrollado por foduucom y distribuido a través del runtime Cactus (`cactus-compute`). Está optimizado para transcripción de voz en inglés y Hinglish (hindi romanizado combinado con inglés, conocido como code-switching `hi-en`) directamente en CPU y dispositivos edge, sin necesidad de GPU.

El modelo resuelve un problema concreto: la transcripción en tiempo real de audio con mezcla de idiomas en entornos con recursos muy limitados. Su binario compilado en formato `.cact` ocupa 27,99 MB y consume menos de 100 MB de RAM adicional durante la inferencia de 30 segundos de audio, lo que lo hace viable en dispositivos con presupuesto de memoria muy reducido. La arquitectura subyacente no se detalla en la información proporcionada (solo se indica que es un modelo ASR cuantizado con QAT y CQ4); el checkpoint completo en `.safetensors` ocupa 210,4 MB.

Su relevancia actual radica en que combina una huella de memoria mínima con una velocidad de 37,3x tiempo real en CPU (RTF 0,0268x) y una latencia mediana de 152,8 ms, lo que lo posiciona como una alternativa práctica para transcripción on-device en aplicaciones de atención al cliente, accesibilidad y asistencia por voz en contextos indios angloparlantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR cuantizado; runtime Cactus) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de audio: buckets evaluados de 0,5 s a 30 s) |
| Tipos de cuantizacion | CQ4 (4 bits, QAT Stage 2) |
| Idiomas soportados | en, hi (Hinglish / code-switching hi-en) |
| Licencia | apache-2.0 |
| Formato de pesos | `.cact` (binario compilado C++, 27,99 MB) y `.safetensors` (checkpoint completo, 210,4 MB) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna (tipo de red, número de capas, dimensiones ni mecanismo de atención). Se confirma que se trata de un modelo de reconocimiento automático de voz entrenado con cuantización consciente (QAT, Stage 2) en formato CQ4 de 4 bits, y exportado a un binario `.cact` compilado en C++ que se ejecuta sobre el runtime Cactus. El checkpoint completo se distribuye en `.safetensors`, y el repositorio de Hugging Face indicado es `foduucom/foduu-whistle-hinglish` (tamaño de repo: 0,2 GB).

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles. La evaluación se realizó sobre 2.000 clips de test no vistos (3,72 horas) extraídos de `test.parquet`, con desglose por 17 datasets fuente (incluyendo FLEURS, GigaSpeech, Common Voice/indicvoices, LibriSpeech, Shruti Lipikar, Vaani, MUCS Hinglish, entre otros), lo que sugiere una composición de entrenamiento orientada a inglés y hindi indio. No se ha descrito ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en inglés y Hinglish (hindi romanizado + inglés con code-switching).
- Streaming y transcripción en vivo mediante la API `model.stream(audio_chunk_iterator)`, que expone texto comprometido (`text`) y texto pendiente en curso (`pending`).
- Inferencia en CPU y dispositivos edge con presupuesto de memoria inferior a 100 MB.
- Soporte de audio WAV mono a 16 kHz en float32 como entrada (según el ejemplo de quickstart).
- API simple de transcripción: `model.transcribe(wav, language="en")`.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a `en` y `hi-en` (el tag `hi` se refiere a hindi en alfabeto romano).

## Casos de uso

- Transcripción en vivo para atención al cliente en India: al soportar Hinglish (code-switching hi-en), el modelo transcribe conversaciones reales donde el usuario mezcla palabras en inglés y hindi romanizado, con latencia mediana de 152,8 ms adecuada para subtitulado casi en tiempo real.
- Aplicaciones de accesibilidad en dispositivos sin GPU: el consumo máximo de RAM (69,74 MB para 30 s de audio) permite integrar subtítulos automáticos en móviles, ordenadores de bajo coste o dispositivos embebidos con 100 MB de presupuesto de memoria.
- Asistentes de voz offline: la ejecución en CPU (37,3x tiempo real) y la ausencia de dependencia de nube hacen viable un dictado o asistente de voz que funciona sin conexión en entornos rurales o con conectividad intermitente.
- Transcripción de contenido de medio y entretenimiento indio: el desglose por datasets como MUCS Hinglish (WER normalizado 21,95%) y Mann Ki Baat (14,27%) refleja el dominio de audios informales y mixtos, útil para generación de subtítulos y búsqueda en vídeo.
- Sistemas de dictado y documentación clínica/administrativa en inglés y hindi romanizado: el WER normalizado de 8,57% en inglés y 3,94% de CER permiten transcripciones de notas cortas con corrección posterior ligera.
- Procesamiento batch de audios de encuestas y llamadas: el formato `.cact` compilado y el bajo consumo de memoria permiten ejecutar lotes de miles de clips en servidores CPU sin GPUs, controlando los costes de infraestructura.
- Integración en pipelines de CI/CD para pruebas de ASR: la API Python con `cactus-compute` y el checkpoint `.safetensors` permiten automatizar evaluaciones de regresión (WER/CER) sobre conjuntos de audio propios.

## Benchmarks y rendimiento

Evaluado sobre 2.000 clips de test no vistos (3,72 horas) con el runtime C++ `.cact` en CPU:

| Metrica | Valor |
|---|---|
| WER normalizado (overall) | 15,88% |
| CER normalizado (overall) | 6,91% (precisión de carácter: 93,09%) |
| WER bruto (mayúsculas + puntuación + dígitos) | 20,81% |
| Tamano del modelo (.cact, CQ4) | 27,99 MB |
| Delta de RAM pico (30 s de audio) | 69,74 MB (< 100 MB) |
| Velocidad en CPU (RTF) | 0,0268x (37,3x mas rapido que tiempo real) |
| Latencia (p50 / p95) | 152,8 ms / 400,4 ms |
| TTFT (p50) / velocidad de decodificacion | 42,8 ms / 322,6 tok/s |

Desglose por idioma:

| Idioma | Clips | WER normalizado | CER normalizado | WER bruto/puntuacion |
|---|---:|---:|---:|---:|
| `en` | 422 | 8,57% | 3,94% | 11,94% |
| `hi-en` | 1.578 | 18,03% | 7,76% | 23,36% |
| Clips con digitos (0-9) | 307 | 16,88% | 7,42% | 21,89% |

Desglose por fuente (extracto representativo):

| Dataset | Clips | WER normalizado | CER normalizado |
|---|---:|---:|---:|
| `librispeech` | 34 | 6,85% | 2,34% |
| `gigaspeech_s` | 264 | 7,45% | 3,39% |
| `peoples_speech_clean` | 84 | 9,02% | 4,53% |
| `fleurs_english` | 20 | 13,43% | 5,57% |
| `shrutilipi` | 339 | 14,89% | 5,64% |
| `vaani-data` | 482 | 15,81% | 6,82% |
| `mucs_hinglish` | 58 | 21,95% | 13,92% |
| `fleurs_hindi` | 18 | 23,35% | 8,44% |
| `lahaja` | 19 | 24,71% | 8,78% |
| `gramvaani` | 24 | 51,78% | 29,46% |

Desglose por duración de audio:

| Bucket | Clips | WER normalizado | CER normalizado |
|---|---:|---:|---:|
| 0,5 s - 5,0 s | 841 | 17,59% | 8,14% |
| 5,0 s - 15,0 s | 1.091 | 15,17% | 6,52% |
| 15,0 s - 30,0 s | 68 | 18,03% | 7,53% |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecución en CPU; no se proporciona un requisito de VRAM para GPU.
- GPU recomendadas: no disponibles; el modelo se evalúa con el runtime compilado en C++ sobre CPU.
- ¿Cabe en GPU de consumo? No se especifica soporte GPU; el foco declarado es CPU y dispositivos edge.
- Opciones de despliegue: runtime `cactus-compute` (Python, `cactus.agent.whistle.Whistle`), con binario `.cact` descargado mediante `huggingface_hub`. El repositorio de Hugging Face usa la librería `cactus-compute`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Consumo de memoria: delta de RAM pico de 69,74 MB para 30 s de audio (presupuesto < 100 MB).
- Latencia y throughput: latencia p50 152,8 ms, p95 400,4 ms; TTFT p50 42,8 ms; velocidad de decodificación 322,6 tok/s; RTF 0,0268x (37,3x tiempo real) en CPU.
- Entrada de audio: WAV mono, 16 kHz, float32.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foduu-whistle-hinglish (CQ4) | 27,99 MB (.cact) / 210,4 MB (.safetensors) | Audio hasta 30 s evaluados | WER normalizado 15,88% overall (8,57% en, 18,03% hi-en) | apache-2.0 | Hugging Face (foduucom/foduu-whistle-hinglish) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables oficiales en la documentación proporcionada; no se comparan parámetros, contexto ni rendimiento frente a Whisper, Wav2Vec u otras alternativas ASR porque no hay datos en la búsqueda web.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero la distribución de datos (inglés e hindi en India) puede sesgar el rendimiento en otras variantes de inglés o hindi.
- Riesgo de alucinación: no se cuantifica; como modelo ASR, el riesgo se manifiesta en sustituciones e inserciones, reflejadas en el WER bruto del 20,81%.
- Gran variabilidad por fuente: en datasets ruidosos o espontáneos el rendimiento cae notablemente (GramVaani: WER 51,78%, CER 29,46%), frente a dominios leídos (LibriSpeech: WER 6,85%). No es recomendable para audio de muy baja calidad o altamente espontáneo sin validación previa.
- Hinglish es menos preciso que inglés: el WER normalizado en `hi-en` (18,03%) más que duplica el de `en` (8,57%); para producción en escenarios con nhiuria Hetu de Hinglish se requiere revisión humana o corrección posterior.
- Los dígitos y la puntuación aumentan el error: el WER bruto con mayúsculas/puntuación/dígitos (20,81%) supera al normalizado (15,88%), lo que afecta a transcripciones literales.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; no se detectan restricciones adicionales en la información proporcionada.
- Caveat para producción: la documentación no detalla la arquitectura interna ni el proceso de entrenamiento, lo que dificulta auditorías de robustez y atribución de errores. El modelo se asocia a un runtime concreto (`cactus-compute`) y a un formato propietario `.cact`; la portabilidad a otros stacks no está garantizada.
- El modelo no cubre capacidades fuera de ASR (no hay vision, tool calling ni razonamiento general).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foduucom/foduu-whistle-hinglish
- Runtime Cactus (PyPI): https://pypi.org/project/cactus-compute/
- Demo interactiva: https://huggingface.co/spaces/nehulagrawal/foduu-whistle-stt
- Código de entrenamiento y exportación (GitHub): https://github.com/foduucom/Whistle-Hinglish
