# audeolabs/kea-b-0.1-coreml

## Resumen

Kea-B 0.1 Core ML es la conversión al formato Core ML de Kea-B 0.1, un modelo de reconocimiento automático del habla (ASR) desarrollado por Audeo Labs. Se trata de un modelo de tipo TDT (Token-and-Duration Transducer) con encoder FastConformer y pesos binarios de 1 bit, derivado del modelo NVIDIA Parakeet TDT 0.6B v2. Esta variante está empaquetada específicamente para ejecutarse en macOS 26 o posterior, aprovechando el Neural Engine o la CPU del Mac.

El repositorio contiene únicamente los pesos y artefactos necesarios para la inferencia: un encoder compilado en Core ML que procesa fragmentos de 15 segundos de audio a 16 kHz, y las redes de predicción y conjunta (decoder y joint) en FP32 como arrays nativos. No incluye código de ejecución; este debe aportarlo la aplicación que lo consuma, como Sorello, la app de dictado de Audeo Labs para Mac.

La relevancia de este modelo reside en su enfoque de cuantización binaria extrema (1 bit) combinada con una arquitectura transducer eficiente, lo que permite un tamaño de repositorio de solo 0,3 GB y una integración directa con el ecosistema Apple Silicon. Está pensado para dictado y transcripción en inglés sobre hardware de Apple, no para despliegues en servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con encoder FastConformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 15 segundos) |
| Tipos de cuantizacion | Binaria (1 bit) en el encoder; decoder y joint en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (.mlmodelc) para el encoder; arrays binarios FP32 (.f32bin) para decoder y joint; JSON para frontend y vocabulario |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT (Token-and-Duration Transducer), una variante de los transducers RNN que predice conjuntamente tokens y duraciones, lo que permite un alineamiento más eficiente que los transducers clásicos. El encoder es un FastConformer, una variante de Conformer optimizada para reducir el coste computacional en secuencias de audio largas. Los pesos del encoder están cuantizados a 1 bit (binario), lo que reduce drásticamente el tamaño y el coste de memoria, mientras que las redes de predicción y conjunta se mantienen en FP32 para preservar la precisión en la decodificación.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es NVIDIA Parakeet TDT 0.6B v2, y Kea-B 0.1 lo modifica mediante cuantización binaria. La conversión a Core ML se realizó con coremltools 9.0 a partir del fichero `compat/export.safetensors` del repositorio base. La innovación principal es la combinación de cuantización binaria con la arquitectura TDT para obtener un modelo de ASR extremadamente compacto y ejecutable en el Neural Engine de Apple.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz.
- Procesamiento de audio en fragmentos de 15 segundos, con segmentación de audio más largo a cargo del código de la aplicación.
- Decodificación TDT que predice tokens y duraciones de forma conjunta.
- Ejecución en el Neural Engine o la CPU de Macs con macOS 26 o posterior.
- No se documentan capacidades de traducción, diarización, puntuación automática ni detección de idioma.
- No se documenta soporte de tool calling ni de agentes.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Dictado por voz en aplicaciones de macOS: el modelo se integra como motor de transcripción en apps nativas, procesando audio en fragmentos de 15 segundos y ejecutándose en el Neural Engine para minimizar el consumo energético. Es adecuado por su tamaño reducido y su empaquetado Core ML.
- Transcripción de reuniones y notas de voz en local: al ejecutarse en el dispositivo sin depender de la nube, permite transcribir grabaciones en un Mac manteniendo la privacidad del audio. La segmentación en fragmentos de 15 segundos la aporta la aplicación consumidora.
- Subtitulado de vídeos en inglés: integrado en un pipeline de postproducción, el modelo puede transcribir pistas de audio y generar subtítulos, con la ventaja de no requerir GPU dedicada.
- Accesibilidad y entrada por voz: sirve como motor de entrada de texto por voz para usuarios con movilidad reducida en macOS, aprovechando la inferencia local y la baja latencia del Neural Engine.
- Prototipado de ASR en Apple Silicon: investigadores que necesiten un modelo de transcripción compacto para experimentar con cuantización binaria o con despliegue Core ML pueden usar este repositorio como base.
- Transcripción por lotes en estaciones de trabajo Mac: para volúmenes moderados de audio en inglés, el modelo puede procesar colas de ficheros en local sin infraestructura de servidor, con la salvedad de que el código de orquestación debe implementarse aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en el Neural Engine o la CPU de un Mac, no en GPU dedicada.
- GPU recomendadas: no aplica en el sentido convencional; requiere Apple Silicon con Neural Engine o CPU compatible con Core ML.
- Cabe en consumer GPU: no es su objetivo; está pensado para hardware Apple (Mac con macOS 26 o posterior).
- Opciones de despliegue: Core ML (encoder compilado) más código nativo que ejecute el decoder TDT y el frontend; la app Sorello de Audeo Labs es la implementación de referencia.
- Latencia y throughput estimados: no disponible.
- Tamaño del artefacto: 138.084.560 bytes para la carpeta `macos26/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kea-B 0.1 Core ML | no disponible (encoder 1 bit) | fragmentos de 15 s | en | CC-BY-4.0 | Core ML |
| NVIDIA Parakeet TDT 0.6B v2 | 0,6 B | no disponible | en | CC-BY-4.0 | safetensors |
| Whisper (variantes) | 39 M - 1,55 B | 30 s por ventana | multilingue | MIT | safetensors, GGUF, etc. |

La comparación con Whisper es orientativa: Whisper es multilingüe y de propósito general, mientras que Kea-B 0.1 está especializado en inglés y empaquetado para Core ML. No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- El repositorio contiene únicamente pesos; requiere código externo para el frontend, la segmentación de audio y la decodificación TDT.
- El encoder procesa fragmentos de 15 segundos; audios más largos deben segmentarse en la aplicación, con el riesgo de cortes en fronteras de segmento.
- La cuantización binaria de 1 bit puede degradar la precisión respecto al modelo base en FP32; no se han publicado métricas de WER en la información disponible.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla no inglesa, inherente a los modelos ASR.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y el fichero NOTICE con los cambios y las licencias de los datos y herramientas.
- Dependencia de macOS 26 o posterior y de Core ML; no es desplegable en Linux ni en servidores GPU convencionales.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente con datos en inglés, puede presentar peor rendimiento con acentos no nativos o variedades dialectales.

## Enlaces

- Repositorio Core ML: https://huggingface.co/audeolabs/kea-b-0.1-coreml
- Modelo base Kea-B 0.1: https://huggingface.co/audeolabs/kea-b-0.1
- Modelo original NVIDIA Parakeet TDT 0.6B v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- App Sorello (implementación de referencia): https://github.com/audeolabs/sorello
- Sitio de Audeo Labs: https://audeolabs.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
