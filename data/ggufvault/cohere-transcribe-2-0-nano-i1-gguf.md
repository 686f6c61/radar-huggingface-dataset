# ggufvault/cohere-transcribe-2.0-nano-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-i1-GGUF` es una colección de cuantizaciones GGUF en formato iMatrix (perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`) del modelo `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático del habla (ASR) y transcripción desarrollado por Cohere Labs. La cuantización la realiza el usuario ggufvault con llama.cpp y está pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base resuelve transcripción de audio multilingüe con marcas de tiempo a nivel de palabra y alineación forzada, además de ofrecer modos de transcripción `verbatim` y `clean` (limpieza de muletillas y puntuación). Su relevancia actual radica en que ofrece una alternativa compacta (456 M de parámetros según la model card; 83.901.440 parámetros en los metadatos del Hub) con licencia Apache 2.0, apta para ejecutarse en hardware de consumo sin depender de APIs en la nube.

La arquitectura es `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), con plantilla de chat Jinja2 embebida que codifica el idioma y el modo de transcripción en tokens especiales. La cuantización aplica protección de tensores de salida y embeddings en `Q8_0` y calibración con el corpus híbrido `bartowski_v6`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) |
| Parámetros totales | 456 M según model card; 83.901.440 según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (con protección `Q8_0` en salida y embeddings); los K-Quants estáticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) están en el repo separado `ggufvault/cohere-transcribe-2.0-nano-GGUF` |
| Idiomas soportados | Los del repo: ar, de, el, en, es, fr, it, ja. La plantilla reconoce además: ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `cohere_asr_v2`, implementada como `CohereAsrV2ForConditionalGeneration`. El prompt de decodificación se construye con tokens especiales (`<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, token de modo `verbatim`/`clean` y token de idioma o `<|unklang|>` para detección automática). El modelo base incluye marcas de tiempo a nivel de palabra y alineación forzada, y la plantilla exige exactamente un bloque de texto de usuario que contenga el idioma y el modo de transcripción; en caso contrario lanza una excepción.

El entrenamiento del modelo base no está documentado en la información disponible. La cuantización iMatrix de ggufvault usa calibración con el corpus `bartowski_v6` (mezcla híbrida de chat, herramientas, código y cadena de pensamiento), compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). No se indica si el modelo base pasó por RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla y transcripción en ocho idiomas del repo (ar, de, el, en, es, fr, it, ja), con soporte adicional en la plantilla para ko, nl, pl, pt, vi y zh.
- Detección automática de idioma mediante el token `<|unklang|>`.
- Dos modos de transcripción: `verbatim` (fiel, con muletillas) y `clean` (texto limpio con puntuación).
- Marcas de tiempo a nivel de palabra y alineación forzada (*forced alignment*).
- Puntuación automática (`<|pnc|>`).
- Compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- No hay evidencia en la información disponible de tool calling, agentes ni razonamiento multi-paso. El pipeline del repo está etiquetado como `text-generation` y el tag `conversational` aparece, pero la funcionalidad principal es ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede transcribir audio multilingüe con marcas de tiempo por palabra en equipos sin GPU dedicada, gracias a su tamaño compacto (~0,05 GB en `IQ4_XS`).
- Generación de subtítulos: las marcas de tiempo a nivel de palabra y la alineación forzada permiten sincronizar subtítulos SRT/VTT a partir de audio.
- Dictado en aplicaciones de escritorio: integrable vía Ollama o LM Studio para reconocimiento de voz offline en español, inglés, francés, alemán, etc.
- Limpieza de transcripciones: el modo `clean` elimina muletillas y añade puntuación, útil para pasar audio a actas o notas de reunión.
- Análisis de contenido multimedia: procesar archivos de audio para extraer texto con alineación temporal en pipelines de búsqueda o indexación.
- Atención al cliente en centros con requisitos de privacidad: al ejecutarse localmente, el audio no sale de la infraestructura, lo que encaja en entornos regulados.
- Investigación en ASR: la cuantización permite experimentar con modelos ligeros en hardware modesto o en dispositivos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repo incluye los tags `hf-asr-leaderboard`, pero no se proporcionan métricas numéricas (WER, MMLU u otras).

## Requisitos de hardware

- El tamaño recomendado del archivo `IQ4_XS` es de 0,05 GB, lo que indica un uso de memoria muy bajo (del orden de centenares de MB incluyendo el runtime).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU, Raspberry Pi o dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- El repo separado `ggufvault/cohere-transcribe-2.0-nano-GGUF` ofrece K-Quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) para usuarios que prioricen fidelidad.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos de referencia comparables con datos verificables.

## Limitaciones y advertencias

- El tamaño de parámetros presenta una discrepancia entre la model card (456 M) y los metadatos del Hub (83.901.440); conviene verificar antes de dimensionar hardware.
- La cuantización IQ3_M puede degradar la precisión de transcripción frente a `IQ4_XS` o los K-Quants; para producción en idiomas no ingleses se recomienda validar con datos propios.
- Riesgo de alucinación propio de modelos generativos en ASR (repeticiones, texto inventado en silencios), no medido en la información disponible.
- La plantilla de chat lanza excepción si no hay exactamente un bloque de texto de usuario; las integraciones deben respetar ese formato.
- La lista de idiomas del tag del repo (8 idiomas) es más corta que la que acepta la plantilla (14 idiomas); el soporte real de los idiomas extra no está garantizado en la información disponible.
- Licencia Apache 2.0 en el modelo base y en la cuantización, sin restricciones conocidas de uso comercial, pero conviene verificar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano` en su propia ficha.

## Enlaces

- [ggufvault/cohere-transcribe-2.0-nano-i1-GGUF](https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF)
- [Modelo base: CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [K-Quants estándar: ggufvault/cohere-transcribe-2.0-nano-GGUF](https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF)
- [Perfil de ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
