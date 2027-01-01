# DictionLabs/tinyasr-mn-engine-coreml

## Resumen

TinyASR Mongolian for Core ML es una conversión no oficial del paquete `mn` de TinyASR (TelegramMessenger/TinyASR) a formato Core ML, publicada por DictionLabs. El modelo realiza reconocimiento automático del habla (ASR) en mongol y está diseñado para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad y Mac) con un peso total de 81 MB en el repositorio.

La conversión expande los pesos originales de 4 bits, almacena el codificador en 8 bits con cómputo en 16 bits y mantiene los otros tres submodelos en coma flotante de 32 bits. No se ha realizado ningún entrenamiento adicional: se trata exclusivamente de una conversión de formato orientada a la inferencia local en el ecosistema Apple, con un clip de verificación (`check.wav`) incluido para validar que el dispositivo ejecuta el modelo correctamente.

Su relevancia radica en que permite ASR en mongol completamente en dispositivo, sin conexión y con un consumo de memoria muy reducido, lo que facilita aplicaciones de dictado y transcripción en dispositivos Apple. El modelo base procede de Telegram y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo ASR tipo encoder-decoder con módulos de predicción y joint (arquitectura TinyASR de Telegram); detalles internos de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | Ventana de audio de 15 s a 16 kHz (el codificador procesa 15 s de audio y emite una fila cada 40 ms) |
| Tipos de cuantización | Codificador en pesos de 8 bits con cómputo en 16 bits; resto de submodelos en float32; origen convertido desde pesos de 4 bits |
| Idiomas soportados | Mongol (`mn`) |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`: Features, Encoder, Prediction, Joint) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TinyASR de Telegram, compuesta por un módulo de extracción de características (`Features.mlmodelc`), un codificador (`Encoder.mlmodelc`) que transforma las características en una secuencia de filas cada 40 ms, y dos módulos de decodificación (`Prediction.mlmodelc` y `Joint.mlmodelc`) que reciben los últimos seis tokens y una fila del codificador para predecir el siguiente token, su probabilidad y el número de frames a saltar. El vocabulario contiene 2.079 tokens, con el token blank en la posición 2079.

La conversión, realizada por DictionLabs, expande los pesos de 4 bits del paquete original `models/mn.tzf.gz` de TelegramMessenger/TinyASR (commit `0b8ad96c02`) y los transforma a Core ML. No hubo entrenamiento ni ajuste fino. Según la model card, los datos de entrenamiento originales provienen principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, de ESPnet). No se incluyen el beam search, la detección de voz ni el acabado de texto del runtime original de Telegram; la decodificación se realiza con lectura greedy y una lógica de ventanas descrita por el autor.

## Capacidades

- Reconocimiento automático del habla en mongol a partir de audio de 16 kHz en mono.
- Procesamiento de clips de hasta 15 s por ventana; para grabaciones más largas, el autor describe un esquema de solapamiento (aproximadamente 9 s de audio nuevo por ventana, con 2 s de margen a ambos lados y corte en zonas silenciosas).
- Decodificación greedy con reglas de avance de frames (un blank avanza al menos un frame; hasta cinco tokens pueden permanecer en un mismo frame).
- Detección implícita de ausencia de habla: en 94 de 95 clips sin voz (silencio, ruido, calle, café, metro) no generó texto.
- Incluye un clip de verificación (`check.wav`, 6,5 s) para comprobar que el dispositivo calcula correctamente el modelo tras la carga.
- No incluye beam search, detección de voz explícita ni postprocesado de texto.
- No dispone de soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado en dispositivo en apps de iOS y macOS: el modelo ocupa 81 MB y se ejecuta en el Neural Engine, por lo que puede integrarse en aplicaciones de notas o mensajería para transcripción local en mongol sin conexión a internet.
- Transcripción de notas de voz cortas: con ventanas de hasta 15 s, encaja en grabaciones de voz de mensajería y notas rápidas, donde la latencia y el consumo de memoria son críticos.
- Subtitulado o indexación de audio en mongol en Mac: el esquema de ventanas con solapamiento permite procesar grabaciones largas (el autor midió 10 grabaciones de 90 s o más) para generar transcripciones aproximadas.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo casi real para usuarios con discapacidad auditiva en dispositivos Apple, aprovechando la ejecución local y la privacidad que implica no enviar audio a la nube.
- Búsqueda sobre archivos de audio: transcripción previa de grabaciones en mongol para habilitar búsqueda por texto en bibliotecas de audio locales.
- Validación de pipelines de conversión Core ML: el clip `check.wav` y su transcripción esperada permiten verificar en la app que el dispositivo ejecuta el modelo correctamente, útil como test de integración tras actualizaciones de iOS o macOS.

## Benchmarks y rendimiento

Resultados medidos por el autor en el Neural Engine de un Mac, con lectura greedy y tasa de palabras erróneas en porcentaje:

| Prueba | Esta conversión | Runtime de Telegram (mismo paquete, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 14,2 % | 14,6 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 15,3 % | 87,3 % |

El autor señala que el runtime de Telegram leyó cada grabación en una sola pieza y sin su detección de voz, mientras que esta conversión procesa las grabaciones largas por ventanas. En 94 de 95 clips sin habla no se generó texto; el restante produjo unas pocas palabras. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,1 GB (81 MB según la model card); el codificador usa pesos de 8 bits con cómputo en 16 bits y el resto de módulos float32. La memoria en ejecución no está detallada.
- GPU/dispositivos recomendados: Neural Engine de dispositivos Apple; el autor solo lo ha probado en un Mac. No se han probado GPU NVIDIA ni otros aceleradores.
- Compatibilidad con GPU de consumo: orientado a hardware Apple; requiere iOS 17 o macOS 14. No hay datos de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Core ML (`.mlmodelc`) en apps de iOS y macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles; solo se reportan tasas de error, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR Mongolian for Core ML (este) | Mongol | Core ML | Apache-2.0 | Hugging Face, conversión no oficial |
| TelegramMessenger/TinyASR (paquete `mn`) | Mongol | Runtime propio de Telegram (4 bits) | Apache-2.0 | Hugging Face, oficial |
| Otros modelos ASR para mongol | no disponible | no disponible | no disponible | no disponible |

En las pruebas del autor, esta conversión obtiene una tasa de error de 14,2 % en FLEURS test frente al 14,6 % del runtime oficial de Telegram, y una diferencia mucho mayor en grabaciones largas (15,3 % frente a 87,3 %), atribuible al esquema de ventanas. No se dispone de datos de otros modelos ASR comparables en mongol en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en un Mac; no se ha verificado en iPhone ni con dictado real.
- Las métricas corresponden a habla leída; en conversación espontánea el número de errores será mayor.
- En 49 grabaciones de más de 11 s se detectaron 14 fragmentos de 8 o más letras consecutivas ausentes, principalmente en las uniones entre ventanas de lectura.
- El empalme de ventanas es delicado: una ventana que empieza a mitad de frase puede no escribir nada hasta la siguiente, por lo que hay que conservar el texto de la ventana anterior tras el punto de corte.
- Conversión no oficial: Telegram no ha revisado ni respaldado este modelo.
- Requiere iOS 17 o macOS 14.
- No incluye beam search, detección de voz ni acabado de texto del runtime original.
- La decodificación es greedy; no se ofrecen modos alternativos.
- Riesgo de alucinación en audio sin habla bajo (1 de 95 clips generó palabras), pero no es nulo.
- Sesgos: no se documentan sesgos específicos en la información disponible; el entrenamiento original usa audio de YouTube (YODAS v3), lo que puede introducir sesgos de dominio y de hablantes.
- Licencia Apache-2.0 permite uso comercial de los pesos; `check.wav` es CC BY 4.0 y requiere atribución.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-mn-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento original (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset del clip de verificación (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
