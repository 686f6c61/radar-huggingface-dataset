# DreamFoundries/cohere-transcribe-2-coreml

## Resumen

Cohere Transcribe 2 para Core ML es una conversión de los modelos de reconocimiento automático del habla (ASR) Cohere Transcribe 2 (2B) y Cohere Transcribe 2 Nano, desarrollados originalmente por Cohere Labs, a formato Core ML compilado (`.mlmodelc`) para su ejecución en iPhone y Mac. La conversión la mantiene el usuario DreamFoundries y no introduce ningún ajuste fino adicional: preserva las salidas del modelo original. El paquete incluye dos variantes: la versión completa de 2B parámetros (~2,1 GB) y la versión Nano (~515 MB).

El objetivo es claro: llevar un sistema ASR multilingüe de calidad a hardware Apple, aprovechando el Neural Engine y la CPU de los dispositivos. La arquitectura se divide en un codificador de audio (INT8, pensado para el Neural Engine) y un decodificador de texto (FP16, con caché KV explícita de 256 tokens, ejecutado en CPU). El codificador procesa ventanas de 30 segundos de características log-mel de 128 bins (3000 frames) y produce estados de 375 frames junto con logits CTC para alineamiento de palabras.

Es relevante ahora porque permite desplegar transcripción multilingüe en local dentro del ecosistema Apple, sin depender de servicios en la nube, con licencia Apache 2.0 y con verificación de integridad mediante manifiesto SHA-256. La ficha se centra en la conversión Core ML, no en el modelo original de Cohere Labs, del que no se dispone de especificaciones detalladas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ASR + decodificador de texto con caché KV explícita (base: Cohere Transcribe 2) |
| Parametros totales | 2B (variante completa); no disponible para Nano |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana de audio de 30 s (3000 frames de 128 bins log-mel); caché KV de 256 tokens |
| Tipos de cuantizacion | Codificador INT8 por canal; decodificador FP16 |
| Idiomas soportados | Multilingüe (sin listado detallado en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`); incluye `config.json`, `mel_filters.bin`, `tokenizer.json`, `alignment_tokenizer.json`, `manifest.json` |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo original de Cohere Labs, que no se detalla en la información disponible. La estructura Core ML separa dos componentes: un `Encoder.mlmodelc` con pesos INT8 por canal, destinado al Neural Engine (`.cpuAndNeuralEngine`), que recibe una ventana de 30 s de características log-mel de 128 bins (3000 frames) y devuelve estados del codificador (375 frames) más logits CTC para alineamiento de palabras; y un `Decoder.mlmodelc` en FP16 con caché clave/valor explícita de 256 tokens que se pasa de entrada y salida en cada paso, y que rinde mejor en CPU (`.cpuOnly`) porque generar un token por llamada no aprovecha el Neural Engine.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original. La conversión no añade ajuste fino y conserva las salidas del modelo base. El front-end (frecuencia de muestreo, FFT, mel, pre-énfasis), la forma de la caché, el token de fin y los prompts del decodificador por idioma se definen en `config.json`. Se incluye `manifest.json` con ruta, tamaño y SHA-256 de cada archivo para verificación de descargas.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe.
- Transcripción de audio de 16 kHz mono, con corte en ventanas de hasta 30 s para audio más largo.
- Alineamiento de palabras mediante logits CTC del codificador.
- Ejecución local en iPhone y Mac mediante Core ML (Neural Engine y CPU).
- Dos variantes de tamaño: 2B (~2,1 GB) y Nano (~515 MB) para dispositivos con menos recursos.
- Verificación de integridad de la descarga mediante manifiesto SHA-256.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción local en iPhone: integrar el paquete Core ML en una app iOS para dictado y notas de voz sin enviar audio a la nube, usando la variante Nano (~515 MB) en dispositivos con menos memoria.
- Subtitulado de reuniones en Mac: procesar audio de 16 kHz mono en ventanas de 30 s y generar transcripciones con marcas de tiempo gracias a los logits CTC de alineamiento.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real en el dispositivo, con la variante de 2B para mayor calidad cuando el hardware lo permita.
- Procesamiento por lotes de archivos de audio en macOS: usar el codificador en Neural Engine y el decodificador en CPU para transcribir archivos largos divididos en ventanas de 30 s.
- Transcripción multilingüe en apps de viaje o productividad: al ser multilingüe, un mismo binario puede atender varios idiomas configurando los prompts del decodificador por idioma en `config.json`.
- Herramientas de análisis de llamadas o entrevistas en local: pipeline que segmenta el audio, transcribe y alinea palabras para búsqueda y resumen posterior, sin dependencia de servicios externos.
- Distribución de modelos verificables: usar `manifest.json` para validar la integridad de los archivos descargados en un cliente, fijando un commit concreto en lugar de `main`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: variante 2B ~2,1 GB en disco; variante Nano ~515 MB. La memoria en ejecución depende de la ventana de 30 s y de la caché KV de 256 tokens; no se especifica en la información disponible.
- Hardware objetivo: iPhone y Mac con Neural Engine y CPU Apple. El codificador está pensado para `.cpuAndNeuralEngine`; el decodificador, para `.cpuOnly`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete es Core ML para hardware Apple.
- Opciones de despliegue: Core ML en iOS/macOS; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Core ML (2B) | 2B | Ventana de 30 s; caché KV 256 | Core ML (`.mlmodelc`) | Apache 2.0 | Hugging Face (DreamFoundries) |
| Cohere Transcribe 2 Nano Core ML | no disponible | Ventana de 30 s; caché KV 256 | Core ML (`.mlmodelc`) | Apache 2.0 | Hugging Face (DreamFoundries) |
| Cohere Transcribe 2.0 (original) | 2B (según la conversión) | no disponible | no disponible | Apache 2.0 | Hugging Face (CohereLabs) |
| Cohere Transcribe 2.0 Nano (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (CohereLabs) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La conversión no añade ajuste fino; cualquier limitación del modelo original de Cohere Labs se hereda.
- En el codificador de 2B, algunos primeros frames CTC pueden salir como NaN en el Neural Engine; deben tratarse como silencio para el alineamiento.
- El decodificador rinde mejor en CPU; forzarlo al Neural Engine puede no ser eficiente.
- El audio debe ser 16 kHz mono; el audio más largo se corta en ventanas de hasta 30 s, lo que puede afectar a la coherencia en grabaciones largas.
- No se detalla la lista de idiomas soportados ni la calidad por idioma.
- Riesgo de alucinación y sesgos del modelo base: no documentado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda fijar un commit concreto del repositorio en lugar de `main` y verificar la integridad con `manifest.json`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DreamFoundries/cohere-transcribe-2-coreml
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
