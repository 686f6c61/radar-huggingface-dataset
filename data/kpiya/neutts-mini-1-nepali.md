# kpiya/neutts-mini-1-nepali

## Resumen

kpiya/neutts-mini-1-nepali es un ajuste fino (finetune) del modelo de sintesis de voz NeuTTS Mini 1 de Neuphonic, especializado en nepalí escrito en devanagari. Lo desarrolla Kashav Piya (usuario kpiya en Hugging Face) a partir de 40 horas de audio en nepalí, con el objetivo de permitir que dispositivos cotidianos, como telefonos Android, lean texto nepalí en voz alta sin conexion.

El modelo combina una estructura backbone-decoder de aproximadamente 10,7 millones de parametros, distribuida en archivos GGUF cuantizados (el backbone en formato q8_0 y el decoder en su propio GGUF), con un frontend que convierte el texto en devanagari a simbolos internos del tokenizador. La suma de pesos del backbone y del decoder ocupa 75,3 MiB, lo que le permite ejecutarse en CPU y en navegador mediante WebAssembly SIMD.

Su relevancia actual radica en que cubre un nicho poco atendido: TTS de calidad razonable para nepalí (codigo ISO 639-1 "ne"), un idioma con escasos recursos en modelos abiertos de voz. Ademas, el proyecto incorpora clonacion de voz con voces de referencia y publica metricas de rendimiento en dispositivos reales, lo que facilita evaluar su viabilidad en despliegues de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone + decoder estilo MiniTTS (NeuTTS Mini 1) con frontend de texto en nepalí |
| Parametros totales | 10.731.473 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | GGUF, backbone en q8_0; decoder en GGUF; voice encoder upstream en q8_0 |
| Idiomas soportados | nepalí (ne) como idioma de sintesis; las voces de referencia son en ingles |
| Licencia | neutts-open-license-1.1 |
| Formato de pesos | GGUF (backbone, decoder y voice encoder separados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NeuTTS Mini 1 de Neuphonic, que separa el pipeline en un backbone (modelo de lenguaje que procesa simbolos foneticos o tokens internos) y un decoder de audio que genera la forma de onda. Sobre esa base, el autor anadio un vocabulario y embeddings especificos para nepalí y ajusto el backbone con 40 horas de habla nepalí. El decoder no se modifico respecto al modelo original. El encoder de voz, necesario para la clonacion, proviene del repositorio upstream y se distribuye por separado.

El entrenamiento se realizo como finetune del checkpoint neuphonic/neutts-mini-1. No se detallan en la model card los hiperparametros, la composicion exacta del corpus de 40 horas ni si hubo etapas de refinamiento con tecnicas tipo RLHF o DPO. La inferencia requiere un frontend propio (pronounce.py) que transforma el texto devanagari a los simbolos que espera el tokenizador, y un runtime parcheado de NeuTTS; el paquete no funciona directamente en un pipeline estandar de Transformers. La generacion de audio se produce en WAV mono a 24 kHz.

## Capacidades

- Sintesis de voz (text-to-speech) de texto nepalí en devanagari, con salida en WAV mono a 24 kHz.
- Clonacion de voz mediante perfil de voz generado a partir de una grabacion de referencia de 5 a 8 segundos en mono, 24 kHz, 16 bits PCM.
- Voces predefinidas de ejemplo (Amelia y Oscar) procedentes de las referencias de Neuphonic.
- Ejecucion local en CPU, con soporte de despliegue en navegador mediante WebAssembly SIMD.
- Control de reproducibilidad mediante semilla (por ejemplo, seed 43) y numero de hilos configurable.
- Normalizacion y reglas de pronunciacion para nepalí (en RC3 se actualizan "बढ्यौँ" y la palabra final "पक्व").
- No es un modelo de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: sus capacidades se limitan al dominio TTS.

## Casos de uso

- Lectura de noticias y articulos en nepalí en dispositivos Android de gama media: el modelo requiere 75,3 MiB de pesos y puede ejecutarse en CPU; en un Samsung SM-A146U1 (Android 15) genera 32,58 s de audio en 18,03 s (factor de tiempo real 0,554), adecuado para lectura de boletines o articulos.
- Asistencia de accesibilidad para personas con discapacidad visual: la inferencia local sin conexion y el soporte de WebAssembly permiten integrar la lectura de pantalla en navegadores o aplicaciones sin enviar texto a la nube.
- Clonacion de voz para locuciones personalizadas: con una grabacion de 5 a 8 segundos y el voice encoder upstream, se puede crear un perfil de voz para narracion de contenidos propios, siempre que se disponga de autorizacion y se mantenga el perfil en privado.
- Aplicaciones educativas de aprendizaje de nepalí: el modelo lee frases cortas en devanagari con voces diferenciadas (Amelia y Oscar), util para ejercicios de pronunciacion o material didactico offline.
- Locucion de avisos y mensajes institucionales en nepalí: la generacion rapida en equipos de escritorio (en un Apple M5 Pro, 30,90 s de audio en 2,55 s, factor 0,082) permite procesar por lotes textos de anuncios y generar archivos WAV para difusion.
- Prototipado de interfaces conversacionales en nepalí: aunque el modelo no gestiona dialogos, puede conectarse como componente de salida de voz en asistentes sencillos, siempre que se combine con un modulo de texto separado.
- Investigacion sobre TTS de bajos recursos: el repositorio incluye reglas de pronunciacion, scripts de compilacion (build_runtime.sh), sumas de verificacion SHA256 y un benchmark reproducible, lo que facilita estudios comparativos de sintesis de voz en idiomas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS). La model card si incluye una tabla de rendimiento medida en tiempo de generacion:

