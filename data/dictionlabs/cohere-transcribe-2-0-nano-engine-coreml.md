# DictionLabs/cohere-transcribe-2.0-nano-engine-coreml

## Resumen

Cohere Transcribe 2.0 Nano Engine CoreML es una conversión a Core ML de `CohereLabs/cohere-transcribe-2.0-nano`, un modelo de reconocimiento automático de voz (ASR) desarrollado por Cohere Labs y empaquetado por DictionLabs para su ejecución nativa en dispositivos Apple (iPhone, iPad, Mac) mediante la Neural Engine. El problema que resuelve es la inferencia local de voz a texto sin depender de servidores: el repositorio incluye el encoder, el módulo que genera las claves y valores de atención cruzada y el decoder con caché KV, todos en formato `.mlmodelc` con pesos cuantizados a 8 y 16 bits.

La conversión no implica reentrenamiento: los pesos provienen de una copia sin modificar del modelo original en la revisión `43250c45b1ab62bbc16429e685c00a6ee0b099f2`, y las cabezas de timestamps de palabras han sido eliminadas. El vocabulario tiene 16.384 tokens, el modelo admite hasta 35 segundos de audio por ventana de procesamiento aunque solo puede emitir hasta 251 tokens por pasada (en la práctica se recomienda procesar tramos de 25 s), y soporta 14 idiomas. El repositorio ocupa 0,5 GB e incluye un clip de verificación de 5,7 s para comprobar que el dispositivo calcula correctamente antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención cruzada y caché KV (según los componentes Core ML suministrados); detalles internos del transformer base no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 35 s de audio por ventana; máximo 251 tokens generados por pasada; caché de 256 posiciones en el decoder |
| Tipos de cuantizacion | 8 bits (encoder y decoder), 16 bits (módulo de claves/valores de atención cruzada) |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache-2.0 (el modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con archivos `cohere_encoder_v3.mlmodelc`, `cohere_cross_kv.mlmodelc`, `cohere_decoder_cache_external_v5_int8.mlmodelc` y `vocab.json` |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura del modelo original ni los datos de entrenamiento: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es la conversión realizada por DictionLabs: el modelo se ha portado a Core ML sin reentrenamiento, con pesos de encoder y decoder en 8 bits y el módulo `cohere_cross_kv` (que genera las claves y valores de atención cruzada una vez por ventana) en 16 bits. Las cabezas de timestamps de palabras del original no se incluyen.

La interfaz de inferencia es explícita: entrada de 16 kHz mono, features mel de forma `[1,128,3500]` con su longitud, que producen `[1,438,1024]`; el decoder recibe un token y devuelve las puntuaciones del siguiente con una caché de 256 posiciones. El prompt es `13764, 7, 4, 5, MODE, LANGUAGE` y el token de fin es `3`. La variable `MODE` admite `222` (limpio) o `221` (verbatim), y `LANGUAGE` se codifica con un identificador numérico por idioma (por ejemplo, 62 para inglés, 169 para español, 21 para detección automática).

## Capacidades

- Reconocimiento automático de voz en 14 idiomas con selección explícita de idioma o detección automática (identificador 21).
- Dos modos de transcripción: limpio (`222`) y verbatim (`221`), para o bien normalizar el texto o bien conservar muletillas y repeticiones.
- Ejecución local en iPhone, iPad y Mac mediante Core ML y la Neural Engine, sin necesidad de GPU de servidor.
- Procesamiento de audio en tramos largos mediante segmentación en ventanas de 25 segundos cortadas en puntos de silencio.
- Clip de verificación incluido (`check.wav`, 5,7 s) para validar que el dispositivo produce cálculos correctos tras la carga.
- Generación de transcripción con vocabulario de 16.384 tokens.
- No dispone de cabezas de timestamps de palabras en esta conversión, por lo que no puede emitir marcas temporales.
- No se documentan capacidades de traducción, diarización de hablantes ni tool calling.

## Casos de uso

- Dictado local en Mac: la aplicación captura audio a 16 kHz mono, lo segmenta en tramos de hasta 25 s y obtiene el texto sin enviar datos a la nube, lo que resulta adecuado para documentos sensibles como notas médicas o legales.
- Notas de reuniones en dispositivos Apple: con el modo verbatim (`221`) se conserva el texto literal, si bien hay que tener en cuenta la advertencia sobre grabaciones con varios hablantes.
- Subtitulado diferido de grabaciones de una sola voz: el usuario segmenta previamente el audio y transcribe cada ventana, con una tasa de error de 0,9 % en letras documentada para grabaciones de LibriSpeech de 90 s o más en inglés.
- Transcripción de voz en aplicaciones iOS/macOS: al ser un paquete Core ML, se integra en apps nativas que requieran iOS 17 o macOS 14, sin servicios externos ni coste por token.
- Procesamiento por lotes en Mac: se pueden transcribir cientos de clips con la Neural Engine mientras la CPU queda libre para otras tareas.
- Verificación de despliegue: el clip `check.wav` permite comprobar la corrección de la inferencia en un dispositivo nuevo antes de procesar audio real.
- Dictado multilingüe para usuarios europeos: los identificadores de idioma cubren español, francés, alemán, italiano, neerlandés, polaco, portugués, griego y otros, aunque el modelo no se ha probado con dictado real.

## Benchmarks y rendimiento

Evaluación sobre 700 clips de test de FLEURS (50 por idioma), realizada en Neural Engine de un Mac frente al modelo original en PyTorch (32 bits, decodificación greedy), en modo limpio:

| Metrica | Resultado |
|---|---|
| Mismo texto letra a letra | 660 de 700 |
| Mismo texto salvo espacios, puntuación y mayúsculas | 673 de 700 |
| Tasa de error (palabras; caracteres para ja, ko, zh) | 5,30 % original y 5,32 % esta versión; diferencia entre -0,04 y +0,08 puntos (intervalo del 95 %) |

Grabaciones largas (38 grabaciones de un solo hablante de 90 s o más, LibriSpeech test-clean, procesadas en tramos de 25 s):

| Configuración | Error |
|---|---|
| Ventanas de 25 s agrupadas | 0,9 % de letras incorrectas |
| Las mismas 515 frases una a una | 0,8 % de letras incorrectas |

Ninguna ventana alcanzó el límite de tokens en esa prueba.

## Requisitos de hardware

- Inferencia mediante Neural Engine de Apple; el tamaño del repositorio es de 0,5 GB con pesos en 8 y 16 bits, lo que sugiere un consumo de memoria y almacenamiento compatible con dispositivos móviles.
- Requiere iOS 17 o macOS 14 para los `.mlmodelc`.
- No se indica compatibilidad con GPU NVIDIA (CUDA), AMD o CPU de servidor: el formato Core ML está orientado al ecosistema Apple.
- No se documentan cifras de latencia ni de throughput más allá de que las evaluaciones se hicieron en Neural Engine de un Mac.
- No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI, al no ser formatos compatibles.
- El modelo no se ha probado en un iPhone según la documentación disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (original) | Encoder-decoder | 14 | Pesos PyTorch, ejecución con GPU/CPU | Apache-2.0 | Incluye cabezas de timestamps de palabras; mismo error de 5,30 % en FLEURS |
| Cohere Transcribe 2.0 Nano CoreML (este) | Encoder-decoder convertido a Core ML | 14 | `.mlmodelc` (8/16 bits) | Apache-2.0 | Sin timestamps; inferencia en Neural Engine; 5,32 % de error |
| Whisper de OpenAI (familia) | Transformer encoder-decoder | Multilingüe (más de 90 según el tamaño) | Múltiples, incluido Core ML en algunas variantes | MIT / Apache-2.0 según versión | No se dispone de comparación directa en la información suministrada |

No se han proporcionado resultados de benchmarks frente a modelos de terceros, por lo que la única comparación cuantitativa disponible es la del propio modelo convertido frente a los pesos originales.

## Limitaciones y advertencias

- Ruido de fondo con voces: en grabaciones con ruido de cafetería, el modelo generó texto no pronunciado en 7 a 18 de 20 clips según el conjunto de idiomas (18 con inglés, hasta 1.049 letras); con ruido de metro, en 13 de 20 clips. El modelo original se comporta igual en los clips comprobados (inglés y alemán).
- Repeticiones: puede repetir una frase hasta alcanzar el límite de tokens, en hasta 7 de los 20 clips con ruido de metro y 6 de 20 con ruido de cafetería, aunque no ocurrió en ninguno de los 700 clips limpios. Conviene truncar esos finales.
- Varios hablantes en una grabación: puede omitir frases completas. En coreano, 8,4 % de letras incorrectas frente a 2,7 % frase a frase, con 20 o más letras seguidas ausentes en 4 de 10 grabaciones; en japonés, 6,8 % frente a 5,1 % (1 de 10); en chino, 10,7 % frente a 8,5 % (2 de 7).
- Velocidad de habla: la aceleración a 1,4 veces empeora el error al 7,9 % en inglés (frente a 3,9 %) y al 11,3 % en japonés (frente a 6,8 %).
- Límite de salida: aunque acepta hasta 35 s de audio, solo emite 251 tokens por pasada; el audio comentado después de ese punto se pierde, por lo que se recomienda segmentar en tramos de 25 s.
- Sin timestamps de palabras: las cabezas correspondientes no se incluyen en la conversión.
- Pruebas incompletas: no se ha probado en un iPhone ni con dictado real, y las grabaciones largas de un hablante solo se evaluaron en inglés. Todas las mediciones se hicieron en Mac con voz leída y ruido añadido.
- Requisito de sistema: solo funciona en iOS 17 o macOS 14 o versiones posteriores.
- Licencia: el modelo es Apache-2.0, pero `check.wav` está bajo CC BY 4.0 y exige atribución (dataset FLEURS, Conneau et al., 2022).
- No se dispone de datos sobre sesgos demográficos, acentos ni idiomas fuera de los 14 soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DictionLabs/cohere-transcribe-2.0-nano-engine-coreml
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Copia sin modificar usada como fuente: DictionLabs/cohere-transcribe-2.0-nano (revisión `43250c45b1ab62bbc16429e685c00a6ee0b099f2`)
- Dataset FLEURS (clip `check.wav`): https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech (pruebas de grabaciones largas): https://www.openslr.org/12
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
