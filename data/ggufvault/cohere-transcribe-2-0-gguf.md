# ggufvault/cohere-transcribe-2.0-GGUF

## Resumen

cohere-transcribe-2.0-GGUF es la version cuantizada en formato GGUF del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. La cuantizacion la realiza ggufvault mediante llama.cpp, generando ficheros estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura CohereAsrV2ForConditionalGeneration (cohere_asr_v2) con aproximadamente 2.15B de parametros y esta orientado a transcripcion de audio en ocho idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano y japones), con soporte para marcas de tiempo a nivel de palabra y alineamiento forzado. Su licencia Apache 2.0 y su reducido tamano lo hacen adecuado para inferencia en hardware de consumo.

La relevancia de esta publicacion radica en que permite ejecutar un modelo ASR de calidad cercana a BF16 en equipos sin GPU dedicada, con ficheros que van desde 0.10 GB (Q4_K_M) hasta 0.16 GB (Q8_0), facilitando integracion en pipelines de transcripcion locales y aplicaciones sensibles a la privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (cohere_asr_v2) |
| Parametros totales | 2.15B (151.024.640 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla de chat declara ademas ko, nl, pl, pt, vi, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura CohereAsrV2ForConditionalGeneration, disenada especificamente para transcripcion de audio con generacion condicional. La plantilla de chat embebida en los ficheros GGUF revela un esquema de prompt con tokens especiales como `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>` o `<|clean|>` y tokens de idioma (`<|en|>`, `<|es|>`, etc.), lo que indica un diseno orientado a control fino del modo de transcripcion (verbatim o clean) y deteccion automatica de idioma mediante `<|unklang|>`.

La cuantizacion se realiza con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion automatica del habla en ocho idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Deteccion automatica de idioma mediante el token `<|unklang|>` cuando no se especifica idioma.
- Dos modos de transcripcion: verbatim (transcripcion literal) y clean (transcripcion limpia).
- Marcas de tiempo a nivel de palabra (word-timestamps).
- Alineamiento forzado (forced-alignment) entre audio y texto.
- Control de puntuacion mediante el token `<|pnc|>`.
- Compatibilidad con plantillas Jinja2 (`--jinja`) para integracion en pipelines de chat.
- Soporte de inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar audio de reuniones multilingues y generar transcripciones con marcas de tiempo por palabra, utiles para sincronizar subtitulos o localizar intervenciones concretas.
- Generacion de subtitulos para video: gracias al alineamiento forzado y las marcas de tiempo a nivel de palabra, permite crear ficheros SRT o VTT sincronizados sin necesidad de herramientas adicionales de alineamiento.
- Atencion al cliente con transcripcion de llamadas: integrado en un pipeline de telefonia, transcribe conversaciones en tiempo real o diferido para analitica, control de calidad y cumplimiento normativo, con la ventaja de ejecutarse en local sin enviar audio a terceros.
- Documentacion clinica o legal: en entornos con requisitos de privacidad, el despliegue local con Ollama o llama.cpp permite transcribir dictados y entrevistas sin salida de datos a la nube.
- Accesibilidad y subtitulado en directo: el modelo puede alimentar sistemas de subtitulado para personas con discapacidad auditiva en entornos con hardware modesto, dado su reducido consumo de memoria (desde ~0.8 GB en Q8_0).
- Indexacion y busqueda de archivos de audio: la transcripcion con marcas de tiempo permite construir indices de texto buscable sobre grabaciones de podcasts, clases o archivos historicos.
- Pipelines de analitica de voz: combinado con modelos de lenguaje, permite extraer resumenes, temas y acciones a partir de transcripciones generadas localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta hf-asr-leaderboard, pero no incluye cifras concretas de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0.8 GB para Q8_0 (fichero de 0.16 GB), con requisitos proporcionalmente menores para Q6_K, Q5_K_M y Q4_K_M (fichero de 0.10 GB en Q4_K_M).
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente (RTX 3060, RTX 4060, RTX 4090, etc.). Tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-GGUF | 2.15B | no disponible | 8 (ar, de, el, en, es, fr, it, ja) | Apache 2.0 | GGUF |
| Whisper large-v3 | ~1.55B | no disponible | ~99 | MIT | safetensors, GGUF (via conversiones) |
| Whisper medium | ~769M | no disponible | ~99 | MIT | safetensors, GGUF |
| SeamlessM4T v2 | ~2.3B | no disponible | ~100 (voz y texto) | CC-BY-NC 4.0 | safetensors |

Nota: los datos de Whisper y SeamlessM4T se incluyen como referencia general de categoria; no provienen de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo ASR, puede presentar diferencias de precision entre idiomas y acentos.
- Riesgo de alucinacion: en transcripcion automatica, los modelos pueden generar texto plausible en segmentos con ruido o silencio; no se han publicado tasas de error.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. La lista de idiomas del modelo base cubre ocho idiomas, aunque la plantilla de chat declara catorce; conviene verificar el soporte real de los idiomas adicionales (ko, nl, pl, pt, vi, zh).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y la cuantizacion deben mantener los avisos de licencia correspondientes.
- Caveats para produccion: la calibracion se realizo con un corpus mixto de chat, codigo y matematicas, no especificamente de audio, lo que podria afectar ligeramente la calidad de las cuantizaciones mas agresivas (Q4_K_M). Se recomienda validar el WER en el dominio concreto antes de desplegar en produccion.
- El pipeline declarado en el Hub es text-generation, aunque la tarea real es automatic-speech-recognition; esto puede causar confusion al cargar el modelo en herramientas que infieran la tarea a partir del pipeline.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
