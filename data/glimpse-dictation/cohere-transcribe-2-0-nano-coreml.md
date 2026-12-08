# Glimpse-Dictation/Cohere-Transcribe-2.0-Nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs, con 98,2 millones de parametros en su checkpoint publicado (la model card del autor lo describe como un modelo de 450M de parametros). Esta distribuido por Glimpse-Dictation en un formato hibrido optimizado: un encoder convertido a Core ML para la Neural Engine de Apple y un decoder en GGUF para el runtime transcribe.cpp. El modelo base es `CohereLabs/cohere-transcribe-2.0-nano` y se publica bajo licencia Apache 2.0.

El modelo resuelve transcripcion de voz a texto en 14 idiomas con puntuacion, marcas de tiempo a nivel de palabra y un estilo de transcripcion limpio que elimina muletillas y arranques falsos. La relevancia de esta publicacion concreta radica en el empaquetado: permite ejecutar ASR de calidad en hardware Apple Silicon aprovechando la Neural Engine mediante un encoder int8 en Core ML, manteniendo el decoder en GGUF para el runtime transcribe.cpp.

La ficha se centra en el artefacto publicado por Glimpse-Dictation, que incluye cuatro ficheros: decoder GGUF Q8_0, dos variantes de encoder Core ML int8 (macOS 15 o posterior con funciones de 35 s, 15 s y 10,24 s; y macOS 14 con una sola funcion de 35 s) y un GGUF completo Q8_0 para Windows, Intel Macs y cualquier ruta CPU/GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR (encoder convertido a Core ML int8, decoder en GGUF); familia `cohere_v2` en transcribe.cpp |
| Parametros totales | 98.169.735 (safetensors del checkpoint); la model card del autor indica 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 35 s, 15 s y 10,24 s en el encoder Core ML |
| Tipos de cuantizacion | Q8_0 (decoder, GGUF completo y encoder int8) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0), Core ML `.mlmodelc` (int8), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder orientada a reconocimiento automatico del habla. El encoder procesa ventanas de audio (35 s, 15 s y 10,24 s en la variante macOS 15 o posterior) y se ha convertido a Core ML con cuantizacion int8 para ejecutarse en la Neural Engine de Apple Silicon. El decoder, la proyeccion del encoder y las cabeceras de marcas de tiempo se empaquetan en un GGUF Q8_0 que consume el runtime transcribe.cpp. La familia identificada en el runtime es `cohere_v2`.

El proceso de publicacion documentado por el autor es el siguiente: el GGUF completo es la conversion BF16 de `handy-computer/cohere-transcribe-2.0-nano-gguf`, cuantizada a Q8_0 con `transcribe-quantize` de transcribe.cpp; el decoder se extrae con `extract-coreml-decoder.py`; y los encoders se convierten con `convert-cohere-v2-gguf-to-coreml.py --int8`. Frente a las transcripciones de referencia de Cohere, el GGUF completo coincide en 28 de 28 muestras de prueba y el encoder Core ML en 26 de 28 (un final de palabra en frances y un nombre en chino). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Una innovacion destacable es el mecanismo de diccionario: como el modelo no admite prompt para palabras personalizadas, transcribe.cpp aplica un bonus fijo de logit a cada token que continua un termino ya iniciado. En 76 dictados privados con cuatro nombres poco comunes, el modelo los escribe correctamente en el 81 % de los casos (2 % sin diccionario); en 797 dictados sin esos terminos, se inserto un termino y cambio 1 de 31.192 palabras.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Puntuacion automatica en la salida.
- Marcas de tiempo a nivel de palabra.
- Estilo de transcripcion limpio: elimina muletillas y arranques falsos.
- Soporte de diccionario personalizado mediante bonus de logit en decodificacion (sin prompt nativo de palabras personalizadas).
- Ejecucion en Neural Engine de Apple Silicon mediante encoder Core ML int8.
- Ejecucion en CPU/GPU generica mediante el GGUF completo Q8_0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio mas alla de ASR: no disponible.

## Casos de uso

- Dictado en macOS sobre Apple Silicon: el decoder GGUF y el encoder Core ML se combinan en el runtime transcribe.cpp para transcribir dictados cortos con latencia mediana de 58 ms en un M2 Pro, adecuado para entrada de texto por voz en tiempo real.
- Transcripcion de reuniones y notas de voz largas: una grabacion de 554 s se transcribe en 4,07 s en un M2 Pro, lo que permite procesar reuniones completas con marcas de tiempo por palabra.
- Subtitulado y alineacion temporal: las marcas de tiempo a nivel de palabra y la puntuacion permiten generar subtitulos sincronizados sin postprocesado adicional.
- Atencion al cliente y centros de contacto multilingues: cubre 14 idiomas con WER de 4,46 % en FLEURS para los 9 idiomas comunes con Parakeet Ultra, lo que lo hace apto para transcripcion de llamadas en varios mercados.
- Aplicaciones de accesibilidad: transcripcion en local en Apple Silicon sin enviar audio a la nube, gracias a la ejecucion en Neural Engine y al empaquetado Core ML.
- Procesamiento por lotes en Windows o Linux: el GGUF completo Q8_0 de 528 MB se ejecuta en cualquier ruta CPU/GPU mediante transcribe.cpp, util para pipelines de transcripcion masiva.
- Dominios con vocabulario especializado: el diccionario con bonus de logit permite mejorar la escritura de nombres propios y terminos tecnicos (81 % de acierto en nombres poco comunes frente al 2 % sin diccionario).

