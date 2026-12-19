# chux0519/hisoyaka-xasr-zh-en-ane-coreml

## Resumen

Hisoyaka X-ASR Chinese–English (Apple Neural Engine / Core ML) es un paquete de reconocimiento automático del habla (ASR) bilingüe chino–inglés, empaquetado específicamente para ejecución offline en el Apple Neural Engine (ANE) de dispositivos Apple Silicon (iOS 26, iPadOS 26 y macOS 26). Lo publica el desarrollador chux0519 como parte del proyecto Hisoyaka, y deriva del modelo base X-ASR de Gilgamesh-J (Universidad de Fudan, SJTU, HUST y SII), bajo licencia Apache 2.0.

El paquete no es un modelo único, sino un conjunto de artefactos: un encoder Core ML multifunción compilado para ANE con cuantización de paleta de 6 bits (`xasr-enc-multi2-p6.mlmodelc`), un decoder Zipformer sin estado en ONNX, un joiner Zipformer en int8 y un vocabulario BPE. La arquitectura subyacente es un transducer Zipformer, un modelo encoder-decoder con joiner que emite transcripciones de forma streaming o por ventanas estáticas de 9 s (`w448`) y 16 s (`w800`).

Su relevancia radica en que ofrece ASR bilingüe chino–inglés de baja latencia y totalmente offline en hardware Apple, sin necesidad de GPU ni de conexión a la nube, con un tamaño total de repositorio de aproximadamente 0,1 GB. Es una opción práctica para desarrolladores que integran transcripción en apps iOS/macOS con requisitos de privacidad o de funcionamiento sin red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer Transducer (encoder Core ML ANE + decoder ONNX + joiner int8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas estáticas de audio de 9 s (`w448`) y 16 s (`w800`) |
| Tipos de cuantizacion | Encoder: paletización 6-bit (LUT); joiner: int8; decoder: no especificada |
| Idiomas soportados | Chino (zh) e inglés (en), reconocimiento mixto |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`mlmodelc`), ONNX (`decoder`, `joiner`), vocabulario BPE (`tokens.txt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer Transducer, un diseño encoder-decoder con joiner típico de los sistemas ASR modernos de tipo transducer. El encoder se ha convertido a Core ML y compilado para el Apple Neural Engine, con cuantización de paleta de 6 bits y dos ventanas estáticas multifunción: `w448` (9 segundos) y `w800` (16 segundos), lo que permite procesar audio de distinta duración con un único artefacto. El decoder es un Zipformer sin estado exportado a ONNX y el joiner está cuantizado a int8, ambos con nombres de checkpoint `epoch-99-avg-1`, lo que indica un entrenamiento de 99 épocas con promediado de pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. El modelo base X-ASR proviene de Gilgamesh-J (Universidad de Fudan, SJTU, HUST y SII), y la exportación ONNX de decoder, joiner y vocabulario procede del repositorio `csukuangfj2/sherpa-onnx-x-asr-zipformer-transducer-zh-en-punct-int8-2026-06-03`. La innovación destacable es la integración nativa en ANE mediante Core ML multifunción con cuantización de paleta, orientada a inferencia offline en dispositivo.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en chino e inglés, incluyendo habla mixta chino–inglés.
- Procesamiento por ventanas estáticas de 9 s y 16 s mediante encoder multifunción.
- Decodificación transducer con decoder sin estado y joiner int8.
- Tokenización BPE mediante `tokens.txt`.
- Ejecución en Apple Neural Engine (ANE) en iOS 26, iPadOS 26 y macOS 26 sobre Apple Silicon.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto al habla ni modo de razonamiento.

## Casos de uso

- Transcripción offline en apps iOS/macOS: integrar el paquete en una app nativa para transcribir dictado o notas de voz sin conexión, aprovechando la ejecución en ANE y el tamaño reducido (~130,5 MB) del conjunto.
- Reconocimiento de habla mixta chino–inglés: útil en escenarios bilingües donde el usuario alterna entre ambos idiomas en una misma frase, gracias al entrenamiento conjunto zh–en.
- Subtitulado y actas de reuniones en dispositivo: procesar audio por ventanas de 9 s o 16 s para generar transcripciones locales con privacidad, sin enviar audio a la nube.
- Asistentes de voz y comandos por voz: baja latencia en ANE para activación por voz y dictado en apps de productividad.
- Accesibilidad: transcripción en tiempo real de conversaciones para usuarios con discapacidad auditiva en dispositivos Apple.
- Pipelines de audio en macOS: usar los artefactos ONNX (decoder y joiner) junto con el encoder Core ML en herramientas de escritorio para procesamiento por lotes de grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución principal en Apple Neural Engine (ANE) sobre Apple Silicon (iOS 26, iPadOS 26, macOS 26).
- Tamaño total del paquete: aproximadamente 130,5 MB, lo que permite incluirlo en apps móviles.
- No requiere GPU dedicada ni conexión a red; la inferencia es offline en dispositivo.
- El decoder y el joiner en ONNX pueden ejecutarse en CPU mediante runtime ONNX si no se usa el encoder Core ML.
- No se dispone de datos de latencia ni throughput medidos.
- No aplica despliegue en vLLM, llama.cpp, Ollama o TGI, al tratarse de un modelo ASR en Core ML/ONNX, no de un LLM.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hisoyaka X-ASR zh-en ANE CoreML | Zipformer Transducer ASR | zh, en | Core ML + ONNX | Apache-2.0 | Optimizado para ANE, offline |
| X-ASR base (Gilgamesh-J) | Zipformer Transducer ASR | zh, en | no disponible | Apache-2.0 | Modelo base del que deriva |
| sherpa-onnx X-ASR Zipformer int8 | Zipformer Transducer ASR | zh, en | ONNX | Apache-2.0 | Exportación ONNX de referencia |

No se dispone de datos comparativos de rendimiento (WER, latencia) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no se documentan otros idiomas.
- El reconocimiento se limita a ventanas estáticas de 9 s y 16 s; audios más largos requieren segmentación externa.
- No se han publicado métricas de precisión (WER) ni de robustez ante ruido, acentos o habla solapada.
- Riesgo de errores de transcripción en habla mixta o con términos técnicos fuera del vocabulario BPE.
- Dependencia de hardware Apple Silicon y versiones concretas de sistema (iOS/iPadOS/macOS 26); no es portable a otras plataformas sin reexportar.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones a X-ASR y a la exportación ONNX de sherpa-onnx.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/chux0519/hisoyaka-xasr-zh-en-ane-coreml
- Proyecto Hisoyaka: https://github.com/chux0519/Hisoyaka
- Modelo base X-ASR: https://github.com/Gilgamesh-J/X-ASR
- Exportación ONNX de referencia: https://huggingface.co/csukuangfj2/sherpa-onnx-x-asr-zipformer-transducer-zh-en-punct-int8-2026-06-03
