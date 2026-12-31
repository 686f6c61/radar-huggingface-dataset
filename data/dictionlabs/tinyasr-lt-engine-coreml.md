# DictionLabs/tinyasr-lt-engine-coreml

## Resumen

TinyASR Lithuanian for Core ML es una conversión a Core ML del paquete lingüístico `lt-lv` del modelo de reconocimiento automático del habla TinyASR, publicado originalmente por Telegram. La conversión la ha realizado DictionLabs, que no es un lanzamiento oficial y no cuenta con el respaldo de Telegram. El objetivo es ejecutar reconocimiento de voz en lituano de forma local en iPhone, iPad y Mac aprovechando el Neural Engine del chip Apple, con un peso total de 81 MB.

El modelo parte de los pesos de 4 bits del paquete `lt-lv.tzf.gz` de `TelegramMessenger/TinyASR` y los convierte al formato nativo de Apple: el encoder almacena pesos en 8 bits con cómputo en 16 bits, mientras que los otros tres modelos (`Features`, `Prediction` y `Joint`) operan en coma flotante de 32 bits. No se ha realizado ningún entrenamiento adicional, solo la conversión y expansión de los pesos cuantizados.

Es relevante ahora porque demuestra una ruta viable para desplegar reconocimiento de voz de bajo consumo en dispositivos Apple sin depender de servicios en la nube, con resultados medidos en un Mac que igualan o superan al runtime original de Telegram en grabaciones largas (9,0 % frente a 58,5 % de palabras erróneas en Common Voice, y 13,7 % frente a 43,7 % en FLEURS). El modelo incluye además un clip de verificación (`check.wav`) para comprobar que el dispositivo ejecuta correctamente el cálculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transducer (CTC/RNN-T) con modulos Features, Encoder, Prediction y Joint; arquitectura base TinyASR |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 15 s por inferencia (16 kHz mono); procesamiento incremental de ~9 s solapados para grabaciones largas |
| Tipos de cuantizacion | Encoder en pesos de 8 bits con computo en 16 bits; Features, Prediction y Joint en float32; origen en 4 bits expandidos |
| Idiomas soportados | Lituano (codigo de idioma 0 en el encoder); lituano y leton en el paquete `lt-lv`, pero solo se ha medido lituano |
| Licencia | Apache-2.0 (el clip `check.wav` es CC BY 4.0) |
| Formato de pesos | Core ML (`Features.mlmodelc`, `Encoder.mlmodelc`, `Prediction.mlmodelc`, `Joint.mlmodelc`), `vocab.json` con 2.079 tokens (blank en 2079) |

## Arquitectura y entrenamiento

El modelo deriva de TinyASR de Telegram y se distribuye como un transducer de reconocimiento del habla. La conversión separa la inferencia en cuatro modelos Core ML: `Features.mlmodelc` transforma 15 s de audio a 16 kHz en características, `Encoder.mlmodelc` convierte esas características en una fila de salida cada 40 ms (con pesos de 8 bits pensados para el Neural Engine), y `Prediction.mlmodelc` y `Joint.mlmodelc` generan el siguiente token, su probabilidad y los frames a saltar. El decodificador incluido es greedy: un blank avanza al menos un frame, hasta cinco tokens pueden permanecer en el mismo frame antes de avanzar uno, y el último token que persiste más allá del final cuenta. No se incluyen la búsqueda por haz (beam search), la detección de voz ni el postprocesado de texto de Telegram.

Los datos de entrenamiento originales, según Telegram, proceden principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons de ESPnet, bajo CC BY 3.0). Esta conversión no ha realizado ningún entrenamiento: solo expande los pesos de 4 bits, convierte a Core ML y ajusta la precisión del encoder a 8 bits. El decodificado debe encadenarse con un bucle de lectura propio y solapamiento controlado: aproximadamente 9 s de audio nuevo por ventana, corte en un punto silencioso y 2 s de margen en ambos lados.

## Capacidades

- Reconocimiento automático del habla en lituano sobre audio de 16 kHz mono.
- Procesamiento de audio de hasta 15 s por ventana, con bucle de lectura incremental para grabaciones más largas.
- Detección de habla implícita mediante `check.wav` para verificar que el dispositivo calcula correctamente el modelo.
- Ejecución local en Neural Engine de Apple (macOS 14 o iOS 17 o superiores), sin dependencia de red.
- Vocabulario de 2.079 tokens, con detección de silencio y ruido: no emite texto en 84 de 95 clips sin voz.
- Capacidad limitada al idioma lituano; el encoder acepta el código de idioma como número (lituano = 0), pero solo se midió lituano en este repositorio.
- No soporta tool calling, agentes ni multimodalidad: es un modelo únicamente de transcripción de voz a texto.

