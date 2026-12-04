# desert-ant-labs/voz

## Resumen

Voz es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Desert Ant Labs, disenado para transcripcion en dispositivo con marcas de tiempo a nivel de palabra en 25 idiomas. Su propuesta principal es la privacidad y la eficiencia: el audio nunca abandona el dispositivo del usuario, y en plataformas Apple se ejecuta integramente en el Neural Engine, transcribiendo 10 minutos de audio en aproximadamente un segundo. El modelo se distribuye en formatos LiteRT, TFLite y ONNX, con soporte para Core ML en Apple y ONNX Runtime en el resto de plataformas.

La relevancia actual de Voz reside en su enfoque "on-device first": cubre iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con SDKs en Swift, Kotlin y JavaScript. Esto lo posiciona como una alternativa practica a servicios de transcripcion en la nube para aplicaciones que requieren privacidad, baja latencia o funcionamiento sin conectividad. El repositorio ocupa 4,4 GB y la version de pesos publicada es la v0.5.0.

No se dispone de informacion publica sobre el numero de parametros, la arquitectura interna detallada ni los datos de entrenamiento en la model card proporcionada, por lo que esos datos se indican como no disponibles a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline ASR con encoder y decoder; ejecucion via Core ML, LiteRT y ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; lectura en streaming de archivos largos) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en LiteRT/TFLite y ONNX) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | LiteRT, TFLite, ONNX, Core ML |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Resolucion de timestamps | 80 ms a nivel de palabra |
| Version de pesos | v0.5.0 |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de encoder/decoder, numero de capas, dimensiones ocultas ni mecanismo de atencion). Lo que si se describe es el pipeline de despliegue: en plataformas Apple el modelo se ejecuta en el Neural Engine mediante Core ML; en Android a traves de LiteRT con XNNPACK en CPU o GPU cuando se incluye la libreria aceleradora; en Windows mediante ONNX Runtime y DirectML sobre GPU; y en navegador y Node mediante ONNX Runtime, con WebAssembly y WebGPU para el encoder, y WebNN para el decoder cuando el navegador lo soporta.

El modelo produce transcripciones con marcas de tiempo a nivel de palabra con resolucion de 80 ms, y admite un mecanismo de vocabulario personalizado que sesga la ortografia de nombres y terminos tecnicos sin anadir palabras que no se hayan pronunciado. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste supervisado.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos, con marcas de tiempo a nivel de palabra (resolucion de 80 ms).
- Ejecucion completamente en dispositivo, sin envio de audio a servidores externos.
- Soporte de vocabulario personalizado para nombres propios y jerga, con sesgo de ortografia sin insercion de palabras no pronunciadas (no disponible en JavaScript).
- Procesamiento en streaming de archivos largos: la lectura por fragmentos permite transcribir grabaciones de cinco horas con el mismo consumo de memoria que una de cinco minutos.
- Aceleracion por hardware: Neural Engine en Apple, XNNPACK/GPU en Android, DirectML en Windows, WebGPU y WebNN en navegador.
- API unificada en Swift, Kotlin y JavaScript, con SDKs que gestionan la descarga y el almacenamiento del modelo en el dispositivo.
- No incluye deteccion automatica de idioma; el autor recomienda usar su modelo Ear para identificar el idioma antes de transcribir.

## Casos de uso

