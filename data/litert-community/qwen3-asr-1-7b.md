# litert-community/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Qwen (Alibaba) y redistribuido por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo recibe audio PCM de 16 kHz y produce texto, e integra en una sola arquitectura un codificador de audio de 24 capas que alimenta a un modelo de lenguaje Qwen3 de 28 capas.

Con 2.040 millones de parámetros, cubre identificación de idioma y transcripción en 30 idiomas (entre ellos español, inglés, mandarín, árabe, alemán, francés, portugués, japonés, coreano o hindi) y 22 dialectos chinos. La conversión de litert-community cuantiza el modelo a int8 de forma dinámica en los pesos del LM y en la tabla de embeddings, con el codificador de audio en fp16, reduciendo el artefacto a unos 2,7 GB.

El interés actual radica en que permite transcripción multilingüe completamente local en móviles y dispositivos tipo edge sin conexión a red, con dos ficheros optimizados para ventanas de audio de 15 s y 30 s respectivamente, y con un grafo de prefill/decode reescrito para GPU (versión de 2026-11-17 en el fichero de 30 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas + modelo de lenguaje Qwen3 de 28 capas (transformer) |
| Parametros totales | 2,04 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV cache de 1024 tokens; ventanas de audio de 15 s (195 tokens de audio) o 30 s (390 tokens de audio) |
| Tipos de cuantizacion | LM int8 dinamico (pesos) con tabla de embeddings int8; codificador de audio fp16 en pesos y fp32 en computo |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro) y 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base disponible en Hugging Face como Qwen/Qwen3-ASR-1.7B-hf |

Otros datos relevantes: tamano del repositorio de 13,5 GB; el fichero de 30 s ocupa 2,69 GB y el de 15 s, 2,70 GB. El pipeline declarado es `automatic-speech-recognition`.

## Arquitectura y entrenamiento

El modelo combina un codificador de audio de 24 capas (precedido de un front end log-mel con la STFT, el banco de filtros Slaney y la normalizacion del extractor original) con un proyector que entrega los tokens de audio al modelo de lenguaje Qwen3 de 28 capas. La salida sigue el formato `language <nombre><asr_text><transcript>`, de modo que el propio LM identifica el idioma y transcribe en una unica pasada autorregresiva. El runtime LiteRT-LM trocea el audio PCM de 16 kHz en tramas de 10 ms y alimenta al codificador con ventanas fijas de 15 s o 30 s que se rellenan con ceros tras el final del clip.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO. En cuanto a innovaciones de la conversion LiteRT-LM, destaca la reescritura del grafo de prefill/decode para GPU en el fichero de 30 s (sin cambios en los pesos), que elevo la decodificacion de 25,4-26,4 tokens/s a 28,5-28,8 tokens/s en una Galaxy S26 durante la primera de tres iteraciones tras un prefill de 512 tokens con LiteRT-LM v0.19.0; iteraciones posteriores se vieron afectadas por el limite termico de la GPU del movil. El fichero de 15 s reduce a la mitad el trabajo de encoder y prefill para clips de hasta 15 s.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de texto: transcripcion de audio PCM de 16 kHz en ventanas de 15 s o 30 s.
- Identificacion automatica del idioma, emitida junto a la transcripcion en el prefijo `language <nombre>`.
- Idioma forzado: anadiendo un item de texto `language <Nombre><asr_text>` en el mismo mensaje, el modelo devuelve solo la transcripcion.
- Cobertura de 30 idiomas y 22 dialectos chinos segun la model card del modelo base.
- Procesamiento local sin conexion (on-device): los ficheros `.litertlm` incluyen el extractor de caracteristicas, el codificador y el LM en un unico artefacto.
- Soporte de dos ventanas de audio: 15 s (195 tokens de audio por ventana) y 30 s (390 tokens de audio por ventana); clips de mas de 15 s se procesan en dos ventanas con el fichero de 15 s.
- No se mencionan capacidad de tool calling, agentes, vision ni audio-vision en la informacion disponible.

## Casos de uso

- Subtitulado y transcripcion offline en movil: integrando el fichero `.litertlm` con `litertlm-android` y el runtime LiteRT-LM, una aplicacion Android puede transcribir clips de hasta 30 s sin red; la demo oficial lo ejecuta en una Galaxy S26 en CPU con 4 hilos y modo avion.
- Notas de voz multilingues en dispositivos edge: transcribir grabaciones cortas en 30 idiomas con identificacion automatica del idioma, util para asistentes personales sin conexion.
- Diarizacion y post-procesado posterior en kioscos o dispositivos empotrados: el modelo entrega texto limpio que otros componentes pueden clasificar o resumir, gracias a la salida estructurada `language <nombre><asr_text><transcript>`.
- Investigacion en ASR en castellano: el castellano esta entre los 30 idiomas cubiertos, lo que permite evaluar CER o WER en castellano sobre FLEURS u otros corpus, aunque la model card solo publica mediciones para ingles, mandarin y japones.
- Prototipado de aplicaciones de accesibilidad: transcripcion en movil para personas con discapacidad auditiva usando el fichero de 15 s (menos coste de encoder y prefill en clips cortos).
- Integracion en pipelines de voz para asistentes de bajo consumo: el modelo forzado de idioma (`language Spanish<asr_text>`) evita el riesgo de etiquetado incorrecto del idioma en entornos de produccion con idioma conocido a priori.
- Pruebas de despliegue en runtime de Google: validacion de los grafos LiteRT-LM (prefill/decode GPU del fichero de 30 s) con versiones 0.19.0 a 0.19.2 del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta mediciones parciales de ASR sobre FLEURS y de rendimiento del runtime:

