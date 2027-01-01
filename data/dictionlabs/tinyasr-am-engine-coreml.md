# DictionLabs/tinyasr-am-engine-coreml

## Resumen

DictionLabs/tinyasr-am-engine-coreml es una conversión no oficial a Core ML del paquete amaranico (am) de TinyASR, el modelo de reconocimiento automático del habla de Telegram. Lo publica DictionLabs como un paquete ligero de 81 MB pensado para dictado y transcripción en Amárico en iPhone, iPad y Mac, ejecutándose a través del Neural Engine de Apple. El modelo base es TelegramMessenger/TinyASR y no cuenta con aval ni revisión por parte de Telegram. El pack original de 4 bits de TinyASR se ha expandido, convertido a Core ML y ajustado para el Neural Engine del Mac. Se distribuye bajo licencia Apache 2.0 tanto el modelo como el código de conversión de la ficha, con un único archivo de audio de control bajo CC BY 4.0. La arquitectura concreta del modelo base no se detalla en la información proporcionada; por el formato de archivos (Features, Encoder, Prediction, Joint) y el flujo descrito, se corresponde con un reconocedor de voz de tipo encoder-joint (wav2vec/transducer o RNN-T), con ventanas de 15 segundos y 2.079 tokens de vocabulario más uno de blank.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de voz encoder + joint (formato transducer/RNN-T, segun los cuatro submodelos: Features, Encoder, Prediction, Joint) |
| Parametros totales | Bien no disponible en detalle; paquete de 81 MB (4 bits expandido, encoder en 8 bits, resto en 32 bits float) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de hasta 15 s de audio a 16 kHz; en grabaciones largas, unos 9 s de audio nuevo por ventana con 2 s de solape |
| Tipos de cuantizacion | Peso de encoder en 8 bits (computo en 16 bits); Prediction y Joint en 32 bits float; conversión desde el pack de 4 bits de TinyASR |
| Idiomas soportados | Amárico (am) únicamente |
| Licencia | Apache 2.0 para el modelo; check.wav bajo CC BY 4.0 |
| Formato de pesos | Core ML (.mlmodelc: Features, Encoder, Prediction, Joint) + vocab.json (2.079 tokens, blank = 2079) |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. Se parte del pack de 4 bits de TinyASR (`models/am.tzf.gz`) de TelegramMessenger/TinyASR, se expanden los pesos, se convierten a Core ML y se almacenan los pesos del encoder en 8 bits con cómputo en 16 bits, mientras que Prediction y Joint permanecen en 32 bits float. La inferencia se apoya en el Neural Engine para el encoder; Features, Prediction y Joint se ejecutan en el procesador. No se ha realizado entrenamiento ni fine-tuning en esta conversión. Tambien quedan fuera las piezas de Telegram como la búsqueda por haz (beam search), la detección de voz y el cierre de texto; el paquete adopta una lectura voraz (greedy) con una lógica de avance de frames propia.

El conjunto de datos de entrenamiento del modelo original es, según la ficha de Telegram, principalmente YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). El clip de comprobación `check.wav` está extraído del conjunto de test de FLEURS en Amárico (Google, CC BY 4.0, frase 1808, `12582596299323967180.wav`), almacenado como WAV mono a 16 kHz con 16 bits y sin recortes.

## Capacidades

- Reconocimiento automático del habla en amárico a partir de audio a 16 kHz.
- Transcripción en ventanas de hasta 15 s; en grabaciones más largas, procesado por tramos de unos 9 s de audio nuevo con 2 s de solape a ambos lados, cortando en puntos silenciosos.
- Regla de decodificación voraz propia: el blank avanza al menos un frame; hasta cinco tokens pueden quedarse en un mismo frame; un último token que dure hasta el final cuenta.
- Detección de silencio/ruido de forma implícita: no emite texto en 91 de 95 clips sin voz.
- Archivo `check.wav` y su transcripción para verificar en el dispositivo que el cómputo es correcto tras cargar el modelo.
- Sin soporte de tool calling, agentes, visión, razonamiento multi-paso ni capacidades multilingües: solo amárico.
- La ficha no menciona etiquetas speciales ni modo de pensamiento.

## Casos de uso

