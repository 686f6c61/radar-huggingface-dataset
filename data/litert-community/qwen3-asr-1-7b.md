# litert-community/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Qwen (Alibaba) y convertido al formato LiteRT-LM por la comunidad litert-community para su ejecucion en dispositivos (on-device). El modelo original combina un encoder de audio de 24 capas con un modelo de lenguaje Qwen3 de 28 capas y 2.040 millones de parametros totales, capaz de transcribir audio y de identificar el idioma de la grabacion en una sola pasada.

Esta version concreta esta empaquetada como un unico archivo `.litertlm` que se ejecuta con el runtime LiteRT-LM de Google, disenado para inferencia en el borde (edge). El archivo incluye el front-end log-mel, el encoder de audio en fp16, el modelo de lenguaje cuantizado a int8 con una cache KV de 1024 tokens y la tabla de embeddings tambien en int8. Existen dos variantes: una con ventana de audio de 30 segundos y otra de 15 segundos, que reduce a la mitad el coste de encoder y prefill.

Su relevancia actual reside en que permite reconocimiento de voz multilingue (30 idiomas y 22 dialectos chinos segun la model card) directamente en un telefono movil, sin conexion a red, con un tamano de archivo en torno a 2,7 GB y velocidades de decodificacion de aproximadamente 28 tokens por segundo en la GPU de un Galaxy S26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio de 24 capas + modelo de lenguaje Qwen3 de 28 capas (transformer multimodal audio-texto) |
| Parametros totales | 2,04 B (2.040 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Cache KV de 1024 tokens en el decoder; ventana de audio de 30 s (390 tokens de audio) o 15 s (195 tokens de audio) |
| Tipos de cuantizacion | LM int8 dinamico (pesos) con tabla de embeddings int8; encoder de audio fp16 con computo fp32 |
| Idiomas soportados | 30 idiomas: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro; ademas 22 dialectos chinos segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors (`Qwen/Qwen3-ASR-1.7B-hf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder clasica para ASR: un encoder de audio de 24 capas procesa la representacion log-mel del audio (calculada internamente por el front-end, que implementa la STFT, el banco de filtros Slaney y la normalizacion del extractor de caracteristicas original), y proyecta la salida hacia el modelo de lenguaje Qwen3 de 28 capas, que genera el texto. La salida sigue el formato `language <nombre><asr_text><transcript>`, de modo que el modelo identifica el idioma y transcribe en la misma generacion.

La conversion a LiteRT-LM divide el modelo en secciones: `tf_lite_audio_encoder_hw` (637 MB), `tf_lite_prefill_decode` (1,74 GB en el archivo de 30 s, 1,75 GB en el de 15 s), `tf_lite_embedder` (313 MB) y el tokenizer. El 17 de noviembre de 2026 se sustituyo el archivo de 30 s por una version cuyo grafo de prefill/decode se reescribio para GPU, sin cambiar ningun peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (audio a texto) en 30 idiomas, incluidos chino mandarin, ingles, cantonés, arabe, aleman, frances, espanol, portugues, japones, coreano, ruso, hindi, tailandes, vietnamita, turco, entre otros.
- Identificacion automatica del idioma de la grabacion, emitida como prefijo `language <nombre>` en la respuesta.
- Forzado de idioma: se puede anadir un item de texto `language Chinese<asr_text>` (u otro idioma) en el mismo mensaje para que el modelo transcriba sin etiqueta de idioma.
- Procesamiento de clips de hasta 30 segundos por ventana (390 tokens de audio); clips mas largos requieren multiples ventanas.
- Ejecucion on-device sin conexion a red (el ejemplo de la model card se ejecuta en modo avion).
- Soporte de inferencia en CPU y GPU mediante el runtime LiteRT-LM.
- Capacidades multilingues con 22 dialectos chinos adicionales segun la model card.

## Casos de uso

- Transcripcion de voz en aplicaciones moviles sin conexion: el modelo se integra mediante la API Kotlin `litertlm-android` y transcribe audio capturado por el microfono del telefono en modo avion, lo que resulta adecuado para apps de notas de voz o accesibilidad que no pueden depender de la nube.
- Subtitulado en tiempo real de reuniones y clases: con clips de hasta 15 o 30 segundos por ventana y una velocidad de decodificacion de unos 28 tokens/s en GPU movil, el modelo puede generar subtitulos con latencia baja en dispositivos de gama alta.
- Asistentes de voz multilingues: la identificacion automatica del idioma permite que un mismo asistente atienda a usuarios que hablan espanol, ingles, mandarin o japones sin configuracion previa.
- Dictado por voz en aplicaciones de productividad: el forzado de idioma mediante el prompt permite fijar el idioma de salida cuando la app conoce el idioma del usuario, evitando errores de etiquetado.
- Transcripcion de contenido audiovisual en el dispositivo: clips de 15 a 30 segundos se procesan en ventanas, lo que permite transcribir podcasts o videos cortos sin enviar el audio a servidores externos.
- Atencion al cliente por voz en el borde: el modelo puede transcribir la consulta del usuario localmente antes de enviar solo el texto a un backend, reduciendo el ancho de banda y mejorando la privacidad.
- Investigacion en ASR multilingue: el formato `.litertlm` y las dos variantes de ventana permiten medir el rendimiento de un modelo Qwen3-ASR en hardware movil con el runtime LiteRT-LM.

## Benchmarks y rendimiento

La model card proporciona resultados de velocidad y de error de transcripcion en el conjunto de prueba FLEURS, no benchmarks estandar como MMLU o HumanEval (no aplicables a un modelo ASR).

| Metrica | Valor |
|---|---|
| Decodificacion en GPU Galaxy S26 (archivo de 30 s nuevo, LiteRT-LM 0.19.0) | 28,5 a 28,8 tokens/s en la primera de tres iteraciones, tras prefill de 512 tokens |
| Decodificacion en GPU Galaxy S26 (archivo de 30 s anterior) | 25,4 a 26,4 tokens/s en las mismas condiciones |
| CER mandarin (plantilla del checkpoint) | 6,65 % |
| CER japones (plantilla del checkpoint) | 6,06 % |
| Etiquetado de idioma en FLEURS | Todos los clips de mandarin y japones correctos; 1 clip de ingles (2 en la ejecucion en GPU) etiquetado como `language None` |
| Etiquetado con plantilla del checkpoint | 8 de 50 clips de mandarin etiquetados como `English` (con transcripcion en chino) |

No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de reconocimiento del habla.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo de 30 s ocupa 2,69 GB y el de 15 s 2,70 GB; se necesita espacio suficiente para cargar el archivo completo en memoria.
- GPU recomendadas: la model card solo documenta ejecucion en la GPU de un Galaxy S26 (SM-S942Q) y en CPU con 4 hilos; no se especifican GPU de escritorio compatibles con LiteRT-LM.
- Cabe en GPU de consumo: si, en moviles de gama alta como el Galaxy S26; no se documenta compatibilidad con RTX 4090, A100 o H100 para este runtime.
- Opciones de despliegue: runtime LiteRT-LM (version 0.19.0 a 0.19.2 para el archivo de 30 s con grafo GPU; 0.17.1 y 0.18.0 para versiones anteriores), API Kotlin `litertlm-android` y `litert-lm-api`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 28 tokens/s de decodificacion en GPU movil tras un prefill de 512 tokens; el coste de encoder y prefill es fijo por ventana (390 tokens de audio en el archivo de 30 s, 195 en el de 15 s), independientemente de la duracion del clip dentro de la ventana.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `Qwen/Qwen3-ASR-1.7B-hf` es la referencia directa, pero no se han incluido sus especificaciones ni las de alternativas como Whisper en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-1.7B (LiteRT-LM) | 2,04 B | Cache KV 1024 tokens; ventana de audio 15/30 s | Apache 2.0 | Hugging Face (litert-community) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo entrenado por Qwen, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: el modelo puede etiquetar incorrectamente el idioma (se observaron clips de mandarin etiquetados como `English` y clips de ingles etiquetados como `language None`), lo que puede producir transcripciones con etiquetas erroneas.
- Limitaciones de contexto: la cache KV es de solo 1024 tokens y la ventana de audio maxima es de 30 segundos; los clips de mas de 30 segundos no se probaron con ninguno de los dos archivos.
- Limitaciones de idioma: aunque la model card declara 30 idiomas, solo se evaluaron ingles, mandarin y japones; el rendimiento en el resto de idiomas no esta verificado.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente.
- Caveats para produccion: el archivo de 30 s solo se probo con LiteRT-LM 0.19.0 a 0.19.2; el archivo de 15 s conserva el grafo anterior y no se sustituyo. El rendimiento en GPU puede degradarse por limites termicos del dispositivo en ejecuciones prolongadas. La compatibilidad con hardware de escritorio no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
