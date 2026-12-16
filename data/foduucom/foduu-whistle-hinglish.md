# foduucom/foduu-whistle-hinglish

## Resumen

Whistle-Hinglish-CQ4 es un modelo compacto de reconocimiento automático del habla (ASR) desarrollado por foduucom, especializado en inglés y hinglish (code-switching hindi-inglés romanizado). El modelo está cuantizado a 4 bits mediante una técnica propietaria denominada CQ4 con entrenamiento con conciencia de cuantización (Stage 2 QAT) y se distribuye en el formato binario `.cact` para ejecutarse con el runtime Cactus (`cactus-compute`) en CPU y dispositivos de borde.

Su relevancia radica en el perfil de recursos extremadamente bajo: el binario CQ4 ocupa 27,99 MB, el pico de memoria RAM en tiempo de ejecución para 30 segundos de audio es de 69,74 MB y alcanza una velocidad de 37,3 veces tiempo real en CPU (RTF 0,0268x). Esto lo sitúa como una alternativa viable para transcripción en dispositivos sin GPU, como móviles, Raspberry Pi o entornos embebidos, donde modelos ASR convencionales como Whisper no caben o son demasiado lentos.

El modelo se publica bajo licencia Apache 2.0 y se acompaña de una matriz de evaluación sobre 2.000 clips no vistos (3,72 horas) con un WER normalizado global del 15,88 %. La arquitectura interna no está detallada en la model card; los datos disponibles son los del runtime y la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; la model card no describe la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CQ4 (4 bits, Stage 2 QAT); checkpoint completo en `.safetensors` (210,4 MB) y binario `.cact` (27,99 MB) |
| Idiomas soportados | Inglés (`en`) y hinglish (`hi-en`, hindi romanizado con code-switching inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (binario CQ4 para runtime Cactus) y `.safetensors` (checkpoint completo) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de encoder/decoder, número de capas, dimensiones o mecanismo de atención). Los únicos datos estructurales disponibles son el tamaño del checkpoint completo (210,4 MB en `.safetensors`) y el del binario cuantizado CQ4 (27,99 MB en `.cact`), lo que indica una reducción de aproximadamente 7,5 veces por la cuantización a 4 bits.

El entrenamiento incluye una fase de QAT (quantization-aware training) en su etapa 2, según indica el nombre del modelo. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó sobre 2.000 clips de `test.parquet` (3,72 horas) con el runtime C++ `.cact` en CPU, e incluye desgloses por idioma, por fuente de datos (17 datasets, entre ellos `fleurs_english`, `fleurs_hindi`, `gigaspeech_s`, `gramvaani`, `indicvoices_r`, `librispeech`, `mucs_hinglish`, `vaani-data` y `whisper_small_hindi`) y por duración del audio.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en inglés y hinglish.
- Inferencia en CPU y dispositivos de borde mediante el runtime Cactus (`cactus-compute`).
- Modo streaming / transcripción en vivo con commits incrementales y texto pendiente (`model.stream()`).
- Entrada de audio a 16 kHz mono en float32.
- Selección de idioma en la llamada de transcripción (`language="en"`).
- Cuantización CQ4 con presupuesto de memoria inferior a 100 MB para 30 segundos de audio.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción en dispositivos móviles sin GPU: el binario `.cact` de 27,99 MB y el pico de RAM de 69,74 MB permiten ejecutar ASR en teléfonos de gama media o Raspberry Pi, con latencia p50 de 152,8 ms.
- Subtitulado o dictado en tiempo real: el modo streaming con commits incrementales y un TTFT p50 de 42,8 ms y 322,6 tokens/s de decodificación lo hace adecuado para interfaces de voz interactivas.
- Atención al cliente en hinglish: el desglose por idioma muestra un WER normalizado del 18,03 % en `hi-en` (1.578 clips), lo que permite transcribir conversaciones con code-switching hindi-inglés en centros de contacto.
- Procesamiento por lotes en servidores CPU: con RTF 0,0268x (37,3 veces tiempo real), un solo núcleo CPU puede transcribir horas de audio en minutos, útil para archivado o análisis de llamadas.
- Aplicaciones de campo con conectividad limitada: el modelo puede empaquetarse en aplicaciones offline para transcripción de notas de voz en zonas rurales, donde los datasets de evaluación incluyen `rural_women` y `gramvaani`.
- Integración en pipelines de voz para asistentes locales: la API de Python con `Whistle(weights=...)` y `model.transcribe()` facilita su inclusión en asistentes de voz on-device sin dependencias de GPU.
- Evaluación de calidad de audio o generación de transcripciones para datasets: el desglose por duración (0,5 s a 30 s) y por fuente permite usar el modelo como etiquetador automático de clips cortos.

## Benchmarks y rendimiento

Evaluación sobre 2.000 clips no vistos (3,72 horas) con el runtime C++ `.cact` en CPU:

| Metrica | Valor |
|---|---|
| WER normalizado | 15,88 % |
| CER normalizado | 6,91 % (precisión de caracteres: 93,09 %) |
| WER bruto (mayúsculas, puntuación, dígitos) | 20,81 % |
| Tamano del binario `.cact` (CQ4) | 27,99 MB |
| Pico de RAM en ejecucion (audio de 30 s) | 69,74 MB |
| Velocidad en CPU (RTF) | 0,0268x (37,3x mas rapido que tiempo real) |
| Latencia p50 / p95 | 152,8 ms / 400,4 ms |
| TTFT p50 / velocidad de decodificacion | 42,8 ms / 322,6 tok/s |

