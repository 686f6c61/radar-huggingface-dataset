# desert-ant-labs/voz

## Resumen

Voz es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Desert Ant Labs, disenado para transcripcion on-device con marcas de tiempo a nivel de palabra en 25 idiomas europeos. Su propuesta central es la privacidad y la eficiencia: el audio nunca abandona el dispositivo, y en plataformas Apple se ejecuta integramente en el Neural Engine, transcribiendo 10 minutos de audio en aproximadamente un segundo. El modelo se distribuye como pesos LiteRT/TFLite, ONNX y Core ML dentro de un SDK multi-plataforma (Swift, Kotlin, JavaScript) que cubre iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El modelo resuelve el problema de la transcripcion de alta calidad sin dependencia de la nube, algo critico para aplicaciones que manejan audio sensible (reuniones, notas de voz, contenido medico o legal) o que operan en entornos con conectividad limitada. La inclusion de marcas de tiempo a nivel de palabra con resolucion de 80 ms lo hace apto para subtitulado, alineacion forzada y busqueda dentro de audio.

La version actual de los pesos es v0.5.0 y el repositorio ocupa 4,4 GB, lo que sugiere un paquete con multiples backends y posiblemente varias precisiones. La licencia es propietaria de tipo source-available (desert-ant-labs-source-available), no open source, lo que condiciona su uso comercial. El modelo no detecta idioma automaticamente; el propio autor recomienda usar su modelo complementario Ear para esa tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; se distribuye como grafos LiteRT/TFLite, ONNX y Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; el SDK lee ficheros grandes en piezas) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos LiteRT, ONNX y Core ML; no se detallan precisiones) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | desert-ant-labs-source-available (propietaria, source-available) |
| Formato de pesos | LiteRT/TFLite, ONNX, Core ML |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (no se especifica si es un transformer encoder-decoder, un modelo tipo Conformer o una variante streaming). Lo que si se documenta es el pipeline de despliegue: los grafos se ejecutan mediante LiteRT con XNNPACK en CPU o GPU en Android, mediante Core ML en el Neural Engine en plataformas Apple, mediante ONNX Runtime con DirectML en Windows y mediante ONNX Runtime Web (WebGPU para el encoder, WebNN para el decoder cuando esta disponible) en navegador y Node.

El modelo produce transcripciones con marcas de tiempo por palabra a resolucion de 80 ms y expone un factor de tiempo real (realtime factor) como metrica de rendimiento. Soporta un mecanismo de vocabulario personalizado que sesga la decodificacion hacia grafias concretas (nombres propios, marcas, jerga) sin anadir palabras que no se hayan pronunciado. No se han publicado en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste supervisado.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos, con salida de texto plano y marcas de tiempo por palabra.
- Marcas de tiempo a nivel de palabra con resolucion de 80 ms, adecuadas para subtitulado y alineacion.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Aceleracion por hardware: Neural Engine en Apple, XNNPACK/GPU en Android, DirectML en Windows, WebGPU/WebNN en navegador.
- Vocabulario personalizado para sesgar la transcripcion hacia nombres y terminos concretos (no disponible en JavaScript).
- Procesamiento por fragmentos en navegador: un fichero de cinco horas no consume mas memoria que uno de cinco minutos.
- Streaming de WAV directo y decodificacion de otros formatos mediante WebCodecs.
- No incluye deteccion automatica de idioma; requiere indicar el idioma o usar un detector externo.

## Casos de uso

- Notas de voz y reuniones en dispositivos Apple: la transcripcion se ejecuta en el Neural Engine a unos 10 minutos de audio por segundo, lo que permite transcribir reuniones largas al instante sin enviar audio a servidores y con marcas de tiempo para navegar por la grabacion.
- Subtitulado y generacion de subtitulos: las marcas de tiempo por palabra con resolucion de 80 ms permiten construir ficheros de subtitulos alineados y resaltados karaoke sin postprocesado adicional.
- Aplicaciones de dictado en Android: el SDK Kotlin ejecuta los grafos LiteRT con XNNPACK o GPU, adecuado para apps de notas que necesitan transcripcion offline en dispositivos de gama media.
- Busqueda dentro de audio y archivos multimedia: al disponer de timestamps por palabra, se puede indexar el texto transcrito y saltar al instante exacto de una grabacion, util en herramientas de gestion documental o archivos de podcasts.
- Transcripcion en navegador para herramientas SaaS: el SDK JavaScript con WebGPU/WebNN procesa audio localmente en el cliente (125x tiempo real en un M5, 38x en un M1, 35x en Safari), lo que reduce costes de servidor y elimina el envio de audio a terceros.
- Procesamiento por lotes en servidor con Node: usando onnxruntime-node en CPU se pueden transcribir colas de ficheros con la misma API y timestamps, util para pipelines internos donde la privacidad del audio es requisito.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones o contenido audiovisual en el propio dispositivo, con vocabulario personalizado para nombres de personas y terminos tecnicos del contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (WER, MMLU u otros) en la informacion disponible. La model card unicamente aporta metricas de velocidad:

