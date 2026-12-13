# kaptionai/rumble-2-flash-ane

## Resumen

Rumble-2-Flash-ANE es un paquete de inferencia para Apple silicon del modelo de reconocimiento automatico del habla (ASR) Reson8/Rumble-2-Flash, publicado por kaptionai. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada: el codificador de audio del modelo base se convierte a un programa Core ML que se ejecuta en el Neural Engine, mientras que el decodificador de texto se distribuye como un GGUF sin modificar y se ejecuta con llama.cpp sobre Metal. El resultado es un unico archivo zip que permite transcribir audio en macOS 15 o posterior sin depender de PyTorch ni de frameworks de servidor.

El modelo base es un fine-tune de Qwen/Qwen3-ASR-0.6B (Apache-2.0) en el que se ha recortado el decodificador a 14 capas y el vocabulario a 99.630 tokens. El paquete conserva la licencia Apache-2.0 del modelo original y esta pensado para transcripcion local en equipos Apple, con ventanas de audio de 8 segundos, contexto de 1.024 tokens y decodificacion voraz.

Su relevancia actual radica en que demuestra un patron de despliegue hibrido (encoder en Neural Engine, decoder en Metal via llama.cpp) para modelos ASR pequenos en hardware de consumo Apple, con soporte de 45 idiomas y un tamano total descomprimido de unos 472 MB. No esta respaldado por Reson8, AtomicChat ni Alibaba Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio transformer (18 capas, `audio_tower` + `multi_modal_projector`) convertido a Core ML ML Program; decoder autoregresivo de 14 capas en GGUF |
| Parametros totales | no disponible (modelo base derivado de Qwen3-ASR-0.6B con decoder recortado a 14 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en el decoder |
| Tipos de cuantizacion | Encoder: pesos int8 (lineal, simetrico, por canal), activaciones fp16; decoder: GGUF Q5_K_M (`Rumble-2-Flash-AD-Q5_K_M.gguf`) |
| Idiomas soportados | 45: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (encoder) + GGUF (decoder) + binarios auxiliares (`vocab.bin`, `mel.bin`, `asr.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo nuevo: reempaqueta Reson8/Rumble-2-Flash (revision `a0c34287229103b706c670d70791683e34379732`), que a su vez es un fine-tune de Qwen/Qwen3-ASR-0.6B con el decoder recortado a 14 capas y vocabulario de 99.630 tokens. El codificador de audio y el proyector multimodales del `model.safetensors` original (18 capas, tensores `model.audio_tower.*` y `model.multi_modal_projector.*`) se reconstruyeron en PyTorch sustituyendo las capas lineales por convoluciones 1x1, se trazaron y se convirtieron con coremltools 9.0 (torch 2.7) a un ML Program con activaciones fp16 para una ventana fija de 8 segundos: entrada `mel` [1, 128, 800] y `mask` [1, 1, 1, 104], salida `audio` [1, 104, 1024]. Los pesos se almacenan en int8 por canal. La reconstruccion en PyTorch coincide con el modelo de Transformers con un error de 1e-5, y Core ML asigna las 597 operaciones al Neural Engine.

El decodificador es una copia sin modificar del GGUF de AtomicChat/Rumble-2-Flash-GGUF (revision `d036f2af3cd5229375714d7f1749792cce3c6a88`), concretamente `Rumble-2-Flash-AD-Q5_K_M.gguf`. El prompt en `asr.json` incluye los tokens de control de Reson8 para el turno de sistema (los valores por defecto de la plantilla de chat del modelo), un turno de audio y el turno del asistente, ademas de identificadores de idioma forzado para 25 idiomas. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla en 45 idiomas, incluidos espanol, ingles, portugues, frances, aleman, italiano, ruso, arabe, turco, hindi, vietnamita, indonesio, tailandes, neerlandes, polaco, sueco, danes, finlandes, griego, hungaro, rumano, checo, persa, malayo, filipino y macedonio con identificador de idioma forzado.
- Transcripcion de audio mono a 16 kHz con log-mel de 128 bins en ventanas de 8 segundos.
- Tokens de control del modelo base para el turno de sistema, que permiten ajustar el comportamiento de transcripcion.
- Decodificacion voraz con contexto de 1.024 tokens.
- Ejecucion local en Apple silicon: encoder en Neural Engine y decoder en Metal mediante llama.cpp.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No genera marcas de tiempo por palabra; la salida es solo texto.
- No soporta vision, audio de entrada mas alla del ASR ni modo thinking.

## Casos de uso

- Transcripcion de notas de voz en macOS: el paquete permite procesar audio localmente en un Mac con Apple silicon sin enviar datos a la nube, usando el encoder en el Neural Engine y el decoder en Metal. Es adecuado por su tamano reducido (unos 472 MB descomprimidos) y su licencia permisiva.
- Subtitulado de reuniones y clases grabadas: con ventanas de 8 segundos y contexto de 1.024 tokens se pueden transcribir fragmentos sucesivos de audio mono a 16 kHz, integrando el flujo en una aplicacion de escritorio nativa.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo casi real para personas con dificultades auditivas, aprovechando la aceleracion por hardware del Neural Engine en equipos Apple.
- Procesamiento por lotes de archivos de audio en pipelines locales: al distribuirse como zip con binarios y manifiesto SHA-256, se puede integrar en scripts de automatizacion que invoquen Core ML y llama.cpp sin dependencias de Python en produccion.
- Transcripcion multilingue en centros de soporte: los 45 idiomas y los identificadores de idioma forzado permiten fijar el idioma de entrada cuando se conoce, reduciendo errores en llamadas o mensajes de voz.
- Prototipado de asistentes de voz en el escritorio: la combinacion de un encoder Core ML y un decoder GGUF facilita experimentar con ASR local en macOS antes de escalar a infraestructura con GPU.
- Investigacion en eficiencia de despliegue: sirve como referencia reproducible de conversion de un encoder transformer a Core ML con cuantizacion int8 y ejecucion integra en el Neural Engine.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de Kaption en un M4 Pro con clips de FLEURS, comparando este paquete con el paquete Qwen3-ASR:

| Metrica | Rumble-2-Flash-ANE | Qwen3-ASR-0.6B (paquete de referencia) |
|---|---|---|
| Tasa de error de caracteres en chino (40 clips) | 7,4 | 5,4 |
| Tasa de error de palabras en ingles, espanol y portugues (240 clips) | 4,0 | 5,6 |
| Texto inventado en silencio digital (36 clips sin habla) | texto en 10 clips, la mayoria una frase repetida (295 palabras en total) | no disponible |
| Marcas de tiempo por palabra | no soportadas | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma explicita; el zip ocupa 439,9 MB y el contenido descomprimido 471,9 MB, por lo que el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple silicon.
- GPU y aceleradores recomendados: Neural Engine para el encoder y GPU con Metal para el decoder en llama.cpp. Medido en un M4 Pro.
- Compatibilidad con hardware de consumo: si, en Mac con Apple silicon y macOS 15 o posterior. Un Mac de 8 GB y un M1 no fueron medidos por el autor.
- Opciones de despliegue: programa anfitrion que ejecute `encoder.mlpackage` con Core ML y alimente sus embeddings a `decoder.gguf` en llama.cpp sobre Metal. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp en otras plataformas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato y plataforma |
|---|---|---|---|---|---|
| Rumble-2-Flash-ANE (este paquete) | no disponible (base Qwen3-ASR-0.6B con decoder de 14 capas) | 1.024 tokens | 45 | Apache-2.0 | Core ML + GGUF, Apple silicon |
| Qwen3-ASR-0.6B | 0,6 mil millones (aproximado por el nombre) | no disponible | no disponible | Apache-2.0 | safetensors, multiplataforma |
| Reson8/Rumble-2-Flash | no disponible | no disponible | no disponible | Apache-2.0 | safetensors, multiplataforma |
| kaptionai/qwen3-asr-ane | no disponible | no disponible | no disponible | Apache-2.0 | Core ML + GGUF, Apple silicon |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de las alternativas salvo los de la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El chino es mas debil que en Qwen3-ASR-0.6B: tasa de error de caracteres de 7,4 frente a 5,4 en 40 clips de FLEURS.
- Genera texto inventado ante silencio digital: en 36 clips sinteticos sin habla escribio texto en 10, la mayoria una frase repetida (295 palabras en total). Es necesario anteponer una puerta de deteccion de actividad vocal y no enviar silencio al modelo.
- No soporta hebreo; los 45 idiomas son los listados en los metadatos.
- No produce marcas de tiempo por palabra; la salida es solo texto.
- No se midio el comportamiento en un Mac de 8 GB ni en un M1.
- Requiere macOS 15 o posterior y Apple silicon; no es portable a otras plataformas en este formato.
- Licencia Apache-2.0, que permite uso comercial, pero el paquete no esta respaldado por Reson8, AtomicChat ni Alibaba Qwen.
- Riesgo de alucinacion en audio de baja calidad o con ruido, derivado del comportamiento observado en silencio.
- El contexto del decoder esta limitado a 1.024 tokens, lo que restringe la duracion de las transcripciones por invocacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaptionai/rumble-2-flash-ane
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- GGUF del decoder: https://huggingface.co/AtomicChat/Rumble-2-Flash-GGUF
- Paquete de referencia para Apple silicon: https://huggingface.co/kaptionai/qwen3-asr-ane
- Sitio de Kaption AI: https://kaptionai.com/
- Version de escritorio de Kaption AI: https://kaptionai.com/desktop/
- Aplicacion web de Kaption AI: https://app.kaptionai.com/
- Kaption MCP: https://mcp.kaptionai.com/
