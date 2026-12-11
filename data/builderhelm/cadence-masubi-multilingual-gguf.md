# BuilderHelm/Cadence-Masubi-Multilingual-GGUF

## Resumen

Cadence Masubi Multilingual es un modelo de reconocimiento automatico del habla (ASR) desarrollado por BuilderHelm, un estudio independiente que lo distribuye como parte de su familia de modelos Cadence y de su aplicacion de dictado ZenVoice. Se trata de un ajuste fino (fine-tune) del modelo NVIDIA Parakeet TDT 0.6B v3, sobre el que se ha realizado una continuacion de entrenamiento de 500 actualizaciones para adaptarlo al dictado offline en dispositivos Apple. El modelo conserva las 25 lenguas y el tokenizador originales del modelo base.

La relevancia actual del modelo reside en su enfoque de despliegue local: se distribuye en dos formatos, Core ML (FP16, 1,27 GB) para ejecucion nativa en Apple Silicon mediante la libreria BuilderHelmAudio, y GGUF (Q8_0, 941 MB) para su uso con parakeet.cpp y aceleracion Metal. Esto permite transcripcion de voz sin conexion en un Mac, sin depender de servicios en la nube.

Arquitectonicamente hereda el diseno TDT (Token-and-Duration Transducer) de Parakeet, con un total de 627.090.582 parametros. El modelo esta pensado exclusivamente para transcripcion de audio, no para generacion de texto libre, y su licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder + predictor + joint |
| Parametros totales | 627.090.582 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 15 y 30 segundos en el encoder |
| Tipos de cuantizacion | Q8_0 (GGUF) y FP16 (Core ML) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (masubi-step500-q8_0.gguf) y Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El modelo es una continuacion de NVIDIA Parakeet TDT 0.6B v3, un transducer que combina un encoder acustico con un predictor y una red conjunta (joint) que emite tokens y duraciones. La exportacion a Core ML divide el modelo en cinco paquetes: Preprocessor (features log-mel y normalizacion de ventana), Encoder y EncoderTail (dos etapas secuenciales con funciones de 15 y 30 segundos), Predictor y Joint. La version GGUF empaqueta los pesos, los metadatos de arquitectura y el tokenizador en un unico fichero.

El entrenamiento consistio en 500 actualizaciones sobre una NVIDIA L4, ajustando las cuatro capas superiores del encoder y las redes predictor y joint, con un presupuesto de lote de 40 segundos de audio, 50 pasos de calentamiento y comprobaciones de desarrollo cada 100 actualizaciones. Posteriormente se realizaron dos experimentos adicionales de 500 actualizaciones con mezclas de datos distintas (original y prioritaria por idioma), pero el checkpoint publicado es el del paso 500 original, seleccionado por WER de desarrollo equitativo entre idiomas. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Transcripcion de voz a texto (ASR) en 25 lenguas europeas, con deteccion automatica del idioma a partir del audio.
- Funcionamiento completamente offline en Apple Silicon, sin llamadas a servicios externos.
- Dos runtimes: Core ML via BuilderHelmAudio (Swift) y GGUF via parakeet.cpp con Metal.
- Decodificacion TDT con emision conjunta de tokens y duraciones.
- Procesamiento por ventanas de audio de 15 y 30 segundos en el encoder.
- No soporta tool calling, function calling, agentes ni generacion de texto libre.
- No dispone de modo de razonamiento (thinking), vision ni audio de salida.

## Casos de uso

