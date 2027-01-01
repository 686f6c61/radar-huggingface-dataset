# DictionLabs/tinyasr-te-engine-coreml

## Resumen
DictionLabs/tinyasr-te-engine-coreml es una conversión no oficial a Core ML del paquete `ta-te-kn-ml` de TinyASR, el modelo de reconocimiento automático del habla de Telegram, especializado en télugu (código de idioma `te`). Se distribuye como un paquete de unos 89 MB con cuatro submodelos (`Features`, `Encoder`, `Prediction` y `Joint`) más un vocabulario de 4.127 tokens, pensado para ejecutarse en el Neural Engine de iPhone, iPad y Mac.

El modelo resuelve la transcripción local de audio en télugu en dispositivos Apple, sin necesidad de conexión ni de servidores externos. La conversión expande los pesos de 4 bits del original, almacena el encoder en 8 bits (con cómputo en 16 bits) y el resto de submodelos en float de 32 bits, sin reentrenamiento alguno.

Su relevancia radica en que permite inferencia ASR privada y de baja latencia en hardware de consumo, aunque las mediciones publicadas proceden únicamente de un Mac y de habla leída. El autor advierte de que no es una publicación oficial de Telegram y de que solo se ha medido el idioma télugu, pese a que el paquete original cubre también tamil, canarés y malabar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de reconocimiento automático del habla (submodelos `Features`, `Encoder`, `Prediction`, `Joint`), conversión a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana máxima de 15 s de audio a 16 kHz; en grabaciones largas, ventanas de aproximadamente 9 s de audio nuevo con 2 s de solapamiento a cada lado |
| Tipos de cuantizacion | Encoder con pesos en 8 bits y cómputo en 16 bits; `Prediction` y `Joint` en float de 32 bits; pesos originales de 4 bits expandidos durante la conversión |
| Idiomas soportados | Télugu (`te`, código `language=1`); el paquete original incluye tamil, télugu, canarés y malabar, pero solo se midió télugu |
| Licencia | Apache-2.0 (el archivo `check.wav` se distribuye bajo CC BY 4.0) |
| Formato de pesos | Core ML (`.mlmodelc`); vocabulario en `vocab.json` con 4.127 tokens y blank en la posición 4127 |

## Arquitectura y entrenamiento
El modelo deriva de `TelegramMessenger/TinyASR` (revisión `0b8ad96c02`), concretamente del paquete `models/ta-te-kn-ml.tzf.gz`. El pipeline se descompone en cuatro módulos: `Features.mlmodelc` convierte 15 s de audio a 16 kHz en características junto con su longitud; `Encoder.mlmodelc` transforma esas características en una fila por cada 40 ms de audio; `Prediction.mlmodelc` y `Joint.mlmodelc` consumen los últimos seis tokens emitidos y una fila del encoder para producir el siguiente token, su probabilidad y el número de frames a saltar. El vocabulario consta de 4.127 tokens con el blank en la posición 4127.

No hubo entrenamiento en esta conversión: los pesos de 4 bits se expandieron, se convirtieron a Core ML y se eligió precisión de 8 bits para el encoder y de 32 bits para el resto. La decodificación es voraz con una regla concreta: un blank avanza al menos un frame, se permiten hasta cinco tokens sobre un mismo frame y después se avanza uno; también cuenta un último token que se prolongue más allá del final. Telegram señala que los datos de entrenamiento proceden principalmente de YODAS v3 (ESPnet), un corpus de audio de YouTube con licencias Creative Commons; no se detalla el número de tokens ni si hubo ajuste con RLHF o DPO.

## Capacidades
- Transcripción de voz a texto en télugu (`te`), en ventanas de hasta 15 s a 16 kHz.
- Procesamiento por lotes de ventanas deslizantes para grabaciones largas: aproximadamente 9 s de audio nuevo por ventana, cortado en un punto silencioso y con 2 s de solapamiento a ambos lados.
- Detección indirecta de silencio: no generó texto en 91 de 95 recortes sin habla (silencio, ruido, calle, café, metro); en los otros 4 produjo unas pocas palabras.
- Ejecución nativa en el Neural Engine de Apple mediante Core ML, con requisito de iOS 17 o macOS 14.
- Autocomprobación en dispositivo: el paquete incluye `check.wav` (5,9 s) para verificar al cargar que el dispositivo calcula correctamente el modelo.
- No incluye la búsqueda por haz (beam search), la detección de voz ni el postprocesado de texto del runtime original de Telegram.

