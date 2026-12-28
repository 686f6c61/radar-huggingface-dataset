# MerriWit/sherpa-onnx-cohere-transcribe-2.0-nano-int8-android

## Resumen
Este repositorio contiene una exportación en ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, adaptada al layout que espera el reconocedor `cohere_transcribe` de sherpa-onnx. Está pensada para ejecución en dispositivos Android (arm64) con precisión int8 y la publica el usuario MerriWit como copia independiente de la conversión de Sporer, con un cambio puntual en el decodificador para corregir la salida en Android.

El problema que resuelve es concreto: en una tableta Android con sherpa-onnx 2.0.4, el decoder original cargaba pero producía texto sin sentido debido a sus pasos `MatMulNBits`. En esta copia los pesos int8 se multiplican a float32 una vez y se usan pasos `MatMul` convencionales, con lo que la transcripción sale correcta en el mismo dispositivo.

Es relevante porque permite transcripción local en móvil y tableta sin depender de la nube, con 14 idiomas declarados y un tamaño de repositorio de 0,6 GB. El modelo no se reentrenó ni recuantizó: solo se modificó `decoder.onnx` y `decoder.onnx.data` (unos 37 MB más grandes), mientras que `encoder.onnx`, `encoder.onnx.data` y `tokens.txt` quedan sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (exportación ONNX con encoder y decoder separados, formato sherpa-onnx `cohere_transcribe`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (límite de audio de unos 35 segundos por llamada) |
| Tipos de cuantizacion | int8 (pesos del decodificador convertidos a int8 y multiplicados a float32 en tiempo de ejecución) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `encoder.onnx.data`, `decoder.onnx`, `decoder.onnx.data`) y `tokens.txt` |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano`. Lo que sí indica la model card es que se trata de una exportación ONNX con dos componentes diferenciados: un encoder (`encoder.onnx` y `encoder.onnx.data`) y un decoder (`decoder.onnx` y `decoder.onnx.data`), junto con un vocabulario en `tokens.txt`. El pipeline declarado es `automatic-speech-recognition` y la librería ONNX.

El único cambio técnico respecto a la conversión original de Sporer está en el decodificador: los pesos int8 de sus pasos `MatMulNBits` se multiplican a float32 una vez y a partir de ahí se emplean pasos `MatMul` planos. Esto incrementa el decodificador en aproximadamente 37 MB, pero corrige la generación de texto incorrecta observada en Android arm64 con sherpa-onnx 2.0.4. No hubo reentrenamiento ni nueva cuantización. Se incluye un fichero `SHA256SUMS` con los checksums de todos los ficheros.

## Capacidades
- Transcripción de voz a texto (speech-to-text) mediante el reconocedor `cohere_transcribe` de sherpa-onnx.
- Soporte declarado de 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución local en Android arm64 con sherpa-onnx 2.0.4, sin conexión a la nube.
- Entrada de audio de hasta aproximadamente 35 segundos por llamada.
- No dispone de detección automática de idioma: el idioma debe indicarse explícitamente.
- No genera timestamps.
- No se menciona soporte de tool calling, agentes ni capacidades multimodales distintas de la de voz.

## Casos de uso
- Dictado en aplicaciones Android: integrar el modelo en una app de notas por voz para transcribir en el propio dispositivo, evitando enviar audio a servicios externos y aprovechando que el artefacto está pensado para arm64.
- Subtitulado y actas de reuniones de corta duración: dividir el audio en fragmentos de menos de 35 segundos y transcribirlos secuencialmente con el idioma indicado de antemano.
- Atención al cliente en dispositivos de campo: transcribir mensajes de voz de usuarios en español, francés, alemán o inglés en terminales sin conectividad fiable.
- Investigación lingüística de campo: recoger y transcribir muestras de habla en varios de los 14 idiomas en tabletas, aprovechando la ejecución offline.
- Asistentes de accesibilidad: convertir voz en texto en tiempo real o cuasi real en dispositivos de gama media con sherpa-onnx embebido.
- Pipelines de verificación en PC: usar la misma exportación ONNX en un PC para validar transcripciones antes de desplegarlas en la tableta, ya que el autor probó el modelo en ambos entornos.
- Transcripción de comandos de voz en aplicaciones industriales: procesar locuciones cortas y repetitivas (órdenes, partes de trabajo) en dispositivos sin salida a internet.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB en disco y el decodificador modificado es unos 37 MB mayor que el original.
- CPU recomendada: arm64 (el autor lo probó en una tableta Android con sherpa-onnx 2.0.4) y PC.
- GPU: no disponible; el caso de uso documentado es ejecución en CPU.
- Cabe en dispositivos móviles Android arm64, según la prueba del autor.
- Opciones de despliegue: sherpa-onnx (reconocedor `cohere_transcribe`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo informa de la corrección de la salida en la tableta probada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Se puede mencionar, como alternativa concreta en el mismo ecosistema, la conversión previa del mismo modelo base:

| Modelo | Formato | Cambio principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| MerriWit/sherpa-onnx-cohere-transcribe-2.0-nano-int8-android | ONNX + sherpa-onnx | Decoder con pesos int8 multiplicados a float32 y pasos `MatMul` | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8 | ONNX + sherpa-onnx | Conversión a layout sherpa-onnx con `MatMulNBits` | Apache 2.0 (según la cadena de créditos) | Hugging Face |
| investguy/cohere-transcribe-2.0-nano-int8-onnx | ONNX int8 | Exportación y cuantización int8 originales | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | Modelo base original | No aplica | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos, pero el autor solo probó inglés; el comportamiento en los otros 13 idiomas no está verificado en esta copia.
- Riesgo de alucinación o de transcripción incorrecta: en la tableta Android probada, la versión de Sporer producía texto basura; esta copia lo corrige, pero solo se verificó en un dispositivo y en PC.
- El idioma debe pasarse explícitamente; no hay detección automática de idioma.
- Sin timestamps.
- Límite de audio de unos 35 segundos por llamada; los audios más largos deben dividirse previamente.
- Es obligatorio mantener los ficheros `.onnx.data` junto a sus `.onnx` correspondientes; si se separan, la carga falla.
- El decodificador es unos 37 MB más grande que en la conversión original, por la conversión de pesos int8 a float32 en tiempo de carga.
- Licencia Apache 2.0, permisiva para uso comercial, con la obligación de conservar avisos y atribuciones (`LICENSE`, `NOTICE.md`).
- Repositorio independiente: no está afiliado ni respaldado por Cohere.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes: no existe validación comunitaria de su funcionamiento.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/MerriWit/sherpa-onnx-cohere-transcribe-2.0-nano-int8-android
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Layout sherpa-onnx original: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8
- Exportación y cuantización int8 ONNX: https://huggingface.co/investguy/cohere-transcribe-2.0-nano-int8-onnx
