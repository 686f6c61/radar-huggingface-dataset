# ggufvault/cohere-transcribe-2.0-nano-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` es una recopilación de cuantizaciones GGUF del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático del habla (ASR) de Cohere Labs con arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) y 456 millones de parámetros. El paquete lo publica el usuario ggufvault y está pensado para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve transcripción de audio multilingüe con marcas de tiempo a nivel de palabra y alineamiento forzado, e incluye un modo de transcripción `verbatim` o `clean` seleccionable mediante la plantilla de chat. Su relevancia radica en que permite desplegar ASR de calidad en hardware de consumo (los ficheros cuantizados ocupan del orden de 0,05 GB en IQ4_XS), con licencia Apache 2.0 y soporte para ocho idiomas declarados en los metadatos del Hub (árabe, alemán, griego, inglés, español, francés, italiano y japonés), aunque la plantilla de chat embebida referencia un conjunto más amplio.

Esta ficha describe la variante cuantizada i1-GGUF con cuantizaciones no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M` generadas con iMatrix y protección de tensores de salida/embedding en `Q8_0`. Existe además un repositorio hermano con cuantizaciones K-quant estáticas (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), transformer para ASR con decodificación condicional |
| Parametros totales | 456M (metadatos del Hub: 83.901.440 pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, perfil `sota_protect`, protección `Q8_0` en salida/embedding) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (metadatos); la plantilla de chat lista además ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `CohereAsrV2ForConditionalGeneration`, un transformer condicional para generación de transcripciones a partir de audio, con tokens especiales de control (`<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>`, `<|clean|>`, `<|unklang|>`, `<|endoftext|>`). La plantilla Jinja2 embebida en el GGUF exige exactamente un bloque de texto de usuario por conversación, con los campos `language` y `transcript_mode`; el idioma puede fijarse explícitamente o dejarse como `None` para detección automática.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando iMatrix y un corpus de calibración híbrido denominado `bartowski_v6` (GGUFVault v6), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla y transcripción multilingüe en ocho idiomas declarados (árabe, alemán, griego, inglés, español, francés, italiano y japonés).
- Marcas de tiempo a nivel de palabra (`word-timestamps`).
- Alineamiento forzado (`forced-alignment`).
- Dos modos de transcripción: `verbatim` (transcripción literal) y `clean` (transcripción limpia).
- Detección automática de idioma cuando no se especifica uno.
- Puntuación y capitalización controlables mediante el token `<|pnc|>`.
- Compatible con la plantilla de chat Jinja2 (`--jinja`) para su uso en runtimes conversacionales.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo genera transcripciones con marcas de tiempo por palabra, lo que permite sincronizar el texto con el audio y construir actas indexables por minuto.
- Subtitulado automático: el modo `verbatim` y las marcas de tiempo facilitan la generación de subtítulos SRT/VTT ajustados al habla real.
- Búsqueda y recuperación sobre audio archivado: al producir transcripciones alineadas, se pueden indexar fragmentos de audio por palabra para búsqueda semántica en archivos de podcasts o grabaciones.
- Atención al cliente con análisis posterior: transcripción local de llamadas en español, francés o alemán sin enviar audio a servicios en la nube, con licencia Apache 2.0 que permite uso comercial.
- Generación de datasets de ASR: el alineamiento forzado y las marcas de tiempo permiten crear corpus etiquetados para entrenar o evaluar otros modelos de voz.
- Despliegue en dispositivos de borde: con cuantizaciones IQ4_XS de unos 0,05 GB, el modelo puede ejecutarse en portátiles o mini-PC con Ollama o llama.cpp para dictado y transcripción offline.
- Accesibilidad: transcripción en tiempo casi real de contenido audiovisual para personas con discapacidad auditiva, ejecutándose íntegramente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `hf-asr-leaderboard`, pero no se aportan métricas concretas (WER, CER) en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero IQ4_XS ocupa aproximadamente 0,05 GB; el repositorio completo mide 0,2 GB. La memoria mínima indicada por el autor para IQ4_XS es del orden de decenas de MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier RTX o GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GTX 16xx y RTX 30xx/40xx.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (i1-GGUF) | 456M | No disponible | 8 declarados | Apache 2.0 | GGUF |
| Whisper large-v3 | 1.550M | No disponible | ~99 | MIT | Safetensors, GGUF (terceros) |
| Whisper small | 244M | No disponible | ~99 | MIT | Safetensors, GGUF (terceros) |
| Cohere transcribe 2.0 nano (base) | 456M | No disponible | 8 declarados | Apache 2.0 | Safetensors |

La comparación con Whisper es cualitativa: Whisper cubre más idiomas, mientras que este modelo añade marcas de tiempo por palabra y alineamiento forzado de forma nativa. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El pipeline declarado en el Hub es `text-generation`, aunque el modelo es de ASR; algunas herramientas pueden clasificarlo incorrectamente.
- La plantilla de chat exige exactamente un bloque de texto de usuario por conversación; un formato incorrecto provoca una excepción.
- Los idiomas declarados en los metadatos son ocho, pero la plantilla de chat admite más (ko, nl, pl, pt, vi, zh); no está claro si el modelo los soporta con calidad.
- La cuantización IQ3_M puede degradar la precisión de transcripción; se recomienda IQ4_XS o superior para producción.
- No hay datos publicados de WER ni de sesgos por idioma o acento.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base.
- El repositorio es una cuantización de terceros (ggufvault), no oficial de Cohere Labs; la reproducibilidad depende del proceso de cuantización documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de cuantizaciones K-quant: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
