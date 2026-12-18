# debdut/ufakzeka-kulak-coreml-q4

## Resumen

ufakzeka-kulak-coreml-q4 es una conversión a CoreML del modelo de reconocimiento automático de voz (ASR) `ufakai/ufakzeka-kulak`, empaquetada para ejecutarse sobre la Apple Neural Engine (ANE). El modelo sigue la arquitectura FastConformer-TDT (Token-and-Duration Transducer), un esquema transducer que predice tanto tokens como duraciones, y está especializado en turco (`tr`). El autor de la conversión es el usuario `debdut`.

El artefacto está pensado para inferencia local en dispositivos Apple con Neural Engine, con un tamaño en disco de 26,9 MB y una tasa de procesamiento reportada de 128,5 RTFx. La model card reporta un WER del 10,22 % y un CER del 2,85 % sobre turco. La relevancia práctica radica en que permite transcripción de voz en local con muy baja huella de memoria, sin depender de la nube.

El repositorio de Hugging Face figura con 0 descargas y 0 likes, tamaño de repo 0,0 GB y sin licencia, idiomas ni pipeline declarados en los metadatos de la plataforma; los datos de idioma y métricas provienen exclusivamente de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer Token-and-Duration) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int4 en el encoder (`encoder.mlmodelc`), FP16 en LSTM/Joint |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | CoreML (`encoder.mlmodelc` compilado) + `decoder_joint.safetensors` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo transducer basado en FastConformer, una variante de Conformer optimizada para procesar secuencias de audio con atención de submuestreo. La cabeza de decodificación emplea TDT (Token-and-Duration Transducer), que predice de forma conjunta el token emitido y su duración, lo que permite saltar frames y acelerar la decodificación frente a un transducer clásico. La conversión CoreML separa el encoder (cuantizado a Int4) del decoder/joint (mantenido en FP16 con componentes LSTM), de modo que el encoder se ejecuta en la Apple Neural Engine.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura FastConformer-TDT y la compilación específica para ANE.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) en turco.
- Decodificación transducer TDT con predicción conjunta de token y duración.
- Ejecución acelerada en Apple Neural Engine mediante CoreML (`ComputeUnit.ALL`).
- Inferencia local en dispositivo con huella de disco reducida (26,9 MB).
- Procesamiento de audio con throughput reportado de 128,5 RTFx.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes.

## Casos de uso

- Transcripción local en macOS/iOS: integrar `encoder.mlmodelc` y `decoder_joint.safetensors` en una app Apple para convertir voz en texto sin enviar audio a servidores externos, aprovechando la ANE.
- Subtitulado de contenido en turco: procesar ficheros de audio o vídeo en lotes con el alto RTFx (128,5) para generar transcripciones de forma rápida en equipos Apple.
- Asistentes de voz offline: alimentar un pipeline de comandos por voz en turco en dispositivos con Neural Engine, con latencia de carga baja (1,63 s).
- Notas de reuniones en turco: transcribir grabaciones locales en un Mac para generar actas o resúmenes posteriores, manteniendo los datos en el dispositivo.
- Accesibilidad: dictado por voz en turco para usuarios con dificultades motoras en aplicaciones nativas de Apple.
- Investigación en ASR de bajo recursos: usar el modelo como baseline ligero (26,9 MB) para experimentos de reconocimiento de voz en turco con requisitos de memoria mínimos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,9 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 1,63 s |
| RTFx | 128,5 |
| WER global | 10,22 % |
| CER global | 2,85 % |
| WER/CER por idioma (`tr`) | 10,22 % WER / 2,85 % CER |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Tamaño en disco de 26,9 MB, lo que permite incluirlo en apps móviles sin impacto apreciable.
- Ejecución orientada a Apple Neural Engine (ANE); requiere hardware Apple compatible con CoreML y `ComputeUnit.ALL`.
- No se especifica VRAM ni memoria unificada mínima; la memoria pico figura como no disponible.
- Despliegue mediante `coremltools` (`CompiledMLModel`) cargando `encoder.mlmodelc` y `decoder_joint.safetensors`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR CoreML).
- Latencia de carga reportada: 1,63 s. Throughput: 128,5 RTFx.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo es una conversión CoreML de `ufakai/ufakzeka-kulak`; no se han aportado métricas de alternativas como Whisper o wav2vec2 para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Especializado únicamente en turco (`tr`); no se declaran otros idiomas.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar el repositorio upstream.
- Metadatos de Hugging Face incompletos (pipeline, idiomas y licencia sin declarar; 0 descargas y 0 likes).
- El rendimiento (WER 10,22 %, CER 2,85 %) procede de la model card y no se ha verificado de forma independiente.
- Restringido a ecosistema Apple/CoreML; no es directamente portable a GPUs NVIDIA ni a servidores Linux sin reconversión.
- Riesgo de errores de transcripción en audio con ruido, acentos o vocabulario técnico, inherente a un WER del 10,22 %.
- No se documentan sesgos específicos ni comportamiento fuera del dominio turco.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/ufakzeka-kulak-coreml-q4
- Modelo upstream citado en la model card: `ufakai/ufakzeka-kulak` (no se proporciona URL directa en la información disponible)