## Casos de uso

- Dictado local en macOS e iOS: dictado de notas y mensajes en lituano usando el Neural Engine, sin enviar audio a servidores, aprovechando el bajo tamaño (81 MB) y las ventanas de 15 s.
- Transcripción de grabaciones de reuniones: el bucle de lectura con ~9 s de solapamiento permitiría transcribir audios de varios minutos en local, con la advertencia de omitir alguna palabra en las costuras entre ventanas.
- Subtitulado de contenido audiovisual lituano: procesado por lotes de clips de 15 s o menos, adecuado para material pregrabado y no para tiempo real estricto hasta validar la latencia en iPhone.
- Aplicaciones de accesibilidad: integración como motor de voz a texto integrado en apps para iPhone/iPad dirigidas a usuarios lituanoparlantes, con verificación de integridad mediante `check.wav` al arranque.
- Procesamiento de voz en entornos sin conectividad: transcripción de entrevistas o notas de campo en zonas sin red, tirando de la eficiencia del Neural Engine.
- Verificación de despliegue en pipelines: el clip `check.wav` (7,4 s, frase conocida) permite comprobar en cada build que la conversión Core ML produce la transcripción correcta en el dispositivo.

## Benchmarks y rendimiento

Resultados medidos en Neural Engine de un Mac, porcentaje de palabras erróneas con lectura greedy:

| Conjunto de prueba | Este build (Core ML) | Runtime de Telegram, mismo paquete |
|---|---|---|
| FLEURS test, 100 clips | 12,6 % | 12,4 % |
| Common Voice 17 test, 100 clips | 9,7 % | 10,2 % |
| Common Voice, 12 grabaciones de ~90 s (un hablante cada una) | 9,0 % | 58,5 % |
| FLEURS, 10 grabaciones de ~90 s | 13,7 % | 43,7 % |

Sin voz (silencio, ruido, calle, voces de cafetería, metro): 84 de 95 clips sin texto; los 11 restantes produjeron unas pocas palabras.

## Requisitos de hardware

- VRAM/RAM estimada: tamaño total del repositorio de 0,1 GB (81 MB de modelos); el encoder en 8 bits con cómputo en 16 bits lo hace apto para dispositivos con poca memoria unificada.
- GPU recomendadas: Neural Engine de Apple Silicon (Mac con chip Apple); el encoder está optimizado para el Neural Engine según la model card.
- Cabida en hardware de consumo: sí, en equipos Apple con iOS 17 o macOS 14; no se recomienda asumirlo en GPU discretas de PC sin reconversión.
- Opciones de despliegue: Core ML en aplicaciones nativas de Apple; el paquete original de Telegram puede ejecutarse con su runtime propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI por no aplicarse a este formato.
- Latencia y throughput: no disponible; solo se reporta precisión de transcripción, no velocidad en tiempo real.

## Comparativa con modelos similares

No se han proporcionado comparativas con otros modelos en la información disponible; la tabla siguiente recoge lo que sí está documentado.

| Modelo | Formato | Languages | Licencia | Estado |
|---|---|---|---|---|
| TinyASR `lt-lv` (Telegram) | Paquete `tzf.gz` propio | Lituano y leton | Apache-2.0 | Original |
| Este build (DictionLabs) | Core ML (`mlmodelc`) | Lituano (medido) | Apache-2.0 | Conversión no oficial |

## Limitaciones y advertencias

- Solo probado en un Mac; no se ha ensayado en iPhone ni con dictado real.
- Los números corresponden a habla leída; la conversación espontánea producirá más errores.
- La mayoría de números y años se escriben como palabras, no como dígitos.
- En grabaciones superiores a 11 s puede omitir algunas palabras en las costuras entre ventanas: 3 casos en 54 grabaciones.
- Requiere iOS 17 o macOS 14.
- No es un lanzamiento oficial de Telegram y no cuenta con su respaldo.
- Riesgo de alucinación bajo pero presente: en clips sin voz, 11 de 95 generaron algunas palabras.
- Solo se midió lituano; no hay datos de rendimiento en leton aunque el paquete lo contenga.
- La licencia del modelo es Apache-2.0, pero el clip `check.wav` es CC BY 4.0 y los datos de entrenamiento originales derivan de YODAS v3 (CC BY 3.0), por lo que conviene citar atribuciones en productos comerciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DictionLabs/tinyasr-lt-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
