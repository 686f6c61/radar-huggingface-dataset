# huaxel/TinyASR-GGUF

## Resumen

TinyASR-GGUF es la coleccion de conversiones a formato GGUF de los pesos oficiales de TelegramMessenger/TinyASR, un modelo de reconocimiento automatico del habla (ASR) con licencia Apache-2.0. La ha publicado el usuario huaxel a finales de diciembre de 2026 y cubre los 38 paquetes de idiomas oficiales, que en total abarcan 75 idiomas y variantes de escritura. El modelo esta pensado para transcripcion offline y, en la variante en-es-it-pt, tambien para transcripcion en streaming.

El modelo combina un encoder Zipformer2 o Zapformer con un decodificador TDT (Token-and-Duration Transducer), una arquitectura especializada en ASR de bajo consumo. Los pesos completos suman unos 65,7 millones de parametros, lo que situa al modelo en la gama ligera: los presets cuantizados ocupan entre 53 MB y 236 MB. Es relevante porque ofrece ASR multilingue amplio bajo licencia permisiva y en un contenedor que puede ejecutarse en CPU sin framework de inferencia propietario.

La integracion con el ecosistema es todavia incipiente: los archivos no son compatibles con whisper.cpp ni con llama.cpp, y requieren audio.cpp o una version de transcribe.cpp procedente de un pull request abierto que todavia no se ha fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zipformer2 / Zapformer con decodificador TDT transducer |
| Parametros totales | 65.689.506 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 20 s en el camino offline de audio.cpp; streaming en los presets en-es-it-pt de transcribe.cpp) |
| Tipos de cuantizacion | Q4_0 en los 38 paquetes de idioma; F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M en los presets en-es-it-pt |
| Idiomas soportados | 75 idiomas y variantes (38 paquetes); castellano incluido en en-es-it-pt |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con esquema audiocpp |

## Arquitectura y entrenamiento

El modelo base, TelegramMessenger/TinyASR, es un sistema ASR que empareja un encoder Zipformer2 (o, en parte de los paquetes, Zapformer) con un decodificador TDT. Los archivos GGUF se generaron con una version ampliada de `tools/gguf/tinyasr_convert.py` de audio.cpp, que anade soporte para los paquetes Zapformer, recodifica el almacenamiento a Q4_0 y actualiza los metadatos de licencia y procedencia a Apache-2.0. La conversion solo modifica el contenedor y la codificacion de almacenamiento: los pesos no se reentrenaron.

No se ha publicado en la informacion disponible el numero de horas o tokens de audio de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion posteriores al decodificador TDT estandar. Los presets de precision fija (F32 a Q4_K_M) usan el layout GGUF solo para ASR de la PR #352 (771 tensores), mientras que los 38 paquetes Q4_0 conservan el layout original de audio.cpp. Los metadatos de los presets en-es-it-pt se revisaron el 31 de diciembre de 2026 para registrar codigos por variante de idioma y el tamano de bloque de streaming y el contexto izquierdo.

## Capacidades

- Reconocimiento automatico del habla en 75 idiomas y variantes de escritura, incluidos el castellano, arabe, chino, hindi, javanes, japones, coreano y ruso, entre otros.
- Transduccion de audio a texto con marcas de tiempo a nivel de token gracias al decodificador TDT.
- Transcripcion offline con ventana de audio de hasta 20 segundos en el camino integrado en audio.cpp.
- Transcripcion en streaming en los seis presets de precision fija en-es-it-pt, que anuncian la capacidad `stt.capability.streaming=true` para el handler de streaming de la PR #352 de transcribe.cpp.
- Soporte de variantes regionales y de escritura, como arabe de Egipto, Levante, Golfo, Iraq, Marruecos, Argelia, Tunez, Libia, Sudan, Yemen y Mauritania, chino simplificado y tradicional, y serbio en cirilico y latin.
- Indexacion para busqueda del paquete adecuado mediante el archivo `manifest.json` y verificacion de integridad con `SHA256SUMS` y `SOURCE_SHA256SUMS`.
- No dispone de capacidad de traduccion, diarizacion de hablantes, deteccion de emociones ni razonamiento multimodal.

## Casos de uso