## Casos de uso
- Dictado local en aplicaciones de iOS y macOS: el paquete de 89 MB se integra en una app y transcribe en el Neural Engine sin conexión, con ventanas de hasta 15 s para dictado de frases.
- Transcripción de notas de voz en el dispositivo: grabaciones más largas se procesan con ventanas de unos 9 s y solapamiento de 2 s, sin enviar el audio a servidores externos.
- Subtitulado offline de contenido en télugu: la segmentación por ventanas cortadas en puntos silenciosos permite generar subtítulos aproximados sin infraestructura en la nube.
- Verificación de despliegue en dispositivo: `check.wav` y su texto de referencia sirven para comprobar que el hardware y la versión de Core ML reproducen el resultado esperado antes de publicar una app.
- Aplicaciones con requisitos de privacidad: al ejecutarse en hardware local, el audio no sale del dispositivo, lo que resulta adecuado para entornos sanitarios, legales o corporativos.
- Experimentación con ASR multilingüe: el encoder recibe el idioma como número (`language=1` para télugu) y el paquete original cubre tamil, télugu, canarés y malabar, lo que permite probar otros idiomas, aunque solo télugu está medido.
- Investigación como referencia: permite replicar el pipeline de conversión de TinyASR a Core ML y comparar precisión entre el runtime de Telegram y la decodificación voraz en Neural Engine.

## Benchmarks y rendimiento
Mediciones publicadas en la model card en el Neural Engine de un Mac, con decodificación voraz y palabras erróneas en %:

| Prueba | Esta conversión | Runtime de Telegram, mismo paquete, voraz |
|---|---|---|
| FLEURS test, 100 recortes | 21,6 | 21,3 |
| FLEURS, 10 grabaciones de 90 s o más, uniendo recortes | 20,2 | 27,3 |

Otras mediciones publicadas: sin texto en 91 de 95 recortes sin habla; en 52 grabaciones de más de 11 s se perdieron 2 fragmentos de 8 o más letras seguidos, principalmente en las uniones entre ventanas. El runtime de Telegram leyó cada grabación de una sola pieza y sin su detección de voz.

## Requisitos de hardware
- VRAM: no aplica; el despliegue es en Neural Engine, con paquete de 89 MB y repo de 0,1 GB.
- Hardware: iPhone, iPad y Mac compatibles con Core ML en Neural Engine; requiere iOS 17 o macOS 14.
- GPU de escritorio (A100, H100, RTX 4090): no disponible; este artefacto es específico de Core ML y no se ofrece para esas plataformas.
- Solo se ha probado en un Mac; no se ha probado en un iPhone.
- Opciones de despliegue: únicamente el runtime de Core ML en dispositivos Apple; no disponible para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la dimensión temporal conocida es que el encoder produce una fila por cada 40 ms de audio.
- Decodificación voraz con regla de avance de frames; no se incluye búsqueda por haz.

## Comparativa con modelos similares
| Modelo | Idiomas | Tamaño | Licencia | Formato y desplegable | Precisión publicada |
|---|---|---|---|---|---|
| DictionLabs/tinyasr-te-engine-coreml | Télugu (medido); paquete original con tamil, télugu, canarés y malabar | 89 MB (repo 0,1 GB) | Apache-2.0 | Core ML (`.mlmodelc`), solo Apple vía Neural Engine | 21,6 % WER en FLEURS test (100 recortes), Mac |
| TelegramMessenger/TinyASR (`ta-te-kn-ml`) | Télugu, tamil, canarés y malabar | 4 bits (pesos originales) | Apache-2.0 | Formato propio de Telegram (`.tzf.gz`), runtime propio | 21,3 % WER en FLEURS test; 27,3 % en grabaciones largas uniendo recortes |
| Otros modelos ASR solo télugu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conversión no oficial: Telegram no ha revisado ni respalda este artefacto.
- Solo se ha probado en un Mac; no se ha probado en iPhone ni con dictado real.
- Los resultados corresponden a habla leída; la conversación libre producirá más errores.
- En 52 grabaciones de más de 11 s se perdieron 2 fragmentos de 8 o más letras seguidos, sobre todo en las uniones de ventanas. Una ventana que empieza a mitad de frase puede no emitir nada hasta la siguiente, por lo que el ensamblado requiere conservar texto de la ventana anterior después del punto de corte.
- Ventana máxima de 15 s; longitud de contexto de audio limitada.
- Solo télugu está medido; el comportamiento en tamil, canarés y malabar es desconocido.
- No incluye búsqueda por haz, detección de voz ni postprocesado de texto del original.
- Requiere iOS 17 o macOS 14; no es portable a GPU de escritorio ni a servidores.
- Licencia Apache-2.0 para los archivos del modelo; `check.wav` es CC BY 4.0. Los datos de entrenamiento declarados (YODAS v3) tienen licencias Creative Commons con atribución por fuente, según la model card original.
- Riesgo de fallo en silencio: 4 de 95 recortes sin habla produjeron algunas palabras.
- Creado y actualizado el 2027-01-01; 0 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-te-engine-coreml
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento declarado (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Dataset de la grabación de prueba (FLEURS): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