| Medicion | Resultado | Condiciones |
|---|---|---|
| CER mandarin | 6,65 % | Con la plantilla de chat del checkpoint (turno de sistema vacio y saltos de linea); 8 de 50 clips etiquetados como `English` |
| CER japones | 6,06 % | Mismas condiciones que mandarin |
| Identificacion de idioma | 11 de 11 clips (mandarin y japones) correctos con idioma forzado | Mensaje con `language Chinese<asr_text>` o similar |
| Identificacion de idioma | Todos los clips de mandarin y japones etiquetados correctamente; 1 clip en ingles etiquetado como `language None` (2 en la ejecucion con GPU) | Evaluacion estandar sobre FLEURS |
| Decodificacion GPU (fichero 30 s, version 2026-11-17) | 28,5-28,8 tokens/s | Galaxy S26 GPU, primera de tres iteraciones tras prefill de 512 tokens, LiteRT-LM v0.19.0 |
| Decodificacion GPU (fichero 30 s, version anterior) | 25,4-26,4 tokens/s | Mismas condiciones; iteraciones posteriores lastradas por limite termico |

## Requisitos de hardware

- VRAM/tamano en disco: los ficheros `.litertlm` ocupan aproximadamente 2,69 GB (30 s) y 2,70 GB (15 s), con LM int8 y codificador de audio fp16; el repositorio completo ocupa 13,5 GB.
- Ejecucion en CPU: validada en una Galaxy S26 (SM-S942Q) con 4 hilos de CPU en modo avion, usando `litertlm-android` 0.17.1 a traves de la API Kotlin Conversation.
- Ejecucion en GPU movil: grafo reescrito para GPU en el fichero de 30 s; medido con LiteRT-LM 0.19.0 a 0.19.2. El fichero de 15 s no tiene el grafo GPU de 2026-11-17 y conserva la forma anterior.
- Opciones de despliegue: runtime LiteRT-LM (repositorio google-ai-edge/LiteRT-LM), libreria Android `litertlm-android`, herramienta `litert-lm-api`. No hay informacion sobre despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 28,5-28,8 tokens/s de decodificacion en GPU de Galaxy S26 (fichero de 30 s, primera iteracion tras prefill de 512 tokens). El coste de encoder y prefill depende de la ventana fija (195 o 390 tokens de audio segun fichero) y no del duracion real del clip.
- Compatibilidad con GPU de escritorio (A100, H100, RTX 4090): no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas oficiales ni de resultado de benchmarks heterogeneos en la informacion disponible. Como referencia, la model card solo cita el modelo base sin cuantizar:

| Modelo | Parametros | Ventana de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Qwen3-ASR-1.7B | 2,04 B | 15 s o 30 s | `.litertlm` | Apache 2.0 | Hugging Face (litert-community) |
| Qwen/Qwen3-ASR-1.7B-hf | 2,04 B | No disponible en la informacion | No disponible | Apache 2.0 (heredada) | Hugging Face (Qwen) |
| Otros modelos ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Clips de mas de 30 s no se han probado con ninguno de los dos ficheros; clips de mas de 15 s requieren dos ventanas con el fichero de 15 s.
- Con la plantilla de chat del checkpoint se observaron 8 de 50 clips en mandarin etiquetados erroneamente como `English` (aunque la transcripcion era china); la plantilla de litert-torch (sin turno de sistema) no presento este problema en las mediciones reportadas.
- En ingles, algunos clips devolvieron `language None` seguido de la transcripcion correcta.
- Los mensajes de sistema son ignorados por la plantilla.
- El fichero de 15 s no dispone del grafo GPU de 2026-11-17; solo el fichero de 30 s lo incorpora.
- Las iteraciones posteriores a la primera pueden sufrir ralentizacion por limite termico de la GPU del dispositivo.
- El fichero de 30 s con grafo GPU solo se ha probado con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores del runtime no se han probado con el.
- No hay informacion sobre sesgos del modelo ni sobre metricas de alucinacion en la model card.
- La licencia Apache 2.0 permite uso comercial, pero no hay informacion sobre los terminos del modelo base Qwen/Qwen3-ASR-1.7B-hf mas alla de lo que indica la model card del derivado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/litert-community/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
