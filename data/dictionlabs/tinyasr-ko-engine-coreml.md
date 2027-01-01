# DictionLabs/tinyasr-ko-engine-coreml

## Resumen

TinyASR Korean for Core ML es una conversión a Core ML del paquete `ko` de TinyASR, el modelo de reconocimiento automático del habla (ASR) desarrollado por Telegram. La conversión la realiza DictionLabs a partir del checkpoint `0b8ad96c02` de `TelegramMessenger/TinyASR` (paquete de 4 bits `models/ko.tzf.gz`), sin reentrenamiento adicional. El objetivo es ejecutar ASR en coreano de forma local en iPhone, iPad y Mac aprovechando el Neural Engine y la CPU.

El modelo se distribuye como cuatro artefactos `.mlmodelc` (Features, Encoder, Prediction y Joint) y un vocabulario de 3.103 tokens (con blanco en la posición 3103). El resultado es un paquete de aproximadamente 85 MB (0,1 GB en el repositorio), pensado para apps que necesitan transcripción en dispositivo sin depender de servicios en la nube. No es una publicación oficial de Telegram y no cuenta con su aval.

La relevancia de esta ficha es acotada pero concreta: es una alternativa de despliegue en ecosistema Apple para un modelo base pequeño, con mediciones públicas de tasa de error de letras en FLEURS coreano y una política de ventana documentada para audio largo. No se publican datos de arquitectura detallados ni resultados de benchmarks estándar más allá de esas mediciones de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (encoder-decoder ASR del tipo prediction/joint heredado de TinyASR; detalles internos no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica como contexto de texto; ventana de audio de hasta 15 s por inferencia |
| Tipos de cuantizacion | Pesos originales en 4 bits expandidos; encoder almacenado en 8 bits con cómputo en 16 bits; los otros tres submodelos en float de 32 bits |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 (los archivos del modelo); `check.wav` bajo CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json` y `check.wav` |

Otros datos de interés: tamaño del repo 0,1 GB; modelo base `TelegramMessenger/TinyASR`; pipeline `automatic-speech-recognition`; requisito de sistema iOS 17 o macOS 14.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de TinyASR de Telegram, un ASR pequeño distribuido originalmente como paquete cuantizado de 4 bits (`ko.tzf.gz`). La model card no describe en detalle las capas internas, por lo que no se puede confirmar si es un transformer estándar ni el número de parámetros. El flujo de inferencia se reparte en cuatro artefactos: Features (convierte 15 s de audio a 16 kHz en características), Encoder (produce una fila cada 40 ms, con pesos en 8 bits y pensado para el Neural Engine) y los módulos Prediction y Joint, que reciben los últimos seis tokens y una fila para emitir el siguiente token, su probabilidad y los frames a saltar.

En cuanto al entrenamiento, esta conversión no entrenó el modelo: solo expandió los pesos de 4 bits, los convirtió a Core ML y asignó precisiones. Telegram declara que los datos de entrenamiento proceden principalmente de YODAS v3 (corpus de audio de YouTube con licencias Creative Commons, de ESPnet). No se indica número de tokens, composición exacta del dataset ni uso de RLHF o DPO. Tampoco se incluyen en esta conversión el beam search, la detección de voz ni el postprocesado de texto que sí trae el runtime de Telegram.

## Capacidades

- Reconocimiento automático del habla en coreano sobre audio de 16 kHz mono.
- Procesamiento por ventanas de hasta 15 s de audio por inferencia.
- Encadenado manual para grabaciones largas: unos 9 s de audio nuevo por ventana, corte en un punto silencioso y 2 s de solapamiento a cada lado.
- Decodificación greedy documentada: el blanco avanza al menos un frame, hasta cinco tokens pueden permanecer en un frame y se contabiliza un último token que se prolonga más allá del final.
- Pieza de verificación (`check.wav`, 9,4 s) para comprobar que el dispositivo calcula correctamente el modelo tras la carga.
- Sin detección de actividad de voz integrada: la card reporta 91 de 95 clips sin habla sin texto generado y 4 con algunas palabras.
- No se documentan capacidades de traducción, diálogo, tool calling ni agentes; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción en dispositivo en apps de notas de iOS y macOS: el paquete de 85 MB y el reparto entre Neural Engine y CPU permiten dictado o transcripción local sin enviar audio a servidores, siempre que la app gestione el troceado en ventanas de hasta 15 s.
- Accesibilidad para usuarios coreanohablantes: subtítulos en tiempo casi real de grabaciones cortas o audios de mensajería, usando el campo de probabilidad del módulo Joint para filtrar emisiones poco fiables.
- Procesado por lotes de audios cortos en Mac: transcripción de clips de menos de 15 s (por ejemplo, respuestas de voz de mensajería) con el encoder ejecutándose en el Neural Engine y los módulos Prediction y Joint en CPU.
- Verificación de integridad de despliegue: usar `check.wav` y su transcripción de referencia como prueba de humo tras instalar el modelo en un dispositivo nuevo, comprobando que la cadena Core ML produce el texto esperado.
- Segmentación de reuniones o entrevistas largas: con el esquema de ventanas solapadas de 9 s + 2 s por lado y la regla de unión documentada, se pueden transcribir grabaciones de 90 s o más, aceptando la pérdida ocasional de fragmentos en las juntas.
- Prototipado de ASR híbrido en el borde: combinar esta conversión con un detector de voz externo (ya que el modelo no lo incluye) para filtrar silencios antes de invocar Features y Encoder, reduciendo cómputo en dispositivos con batería limitada.

## Benchmarks y rendimiento

Las únicas mediciones publicadas son las de la model card, en el Neural Engine de un Mac, con lectura greedy y expresadas como porcentaje de letras erróneas:

| Conjunto | Esta conversión (Core ML) | Runtime de Telegram, mismo paquete |
|---|---|---|
| FLEURS test, 100 clips | 5,8 % | 5,0 % |
| FLEURS, 10 grabaciones de 90 s o más, clips unidos | 6,5 % | 10,8 % |

Notas de esas mediciones: el runtime de Telegram leyó cada grabación de una sola pieza y sin su detección de voz; esta conversión usa ventanas para audios largos, lo que explica la mejora en el segundo caso pese a la ligera pérdida en clips cortos. En 91 de 95 clips sin habla no se generó texto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER por conjunto) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el paquete ocupa unos 85 MB en disco y el consumo de memoria en ejecución no está documentado.
- Aceleración: el Encoder está preparado para el Neural Engine; Features, Prediction y Joint se ejecutan en CPU. No se documenta uso de GPU.
- Dispositivos objetivo: iPhone, iPad y Mac con iOS 17 o macOS 14 como mínimo. Las pruebas publicadas se hicieron únicamente en un Mac.
- Cabe en hardware de consumo: sí, en dispositivos Apple compatibles con Core ML; no hay datos para GPUs NVIDIA ni para despliegue en servidor.
- Opciones de despliegue: Core ML en apps nativas Apple. No hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje en safetensors/GGUF.
- Latencia y throughput: no disponibles. La card solo indica el tamaño de ventana (15 s máximo, 9 s de avance por ventana) y el salto temporal del encoder (una fila cada 40 ms).

## Comparativa con modelos similares

| Modelo | Enfoque | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR Korean Core ML (esta ficha) | Conversión Core ML del paquete `ko` de TinyASR; 85 MB; ventana de 15 s | Coreano | Apache-2.0 | Hugging Face, 0 descargas en el momento de la consulta |
| TelegramMessenger/TinyASR (`ko`) | Modelo base original; runtime propio de Telegram con beam search, detección de voz y postprocesado | Coreano | Apache-2.0 | Hugging Face |
| Otras alternativas ASR en coreano | No disponible | No disponible | No disponible | No disponible |

Comparado con el modelo base, esta conversión sacrifica prestaciones del runtime (beam search, detección de voz, postprocesado) y tiene una tasa ligeramente peor en clips cortos (5,8 % frente a 5,0 %), pero mejora en grabaciones largas (6,5 % frente a 10,8 %) gracias al troceado en ventanas. No se dispone de datos para comparar con otros sistemas ASR coreanos.

## Limitaciones y advertencias

- Solo probado en Mac: no hay pruebas en iPhone ni con dictado real, pese a que ese es el uso previsto.
- Las cifras de error son para habla leída; la conversación libre producirá más errores, según el autor.
- En 75 grabaciones de más de 11 s se pierden 10 fragmentos de 8 o más letras consecutivas, principalmente en las uniones entre ventanas. El código de unión debe seguir la regla documentada o empeorar aún más el resultado.
- Sin detección de voz integrada: 4 de 95 clips sin habla generaron algunas palabras.
- No es una release oficial de Telegram ni cuenta con su aval.
- El postprocesado de texto y el beam search no están incluidos, lo que afecta a la calidad frente al runtime original.
- Requiere iOS 17 o macOS 14 como mínimo.
- Atribución obligatoria: los datos de entrenamiento declarados (YODAS v3) están bajo CC BY 3.0 y `check.wav` bajo CC BY 4.0; el uso comercial debe respetar esa atribución aunque el código del modelo sea Apache-2.0.
- El repositorio registra 0 descargas y 0 likes, y se creó y actualizó el mismo día, por lo que no hay validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-ko-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