- Dictado en iPhone, iPad o Mac: una app de escritorio puede integrar el modelo para transcribir notas de voz del usuario en amárico suficientemente cortas (hasta 15 s por ventana) con la ventaja de ejecutarse en local con el Neural Engine, sin conexión.
- Verificación de despliegue en producción: incluir `check.wav` y su transcripción conocida en un test automático que se ejecuta al cargar la app para detectar que la conversión Core ML se comporta igual en el dispositivo del usuario.
- Transcripción de clips cortos de YouTube o grabaciones de voz en amárico: utilizable para crear subtítulos o transcripciones auxiliares si las grabaciones son breves y se cortan manualmente en tramos de 15 s.
- Aplicaciones de accesibilidad: integración en herramientas de voz a texto en amárico para usuarios en Mac o iOS 17+/macOS 14+ con hardware Apple.
- Transcripción de material de enseñanza: clips de lectura y ejercicios en amárico para alumnos de lengua, dado que el modelo está medido con habla leída (19,0 % de palabras erróneas en FLEURS).
- Prototipado de pipelines de transcripción para investigación en ASR de bajo recurso en amárico: evaluación rápida con datos públicos como FLEURS sin necesidad de servidores ni GPU externas.
- Aplicación de grabación de notas largas por tramos: el propio esquema de ventanas del modelo permite emitir transcripción incremental con cortes en silencios, útil en apps que graban reuniones o entrevistas cortas en amárico.

## Benchmarks y rendimiento

Métricas publicadas en la ficha, medida como porcentaje de palabras erróneas (WER) con lectura voraz en el Neural Engine de un Mac, comparando esta conversión con el runtime de Telegram sobre el mismo pack:

| Evaluación | Esta conversión (Core ML) | Runtime de Telegram (greedy) |
|---|---|---|
| FLEURS test, 100 clips | 19,0 % | 18,6 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 19,8 % | 25,8 % |

Además: el modelo no emitió texto para 91 de 95 clips sin habla (silencio, ruido, calle, voces de cafetería, metro); los otros 4 produjeron unas pocas palabras. En 57 grabaciones de más de 11 s se detectaron 2 fragmentos perdidos de 8 o más letras consecutivas, la mayoría en las juntas entre ventanas. El runtime de Telegram se ejecutó sobre cada grabación de una sola pieza y sin detección de voz; esta conversión lo hace por ventanas.

## Requisitos de hardware

- Probado únicamente en un Mac con Neural Engine; no se ha probado en iPhone ni con dictado real.
- Requiere iOS 17 o macOS 14 o superior.
- VRAM estimada: no aplica como VRAM clásica; el paquete ocupa 81 MB en disco y se ejecuta con el Neural Engine (encoder) y la CPU (resto de submodelos). No se proporcionan cifras de memoria en tiempo de ejecución.
- GPU recomendadas: hardware Apple con Neural Engine (equipos Mac con chip Apple Silicon) por la orientación de Core ML; no se indican requisitos alternativos.
- Despliegue: paquete Core ML (.mlmodelc) integrado en aplicaciones iOS/macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo Core ML de ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa con alternativas de la misma categoría. La ficha solo ofrece comparación interna frente al runtime original del mismo pack de TinyASR, con los resultados de la sección de benchmarks. No se indican modelos comparables de ASR en amárico.

## Limitaciones y advertencias

- Conversión no oficial: Telegram no ha revisado ni respaldado esta versión.
- Probado solo en Mac; el comportamiento en iPhone/iPad y con dictado real no está verificado.
- Los resultados de WER se refieren a habla leída; la conversación libre dará más errores.
- Riesgo de omisiones en las ventanas: en 57 grabaciones de más de 11 s se perdieron 2 secuencias de 8 o más letras, sobre todo en las juntas; al integrar tramos, hay que tener cuidado con las ventanas que empiezan a mitad de frase.
- El modelo no incluye búsqueda por haz, detección de voz ni cierre de texto, que sí tenía el runtime de Telegram; esto puede afectar a la calidad en grabaciones reales.
- Sin soporte multilingüe: solo amárico.
- Requiere iOS 17 o macOS 14.
- Licencia Apache 2.0 para el modelo, pero el clip de comprobación `check.wav` está bajo CC BY 4.0 y los datos de entrenamiento de origen (YODAS v3) bajo CC BY 3.0: conviene mantener la atribución correspondiente en cualquier redistribución derivada.
- No hay datos sobre sesgos demográficos ni idiolectales.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/tinyasr-am-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Conjunto de datos YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Conjunto de datos FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