- Transcripcion de reuniones en aplicaciones moviles: el modelo procesa audio multi-turno con marcas de tiempo por palabra, lo que permite generar actas con atribucion temporal y mantener el audio en el dispositivo por motivos de privacidad.
- Subtitulado de video en el navegador: mediante WebGPU y WebAssembly, la transcripcion se ejecuta en el cliente con marcas de tiempo de 80 ms, adecuadas para generar subtitulos sincronizados sin subir el video a un servidor.
- Notas de voz en macOS e iOS: la ejecucion en el Neural Engine permite transcribir 10 minutos de audio en aproximadamente un segundo, lo que hace viable la transcripcion instantanea al dictar.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones o contenido audiovisual en Android, Linux y Windows, con soporte de vocabulario personalizado para nombres de personas.
- Procesamiento por lotes en servidores Node: la version JavaScript con ONNX Runtime en CPU permite transcribir archivos en backend sin dependencias nativas, util para pipelines de ingestion de audio.
- Herramientas de periodismo y entrevistas: el procesamiento por fragmentos permite transcribir grabaciones de varias horas con memoria constante, y el vocabulario personalizado mejora la precision de nombres y terminos especificos del tema.
- Integracion en apps de videollamadas o grabacion: el SDK de Kotlin y Swift permite descargar el modelo durante el onboarding y reutilizar la instancia del reconocedor para evitar latencias de carga.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad en Apple Neural Engine | 10 minutos de audio en aproximadamente 1 segundo |
| Factor de tiempo real (Chromium, M5) | 125x |
| Factor de tiempo real (Chromium, M1) | 38x |
| Factor de tiempo real (Safari) | 35x |
| Tiempo de carga inicial tras descarga (Apple) | 10-30 s (preparacion Core ML para Neural Engine) |
| Tiempo de carga posterior (Apple) | 0,2 s |
| Word error rate | Coincide con la build de Core ML en la version de navegador (sin cifra publicada) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM y memoria: no se especifican requisitos minimos de memoria; el repositorio de pesos ocupa 4,4 GB, aunque el SDK descarga solo lo necesario para cada plataforma.
- Apple: ejecucion en Neural Engine (iPhone, iPad, Mac, Apple TV, Vision Pro); no requiere GPU dedicada.
- Android: LiteRT con XNNPACK en CPU o GPU si se incluye la libreria aceleradora; el autor advierte factores de tiempo real muy inferiores a los del Neural Engine.
- Windows: ONNX Runtime con DirectML sobre GPU.
- Navegador: WebGPU para el encoder y WebNN para el decoder cuando esta disponible (por ejemplo, Chromium en Mac); en su defecto, ejecucion en WebAssembly.
- Node: ONNX Runtime en CPU; requiere instalar `onnxruntime-node` manualmente.
- Despliegue: SDKs oficiales de Desert Ant Labs (Swift, Kotlin, JavaScript); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 125x tiempo real en M5 con Chromium, 38x en M1, 35x en Safari; en Android el rendimiento es considerablemente menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Voz (Desert Ant Labs) | no disponible | no disponible | 25 | source-available | On-device (Core ML, LiteRT, ONNX) |
| Whisper (OpenAI) | 39M-1,55B | 30 s por ventana | ~99 | MIT | On-device y servidor (varias implementaciones) |
| Parakeet (NVIDIA) | ~0,6B | no disponible | principalemente ingles | CC-BY-4.0 | GPU NVIDIA |
| Moonshine (Useful Sensors) | 27M-61M | variable | ingles | MIT | On-device |

La comparativa se basa en caracteristicas generales de modelos ASR conocidos; no se dispone de datos de rendimiento comparativo publicados para Voz en la informacion proporcionada. Voz destaca por su cobertura de 25 idiomas con marcas de tiempo por palabra y su despliegue multi-plataforma, mientras que Whisper ofrece una licencia permisiva (MIT) y mayor numero de idiomas, y Parakeet y Moonshine estan mas orientados a ingles y a hardware especifico.

## Limitaciones y advertencias

- La licencia es source-available (desert-ant-labs-source-available), no open source; es necesario revisar los terminos en https://license.desertant.com/ antes de uso comercial.
- No incluye deteccion automatica de idioma; es necesario identificar el idioma previamente con otro modelo (Ear) o conocerlo de antemano.
- El rendimiento en Android es notablemente inferior al de Apple Neural Engine, segun advierte el propio autor.
- La carga inicial en Apple tras la descarga tarda entre 10 y 30 segundos mientras Core ML prepara el modelo; conviene hacerla durante el onboarding.
- El vocabulario personalizado no esta disponible en JavaScript, y listas genericas o demasiado largas pueden empeorar las transcripciones.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni datos de entrenamiento, lo que limita la evaluacion de riesgos.
- El modelo esta orientado a 25 idiomas europeos; no cubre otras familias linguisticas.
- No se publican cifras de word error rate por idioma, solo la afirmacion de que la version de navegador iguala a la de Core ML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/voz
- Pesos v0.5.0: https://huggingface.co/desert-ant-labs/voz/tree/v0.5.0
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Documentacion de Ear (deteccion de idioma): https://desertant.com/docs/ear/
- Paquete npm: https://www.npmjs.com/package/@desert-ant-labs/voz