| Dispositivo | Audio generado | Tiempo de generacion | Factor de tiempo real |
|---|---:|---:|---:|
| Samsung SM-A146U1 (Android 15) | 32,58 s | 18,03 s | 0,554 |
| Apple M5 Pro (macOS) | 30,90 s | 2,55 s | 0,082 |

Las mediciones usan voz Amelia, cinco frases cortas repetidas tres veces, incluyen la carga del modelo y excluyen la reproduccion y la configuracion de la voz. Las cifras corresponden a las reglas de pronunciacion originales RC2; RC3 mantiene los mismos pesos y actualiza dos reglas de pronunciacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 75,3 MiB de pesos (backbone mas decoder) en cuantizacion q8_0, segun la model card; el voice encoder se descarga aparte como GGUF q8_0.
- GPU recomendadas: no disponibles; el modelo esta disenado para ejecucion en CPU y no requiere GPU dedicada.
- Cabe en cualquier dispositivo con CPU y memoria libre suficiente para unos cientos de MiB durante la carga (telefonos Android, portatiles, navegador con WebAssembly SIMD).
- Opciones de despliegue: runtime parcheado de NeuTTS con CLI (build_runtime.sh y native-build/neutts), soporte nativo en macOS y Android; navegador via WebAssembly SIMD en la demo de Hugging Face Spaces; no funciona directamente con pipelines estandar de Transformers.
- Latencia y throughput: factor de tiempo real 0,554 en Samsung SM-A146U1 y 0,082 en Apple M5 Pro, segun las mediciones publicadas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kpiya/neutts-mini-1-nepali | 10,73 M | TTS, GGUF q8_0 | nepalí (ne) | neutts-open-license-1.1 | Hugging Face, demo en Spaces, codigo en GitHub |
| neuphonic/neutts-mini-1 | no disponible | TTS, GGUF | no disponible en la informacion | neutts-open-license-1.1 | Repositorio upstream en Hugging Face |
| Otros TTS para nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado es el modelo base neuphonic/neutts-mini-1, del que este finetune hereda arquitectura, decoder y licencia, y al que anade vocabulario, embeddings y soporte de nepalí. No se dispone en la informacion de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La model card marca el modelo como experimental, por lo que no conviene asumirlo listo para produccion sin validacion propia.
- No funciona directamente en un pipeline estandar de Transformers: requiere el frontend de nepalí incluido y un runtime de NeuTTS parcheado.
- La clonacion de voz necesita solicitar el voice encoder upstream con cuenta autorizada de Hugging Face y completar los pasos de acceso en la pagina de Neuphonic.
- El perfil de voz generado y la grabacion de referencia contienen datos biometricos; el autor recomienda mantenerlos en privado y usar solo voces con autorizacion.
- El idioma de sintesis es nepalí (ne); las voces de referencia por defecto (Amelia y Oscar) proceden del modelo original en ingles.
- No se han publicado datos de sesgos, tasas de alucinacion o calidad subjetiva del audio mas alla de los ejemplos de la model card.
- La licencia neutts-open-license-1.1 es una licencia personalizada, no una licencia estandar de codigo abierto; es necesario revisar sus condiciones antes de un uso comercial.
- El rendimiento en la model card se midio con reglas de pronunciacion RC2; RC3 mantiene los pesos pero cambia dos reglas de pronunciacion, por lo que pequeñas variaciones de pronunciacion son esperables.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que indica una adopcion todavia muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kpiya/neutts-mini-1-nepali
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kpiya/nepali-voice
- Codigo fuente en GitHub: https://github.com/kashavpiya/neutts-mini-1-nepali
- Modelo base (Neuphonic NeuTTS Mini 1): https://huggingface.co/neuphonic/neutts-mini-1
- Licencia del modelo base: https://huggingface.co/neuphonic/neutts-mini-1/blob/0d00c58515ae2063ef41a9781a64005a0bab6ed0/LICENSE
- Runtime de NeuTTS (upstream): https://github.com/neuphonic/neutts
- Voice encoder upstream: https://huggingface.co/neuphonic/neutts-mini-1/blob/0d00c58515ae2063ef41a9781a64005a0bab6ed0/neutts-voice-encoder-q8_0.gguf