- Transcripcion masiva de audios internos (reuniones, notas de voz de aplicaciones de mensajeria) en servidor: con 65,7 millones de parametros y cuantizacion Q4_0 el procesamiento en CPU es viable a gran escala, y el soporte de 75 idiomas permite un unico pipeline para equipos distribuidos.
- Subtitulado y actas en castellano, italiano, portugues e ingles: el preset `en-es-it-pt` permite usar un mismo archivo para los cuatro idiomas y, en la version de transcribe.cpp con streaming, generar texto mientras se captura el audio.
- Transcribe en aplicaciones de escritorio y moviles: los presets Q4_K_M (53 MB) y Q5_K_M (56 MB) caben en memoria y disco de dispositivos modestos, y al ser GGUF se pueden integrar en aplicaciones nativas que sirvan audio.cpp.
- Indexado de archivos de audio para busqueda: el decodificador TDT permite obtener marcas temporales por token, lo que habilita saltar al segundo exacto de una grabacion durante una busqueda en el archivo.
- Atencion al cliente y registros de llamadas en regiones multilingues: los paquetes regionales (por ejemplo `ar` con doce variantes, `hi-mr-ur` o `gu-bn-pa-si-or-as`) cubren lenguas que rara vez estan soportadas por modelos ASR generalistas.
- Notas de voz en entornos sin conectividad: el modelo corre offline y su tamano reducido permite desplegarlo en un servidor local o en un portatil, sin enviar audio a servicios en la nube.
- Investigacion en ASR para lenguas de bajos recursos: la lista de 75 idiomas incluye varios (ku, tk, tg, ba, tt, mn, my) con muy poca cobertura en modelos abiertos, lo que facilita baselines reproducibles bajo licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable: los presets Q4_K_M (53 MB) y Q4_0 de los paquetes de idioma ocupan entre decenas y cientos de megabytes, y audio.cpp esta orientado a ejecucion en CPU.
- VRAM estimada: entre 53 MB y 236 MB para los presets en-es-it-pt (Q4_K_M a F32); el resto de paquetes Q4_0 se situan en un orden de magnitud similar, aunque no se detalla el tamano de cada archivo individual.
- GPU: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada; el modelo caberia incluso en aceleradores de muy baja VRAM, pero no se han publicado pruebas en GPU en la informacion disponible.
- Opciones de despliegue: `transcribe-cli` compilado desde la rama `tinyasr-pr` de handy-computer/transcribe.cpp, o audio.cpp para los 12 paquetes Zipformer2 Q4_0 (`ar`, `en-es-it-pt`, `en-fa`, `en-km`, `en-ru-uk`, `fr-de`, `hi-mr-ur`, `id-ms`, `pl-cs-sk`, `tr-az`, `uz` y `zh`).
- No compatible con whisper.cpp, llama.cpp, vLLM, Ollama ni TGI; no se ha publicado soporte para estas herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| TinyASR-GGUF | 65,7 M | 20 s offline; streaming en presets en-es-it-pt | 75 idiomas y variantes | Apache-2.0 | audio.cpp, transcribe.cpp (PR #352) |
| Whisper (variantes base/small, como referencia conceptual) | no disponible en la informacion | no disponible | multilingue, extinguible | MIT | whisper.cpp y ecosistema amplio |
| wav2vec2 / MMS de Meta (como referencia conceptual) | no disponible en la informacion | no disponible | multilingue amplio | MIT/Apache | transformers |

Los dos modelos de referencia solo se mencionan para situar la categoria; los datos concretos no proceden de la informacion disponible y deberian verificarse en sus propias fichas.

## Limitaciones y advertencias

- No es compatible con whisper.cpp ni con llama.cpp: es imprescindible usar audio.cpp o transcribe.cpp. Una distribucion sin esas herramientas no puede ejecutar los archivos.
- El soporte en transcribe.cpp todavia esta pendiente de una PR abierta (#352); hasta su integracion debe compilarse la rama `tinyasr-pr`, lo que complica el despliegue en produccion.
- audio.cpp no soporta los 26 paquetes Zapformer ni los presets de precision fija, y su camino para TinyASR es solo offline con limite de 20 segundos por tramo.
- Los 38 paquetes Q4_0 no declaran las claves `stt.capability.*` y delegan en los valores por defecto de la familia TinyASR en transcribe.cpp, por lo que el comportamiento puede variar segun la version del runtime.
- Riesgo de alucinacion en audio de baja calidad, ruido de fondo o acentos fuera del dominio de entrenamiento; no se han publicado tasas de error (WER) para valorarlo.
- El inventario de idiomas no debe confundirse con el soporte funcional: algunos paquetes agrupan varias lenguas minoritarias (por ejemplo, asiaticas o caucasicas) con un mismo conjunto de pesos, lo que puede degradar la precision en las lenguas menos representadas.
- Licencia Apache-2.0: uso comercial permitido, con mantenimiento del aviso de licencia y del texto de atribucion correspondiente.
- La fecha de publicacion es reciente (diciembre de 2026) y el modelo tiene muy pocas interacciones (1 like), por lo que conviene validar su comportamiento antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos demograficos ni sobre pruebas de robustez a ruido.

## Enlaces

- Hugging Face: https://huggingface.co/huaxel/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Pull request de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/pull/352
- Repositorio de audio.cpp: no disponible en la informacion proporcionada (el enlace no se cita en la model card)
- Repositorio de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Paper: no disponible