| Metrica | Valor |
|---|---|
| Throughput en Neural Engine (Apple) | 10 minutos de audio en ~1 segundo |
| Throughput en navegador Chromium (M5) | 125x tiempo real |
| Throughput en navegador Chromium (M1) | 38x tiempo real |
| Throughput en Safari | 35x tiempo real |
| Resolucion de timestamps | 80 ms |
| Tiempo de carga tras primera preparacion (Apple) | 0,2 s (la primera carga tras descarga tarda 10-30 s) |

## Requisitos de hardware

- El modelo esta pensado para ejecucion on-device; no se publican requisitos de VRAM ni de GPU de servidor.
- Plataformas Apple: se ejecuta en el Neural Engine (iPhone, iPad, Mac, Apple TV, Vision Pro); no requiere GPU dedicada.
- Android: LiteRT con XNNPACK en CPU o GPU cuando la libreria aceleradora se incluye en la app; el propio autor advierte que los factores de tiempo real son muy inferiores a los del Neural Engine.
- Windows: ONNX Runtime con DirectML sobre GPU.
- Navegador: WebGPU para el encoder y WebNN para el decoder cuando el navegador lo soporta (Chromium en Mac); requiere un navegador moderno con aceleracion.
- Node: onnxruntime-node sobre CPU; el SDK no importa el addon nativo automaticamente, hay que pasarlo en `load({ ort })`.
- El repositorio ocupa 4,4 GB, lo que da una idea del espacio en disco necesario si se incluyen todos los backends.
- Opciones de despliegue: SDK oficial Swift, Kotlin y JavaScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue on-device |
|---|---|---|---|---|---|
| Voz (Desert Ant Labs) | no disponible | no disponible | 25 | source-available propietaria | Si (Apple, Android, Windows, web, Node) |
| Whisper (OpenAI) | 39M-1,55B segun variante | 30 s por ventana | ~99 | MIT | Si (whisper.cpp, ONNX) |
| Parakeet (NVIDIA) | no disponible | no disponible | principalmente ingles | no disponible en la informacion | Si (NeMo, ONNX) |

La comparacion cuantitativa de precision no es posible porque Voz no publica WER en la informacion disponible. Frente a Whisper, la ventaja de Voz es la integracion nativa con Neural Engine y un SDK multi-plataforma con timestamps por palabra; la desventaja es la licencia propietaria y la ausencia de deteccion automatica de idioma.

## Limitaciones y advertencias

- Licencia source-available propietaria: no es open source; el uso comercial esta sujeto a los terminos de desert-ant-labs-source-available, que deben revisarse antes de integrar el modelo en un producto.
- No detecta el idioma automaticamente; es necesario indicarlo o usar un detector externo (el autor sugiere su modelo Ear).
- La cobertura linguistica se limita a 25 idiomas europeos; no incluye arabe, chino, japones, coreano ni lenguas asiaticas o africanas.
- El vocabulario personalizado no esta disponible en JavaScript y, segun el autor, una lista larga y generica empeora las transcripciones.
- En Android el rendimiento es notablemente inferior al de Apple; conviene ejecutar la transcripcion fuera del hilo principal y reutilizar la instancia del reconocedor.
- La primera carga tras la descarga en Apple tarda entre 10 y 30 segundos mientras Core ML prepara el modelo; se recomienda descargar y cargar durante el onboarding.
- No se publican datos sobre sesgos, tasas de alucinacion ni WER por idioma en la informacion disponible.
- El modelo esta en version 0.5.0, lo que sugiere una API y unos pesos aun en evolucion; conviene fijar la version de los pesos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/voz
- Pesos v0.5.0: https://huggingface.co/desert-ant-labs/voz/tree/v0.5.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del modelo Ear (deteccion de idioma): https://desertant.com/docs/ear/
