# ggufvault/cohere-transcribe-2.0-nano-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-nano-GGUF` es la version cuantizada en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0-nano`, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs y convertido a cuantizacion estatica K-Quant por el usuario ggufvault mediante llama.cpp. El modelo resuelve transcripcion de audio multilinguee con marcas de tiempo a nivel de palabra y alineamiento forzado, y su relevancia actual radica en que permite ejecutar un modelo ASR de calidad en hardware local modesto (menos de 1 GB de RAM/VRAM en las cuantizaciones mas agresivas).

La arquitectura es `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), con 456 millones de parametros segun la model card del cuantizador (los metadatos del Hub reportan 83.901.440 parametros de pesos completos, discrepancia que conviene verificar contra el modelo base). Soporta ocho idiomas declarados en los metadatos (ar, de, el, en, es, fr, it, ja), aunque la plantilla de chat Jinja embebida en los GGUF lista catorce idiomas adicionales (ko, nl, pl, pt, vi, zh). La licencia es Apache 2.0 y el repositorio ocupa 0,3 GB en total, con ficheros individuales desde 0,06 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 456M segun model card; 83.901.440 en metadatos del Hub (no disponible la cifra definitiva) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `i1-GGUF` |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (metadatos); la plantilla Jinja admite ademas ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `cohere_asr_v2`, orientada a generacion condicional para tareas de reconocimiento automatico del habla. La plantilla de chat Jinja embebida en los ficheros GGUF revela el diseno de la interfaz de inferencia: el prompt se construye con los tokens especiales `<|startofcontext|>`, `<|startoftranscript|>` y `<|pnc|>`, seguido de un bloque de modo de transcripcion (`<|verbatim|>` o `<|clean|>`) y un token de idioma (`<|unklang|>` para deteccion automatica o `<|xx|>` para idioma fijo). El token EOS es `<|endoftext|>`. Esta estructura indica que el modelo fue entrenado para emitir transcripciones condicionadas por idioma y modo de transcripcion, con soporte de marcas de tiempo a nivel de palabra y alineamiento forzado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos y un corpus de calibracion denominado `bartowski_v6` (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo, con 40 chunks de 512 tokens, aproximadamente 20.480 tokens de calibracion). Esta calibracion esta orientada a modelos de texto generativo, no especificamente a audio, lo que constituye una advertencia relevante sobre la fidelidad de las cuantizaciones bajas para tareas ASR.

## Capacidades

- Transcripcion automatica del habla multilinguee en ocho idiomas declarados (arabe, aleman, griego, ingles, espanol, frances, italiano y japones).
- Deteccion automatica de idioma mediante el token `<|unklang|>` o seleccion explicita del idioma mediante token dedicado.
- Dos modos de transcripcion: `verbatim` (literal, con muletillas y repeticiones) y `clean` (texto limpio).
- Marcas de tiempo a nivel de palabra (`word-timestamps`).
- Alineamiento forzado (`forced-alignment`), util para sincronizar transcripciones con audio existente.
- Compatible con el pipeline `text-generation` de transformers y con el ecosistema llama.cpp/Ollama/LM Studio.
- Soporte de plantilla Jinja2 embebida con `--jinja` en llama.cpp.
- No se declaran capacidades de vision, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: el modelo puede procesar audio en espanol, ingles, frances, aleman y otros idiomas con marcas de tiempo por palabra, lo que facilita la generacion de actas sincronizadas con el audio sin enviar datos a servicios en la nube.
- Subtitulado automatico: gracias al alineamiento forzado y a las marcas de tiempo por palabra, el modelo permite generar subtitulos SRT/VTT con precision temporal directamente desde el audio.
- Analisis de contenido audiovisual en investigacion: investigadores pueden transcribir corpus de entrevistas o grabaciones de campo en varios idiomas en una GPU consumer, con la cuantizacion Q8_0 (0,09 GB) como opcion de maxima fidelidad.
- Integracion en pipelines de accesibilidad: despliegue con Ollama o llama.cpp en un servidor modesto para transcribir audio de usuarios con discapacidad auditiva en tiempo casi real.
- Procesamiento por lotes de archivos de audio: el tamano reducido del modelo (0,06 GB en Q4_K_M) permite cargar y descargar el modelo repetidamente en entornos con memoria limitada, adecuado para tareas batch de transcripcion.
- Cumplimiento normativo y privacidad: organizaciones que no pueden enviar audio a APIs externas pueden ejecutar el modelo en local con LM Studio o Jan, manteniendo los datos dentro de la infraestructura propia.
- Prototipado rapido de aplicaciones de voz: desarrolladores que necesitan un ASR ligero para integrar en asistentes o sistemas de dictado pueden usar la cuantizacion Q4_K_M como punto de partida antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `hf-asr-leaderboard`, pero no se proporcionan cifras de WER, MMLU ni otros indicadores numericos en los datos facilitados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,7 GB minimo para Q8_0 (0,09 GB de fichero), segun la tabla del repositorio. Para Q4_K_M (0,06 GB de fichero) se espera un requisito inferior, aunque no se indica cifra exacta.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien cabe en CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La libreria declarada es transformers, aunque el formato GGUF esta pensado para los runtimes anteriores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Whisper de OpenAI u otros modelos ASR. La comparativa queda como no disponible.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: la model card indica 456M mientras que los metadatos del Hub reportan 83.901.440; conviene verificar contra el modelo base `CohereLabs/cohere-transcribe-2.0-nano`.
- La calibracion de las cuantizaciones se realizo con un corpus orientado a texto generativo (chat, tool calling, CoT, codigo), no a audio, lo que puede degradar la calidad ASR en cuantizaciones bajas como Q4_K_M.
- El pipeline declarado es `text-generation`, no `automatic-speech-recognition`, lo que puede causar problemas de integracion en herramientas que esperan el pipeline ASR.
- Los idiomas declarados en los metadatos (8) no coinciden con los admitidos por la plantilla Jinja embebida (14); el comportamiento real con los idiomas adicionales no esta documentado.
- No se han publicado benchmarks que permitan evaluar el impacto de la cuantizacion en la tasa de error de palabra (WER).
- Riesgo de alucinacion en segmentos de audio con ruido, silencios largos o idiomas no soportados: no disponible informacion especifica.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar los terminos del modelo base.
- El repositorio tiene 438 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
