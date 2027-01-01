# litetune/tinyasr-litert

## Resumen

TinyASR for LiteRT es una conversión y cuantización del proyecto de reconocimiento automático de voz TinyASR de Telegram (`TelegramMessenger/TinyASR`), realizada por litetune. El modelo original es un transductor (transducer, TDT) basado en arquitecturas ZapFormer/Zipformer que transcribe clips de audio de hasta 30 segundos en el idioma indicado. Este repositorio contiene los paquetes convertidos a `model.tflite` para LiteRT, ejecutables en CPU y GPU.

El interés de esta versión reside en el despliegue en dispositivo (on-device): el repositorio ofrece cuatro precisiones (fp32, fp16, int8, int4) con tamaños que van de 47 MB a 272 MB según el paquete y la precisión, y un perfil de decodificación (`stt_profile.json`) que contiene los tokens, el front-end de audio y los ajustes de decodificación. Está pensado para aplicaciones móviles o embebidas que necesiten transcripción local sin depender de servicios en la nube.

Los idiomas soportados son inglés, ruso y ucraniano en el paquete `en-ru-uk`, y coreano en el paquete `ko`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (transducer, TDT) basado en Zapformer/Zipformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio de hasta 30 segundos por clip) |
| Tipos de cuantizacion | fp32, fp16, int8, int4 |
| Idiomas soportados | Ingles, ruso, ucraniano (paquete `en-ru-uk`); coreano (paquete `ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`model.tflite`), con perfil `stt_profile.json` |
| Libreria / runtime | LiteRT (`ai-edge-litert`) |
| Entrada de audio | WAV mono, 16 kHz, maximo 30 segundos |
| Tamanos por precision | `en-ru-uk`: 260 MB (fp32), 139 MB (fp16), 77 MB (int8), 49 MB (int4); `ko`: 272 MB (fp32), 143 MB (fp16), 47 MB (int4) |

## Arquitectura y entrenamiento

El modelo se basa en un transductor (transducer) con decodificacion TDT (Token-and-Duration Transducer), donde cada paso emite un token o un blank junto con una duracion que avanza la posicion en la secuencia codificada. La model card cita Zapformer y Zipformer como arquitecturas asociadas y el tag `transducer`. El front-end de audio es un banco de filtros log-mel de 80 bandas estilo Kaldi (ventana povey, tramas de 25 ms cada 10 ms), segun la implementacion de referencia del script de ejemplo.

El entrenamiento del modelo original no se detalla en la informacion disponible: no se indican el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La model card indica que la conversion y cuantizacion fue realizada por litetune y que, en los tests realizados, el WER de ningun archivo fue claramente superior al del modelo original.

## Capacidades

- Reconocimiento automatico de voz (speech-to-text) para clips de audio de hasta 30 segundos.
- Transcripcion monolingue seleccionando el idioma en el perfil de decodificacion (`en`, `ru`, `uk`, `ko`, segun paquete).
- Decodificacion greedy TDT con control de tokens permitidos por idioma.
- Inferencia en dispositivo con LiteRT en CPU y GPU.
- Soporte de cuantizacion a int8 e int4 para reducir el tamano del modelo.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion local en aplicaciones moviles: el paquete `en-ru-uk/int4` (49 MB) cabe en un telefono moderno y permite transcribir notas de voz sin conexion ni servicios en la nube.
- Dictado por voz en aplicaciones de escritorio o moviles: el modelo procesa clips de hasta 30 segundos, adecuado para comandos y frases cortas en ingles, ruso, ucraniano o coreano.
- Subtitulado ligero de audio pregrabado: dividiendo las grabaciones en fragmentos de hasta 30 segundos y ejecutando el modelo en lote, se pueden generar transcripciones para contenido en los cuatro idiomas soportados.
- Sistemas de atencion al cliente en dispositivo con privacidad de datos: al ejecutarse localmente con LiteRT, el audio no sale del dispositivo, lo que resulta util en entornos regulados.
- Integracion en aplicaciones kiosk o terminales embebidos: el formato TFLite y el perfil JSON permiten integrar la transcripcion en dispositivos con recursos limitados usando la precision int4 o int8.
- Investigacion y evaluacion de ASR en dispositivo: los diferentes niveles de precision (fp32 a int4) permiten medir el impacto de la cuantizacion en WER y latencia sobre el mismo modelo.

## Benchmarks y rendimiento

La model card indica que se realizaron pruebas de WER y que, en esos tests, ningun archivo presento un WER claramente superior al del modelo original, pero no se publcan valores numericos concretos. Las metricas declaradas son WER.

| Metrica | Resultado |
|---|---|
| WER | No se especifican valores numericos; la model card afirma que ningun archivo presenta WER claramente superior al original |

No se han publicado resultados de benchmarks con cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los modelos van de 47 MB (int4) a 272 MB (fp32); la inferencia puede ejecutarse en memoria de CPU o GPU compartida, por lo que no se requiere VRAM dedicada especifica.
- GPUs recomendadas: el repositorio indica compatibilidad con CPU y GPU de LiteRT; no se enumeran modelos concretos de GPU.
- Cabe en GPU de consumo: si, dado el tamano (47-272 MB) puede ejecutarse en cualquier GPU actual via LiteRT.
- Opciones de despliegue: LiteRT (`ai-edge-litert`) con `CompiledModel`; existe tambien una version ONNX del mismo modelo en `litetune/tinyasr-onnx`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| litetune/tinyasr-litert (este) | 47-272 MB segun precision | en, ru, uk, ko | TFLite | Apache 2.0 |
| TelegramMessenger/TinyASR (original) | no disponible | en, ru, uk, ko | no disponible | Apache 2.0 (heredada) |
| litetune/tinyasr-onnx | no disponible | en, ru, uk, ko | ONNX | Apache 2.0 |

No se dispone de comparativas con valores de WER frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos conocidos en la model card.
- Alucinaciones: como todo modelo ASR, puede producir transcripciones erroneas en audio con ruido, acentos marcados o dominios especializados; no se ha evaluado especificamente.
- Limite de duracion: solo acepta clips de hasta 30 segundos (16000 Hz, mono), lo que requiere segmentar grabaciones largas.
- Idiomas limitados: la model card solo garantiza en, ru, uk y ko segun el paquete; no hay indicacion de capacidad multilingue mas amplia.
- Licencia: Apache 2.0, permite uso comercial y redistribucion con atribucion.
- Integracion: la decodificacion requiere el `stt_profile.json` y la implementacion del front-end de audio y decodificacion TDT; no es una simple llamada de inferencia sin codigo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/tinyasr-litert
- Modelo original: https://huggingface.co/TelegramMessenger/TinyASR
- Version ONNX: https://huggingface.co/litetune/tinyasr-onnx
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Sitio litetune: https://litetune.dev
- Licencia: https://huggingface.co/litetune/tinyasr-litert/blob/main/LICENSE
