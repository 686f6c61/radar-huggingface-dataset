# ggufvault/cohere-transcribe-2.0-nano-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-GGUF` es la versión cuantizada en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. La cuantización la realiza el usuario ggufvault mediante `llama.cpp` con el método Static K-Quants, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve transcripción de audio multilingüe con marcas de tiempo a nivel de palabra y alineación forzada. Su arquitectura es `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) y el modelo base declara 456M de parámetros, aunque los metadatos del Hub reportan 83.901.440 parámetros de pesos completos; el repositorio ocupa 0,3 GB en total. Es relevante porque permite ejecutar transcripción de voz de alta calidad en hardware de consumo, con una huella de memoria inferior a 1 GB en la cuantización Q8_0.

La licencia es Apache 2.0, lo que facilita el uso comercial y la integración en productos propios. El modelo soporta ocho idiomas declarados en la ficha del Hub (árabe, alemán, griego, inglés, español, francés, italiano y japonés), aunque la plantilla de chat embebida en el GGUF contempla catorce idiomas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 456M segun la model card; 83.901.440 segun metadatos del Hub (dato discrepante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (Static K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (ficha); la plantilla Jinja contempla ademas ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es `CohereAsrV2ForConditionalGeneration`, identificada con el tag `cohere_asr_v2`. Se trata de un modelo de transcripción de voz que emplea tokens especiales de control (`<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>`, `<|clean|>`, `<|unklang|>`) y una plantilla Jinja2 que permite fijar el idioma y el modo de transcripción (`verbatim` o `clean`). El modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, pero la model card de esta cuantización no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantización se realiza con `llama.cpp` mediante Static K-Quants. El corpus de calibración empleado es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Conviene señalar que este corpus de calibración está orientado a chat, herramientas, código y razonamiento matemático, no específicamente a audio, lo que puede afectar a la fidelidad de la cuantización en tareas ASR.

## Capacidades

- Transcripción automática de voz multilingüe en ocho idiomas declarados (árabe, alemán, griego, inglés, español, francés, italiano y japonés).
- Marcas de tiempo a nivel de palabra (`word-timestamps`).
- Alineación forzada (`forced-alignment`).
- Dos modos de transcripción: `verbatim` (literal, con muletillas) y `clean` (limpio).
- Detección automática de idioma mediante el token `<|unklang|>` cuando no se especifica idioma.
- Control de puntuación mediante el token `<|pnc|>`.
- Compatible con el ecosistema `llama.cpp`, Ollama, LM Studio, Jan y Open WebUI.
- Plantilla de chat Jinja2 embebida en el GGUF, utilizable con `--jinja`.
- Token de parada/EOS: `<|endoftext|>`.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo genera transcripciones con marcas de tiempo por palabra, lo que permite sincronizar el texto con el audio y generar subtítulos o actas navegables. Su huella inferior a 1 GB en Q8_0 lo hace apto para ejecutarse en portátiles.
- Subtitulado automático de vídeo: combinando la salida con marcas de tiempo a nivel de palabra y el modo `verbatim`, se pueden generar ficheros SRT o VTT con sincronización precisa sin depender de servicios en la nube.
- Atención al cliente con voz: integrado en un pipeline de telefonía o VoIP, el modelo transcribe la llamada en tiempo casi real y alimenta un sistema posterior de análisis o enrutamiento. El soporte de ocho idiomas cubre mercados europeos y de Oriente Medio.
- Búsqueda y análisis de archivos de audio: transcripción por lotes de grabaciones (podcasts, llamadas, notas de voz) para indexarlas en un motor de búsqueda textual. La licencia Apache 2.0 permite uso comercial sin restricciones.
- Generación de datos para entrenamiento ASR: el modo `verbatim` y la alineación forzada permiten producir corpus etiquetados con timestamps a partir de audio sin transcribir, útil para aumentar datasets de entrenamiento.
- Asistentes de voz locales y privados: al ejecutarse con llama.cpp u Ollama en hardware de consumo, el modelo permite construir asistentes de voz que no envían audio a terceros, relevante en entornos sanitarios o legales.
- Accesibilidad: transcripción en directo de clases, conferencias o contenidos audiovisuales para personas con discapacidad auditiva, con despliegue en un servidor modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `hf-asr-leaderboard`, pero no incluye cifras de WER, MMLU ni de ningún otro conjunto de evaluación.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la tabla de ficheros de la model card: Q8_0 ~0,7 GB, Q6_K y Q5_K_M entre 0,06 y 0,09 GB de fichero, Q4_K_M 0,06 GB (recomendada por el autor como mejor equilibrio precisión/velocidad/memoria).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU y en Apple Silicon.
- Despliegue mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Repositorio total de 0,3 GB, lo que facilita el almacenamiento en disco y la distribución.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF) | 456M (model card) / 83,9M (Hub) | no disponible | Apache 2.0 | GGUF en llama.cpp, Ollama, LM Studio |
| Whisper large-v3 (OpenAI) | ~1.550M | 30 s de audio por ventana | MIT | Múltiples formatos, amplio ecosistema |
| Whisper small (OpenAI) | ~244M | 30 s de audio por ventana | MIT | Múltiples formatos |
| Whisper tiny (OpenAI) | ~39M | 30 s de audio por ventana | MIT | Múltiples formatos |

La comparativa se basa únicamente en datos públicos de tamaño y licencia; no se dispone de cifras de WER para establecer una comparación de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Discrepancia de parámetros: la model card declara 456M y los metadatos del Hub 83.901.440; conviene verificar el tamaño real antes de dimensionar el despliegue.
- El corpus de calibración (`bartowski_v6`) está orientado a chat, herramientas, código y matemáticas, no a audio, por lo que la cuantización puede degradar la precisión ASR respecto al modelo base en BF16.
- La ficha declara ocho idiomas, pero la plantilla Jinja embebida contempla catorce; el soporte real de los idiomas adicionales (ko, nl, pl, pt, vi, zh) no está verificado en la información disponible.
- El pipeline del Hub está etiquetado como `text-generation`, no como `automatic-speech-recognition`, lo que puede provocar que algunas herramientas de Hugging Face no lo detecten correctamente como modelo ASR.
- Riesgo de alucinación en audio con ruido, música de fondo o hablantes solapados; no hay datos publicados de WER que cuantifiquen este riesgo.
- No se detalla la longitud máxima de audio procesable ni el contexto del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` por si añade restricciones adicionales.
- El repositorio tiene 542 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero recomendado Q4_K_M: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF/resolve/main/cohere-transcribe-2.0-nano-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF/resolve/main/cohere-transcribe-2.0-nano-Q8_0.gguf
