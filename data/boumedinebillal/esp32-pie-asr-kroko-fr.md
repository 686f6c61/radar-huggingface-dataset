# BoumedineBillal/esp32-pie-asr-kroko-fr

## Resumen

esp32-pie-asr-kroko-fr es un modelo de reconocimiento automatico del habla (ASR) en frances, en modo streaming y de vocabulario abierto, disenado para ejecutarse integramente en un microcontrolador ESP32-P4 sin conexion a la nube ni acelerador neuronal. Lo publica Boumedine Billal como una version cuantizada del modelo comunitario Kroko-ASR de Banafo, comprimida de 71 MB a 26,66 MB mediante cuantizacion mixta de 2 y 4 bits y repaquetado para los kernels SIMD PIE del ESP32-P4.

El modelo mantiene el rendimiento del original con un coste de solo 0,09 puntos de WER: 13,11 % en FLEURS frances (beam search de 4 hipotesis) frente al 13,02 % de Kroko tal cual se publico. Se trata de un transducer Zipformer de 65,7 millones de parametros, con 290 matrices en el encoder (188 de ellas en 4 bits) y activaciones enteras calibradas sobre audio de entrenamiento de FLEURS.

Su relevancia radica en que demuestra ASR neuronal de calidad util en hardware de menos de un dolar de categoria MCU, abriendo la puerta a dispositivos empotrados con privacidad total (el audio nunca sale del dispositivo). El metodo esta descrito en el paper "Streaming Speech Recognition on a Microcontroller: a 65.7M-Parameter Transducer in 2 and 4 Bits on the ESP32-P4".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer Zipformer (encoder-decoder-predictor) |
| Parametros totales | 65,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks; palabras cada 1,28 s) |
| Tipos de cuantizacion | Mixta 2/4 bits en grupos de 128 con escala; activaciones int16 entre productos e int8 en los productos |
| Idiomas soportados | Frances (fr) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | Formato propietario `KRK1` (no cargable en PyTorch ni ONNX Runtime); `config.json` con tamano, CRC-32 y SHA-256 |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer heredado de Kroko-ASR (release sherpa-onnx del 2025-08-06), sin reentrenamiento: la cuantizacion se aplica sobre los pesos ya entrenados. Cada matriz grande del encoder, decoder y predictor se comprime a 2 o 4 bits en grupos de 128 elementos, cada grupo con su propia escala; 188 de las 290 matrices del encoder quedan en 4 bits. Las activaciones se mantienen en enteros: int16 entre productos e int8 dentro de ellos, calibradas sobre el split de entrenamiento de FLEURS frances.

La innovacion clave es el repaquetado de los pesos para los kernels SIMD PIE del ESP32-P4, que ejecutan las multiplicaciones en los dos nucleos RISC-V a 400 MHz. El resultado es un fichero de 26,66 MB que se lee desde una tarjeta microSD al arrancar y se carga en los 32 MB de PSRAM del chip, junto con los 4 MB de estado del motor de inferencia (pieasr). No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento de voz en frances de vocabulario abierto en modo streaming.
- Inferencia on-device completa: no requiere nube ni acelerador neuronal, solo los dos nucleos RISC-V del ESP32-P4.
- Decodificacion con beam search de 4 hipotesis.
- Soporte de frases de activacion (hotwords): la model card indica "coming soon", por lo que no esta disponible en esta version.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Sin capacidades de vision, audio generativo ni texto; solo transcripcion de audio a texto.
- Salida incremental por chunks: las palabras aparecen en pasos de 1,28 s.

## Casos de uso

- Dispositivos de domotica por voz: un ESP32-P4 con microfono, pantalla y microSD puede transcribir comandos en frances sin enviar audio a la nube, con privacidad total y latencia por chunk de 1,28 s.
- Interfaces de voz para electrodomesticos y wearables: el modelo cabe en 26,66 MB y se ejecuta en un MCU de bajo coste, lo que permite integrar ASR en productos sin conectividad.
- Transcripcion de voz en entornos con requisitos de privacidad (sanidad, industria, defensa): al no salir el audio del dispositivo, se elimina el riesgo de filtracion en la nube.
- Subtitulado local en kioscos y paneles informativos: el streaming por chunks permite mostrar texto en una pantalla a medida que se habla.
- Prototipado de asistentes de voz empotrados: el motor pieasr y el firmware son open source, lo que facilita iterar sobre hardware ESP32-P4 sin depender de servicios externos.
- Investigacion en ASR de bajo consumo: sirve como referencia reproducible para estudiar cuantizacion mixta 2/4 bits y kernels SIMD en MCU.
- Accesibilidad en dispositivos portatiles: transcripcion local en frances para personas con dificultades auditivas en entornos sin red.

