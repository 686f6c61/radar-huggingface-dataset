# coder543/nemotron-3.5-asr-streaming-0.6b-coreai

## Resumen

Nemotron 3.5 ASR Streaming 0.6B CoreAI es una conversión de los pesos oficiales de NVIDIA (`nvidia/nemotron-3.5-asr-streaming-0.6b`) a un formato de assets ejecutables sobre Apple Neural Engine mediante las APIs de Apple Core AI, publicada por el usuario coder543 bajo el paraguas del runtime Glade. No es un modelo nuevo ni un reentrenamiento: es un artefacto de despliegue optimizado para inferencia en dispositivos físicos con macOS 27 o iOS 27, con cuantización W8A16 en el encoder y FP16 en el resto de grafos. El modelo base es un sistema de reconocimiento automático del habla en streaming de aproximadamente 0,6 mil millones de parámetros, entrenado por NVIDIA para transcripción incremental con estado persistente entre actualizaciones.

La relevancia de esta conversión radica en que demuestra que un ASR multilingüe de tamaño medio puede ejecutarse íntegramente sobre la Neural Engine de un iPhone o un Mac sin intervención de la GPU, con latencias del orden de decenas de milisegundos por bloque de audio y un rendimiento medido de 50-64× en tiempo real. Cada actualización consume 1,12 segundos de audio nuevo a 16 kHz mono, manteniendo el estado de atención, convolución, subsampling y decodificador recurrente entre bloques, lo que permite transcripción continua sin reiniciar el contexto acústico.

El bundle cubre 28 idiomas, emplea greedy decoding recurrente y se distribuye como assets `.aimodel` que se especializan en el dispositivo en el primer arranque, no como modelos Core ML ni binarios precompilados. La licencia es OpenMDW 1.1, distinta de la del modelo base, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder en streaming orientado a ANE (W8A16) con subsampling causal FP16, predictor recurrente FP16 y grafos de vocabulario; decodificacion greedy recurrente |
| Parametros totales | Aproximadamente 0,6 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 56 posiciones de historia pasada en la configuracion oficial de Transformers (el bundle FluidAudio declara 42) |
| Tipos de cuantizacion | W8A16 en el encoder; FP16 en subsampling, predictor y vocabulario |
| Idiomas soportados | 28: ar, bg, cs, da, de, en, es, et, fi, fr, hi, hr, hu, it, ja, ko, nb, nl, pl, pt, ro, ru, sk, sv, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | Assets `.aimodel` para Apple Core AI, especializados en dispositivo; no son Core ML ni binarios precompilados |
| Entrada de audio | 16 kHz mono, bloques de 1,12 s por actualizacion |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un sistema ASR en streaming con encoder, subsampling causal y un predictor recurrente que mantiene estado entre llamadas, combinado con grafos de vocabulario separados. En esta conversión, el encoder se ha cuantizado a W8A16 y orientado a la Neural Engine, mientras que el subsampling causal, el predictor recurrente y los grafos de vocabulario permanecen en FP16. El estado de atención, convolución, subsampling y decodificador persiste a través de las actualizaciones, de modo que el modelo procesa audio de forma incremental sin recalcular el pasado. La decodificación es greedy y recurrente, ejecutada por el host con los datos proporcionados.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base, más allá de lo que declare la model card original de NVIDIA. La innovación técnica destacable de esta publicación no está en el entrenamiento sino en el despliegue: la especialización en dispositivo de los assets `.aimodel`, la separación de grafos para maximizar la participación de la ANE y la conservación explícita del estado recurrente entre bloques de 1,12 s. La model card advierte además que la salida proyectada del encoder superó un umbral de error numérico del 5 %, alcanzando aproximadamente un 17 % de RMS relativo en un fixture de diagnóstico, lo que sitúa la fidelidad numérica por debajo de la fuente FP32 en ese escenario concreto.

## Capacidades

