# ggufvault/cohere-transcribe-2.0-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-i1-GGUF` es una cuantización en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0`, un sistema de reconocimiento automático de voz (ASR) y transcripción desarrollado por Cohere Labs. El modelo base resuelve el problema de la transcripción de audio multilingüe con marcas de tiempo a nivel de palabra y alineación forzada, y esta variante GGUF lo empaqueta para su despliegue local en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La arquitectura es `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), con 2,15 mil millones de parámetros totales (151.024.640 según los metadatos del Hub para el checkpoint base). Aunque la etiqueta de pipeline es `text-generation`, el modelo está orientado a tareas de audio y transcripción, con soporte para 8 idiomas declarados en la model card (árabe, alemán, griego, inglés, español, francés, italiano y japonés) y una lista ampliada en la plantilla de chat que incluye coreano, neerlandés, polaco, portugués, vietnamita y chino.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ligera (el archivo IQ4_XS ocupa 0,09 GB) para transcripción local sin depender de servicios en la nube, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 2,15B (151.024.640 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales con protección de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla de chat amplía a ko, nl, pl, pt, vi, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `CohereAsrV2ForConditionalGeneration`, una arquitectura específica de Cohere para reconocimiento automático de voz con generación condicional. La plantilla de chat embebida en los archivos GGUF revela un diseño basado en tokens especiales de contexto y transcripción: `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, tokens de modo de transcripción (`<|verbatim|>`, `<|clean|>`) y tokens de idioma (`<|unklang|>` para detección automática o `<|es|>`, `<|en|>`, etc.). Esto indica un esquema de prompting estructurado para controlar el idioma y el estilo de transcripción.

La cuantización se realizó con llama.cpp mediante el método `i1-GGUF` (iMatrix), con un perfil de protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`). El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros de calibración `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) y transcripción de audio multilingüe en 8 idiomas declarados (árabe, alemán, griego, inglés, español, francés, italiano y japonés), con detección automática de idioma mediante `<|unklang|>`.
- Marcas de tiempo a nivel de palabra (word-timestamps) y alineación forzada (forced-alignment).
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpio).
- Soporte de tool calling / function calling según las etiquetas del repositorio (`endpoints_compatible`, `conversational`).
- Capacidades conversacionales multi-turno mediante plantilla Jinja2 embebida compatible con `--jinja`.
- Generación de texto y razonamiento según la etiqueta `text-generation` del pipeline, aunque la orientación principal es ASR.
- Integración con ecosistemas locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio de reuniones en texto con marcas de tiempo por palabra, lo que permite generar actas indexadas y buscar fragmentos concretos por minuto y segundo. El modo `clean` elimina muletillas y repeticiones, adecuado para documentación.
- Subtitulado automático de vídeo: gracias a las marcas de tiempo a nivel de palabra y a la alineación forzada, se pueden generar archivos SRT o VTT sincronizados para contenido en español, inglés, francés, alemán, italiano, japonés, árabe o griego.
- Atención al cliente con análisis de llamadas: el modelo transcribe grabaciones de soporte telefónico en modo `verbatim` para auditoría de calidad, con detección automática de idioma cuando el cliente cambia de lengua.
- Pipeline de accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones locales, con despliegue en Ollama o LM Studio sin enviar datos a la nube.
- Procesamiento de archivos de audio en lote en entornos con recursos limitados: el archivo IQ4_XS (0,09 GB) permite ejecutar transcripción en equipos con poca VRAM o incluso en CPU, adecuado para digitalizar archivos históricos o entrevistas.
- Integración en agentes conversacionales de voz: la plantilla de chat estructurada con tokens de idioma y modo de transcripción facilita encadenar ASR con un LLM posterior para resúmenes, extracción de entidades o generación de respuestas.
- Análisis de contenido multimedia para investigación: transcripción de corpus de audio multilingüe con alineación forzada para estudios lingüísticos o de ciencias sociales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `hf-asr-leaderboard`, lo que sugiere que el modelo base puede estar evaluado en dicha clasificación, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB como mínimo según la model card para la cuantización IQ4_XS (0,09 GB de archivo). Para IQ4_NL e IQ3_M los requisitos son similares, en torno a 0,7-1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter como A100 o H100 (aunque estas últimas están sobredimensionadas para este tamaño).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/cohere-transcribe-2.0-i1-GGUF | 2,15B | no disponible | 8 declarados (14 en plantilla) | Apache 2.0 | GGUF |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15B | no disponible | 8 declarados | Apache 2.0 | safetensors |
| Whisper large-v3 (referencia ASR) | ~1,55B | no disponible | ~99 | MIT | múltiples |
| Whisper small (referencia ASR) | ~244M | no disponible | ~99 | MIT | múltiples |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a parámetros, licencia y formato; el modelo de Cohere se distingue por su soporte de marcas de tiempo por palabra, alineación forzada y modos de transcripción `verbatim`/`clean`, características que no están documentadas en la información disponible para los modelos Whisper de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; en modelos ASR el riesgo se manifiesta como transcripciones inventadas en segmentos con ruido o silencio, pero no se documenta específicamente para este modelo.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada. Los idiomas declarados en la model card son 8, aunque la plantilla de chat admite 14; no se garantiza el rendimiento en los idiomas adicionales (ko, nl, pl, pt, vi, zh).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- La etiqueta de pipeline es `text-generation`, lo que puede confundir en la integración: el modelo está orientado a ASR y requiere audio como entrada, no solo texto.
- La plantilla de chat exige exactamente un bloque de texto de usuario con los campos `language` y `transcript_mode`; el incumplimiento provoca una excepción, lo que requiere validación en producción.
- La cuantización IQ3_M puede degradar la precisión de transcripción frente a IQ4_XS o IQ4_NL; se recomienda IQ4_XS para equilibrio precisión/velocidad según la model card.
- El repositorio tiene 0 likes y 750 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cuantizaciones estándar K-Quants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/resolve/main/cohere-transcribe-2.0.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/resolve/main/cohere-transcribe-2.0.i1-IQ4_NL.gguf