## Benchmarks y rendimiento

| Modelo | Parametros | Pesos | Plataforma | Streaming | WER FLEURS francais (test) |
|---|---|---|---|---|---|
| esp32-pie-asr-kroko-fr | 65,7 M | 2/4 bits, 26,66 MB | ESP32-P4 (2 x 400 MHz RISC-V) | si | 13,11 % (beam 4) |
| Kroko as released (sherpa-onnx 2.0.3) | 65,7 M | int8, 71 MB | PC | si | 13,02 % (beam 4) |

El WER de 13,11 % lo calcula el autor con el build de PC del motor sobre las 676 clips de FLEURS frances test, con el normalizador de texto basico de Whisper. El dato de Kroko se mide de la misma forma, con 1 s de silencio tras cada clip. La model card no publica datos de velocidad, latencia ni bit-exactitud ("coming soon").

## Requisitos de hardware

- Hardware objetivo: ESP32-P4 de revision de chip v3 (ESP32-P4X) con 32 MB de PSRAM, microfono, pantalla y tarjeta microSD.
- Memoria: los 26,66 MB de pesos y los 4 MB de estado del motor residen en la PSRAM de 32 MB; los pesos se leen de la microSD al arrancar.
- No cabe en GPU consumer ni en otros MCU: el fichero `KRK1` solo lo carga el motor pieasr, no PyTorch ni ONNX Runtime.
- Despliegue: exclusivamente mediante el firmware y motor open source github.com/BoumedineBillal/esp32-pie-asr; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: las palabras aparecen en pasos de 1,28 s; velocidad y latencia detalladas no disponibles ("coming soon").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esp32-pie-asr-kroko-fr | 65,7 M | streaming, chunks de 1,28 s | 13,11 % WER FLEURS fr | CC-BY-SA 4.0 | Hugging Face, motor open source |
| Kroko-ASR (Banafo) | 65,7 M | streaming | 13,02 % WER FLEURS fr | CC-BY-SA | Hugging Face, sherpa-onnx |
| Otros modelos ASR frances | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica explicitamente "coming soon" en la fila de otros modelos comparables, por lo que no se dispone de mas alternativas documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo frances: no soporta otros idiomas.
- El WER de 13,11 % se mide sobre habla leida (FLEURS); ruido, distancia al microfono y acentos lo empeoran.
- Las palabras aparecen en pasos de 1,28 s, lo que limita la sensacion de tiempo real en dialogos rapidos.
- Requiere ESP32-P4 revision v3 con PIE SIMD y 32 MB de PSRAM; no funciona en otras variantes del chip.
- El formato `KRK1` es propietario del motor pieasr: no se puede cargar en PyTorch ni en ONNX Runtime.
- Licencia CC-BY-SA 4.0: permite uso comercial pero obliga a compartir derivados bajo la misma licencia y a atribuir a Banafo y a Boumedine Billal.
- Riesgo de alucinacion y errores de transcripcion en audio degradado, propio de los modelos ASR; no se documentan sesgos especificos.
- Funcionalidades de hotwords, velocidad, latencia y bit-exactitud aun no publicadas ("coming soon").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoumedineBillal/esp32-pie-asr-kroko-fr
- Modelo base Kroko-ASR: https://huggingface.co/Banafo/Kroko-ASR
- Version inglesa: https://huggingface.co/BoumedineBillal/esp32-pie-asr-kroko-en
- Paper: https://huggingface.co/papers/2610.38739
- Motor y firmware: https://github.com/BoumedineBillal/esp32-pie-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- GitHub del autor: https://github.com/BoumedineBillal
- Hugging Face del autor: https://huggingface.co/BoumedineBillal
