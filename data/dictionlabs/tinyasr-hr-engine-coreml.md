# DictionLabs/tinyasr-hr-engine-coreml

## Resumen

TinyASR Croatian for Core ML es una conversión no oficial de un paquete multilingüe de reconocimiento automático del habla de Telegram, empaquetada por DictionLabs para ejecutarse en el Neural Engine de dispositivos Apple bajo Core ML. El modelo base es `TelegramMessenger/TinyASR`, en su pack `bg-sr-hr-bs-sl-mk` (búlgaro, serbio, croata, bosnio, esloveno y macedonio), y permite fijar el idioma mediante un parámetro numérico: el croata corresponde al índice 3. El repositorio pesa aproximadamente 0,1 GB (81 MB según la model card), está licenciado bajo Apache-2.0 y solo proporciona datos medidos para el croata. La motivación práctica es llevar ASR ligero a aplicaciones nativas en iPhone, iPad y Mac sin depender de servicios en la nube. La arquitectura subyacente de TinyASR no se detalla en la model card; lo que sí se describe es el flujo de inferencia (extractor de features, encoder, predictor y joint) y la estrategia de ventana de hasta 15 s con solapamiento para audio más largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo Core ML de ASR con `Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc` y `Joint.mlmodelc`; el tipo exacto de red no se detalla en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje: ventana de audio de 15 s; para grabaciones largas, aproximadamente 9 s de audio nuevo por ventana, con 2 s de solape a ambos lados |
| Tipos de cuantizacion | Pesos de encoder en 8 bits (cómputo en 16 bits); predictor y joint en 32 bits; el pack original de TinyASR era de 4 bits |
| Idiomas soportados | Croata (`hr`, medido) y, en el pack origen, búlgaro, serbio en dos alfabetos, bosnio, esloveno y macedonio (no evaluados en este repositorio) |
| Licencia | Apache-2.0 (los archivos del modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`) |

## Arquitectura y entrenamiento

La model card define una tubería de inferencia compuesta por cuatro submodelos Core ML: `Features.mlmodelc` convierte hasta 15 s de audio a 16 kHz en features; `Encoder.mlmodelc` transforma esas features en una fila por cada 40 ms con pesos en 8 bits y cómputo en 16 bits; y `Prediction.mlmodelc` junto con `Joint.mlmodelc` generan el siguiente token, su probabilidad y el número de frames a saltar a partir de los últimos seis tokens y una fila. El vocabulario contiene 2 079 tokens, con el token blank en el índice 2079. La conversión no realizó entrenamiento: expandió los pesos de 4 bits del pack `models/bg-sr-hr-bs-sl-mk.tzf.gz`, convirtió el modelo a Core ML y dejó fuera el beam search, la detección de voz y el posprocesado de texto de Telegram.

Los datos de entrenamiento corresponden al modelo base: Telegram indica que se nutre principalmente de YODAS v3 de ESPnet (corpus de audio de YouTube con licencias Creative Commons, CC BY 3.0). No se documenta composición detallada, número de tokens audio, ni si hubo etapas de RLHF o DPO. En este repositorio, la decodificación es greedy, con un bucle de lectura que avanza al menos un frame cuando aparece blank, permite hasta cinco tokens en un mismo frame y cuenta un último token que se prolonga más allá del final.

## Capacidades

- Transcripción de voz a texto en croata por lotes de hasta 15 s.
- Segmentación automática de grabaciones largas en ventanas de aproximadamente 9 s con 2 s de solape, cortando en puntos silenciosos.
- Detección del idioma dentro del pack original mediante un parámetro numérico (`language = 3` para croata).
- Ejecución local en dispositivos Apple mediante Core ML y el Neural Engine.
- Verificación de integridad del dispositivo con `check.wav` y la transcripción esperada.
- No incluye detección de actividad de voz, beam search ni normalización de texto.
- No soporta tool calling, agentes, visión, ni razonamiento multi-paso.

## Casos de uso

- Dictado en aplicaciones nativas de iOS y macOS: integrar los cuatro `.mlmodelc` en una app Swift permite transcribir hasta 15 s por turno sin enviar audio a servidores externos, adecuado por su tamaño de 81 MB y su ejecución en el Neural Engine.
- Notas de voz en el área de salud o administración pública: transcribir mensajes pregrabados cortos en croata con dependencia mínima de red, aunque conviene añadir un detector de voz previo por las falsas transcripciones en segmentos sin habla.
- Transcripción de audio de reuniones o entrevistas largas en Mac: la estrategia de ventaneo de 9 s con 2 s de solape permite procesar archivos de varias horas por partes, a costa de pérdidas documentadas en las uniones de ventanas.
- Prototipos de accesibilidad en iPad: dictado local de comandos o notas breves para usuarios con movilidad reducida, sin enviar audio fuera del dispositivo.
- Sistemas de búsqueda sobre archivos de audio personales: indexación local en macOS de grabaciones cortas en croata para consulta posterior, aprovechando el tamaño reducido y la licencia permisiva.
- Evaluación de ASR local frente a servicios en la nube: uso del archivo `check.wav` y la transcripción de referencia para validar la corrección numérica del dispositivo antes de desplegar una app.
- Filtrado de falsos positivos en entornos ruidosos: combinar el modelo con un detector de voz propio, dado que en la prueba del autor 66 de 95 clips sin habla produjeron texto espurio.

## Benchmarks y rendimiento

Los únicos datos medidos corresponden al croata en el Neural Engine de un Mac, con decodificación greedy y tasa de palabras erróneas en porcentaje:

| Prueba | Este build | Runtime de Telegram, mismo pack, greedy |
|---|---|---|
| FLEURS test, 100 clips | 8,2 % WER | 8,3 % WER |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 9,4 % WER | 13,5 % WER |
| Clips sin habla (95 clips: silencio, ruido, calle, café, metro) | Sin texto en 29 de 95; los otros 66 generaron algunas palabras | No disponible |

No se han publicado resultados de benchmarks en la información disponible para otros idiomas del pack ni para conjuntos como Common Voice o MLS.

## Requisitos de hardware

- Ejecución diseñada para el Neural Engine en Apple Silicon y dispositivos iOS/iPadOS.
- Requiere iOS 17 o macOS 14 como mínimo.
- Tamaño del paquete de pesos: 81 MB.
- No se ha probado en iPhone; las mediciones son sobre Mac.
- Opciones de despliegue: Core ML en apps nativas (Swift). No consta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Ventana de audio | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-hr-engine-coreml | no disponible | 15 s | Apache-2.0 | Core ML (Apple) | 8,2 % WER en FLEURS croata según medición propia; sin detección de voz |
| TelegramMessenger/TinyASR (pack bg-sr-hr-bs-sl-mk) | no disponible | no disponible | Apache-2.0 | Runtime propio de Telegram | 8,3 % WER FLEURS croata con greedy; 13,5 % en grabaciones largas según la model card |
| Whisper small de OpenAI | 244 M (dato de referencia externo, no incluido en la model card) | 30 s | MIT (dato externo) | Múltiples (Core ML, ONNX, etc.) | no disponible en las mediciones del autor |

## Limitaciones y advertencias

- Solo se ha probado en Mac; no hay pruebas publicadas en iPhone ni con dictado real.
- Las métricas provienen de habla leída; en conversación espontánea el WER será mayor.
- En 45 grabaciones de más de 11 s se perdieron 8 fragmentos de 8 o más letras consecutivas, la mayoría en las uniones entre ventanas.
- Genera texto incorrecto sobre audio sin voz: 66 de 95 clips sin habla produjeron frases, frecuentemente «Hvala.». Es imprescindible anteponer un detector de actividad de voz.
- No incluye beam search, detección de voz ni posprocesado de texto de Telegram, lo que reduce calidad frente al pipeline original completo.
- Solo el croata está validado; el resto de idiomas del pack no se midió.
- Es una conversión no oficial: Telegram no ha revisado ni respaldado este paquete.
- Se requiere iOS 17 o macOS 14.
- Licencia Apache-2.0 permisiva para uso comercial, salvo el archivo `check.wav`, que es CC BY 4.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-hr-engine-coreml
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3 de ESPnet: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS de Google: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