- Reconocimiento automático del habla en streaming con transcripción parcial incremental y flush final.
- Transcripción multilingüe en 28 idiomas, con prompts de idioma automáticos o explícitos.
- Mantenimiento de estado acústico y de decodificación entre actualizaciones de 1,12 s de audio.
- Ejecución sobre Apple Neural Engine en macOS 27 e iOS 27, con participación verificada de la ANE en todas las llamadas de grafo medidas.
- Gestión de audio de larga duración: la grabación completa de 18 min 15 s se procesa de forma continua sin reinicios.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada distinto de voz mono a 16 kHz.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción en directo en aplicaciones iOS: el modelo procesa bloques de 1,12 s con estado persistente y entrega transcripciones parciales, adecuado para dictado, notas de voz y subtitulado en tiempo real en un iPhone 15 Pro Max con un rendimiento medido de 50,3× en tiempo real.
- Subtitulado de reuniones y videollamadas en macOS: con 64,1× de RTFx en un M3 MacBook Air, el modelo puede transcribir una conferencia de 18 minutos en unos 17 segundos de cómputo, lo que permite generar actas casi instantáneas tras la llamada.
- Procesamiento por lotes de archivos de audio en el dispositivo: la capacidad de procesar grabaciones largas de forma continua y sin conexión a red encaja en flujos de cumplimiento o archivística donde el audio no puede salir del dispositivo.
- Asistentes de voz multilingües: los 28 idiomas y los prompts de idioma permiten cubrir bases de usuarios internacionales con un único bundle, seleccionando el prompt adecuado en tiempo de ejecución.
- Accesibilidad y transcripción en vivo para personas con discapacidad auditiva: la baja latencia por bloque y la ejecución sobre ANE, sin competir por la GPU, facilitan integrarlo en apps que ya renderizan vídeo o interfaces gráficas.
- Indexación y búsqueda de contenido hablado: transcripción local de podcasts o archivos multimedia para generar índices consultables, aprovechando el rendimiento en tiempo real y el bajo consumo relativo de la Neural Engine.
- Evaluación comparativa de runtimes ASR: el bundle incluye trazas de colocación de grafos y métricas reproducibles, útil para equipos que comparan Glade frente a FluidAudio u otras implementaciones en el mismo hardware.

## Benchmarks y rendimiento

Datos medidos por el autor sobre el discurso "We choose to go to the Moon" de JFK, medianas de tres ejecuciones tras un calentamiento, sin pausas en tiempo real y excluyendo carga y E/S de archivos.

| Runtime | Extracto de 20 s | Discurso completo (1.095,3 s) | RTFx completo |
|---|---:|---:|---:|
| Glade (este bundle) | 0,300 s | 17,097 s | 64,1× |
| FluidAudio 1,12 s | 0,444 s | 25,258 s | 43,4× |

| Dispositivo | Entrada | Procesamiento | RTFx |
|---|---|---:|---:|
| iPhone 15 Pro Max, iOS 27 | 20 s | 0,386 s | 51,8× |
| iPhone 15 Pro Max, iOS 27 | 18 min 15 s | 21,785 s | 50,3× |

Precisión: WER normalizado estilo Whisper del 3,20 % (71/2.220) tanto para este bundle como para la fuente oficial FP32 en el discurso completo. En el iPhone, con normalización más simple, 124/2.219 errores frente a 122 en el Mac y 121 en FP32. En pruebas cortas en siete idiomas, 11 de 13 casos coinciden exactamente con los token IDs de la fuente; las diferencias son puntuación en alemán y un carácter chino. El autor advierte que una sola grabación no establece una clasificación general de precisión.

Trazas de colocación: 435 predicciones ANE en 435 llamadas de grafo en Mac, sin intervalos de GPU en el proceso objetivo; 8.442 predicciones ANE en 8.442 llamadas en iPhone (979 encoder, 979 subsampling, 5.506 pasos de predictor y 978 llamadas joint). Preparación completa observada: 26,54 s en Mac y 29,37 s en iPhone la primera vez, y 0,061 s y 0,082 s respectivamente con caché en un proceso nuevo.

