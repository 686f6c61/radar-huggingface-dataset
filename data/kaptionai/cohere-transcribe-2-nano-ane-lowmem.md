# kaptionai/cohere-transcribe-2-nano-ane-lowmem

## Resumen

`kaptionai/cohere-transcribe-2-nano-ane-lowmem` es un paquete CoreML optimizado para Apple Neural Engine (ANE) que contiene una conversión cuantizada del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano`. Lo publica el usuario kaptionai como adaptación del trabajo previo de Whisper Notes (`whispernotes/cohere-transcribe-2-nano-coreml`), orientada a un asistente de streaming en macOS 15 o superior con requisitos de memoria reducidos.

El paquete ocupa 487,8 MB (465,2 MiB) repartidos en 12 ficheros y elimina las cabeceras de marcas temporales a nivel de palabra (`NanoBoundary.mlpackage`, `NanoCTC.bf16` y `ctc_vocab.json`) para ahorrar unos 30,9 MB de descarga y disco. Mantiene el encoder, la proyección K/V de atención cruzada y el decodificador por pasos, todos con cuantización selectiva INT8 por canal.

Su relevancia radica en que permite ejecutar un modelo ASR tipo Whisper/Cohere en hardware Apple sin GPU dedicada, con un consumo de memoria ajustado y bajo licencia Apache 2.0, lo que facilita su integración en aplicaciones de dictado y transcripción local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (conversión CoreML del modelo base Cohere Transcribe 2 Nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventanas de audio de 5 s, 15 s y 35 s (buckets del encoder) |
| Tipos de cuantizacion | INT8 selectivo por canal (encoder, proyección K/V y decodificador); caché KV externa en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlpackage` (con `cohere_v2.json`, `mel_filters.bin`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es `CohereLabs/cohere-transcribe-2.0-nano`, un sistema de reconocimiento automático de voz con arquitectura encoder-decoder de tipo transformer, similar en concepto a Whisper. La conversión a CoreML divide la inferencia en tres componentes: `CohereEncoder.mlpackage`, que procesa el audio en ventanas de 5, 15 o 35 segundos con pesos compartidos; `NanoCrossKV.mlpackage`, que proyecta las claves y valores de la atención cruzada; y `NanoDecoderStep.mlpackage`, que ejecuta la decodificación autorregresiva paso a paso con una caché KV externa en FP16.

La cuantización es selectiva INT8 por canal en los tres módulos, lo que reduce el tamaño y el ancho de banda de memoria manteniendo precisión aceptable. En tiempo de ejecución, el decodificador carga únicamente la función de paso de 1 token (`main`) para minimizar la huella de memoria. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre audio en ventanas de 5, 15 y 35 segundos.
- Decodificación autorregresiva con caché KV externa en FP16.
- Ejecución acelerada por Apple Neural Engine en macOS 15 o superior.
- Diseño de bajo consumo de memoria para asistentes de streaming.
- Sin soporte de marcas temporales a nivel de palabra (cabeceras omitidas en este paquete).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplicables, es un modelo ASR.

## Casos de uso

- Dictado en macOS: el paquete se integra en aplicaciones nativas que transcriben voz a texto en tiempo real usando el Apple Neural Engine, con ventanas de 5 a 35 segundos adaptadas al flujo de habla continua.
- Transcripción local de reuniones: al ejecutarse íntegramente en el dispositivo, permite grabar y transcribir conversaciones sin enviar audio a la nube, útil por privacidad y cumplimiento normativo.
- Subtitulado de contenido grabado: el modelo procesa fragmentos de audio de hasta 35 segundos, adecuado para generar subtítulos por bloques en editores de vídeo para macOS.
- Asistentes de voz en aplicaciones de escritorio: la baja huella de memoria (465 MiB en disco) facilita incluirlo en apps ligeras que ya consumen otros recursos del sistema.
- Accesibilidad: transcripción de voz para personas con discapacidad auditiva en herramientas de comunicación en tiempo real, aprovechando la aceleración ANE para baja latencia.
- Procesamiento por lotes en servidores Mac: despliegue en Mac mini o Mac Studio para transcripciones masivas sin GPU dedicada, con la ventaja de la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: el paquete ocupa 465,2 MiB en disco; el consumo en ejecución no está especificado, pero el diseño "lowmem" y la carga de una sola función de paso del decodificador apuntan a un uso moderado de memoria unificada.
- Hardware recomendado: cualquier Mac con Apple Neural Engine (Apple Silicon: M1, M2, M3, M4 y variantes Pro/Max/Ultra) ejecutando macOS 15 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato CoreML está pensado para Apple Silicon.
- Cabe en equipos de consumo: sí, en Mac con chip de la serie M.
- Opciones de despliegue: CoreML en macOS 15+; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kaptionai/cohere-transcribe-2-nano-ane-lowmem | no disponible | Ventanas de 5/15/35 s | Apache 2.0 | CoreML | Hugging Face |
| whispernotes/cohere-transcribe-2-nano-coreml | no disponible | Ventanas de 5/15/35 s | Apache 2.0 | CoreML | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |

La diferencia principal frente al paquete de Whisper Notes es la omisión de las cabeceras de marcas temporales y el ajuste para el asistente de streaming de Kaption. Frente al modelo original de Cohere Labs, esta versión está cuantizada y empaquetada para Apple Neural Engine.

## Limitaciones y advertencias

- Este paquete no incluye marcas temporales a nivel de palabra; si se necesitan, hay que usar el paquete completo de Whisper Notes.
- Solo funciona en macOS 15 o superior con Apple Neural Engine; no es portable a Linux, Windows ni GPU NVIDIA.
- La cuantización INT8 selectiva puede introducir degradación de precisión frente al modelo original en FP16/BF16, aunque no se han publicado métricas al respecto.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- Riesgo de alucinación típico de los modelos ASR en audio con ruido, silencios largos o voces superpuestas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` para respetar la atribución a Cohere Labs y Whisper Notes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-ane-lowmem
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión CoreML de referencia: https://huggingface.co/whispernotes/cohere-transcribe-2-nano-coreml
