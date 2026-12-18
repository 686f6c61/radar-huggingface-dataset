# debdut/fluid-speech-pro-coreml-q4

## Resumen

`debdut/fluid-speech-pro-coreml-q4` es una conversion a CoreML del modelo de reconocimiento automatico del habla (ASR) `FluidVoice-Labs/fluid-speech-pro`, empaquetada para ejecutarse en el Neural Engine (ANE) y la GPU Metal de los chips Apple. El modelo original emplea la arquitectura Parakeet TDT (Transducer) de NVIDIA, un modelo de tipo transducer con encoder y decoder separados, y esta version lo divide en un modulo de pre-encodeo, tres encoders cuantizados a 4 bits para el ANE y un decoder en formato binario para Metal.

El repo ocupa aproximadamente 0.4 GB y esta orientado a inferencia local de baja latencia en macOS/iOS. Segun la model card, soporta 25 idiomas europeos (entre ellos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, sueco, etc.) y reporta metricas de referencia del modelo MLX `q4` con WER 12.26% y CER 3.12%. La relevancia actual radica en que permite desplegar ASR multilingue de calidad en hardware de consumo Apple sin GPU dedicada, con tiempos de carga de 0.28 s y un encoder que procesa una ventana de 15.36 s en 0.083 s (185.2x RTFx).

No se dispone de informacion sobre el pipeline de Hugging Face, la licencia ni el numero de parametros del modelo en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer ASR), dividida en pre-encoder, 3 encoders ANE y decoder Metal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 15.36 s en la metrica del encoder) |
| Tipos de cuantizacion | 4 bits (encoders ANE); referencia MLX `q4` |
| Idiomas soportados | 25 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | no disponible |
| Formato de pesos | CoreML `.mlmodelc` (ANE) + `decoder_metal.bin` (Metal) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT (Transducer), un diseno de reconocimiento automatico del habla que combina un encoder acustico con un decoder predictor y un modulo de joint para producir transcripciones. En esta conversion a CoreML, el encoder se fragmenta en tres submodelos `encoder_ane_*.mlmodelc` cuantizados a 4 bits y optimizados para ejecutarse en el Neural Engine de Apple, mientras que el decoder se exporta como `decoder_metal.bin` para ejecutarse en la GPU Metal. Un modulo `pre_encode.mlmodelc` realiza el preprocesado de la entrada de audio antes de los encoders.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales mas alla de la propia fragmentacion ANE/Metal y la cuantizacion a 4 bits.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 25 idiomas europeos.
- Transcripcion de audio con arquitectura transducer (Parakeet TDT), adecuada para streaming y procesado por ventanas.
- Ejecucion hibrida en Neural Engine (ANE) y GPU Metal de Apple.
- Inferencia local de baja latencia: carga en 0.28 s y encoder a 185.2x RTFx para ventanas de 15.36 s.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: el modelo es exclusivamente ASR.
- No se documenta soporte de modo thinking ni capacidades de audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion local en macOS/iOS: el modelo puede integrarse en aplicaciones nativas Apple para transcribir audio en tiempo real aprovechando el ANE, con latencias de encoder de 0.083 s por ventana de 15.36 s, lo que permite experiencias de dictado casi instantaneas sin conexion a la nube.
- Subtitulado y actas de reuniones multilingues: con 25 idiomas europeos soportados, es adecuado para generar transcripciones de reuniones o videos en espanol, ingles, frances, aleman, etc., procesando el audio por ventanas de 15.36 s.
- Asistentes de voz offline en dispositivos Apple: el empaquetado CoreML permite desplegar ASR en iPhone, iPad o Mac sin GPU dedicada, reduciendo el consumo energetico al ejecutar los encoders en el ANE.
- Pipelines de accesibilidad: transcripcion de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio y moviles Apple, con privacidad al no enviar audio a servidores externos.
- Procesado por lotes de archivos de audio: el alto RTFx (185.2x) permite transcribir grandes volumenes de grabaciones en estaciones Mac con chip Apple para indexacion o analisis posterior.
- Integracion en herramientas de notas y productividad: dictado por voz en editores de texto, correo o aplicaciones de notas que requieran transcripcion multilingue local y de baja latencia.
- Evaluacion y benchmarking de ASR en hardware Apple: util para investigadores que quieran medir el rendimiento de Parakeet TDT en ANE/Metal frente a referencias MLX `q4` (WER 12.26%, CER 3.12%).

## Benchmarks y rendimiento

Datos reportados en la model card (referencia MLX `q4` y metricas de ejecucion):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 0.28 s |
| Encoder (ventana 15.36 s) | 0.083 s |
| Encoder RTFx | 185.2x |
| WER (referencia MLX `q4`) | 12.26% |
| CER (referencia MLX `q4`) | 3.12% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo ocupa 0.4 GB, por lo que la huella en memoria es reducida; no se especifica un valor exacto de RAM/VRAM en la informacion disponible.
- GPU recomendadas: chips Apple con Neural Engine (serie M) y GPU Metal; no aplica a GPU NVIDIA/AMD en esta build CoreML.
- Compatibilidad con consumer GPU: si, en hardware Apple (Mac con chip M1/M2/M3/M4 o dispositivos iOS compatibles con CoreML y ANE); no es ejecutable en GPUs de consumo NVIDIA/AMD en este formato.
- Opciones de despliegue: CoreML (`coremltools`), con `CompiledMLModel` para cargar `pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc` y `decoder_metal.bin`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: carga 0.28 s, encoder 0.083 s por ventana de 15.36 s (185.2x RTFx).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/fluid-speech-pro-coreml-q4 | no disponible | no disponible (ventana 15.36 s) | WER 12.26% / CER 3.12% (ref. MLX q4) | no disponible | Hugging Face (CoreML, Apple) |
| FluidVoice-Labs/fluid-speech-pro (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Referencia MLX `q4` | no disponible | no disponible | WER 12.26% / CER 3.12% | no disponible | MLX (Apple) |

No se dispone de datos suficientes para comparar con alternativas ASR de otros autores (por ejemplo Whisper o Parakeet TDT original de NVIDIA) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario consultar el repo original `FluidVoice-Labs/fluid-speech-pro` antes de usarlo en produccion.
- Dependencia de hardware Apple: esta build CoreML/ANE/Metal no es portable a GPU NVIDIA/AMD ni a entornos Linux/Windows sin recompilacion.
- Alcance limitado a ASR: no realiza generacion de texto, razonamiento, codigo ni otras tareas; no debe esperarse comportamiento de modelo de lenguaje general.
- Idiomas limitados a 25 lenguas europeas; no se documenta soporte para otras lenguas.
- Riesgo de errores de transcripcion: el WER de referencia es 12.26% y el CER 3.12%, lo que implica una tasa no despreciable de errores en condiciones de audio reales.
- No se documentan sesgos conocidos ni comportamiento en dominios especificos (audio con ruido, acentos, jerga tecnica).
- No se especifica el pipeline de Hugging Face ni el numero de parametros, lo que dificulta estimar requisitos de memoria en escenarios de mayor ventana o batching.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/fluid-speech-pro-coreml-q4
- Modelo original referenciado en la model card: `FluidVoice-Labs/fluid-speech-pro` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