## Requisitos de hardware

- Hardware objetivo: dispositivos físicos Apple Silicon con macOS 27 o iOS 27; los assets se especializan en el dispositivo en el primer uso.
- Huella en disco: repositorio de 0,7 GB; el modelo base ronda los 0,6 mil millones de parámetros.
- Memoria: el bundle se ejecutó en un M3 MacBook Air de 16 GB y en un iPhone 15 Pro Max; no se publica una cifra mínima de memoria.
- GPU: no se requiere GPU para la inferencia; las trazas no muestran intervalos de GPU en el proceso objetivo. La orquestación del host y la extracción de características siguen en CPU.
- Despliegue: exclusivamente mediante Apple Core AI con el runtime Glade; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de pesos en safetensors o GGUF.
- Latencia y throughput: 0,300 s para 20 s de audio en Mac y 0,386 s en iPhone; 17,097 s y 21,785 s para 18 min 15 s respectivamente.
- Preparación: entre 26 y 30 segundos la primera vez, y menos de 0,1 s con caché en un proceso nuevo; las cachés opacas del driver pueden reutilizar trabajo previo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B CoreAI (este) | ~0,6 B | 56 posiciones de historia | 28 | OpenMDW 1.1 | Assets `.aimodel` para Core AI/Glade |
| nvidia/nemotron-3.5-asr-streaming-0.6b (fuente) | ~0,6 B | 56 posiciones de historia | 28 | Segun model card de NVIDIA (no disponible en detalle) | Pesos Transformers FP32 |
| FluidAudio 1,12 s (bundle multilingue) | No disponible | 42 posiciones de historia | No disponible | No disponible | Runtime FluidAudio en Apple Silicon |

La comparación con FluidAudio no es controlada: el bundle de FluidAudio declara 42 posiciones de historia frente a las 56 de esta conversión, por lo que las diferencias de rendimiento y precisión reflejan también esa diferencia de contexto. No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- La salida proyectada del encoder superó el umbral de error numérico del 5 %, alcanzando aproximadamente un 17 % de RMS relativo en un fixture de diagnóstico; la fidelidad numérica frente a FP32 no está garantizada en todos los escenarios.
- Los frames de emisión de tokens no son alineaciones cualificadas de límites de palabra, por lo que no deben usarse para sincronización precisa a nivel de palabra.
- La validación multilingüe es limitada: siete idiomas en pruebas cortas y solo inglés con prompt explícito en el iPhone; no hay validación amplia de WER por idioma.
- Una única grabación de referencia no permite establecer una clasificación general de precisión entre modelos.
- El bundle son assets de modelo, no una aplicación: el host debe implementar extracción continua de características, preservar el estado de los grafos y ejecutar la decodificación greedy.
- La licencia OpenMDW 1.1 es distinta de la del modelo base de NVIDIA; es necesario revisar sus términos para uso comercial y redistribución.
- La especialización en dispositivo implica tiempos de preparación de decenas de segundos en el primer arranque y dependencia de cachés del driver cuyo comportamiento no es totalmente observable.
- La evidencia de colocación en ANE no mide ocupación de unidades aritméticas ni consumo energético; no se emite ninguna afirmación sobre energía.
- El modelo está atado a macOS 27 e iOS 27; no hay soporte documentado para otras plataformas o versiones anteriores.
- No se documentan sesgos específicos, pero al ser una conversión de un ASR entrenado por NVIDIA, hereda los sesgos acústicos y lingüísticos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/nemotron-3.5-asr-streaming-0.6b-coreai
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de referencia del benchmark: https://github.com/coder543/stt-bench-matrix/blob/4689df1aec5dd0e96b223caf3a9a176675c10fa5/samples/jfk_rice_16k.txt
- Repositorio stt-bench-matrix: https://github.com/coder543/stt-bench-matrix
