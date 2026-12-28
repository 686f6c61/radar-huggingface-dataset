# ggufvault/cohere-transcribe-2.0-i1-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-i1-GGUF` es una redistribución cuantizada en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0`, un sistema de reconocimiento automático del habla (ASR) y transcripción de audio con arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`). Lo publica el usuario `ggufvault`, que aplica cuantizaciones no lineales con imatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas con llama.cpp sobre el modelo base de CohereLabs.

El repositorio resuelve el problema del despliegue local del modelo en entornos con pocos recursos: el modelo base ocupa varios gigabytes, mientras que las versiones cuantizadas `IQ4_XS` e `IQ4_NL` pesan unos 0,09 GB cada una y caben en cualquier GPU de consumo o incluso en CPU, manteniendo las funciones de transcripción, marcas temporales por palabra y alineación forzada. El repo completo ocupa 0,3 GB.

Resulta relevante porque permite ejecutar un modelo ASR multilingüe (árabe, alemán, griego, inglés, español, francés, italiano y japonés) en Ollama, llama.cpp, LM Studio, Jan y Open WebUI con licencia Apache 2.0, sin depender de servicios en la nube. El modelo base declara 2,15 B parámetros según la model card, aunque los metadatos del Hub indican 151.024.640 parámetros de pesos completos; esta discrepancia no está resuelta en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), familia transformer |
| Parámetros totales | 2,15 B según la model card del repositorio; 151.024.640 según los metadatos de pesos completos del Hub (dato discrepante) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | También disponibles en este repo: `IQ4_NL`, `IQ4_XS`, `IQ3_M`; en `ggufvault/cohere-transcribe-2.0-GGUF`: `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` |
| Idiomas soportados | Árabe, alemán, griego, inglés, español, francés, italiano y japonés; la plantilla de chat del tokenizador lista además coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantizado con llama.cpp); tags de la librería `transformers` |

## Arquitectura y entrenamiento

La arquitectura es `CohereAsrV2ForConditionalGeneration`, una variante de transformer condicional para generación de transcripciones a partir de audio. La model card no detalla el número de capas, cabezas de atención, dimensión del encoder de audio ni mecanismos internos. El modelo base recibe un audio y genera la transcripción mediante mensajes con bloques de texto que especifican el idioma (`language`) y el modo de transcripción (`transcript_mode`: `verbatim` o `clean`). El tokenizador incluye tokens especiales como `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|unklang|>`, `<|verbatim|>` y `<|clean|>`, lo que indica un control explícito del formato de transcripción y de la detección automática de idioma.

El proceso de cuantización de `ggufvault` usa cuantizaciones no lineales compactas `IQ*` con protección de tensores de salida y embedding a `Q8_0` (perfil `sota_protect`), calibradas sobre un corpus propio llamado `bartowski_v6` que combina texto de calibración de bartowski, OpenHermes 2.5, GSM8K y un dataset de código Python. El proceso de calibración se ejecutó con `--chunks 40` y `--chunk 512`, unas 20.480 tokens. No se dispone de información sobre los datos de entrenamiento del modelo base, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla y transcripción de audio en ocho idiomas: árabe, alemán, griego, inglés, español, francés, italiano y japonés.
- Generación de marcas temporales por palabra (`word-timestamps`) y alineación forzada (`forced-alignment`).
- Dos modos de transcripción controlables: `verbatim` (literal) y `clean` (limpiada).
- Detección automática de idioma mediante el token `<|unklang|>` o selección manual del idioma.
- Control de puntuación y capitalización mediante el token `<|pnc|>`.
- Compatibilidad con plantilla de chat Jinja2 (`--jinja`) embebida en el GGUF.
- Etiquetas declaradas en el repositorio: `conversational`, `audio`, `speech-recognition`, `transcription`.
- No se mencionan capacidades de tool calling, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas en local: el modelo puede procesar audio en varios idiomas y devolver marcas temporales por palabra, útil para generar actas o subtítulos sincronizados sin enviar datos a la nube.
- Generación de subtítulos para vídeo: las marcas temporales y la alineación forzada permiten crear ficheros SRT o VTT con sincronización precisa en español, inglés, francés y otros idiomas soportados.
- Atención al cliente con gravación de llamadas: se puede transcribir audio de soporte en modo `clean` para limpiar muletillas y obtener texto legible para análisis posterior o búsqueda indexada.
- Investigación lingüística y etnográfica: la combinación de modo `verbatim` y detección automática de idioma permite transcribir entrevistas sin preseleccionar el idioma, conservando la literalidad del habla.
- Puede desplegarse en un portátil o en una Raspberry Pi mediante Ollama o llama.cpp en cuantizaciones `IQ4_XS` (~0,09 GB) para transcripción offline en movilidad o entornos sin conexión.
- Integración en pipelines de audio de plataformas de podcast: se puede transcribir el audio en lote y alimentar un índice de búsqueda o un sistema de recomendación por texto.
- Accesibilidad: generación de transcripciones y subtítulos para personas con discapacidad auditiva, ejecutable en local con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según la model card: ~0,7 GB para `IQ4_XS` (~0,09 GB en disco) e `IQ4_NL` (~0,09 GB en disco). No se indican requisitos para `IQ3_M` ni para las cuantizaciones K-quants del otro repositorio.
- La cuantización `IQ4_XS` es la recomendada por el autor del repositorio por su equilibrio entre precisión, velocidad y consumo de memoria.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1660 y similares) y en CPU, dado su reducido tamaño en disco y memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la model card; compatible con el pipeline `transformers` en el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables en la información disponible, por lo que no se puede elaborar una comparativa numérica fiable con alternativas como Whisper u otros ASR cuantizados.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; el riesgo de alucinación en transcripciones (inserción de texto no presente en el audio) no está cuantificado.
- El número de parámetros es incoherente entre la model card (2,15 B) y los metadatos del Hub (151.024.640); conviene verificar el modelo base antes de dimensionar infraestructura.
- La longitud de contexto no está especificada, lo que impide garantizar el rendimiento en audios largos.
- La plantilla de chat exige exactamente un bloque de texto de usuario con `language` y `transcript_mode`; un uso incorrecto provoca una excepción.
- El repositorio se etiqueta como `text-generation`, aunque el modelo es de reconocimiento de voz; esto puede confundir a algunas herramientas que filtren por pipeline.
- El autor de la cuantización es un tercero (`ggufvault`), no CohereLabs; aunque la licencia declarada es Apache 2.0, conviene revisar la licencia del modelo base antes de uso comercial.
- La model card no detalla el impacto de las cuantizaciones `IQ3_M` sobre la calidad de transcripción, que previsiblemente será menor que en `IQ4_XS`.
- El repositorio ha recibido 1.056 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/resolve/main/cohere-transcribe-2.0.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/resolve/main/cohere-transcribe-2.0.i1-IQ4_NL.gguf