Desglose por idioma:

| Idioma | Clips | WER normalizado | CER normalizado | WER bruto/puntuacion |
|---|---:|---:|---:|---:|
| `en` | 422 | 8,57 % | 3,94 % | 11,94 % |
| `hi-en` | 1.578 | 18,03 % | 7,76 % | 23,36 % |
| Clips con digitos (0-9) | 307 | 16,88 % | 7,42 % | 21,89 % |

Desglose por fuente de datos (selección):

| Dataset | Clips | WER normalizado | CER normalizado |
|---|---:|---:|---:|
| `librispeech` | 34 | 6,85 % | 2,34 % |
| `gigaspeech_s` | 264 | 7,45 % | 3,39 % |
| `peoples_speech_clean` | 84 | 9,02 % | 4,53 % |
| `spoken_tutorial` | 39 | 10,20 % | 4,39 % |
| `fleurs_english` | 20 | 13,43 % | 5,57 % |
| `whisper_small_hindi` | 18 | 13,51 % | 4,66 % |
| `mann_ki_baat` | 46 | 14,27 % | 5,58 % |
| `shrutilipi` | 339 | 14,89 % | 5,64 % |
| `svarah` | 20 | 15,18 % | 7,03 % |
| `indicvoices_r` | 20 | 15,48 % | 5,22 % |
| `vaani-data` | 482 | 15,81 % | 6,82 % |
| `rural_women` | 31 | 17,35 % | 6,61 % |
| `indicvoices_spontaneous` | 484 | 20,81 % | 9,30 % |
| `mucs_hinglish` | 58 | 21,95 % | 13,92 % |
| `fleurs_hindi` | 18 | 23,35 % | 8,44 % |
| `lahaja` | 19 | 24,71 % | 8,78 % |
| `gramvaani` | 24 | 51,78 % | 29,46 % |

Desglose por duración del audio:

| Tramo | Clips | WER normalizado | CER normalizado |
|---|---:|---:|---:|
| 0,5 s - 5,0 s | 841 | 17,59 % | 8,14 % |
| 5,0 s - 15,0 s | 1.091 | 15,17 % | 6,52 % |
| 15,0 s - 30,0 s | 68 | 18,03 % | 7,53 % |

## Requisitos de hardware

- Memoria: el binario CQ4 ocupa 27,99 MB y el pico de RAM delta en tiempo de ejecución para 30 segundos de audio es de 69,74 MB, dentro de un presupuesto inferior a 100 MB.
- GPU: no requiere GPU; el modelo está diseñado para CPU. No se documentan requisitos de VRAM ni GPU recomendadas.
- Dispositivos de consumo: cabe en cualquier dispositivo con más de 100 MB de RAM libre, incluidos móviles, Raspberry Pi y microcontroladores con Linux.
- Despliegue: runtime `cactus-compute` (pip install cactus-compute) con API Python (`Whistle`, `model.transcribe()`, `model.stream()`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: RTF 0,0268x en CPU (37,3 veces tiempo real), latencia p50 de 152,8 ms y p95 de 400,4 ms, TTFT p50 de 42,8 ms y 322,6 tokens/s de decodificación.

## Comparativa con modelos similares

La model card no incluye comparativas directas con otros modelos ASR. Los datos disponibles no permiten una comparación rigurosa con alternativas como Whisper o modelos de la librería Cactus, por lo que se indica "no disponible".

| Aspecto | Whistle-Hinglish-CQ4 | Alternativas comparables |
|---|---|---|
| Parametros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| WER normalizado | 15,88 % (global), 18,03 % en `hi-en` | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Hugging Face, runtime Cactus | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el desglose por fuente muestra un WER muy elevado en `gramvaani` (51,78 %) y en `lahaja` (24,71 %), lo que sugiere degradación en audio de baja calidad o dominios poco representados.
- Alucinación: no se documentan tasas de alucinación ni mecanismos de mitigación.
- Cobertura de idioma: solo inglés y hinglish; el hindi en escritura devanagari no está soportado según los idiomas declarados (`en`, `hi` en la etiqueta, pero la descripción habla de hindi romanizado). El WER en hindi puro (`fleurs_hindi`, 23,35 %) es notablemente peor que en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el runtime Cactus (`cactus-compute`) tiene su propia licencia que debe verificarse por separado.
- Producción: el modelo depende del runtime propietario Cactus y del formato `.cact`; no hay soporte documentado para otros runtimes. El checkpoint `.safetensors` se distribuye, pero la model card no detalla cómo cargarlo fuera de Cactus.
- Contexto y duración: la evaluación cubre clips de hasta 30 segundos; no se documenta el comportamiento con audios más largos ni la gestión de ventanas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/foduucom/foduu-whistle-hinglish
- Demo interactiva: https://huggingface.co/spaces/nehulagrawal/foduu-whistle-stt
- Runtime Cactus (PyPI): https://pypi.org/project/cactus-compute/
- Repositorio Cactus: https://github.com/cactus-compute (referenciado como `cactus-compute` en la model card)