## Benchmarks y rendimiento

Medidos con el motor de Glimpse en un M2 Pro (Neural Engine, encoder int8) frente a Parakeet Ultra en la misma configuracion y estilo de transcripcion limpio:

| Metrica | Parakeet Ultra | Cohere Transcribe 2 Nano |
|---|---:|---:|
| FLEURS, 9 idiomas comunes (900 clips), WER | 8,17 % | 4,46 % |
| LibriSpeech test-clean (500 clips), WER | 1,89 % | 2,04 % |
| LibriSpeech test-other (500 clips), WER | 3,57 % | 3,60 % |
| Clip corto, tiempo mediano de transcripcion | 31 ms | 58 ms |
| Grabacion de 554 s, tiempo de transcripcion | 1,54 s | 4,07 s |

Segun el autor, Cohere Transcribe 2 Nano es mejor en FLEURS en aleman, griego (de 34,1 % a 8,2 %), ingles, espanol y neerlandes, sin que ningun idioma empeore de forma significativa; las diferencias en LibriSpeech no son significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF completo Q8_0 ocupa 528 MB; el decoder Q8_0, 145 MB; cada encoder Core ML int8, 328 MB. Al ser un modelo de 98 M de parametros, la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican GPU dedicadas; el diseno prioriza Apple Silicon (Neural Engine). Para GPU generica se usa el GGUF completo via transcribe.cpp.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano del modelo; en Apple Silicon se ejecuta en Neural Engine.
- Opciones de despliegue: transcribe.cpp (rama `glimpse-hq` main, familia `cohere_v2`) con Core ML en Apple Silicon; GGUF completo en Windows, Intel Macs y rutas CPU/GPU. vLLM, llama.cpp, Ollama y TGI no estan documentados para este artefacto.
- Latencia y throughput: en M2 Pro, latencia mediana de 58 ms en clips cortos y 4,07 s para una grabacion de 554 s; Parakeet Ultra es mas rapido (31 ms y 1,54 s) en la misma configuracion.
- Requisitos de sistema: macOS 15 o posterior para el encoder con funciones de 35 s, 15 s y 10,24 s; macOS 14 para el encoder de una sola funcion de 35 s. Los zips se descomprimen junto al decoder GGUF y ambos deben llamarse `cohere-transcribe-2.0-nano-Q8_0-encoder.mlmodelc`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER FLEURS (9 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta publicacion) | 98,2 M (checkpoint) / 450 M (segun autor) | ventanas de 10,24-35 s | 4,46 % | Apache 2.0 | Hugging Face, Core ML + GGUF |
| Parakeet Ultra | no disponible | no disponible | 8,17 % | no disponible | referenciado en la model card |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | 98,2 M (safetensors) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| handy-computer/cohere-transcribe-2.0-nano-gguf | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF BF16 de origen) |

## Limitaciones y advertencias

- El modelo no dispone de prompt nativo para palabras personalizadas; el diccionario se implementa como bonus de logit en transcribe.cpp y no es una capacidad del modelo en si.
- En la prueba de diccionario, el 19 % de los nombres poco comunes no se escribieron correctamente, y en 797 dictados sin esos terminos se inserto un termino erroneo.
- La fidelidad del encoder Core ML es del 26 de 28 muestras frente a las transcripciones de referencia de Cohere (fallos en un final de palabra en frances y un nombre en chino); el GGUF completo coincide en 28 de 28.
- El checkpoint safetensors declara 98,2 M de parametros, mientras que la model card del autor indica 450 M; la discrepancia no se explica en la informacion disponible.
- El artefacto depende de transcribe.cpp en la rama `glimpse-hq` main con la familia `cohere_v2`; no se documenta compatibilidad con otros runtimes.
- El encoder Core ML requiere macOS 15 o posterior para las funciones de 15 s y 10,24 s; en macOS 14 solo hay una funcion de 35 s.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en ASR, ni resultados en idiomas fuera de los 14 declarados.
- Es un modelo de ASR: no realiza generacion de texto libre, razonamiento, codigo ni tool calling.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/Glimpse-Dictation/Cohere-Transcribe-2.0-Nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GGUF BF16 de origen: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Runtime transcribe.cpp: https://github.com/glimpse-hq/transcribe.cpp
- Sitio del autor: https://sayglimpse.com
