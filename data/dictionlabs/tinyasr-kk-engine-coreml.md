# DictionLabs/tinyasr-kk-engine-coreml

## Resumen
TinyASR Kazakh para Core ML es una conversión propia de DictionLabs del pack `kk-ky` de TinyASR, el modelo de reconocimiento automático del habla de Telegram, empaquetado para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad y Mac). El artefacto pesa 85 MB e incluye cuatro modelos Core ML (`Features`, `Encoder`, `Prediction` y `Joint`), un vocabulario de 3.103 tokens y un clip de verificación (`check.wav`) para comprobar que el dispositivo ejecuta correctamente la inferencia tras la carga. La conversión expande los pesos de 4 bits originales a Core ML, almacenando el encoder en 8 bits con cómputo de 16 bits y el resto en coma flotante de 32 bits, sin ningún entrenamiento adicional.

Resuelve el problema de ofrecer transcripción local de kazajo (y potencialmente kirguís, aunque solo el kazajo fue medido por los autores) en dispositivos Apple sin depender de la nube ni del runtime de Telegram. Es relevante porque demuestra que un modelo tipo transducer de pequeño tamaño puede ejecutarse íntegramente en el Neural Engine con latencia de dispositivo y sin conexión, con métricas publicadas sobre FLEURS y Common Voice 17, y porque integra una pieza de verificación reproducible para validar la conversión en el hardware destino.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (con encoder, predictor/`Prediction` y joint network) convertido a Core ML |
| Parametros totales | no disponible (artefacto de 85 MB; encoder con pesos en 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s; streaming con aproximadamente 9 s de audio nuevo por iteración y 2 s de solapamiento a cada lado |
| Tipos de cuantizacion | Pesos originales de 4 bits expandidos; encoder almacenado en 8 bits con cómputo de 16 bits; otros tres modelos en coma flotante de 32 bits |
| Idiomas soportados | Kazajo (`kk`); el pack contiene kazajo y kirguís, pero solo el kazajo fue evaluado en este repositorio |
| Licencia | Apache 2.0 (los pesos); `check.wav` es CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del `kk-ky` pack de `TelegramMessenger/TinyASR`, un sistema de reconocimiento del habla del tipo transducer (RNN-T) compuesto por cuatro módulos: `Features.mlmodelc`, que convierte hasta 15 s de audio a 16 kHz en características; `Encoder.mlmodelc`, que produce una fila de representación por cada 40 ms de audio y se ejecuta en el Neural Engine con pesos de 8 bits y cómputo de 16 bits; `Prediction.mlmodelc` y `Joint.mlmodelc`, que reciben las últimas seis tokens y una fila del encoder y devuelven la siguiente token, su probabilidad y los frames a saltar. El vocabulario contiene 3.103 tokens, con la token de blank en la posición 3103. El encoder toma el idioma como número (`language`); el valor 0 corresponde a kazajo.

La conversión realizada por DictionLabs consistió en expandir los pesos de 4 bits, convertir los módulos a Core ML y reasignar precisiones (8 bits para el encoder, 32 bits para el resto), sin entrenamiento ni ajuste fino. No se incluyen la búsqueda por haces (*beam search*), la detección de voz ni el acabado de texto del runtime original de Telegram. Según la model card, los datos de entrenamiento provienen principalmente de YODAS v3 de ESPnet (corpus de audio de YouTube con licencia Creative Commons); no se especifica el número de tokens, la composición exacta del dataset ni si se usaron técnicas de alineamiento por preferencias (RLHF/DPO).

## Capacidades
- Reconocimiento automático del habla en kazajo para audio de hasta 15 s por ventana, con lectura greedy implementada por los autores.
- Procesamiento por streaming de grabaciones largas mediante ventanas solapadas de aproximadamente 9 s con 2 s de contexto adicional a cada lado.
- Inferencia local en el Neural Engine de Apple (iPhone, iPad y Mac) sin conexión a red.
- Extracción de características de audio y tokenización integradas en el propio paquete Core ML.
- Detección de silencio implícita: en la evaluación se obtuvieron 94 de 95 clips sin habla (silencio, ruido, calle, cafetería, metro) sin transcripción.
- Soporte multilingüe limitado: el encoder acepta el parámetro de idioma (0 = kazajo), aunque el kirguís no fue medido.
- Verificación de integridad mediante el clip `check.wav`, con transcripción de referencia conocida.
- No incluye detección de voz, *beam search* ni acabado de texto.

## Casos de uso
- Dictado *offline* en aplicaciones de notas para iPhone, iPad y Mac: el modelo transcribe voz en kazajo localmente gracias a su ventana de 15 s y al streaming con solapamiento, sin enviar audio a servidores.
- Subtitulado de grabaciones de voz en kazajo: el procesamiento por streaming con el solapamiento indicado (9 s nuevos y 2 s de contexto a cada lado) permite cubrir audios largos con latencia de dispositivo.
- Asistentes de voz embebidos: al ejecutarse en el Neural Engine y no requerir red, encaja en apps nativas Apple con requisitos de privacidad y ahorro energético.
- Herramientas de accesibilidad para hablantes de kazajo: transcripción en tiempo casi real de conversaciones o clases grabadas en dispositivos Apple.
- Traducción y búsqueda sobre audio archivado: la transcripción previa con TinyASR permite después indexar o traducir ficheros de audio en kazajo mediante pipelines de texto separados.
- Validación de conversiones y despliegues: el clip `check.wav` y su transcripción de referencia permiten que la app compruebe al arrancar que el dispositivo computa el modelo correctamente.
- Transcripción de audios cortos en aplicaciones de mensajería: clips de menos de 15 s son el caso natural de la ventana del modelo, con la salvedad de las limitaciones en sentencias muy cortas.

## Benchmarks y rendimiento
Métricas medidas por los autores en el Neural Engine de un Mac, con lectura greedy y tasa de palabras incorrectas en porcentaje:

| Conjunto de prueba | Esta conversión | Runtime de Telegram (mismo pack, greedy) |
|---|---|---|
| FLEURS test, 100 clips | 9,8 | 8,7 |
| Common Voice 17 test, 100 clips | 21,5 | 22,1 |
| Common Voice, 12 grabaciones de un mismo hablante, ~90 s | 13,4 | 37,5 |
| FLEURS, 10 grabaciones de ~90 s | 9,7 | 50,8 |

Además, 94 de 95 clips sin habla no generaron texto y 1 produjo algunas palabras.

## Requisitos de hardware
- Ejecución en Neural Engine de Apple; el artefacto total ocupa 85 MB (tamaño del repositorio: 0,1 GB).
- Requisitos de sistema: iOS 17 o superior, o macOS 14 o superior.
- Solo probado en Mac; no se ha probado en iPhone ni con dictado real.
- No se dispone de estimaciones de VRAM ni de requisitos equivalentes para GPU de NVIDIA u otras plataformas; el formato Core ML no es portable directamente a vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni de throughput; la model card solo indica que los resultados se han medido en el Neural Engine de un Mac.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento (kazajo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Kazakh Core ML (este) | no disponible (85 MB) | 15 s por ventana, streaming solapado | FLEURS 100 clips: 9,8 % WER; CV17: 21,5 % WER | Apache 2.0 | Hugging Face, Core ML |
| TelegramMessenger/TinyASR (`kk-ky`) | no disponible | no disponible | FLEURS 100 clips: 8,7 % WER (runtime de Telegram); CV17: 22,1 % WER | Apache 2.0 | Hugging Face |
| Otros modelos ASR para kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

Los únicos datos comparables disponibles corresponden al propio pack original de Telegram, que obtiene mejor WER en clips cortos de FLEURS (8,7 % frente a 9,8 %) pero mucho peor en grabaciones largas (50,8 % frente a 9,7 % en FLEURS de ~90 s), lo que refleja el trabajo de streaming y solapamiento añadido por la conversión Core ML.

## Limitaciones y advertencias
- Solo se ha probado en un Mac; no hay resultados en iPhone, iPad ni con dictado real.
- Las métricas corresponden a habla leída; la conversación libre producirá más errores.
- En sentencias claras y cortas a veces el modelo no devuelve texto: 6 de 100 clips de Common Voice, aunque el runtime de Telegram da vacío en el mismo número.
- En grabaciones de más de 11 s puede omitir palabras en las costuras entre ventanas (hasta media frase); se detectaron 11 casos en 106 grabaciones. El empalme de ventanas requiere cuidado manual.
- La detección de voz, el *beam search* y el acabado de texto de Telegram no están incluidos; el bucle de lectura greedy debe implementarlo la aplicación.
- El pack contiene kazajo y kirguís, pero solo el kazajo fue medido; no hay garantías de calidad para kirguís.
- Es una conversión no oficial de DictionLabs, no revisada ni respaldada por Telegram.
- Requiere iOS 17 o macOS 14.
- No se dispone de información sobre sesgos ni sobre riesgos de alucinación más allá de los errores de transcripción observados.
- El fichero `check.wav` tiene licencia CC BY 4.0, distinta de la Apache 2.0 del modelo.

## Enlaces
- [Hugging Face: DictionLabs/tinyasr-kk-engine-coreml](https://huggingface.co/DictionLabs/tinyasr-kk-engine-coreml)
- [Modelo base: TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Dataset YODAS v3 (ESPnet)](https://huggingface.co/datasets/espnet/yodas3)
- [Dataset FLEURS (Google)](https://huggingface.co/datasets/google/fleurs)
- [Licencia CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