- Dictado offline en macOS: integracion en aplicaciones de escritura mediante BuilderHelmAudio, transcribiendo audio del microfono sin conexion y con latencia local en un M5.
- Subtitulado de reuniones y llamadas: el modelo transcribe audio en 25 idiomas con deteccion automatica de lengua, adecuado para generar actas o subtitulos en entornos sin red.
- Procesamiento por lotes de archivos de audio: uso de parakeet.cpp con Metal para transcribir grandes volumenes de grabaciones WAV en un Mac de sobremesa.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real para usuarios con dificultades motoras, ejecutandose en el propio dispositivo y preservando la privacidad del audio.
- Transcripcion de contenido multimedia multilingue: podcasts, entrevistas o videos en lenguas europeas, con WER bajo en ingles (4,55%), frances (4,93%) y aleman (4,72%).
- Herramientas de investigacion en ASR: base para experimentos de ajuste fino adicional o para comparar el rendimiento de exportaciones Core ML frente a GGUF sobre el mismo checkpoint.

## Benchmarks y rendimiento

Evaluacion sobre 2.500 clips de FLEURS (100 por idioma) en un Apple M5, con WER ponderado equitativamente por idioma:

| Idioma | Core ML FP16 WER | GGUF Q8_0 WER |
|---|---:|---:|
| Bulgaro | 11,53% | 11,28% |
| Croata | 13,78% | 13,78% |
| Checo | 10,48% | 10,27% |
| Danes | 18,00% | 17,77% |
| Neerlandes | 7,24% | 7,37% |
| Ingles | 4,60% | 4,55% |
| Estonio | 16,98% | 16,73% |
| Finés | 12,34% | 11,84% |
| Frances | 5,22% | 4,93% |
| Aleman | 4,63% | 4,72% |
| Griego | 36,40% | no disponible en la informacion proporcionada |
| WER global | 12,61% | 12,55% |

El resto de idiomas no aparece con cifras en la informacion disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para GGUF Q8_0 (941 MB de pesos) y 1,5 GB para Core ML FP16 (1,27 GB de pesos).
- GPU recomendadas: Apple Silicon (M1 o superior); el modelo fue evaluado en un M5. Para GGUF se requiere parakeet.cpp con soporte Metal.
- Cabe en GPUs de consumo: si, en cualquier Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta ficha.
- Opciones de despliegue: BuilderHelmAudio (Swift, Core ML) y parakeet.cpp (GGUF con Metal).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | WER FLEURS |
|---|---|---|---|---|---|
| Cadence Masubi Multilingual (GGUF Q8_0) | 627 M | 25 | GGUF, Core ML | CC BY 4.0 | 12,55% global |
| NVIDIA Parakeet TDT 0.6B v3 (base) | 600 M aprox. | 25 | safetensors | no disponible en esta ficha | no disponible en esta ficha |
| Cadence Sae EN (misma familia) | no disponible | 1 (ingles) | no disponible | CC BY 4.0 | no disponible |

No se dispone de datos suficientes para comparar con alternativas como Whisper large-v3 o Canary en esta ficha.

## Limitaciones y advertencias

- El modelo es exclusivamente ASR; no genera texto libre ni razona, por lo que no debe emplearse como LLM.
- WER elevado en griego (36,40% en Core ML) y en danes (18,00%), lo que desaconseja su uso en produccion para esas lenguas sin evaluacion adicional.
- Solo se documenta soporte para Apple Silicon; no hay garantias de funcionamiento en otras plataformas.
- El checkpoint es el resultado de solo 500 actualizaciones sobre el modelo base, por lo que las mejoras respecto a Parakeet v3 pueden ser marginales.
- No se especifica el dataset de entrenamiento ni el numero de tokens, lo que limita la reproducibilidad.
- Licencia CC BY 4.0: permite uso comercial con atribucion a BuilderHelm; no se imponen restricciones adicionales conocidas.
- Riesgo de alucinacion en audio con ruido o silencios largos, comun en modelos transducer; no se documenta mitigacion especifica.
- El modelo detecta el idioma automaticamente, pero no se documenta un parametro para forzarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version Core ML: https://huggingface.co/BuilderHelm/Cadence-Masubi-Multilingual-CoreML
- Modelo ingles de la familia: https://huggingface.co/BuilderHelm/Cadence-Sae-EN
- Repositorio BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- parakeet.cpp: https://github.com/mudler/parakeet.cpp
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
