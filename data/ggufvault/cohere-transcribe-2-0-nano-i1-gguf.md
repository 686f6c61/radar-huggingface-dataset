# ggufvault/cohere-transcribe-2.0-nano-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` es una cuantización en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático del habla (ASR) y transcripción desarrollado por Cohere Labs. El modelo original emplea la arquitectura `CohereAsrV2ForConditionalGeneration` (familia `cohere_asr_v2`) con 456 millones de parámetros, y esta versión ha sido cuantizada por ggufvault con el perfil i1 (iMatrix), pensado para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo de transcripción multilingüe (árabe, alemán, griego, inglés, español, francés, italiano y japonés) en hardware de consumo, con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M que reducen el peso del repositorio a unos 0,2 GB. Además de la transcripción, el modelo soporta marcas de tiempo por palabra y alineamiento forzado, lo que lo hace útil para pipelines de subtitulado y análisis de audio.

Es importante señalar que, aunque la model card etiqueta el pipeline como `text-generation`, el modelo base es de ASR: el prompt se construye con tokens especiales de contexto, transcripción y lengua, y la salida es texto transcrito, no generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 456M (metadatos del Hub: 83.901.440) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1 / iMatrix); K-quants estándar Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla de chat admite además ko, nl, pl, pt, vi, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `CohereAsrV2ForConditionalGeneration`, una arquitectura de tipo encoder-decoder orientada a reconocimiento automático del habla dentro de la familia `cohere_asr_v2`. El modelo se expone con una plantilla Jinja2 de chat (embebida en los `.gguf` y compatible con `--jinja`) que construye el prompt mediante tokens especiales: `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>` o `<|clean|>` y el token de lengua (`<|en|>`, `<|es|>`, etc., o `<|unklang|>` para detección automática). El token de fin de secuencia es `<|endoftext|>`.

La cuantización se realizó con llama.cpp usando un perfil i1 con protección de tensores de salida y embeddings en Q8_0 (`sota_protect`), calibrado sobre el corpus `bartowski_v6` (mezcla híbrida de chat, tool calling, código y CoT: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo original ni si se aplicó RLHF o DPO.

## Capacidades

- Transcripción automática del habla (ASR) en ocho idiomas declarados: árabe, alemán, griego, inglés, español, francés, italiano y japonés.
- Detección automática de idioma mediante `<|unklang|>` o selección explícita de lengua en el prompt.
- Dos modos de transcripción: `verbatim` (transcripción literal) y `clean` (transcripción depurada).
- Marcas de tiempo por palabra (word-timestamps) y alineamiento forzado (forced-alignment).
- Puntuación y capitalización controladas mediante el token `<|pnc|>`.
- Soporte de plantilla de chat Jinja2 con `--jinja` para integración en runtimes de llama.cpp.
- Compatibilidad con endpoints y despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera transcripciones con marcas de tiempo por palabra, lo que permite construir ficheros SRT o VTT directamente en pipelines de postproducción sin depender de servicios en la nube.
- Actas y notas de reuniones: transcripción de grabaciones multilingües (español, inglés, francés, alemán, etc.) con modo `clean` para eliminar muletillas y obtener texto legible para resúmenes posteriores.
- Alineamiento forzado de transcripciones existentes: dado un texto y su audio, el modelo puede alinear palabras para sincronizar guiones, audiolibros o material formativo.
- Atención al cliente con grabaciones: transcripción local de llamadas para análisis de calidad, cumplimiento y extracción de información sin enviar audio a terceros, gracias a que el modelo cabe en hardware de consumo.
- Investigación lingüística y corpus orales: generación de transcripciones anotadas en ocho idiomas para estudios comparativos o construcción de datasets de ASR.
- Integración en aplicaciones de escritorio: despliegue vía Ollama o LM Studio en herramientas como Jan u Open WebUI para dictado y transcripción offline en equipos personales.
- Procesado por lotes en servidores modestos: con cuantizaciones IQ4_XS o IQ3_M (decenas de MB por fichero), es viable transcribir grandes volúmenes de audio en CPU o GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `hf-asr-leaderboard`, pero no incluye métricas concretas (WER, MMLU u otras) ni comparativas numéricas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,2 GB; el fichero recomendado IQ4_XS pesa unos 0,05 GB (50 MB), por lo que la inferencia cabe holgadamente en menos de 1 GB de RAM o VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio hermano `ggufvault/cohere-transcribe-2.0-nano-GGUF` ofrece K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (i1-GGUF) | 456M | no disponible | 8 declarados | apache-2.0 | GGUF |
| Whisper large-v3 (referencia) | ~1.550M | no disponible | multilingüe | MIT | safetensors, GGUF |
| Whisper small (referencia) | ~244M | no disponible | multilingüe | MIT | safetensors, GGUF |

La comparativa se ofrece como referencia cualitativa; no se dispone de datos de rendimiento (WER) en la información proporcionada para establecer una comparación numérica con Whisper u otros modelos ASR.

## Limitaciones y advertencias

- El pipeline declarado en el Hub es `text-generation`, lo que puede inducir a error: el modelo es de ASR y requiere el formato de prompt con tokens especiales; no debe usarse como modelo de chat genérico.
- La plantilla de chat exige exactamente un bloque de texto de usuario con `language` y `transcript_mode`; un uso incorrecto provoca excepción.
- Los idiomas declarados en los metadatos son ocho, pero la plantilla admite más (ko, nl, pl, pt, vi, zh); no hay garantía de calidad en los idiomas no declarados.
- Riesgo de alucinación en audio con ruido, solapamiento de voces o idiomas no soportados; no se documentan métricas de error.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento del modelo original.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- Las cuantizaciones IQ3_M pueden degradar la precisión de transcripción frente a IQ4_XS o Q8_0; para producción se recomienda IQ4_XS o superior.
- No hay datos publicados de latencia, throughput ni consumo de memoria medidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
