# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B en version MLX de 8 bits es una cuantizacion del modelo de reconocimiento automatico del habla (ASR) de NVIDIA, realizada por el usuario cagataydev para ejecutarse en el framework MLX de Apple. El modelo original, de 0,6 mil millones de parametros, esta disenado para transcripcion en streaming: genera texto mientras el hablante sigue hablando, lo que lo hace adecuado para aplicaciones en tiempo real sobre dispositivos Apple.

Esta version cuantizada a 8 bits ocupa 756 MB en disco (el repositorio completo pesa 0,8 GB) y mantiene una precision practicamente identica a la del modelo original sin cuantizar: 11,8 % de tasa de error de palabras (WER) en turco y 8,3 % en ingles, frente al 11,9 % y 8,2 % del original. Soporta 34 idiomas, entre ellos espanol, ingles, aleman, frances, arabe, japones, coreano, chino, hindi y la mayoria de lenguas europeas.

Su relevancia radica en que permite desplegar ASR multilingue en streaming directamente en macOS e iOS mediante `mlx-audio`, sin depender de servidores externos, con un peso inferior a 1 GB y una degradacion minima por la cuantizacion. La licencia OpenMDW-1.1 del modelo original se mantiene en esta version derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 0,6 B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); tambien disponibles 6, 5 y 4 bits en repositorios del mismo autor |
| Idiomas soportados | 34: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original en la documentacion proporcionada. Se trata de un modelo de NVIDIA de 0,6 B de parametros orientado a reconocimiento automatico del habla en modo streaming, es decir, con capacidad de emitir transcripcion parcial mientras se recibe audio. El modelo base es `nvidia/nemotron-3.5-asr-streaming-0.6b`.

La version aqui descrita es una conversion a MLX y cuantizacion a 8 bits realizada por cagataydev, sin reentrenamiento. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del corpus) ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La evaluacion del autor indica que la cuantizacion a 8 bits no degrada de forma apreciable la precision respecto al modelo original.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 34 idiomas.
- Transcripcion en streaming: el texto se genera mientras el hablante continua hablando.
- Deteccion automatica del idioma en la transcripcion (segun la metodologia de evaluacion del autor).
- Ejecucion local en dispositivos Apple mediante el framework MLX y la libreria `mlx-audio`.
- Orientado a despliegue en iOS y macOS (tag `ios`).
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica ni marcas de tiempo en la informacion disponible.

## Casos de uso

- Dictado por voz en aplicaciones iOS y macOS: el modelo cabe en 756 MB y se ejecuta en local con MLX, permitiendo dictado sin conexion y sin enviar audio a servidores externos, con transcripcion incremental mientras el usuario habla.
- Subtitulado en tiempo real de reuniones o videollamadas: la naturaleza streaming del modelo permite generar subtitulos parciales durante la conversacion; es adecuado para reuniones en cualquiera de los 34 idiomas soportados.
- Asistentes de voz integrados en apps nativas de Apple: la inferencia local con `mlx-audio` reduce la latencia y elimina la dependencia de APIs en la nube, algo critico para interacciones conversacionales.
- Transcripcion de notas de voz y mensajes de audio: el modelo puede procesar grabaciones cortas en ingles y en la mayoria de lenguas europeas; conviene validar el rendimiento en frases muy cortas en turco, donde el autor reporta fallos frecuentes en fragmentos de 1 a 3 segundos.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en aplicaciones locales, aprovechando el soporte multilingue y la ejecucion en dispositivo.
- Procesamiento de audio en entornos con privacidad estricta: al ejecutarse completamente en local, es apto para aplicaciones sanitarias, legales o corporativas donde el audio no puede salir del dispositivo.
- Prototipado rapido de pipelines ASR: la API de `mlx-audio` permite cargar el modelo y transcribir un fichero WAV en pocas lineas de Python, util para experimentacion en equipos Apple.

## Benchmarks y rendimiento

El autor publica una evaluacion de tasa de error de palabras (WER, menor es mejor) sobre los primeros 100 clips de los conjuntos de test FLEURS de cada idioma, con audio limpio de frases leidas, deteccion de idioma por el propio modelo, ignorando mayusculas y puntuacion, y contando "17" igual que "seventeen":

| Version | Turco (WER) | Ingles (WER) |
|---|---|---|
| Original sin cuantizar | 11,9 % | 8,2 % |
| 8 bits (esta version) | 11,8 % | 8,3 % |

El autor advierte que, con 100 clips, diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- Tamanio en disco: 756 MB para la version de 8 bits; el repositorio completo ocupa 0,8 GB.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; por el tamanio de pesos (756 MB) mas las activaciones, el modelo esta pensado para ejecutarse en memoria unificada de equipos Apple.
- GPU recomendadas: no se especifican; el modelo usa MLX, por lo que esta orientado a chips Apple Silicon (M1 y posteriores) y a dispositivos iOS compatibles.
- Compatibilidad con GPU de consumo: no aplica a GPUs NVIDIA/AMD, ya que el formato MLX es especifico del ecosistema Apple; no hay version GGUF documentada en esta ficha.
- Opciones de despliegue: `mlx-audio` (libreria `mlx_audio.stt`), con carga mediante `load("cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit")` y transcripcion con `model.generate("speech.wav").text`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo indica que el modelo emite texto en streaming mientras el hablante sigue hablando.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. Se ofrece una comparativa de variantes del mismo modelo, que son las alternativas directamente documentadas:

| Modelo | Parametros | Cuantizacion | Tamanio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b (original) | 0,6 B | sin cuantizar | no disponible | OpenMDW-1.1 | Hugging Face (nvidia) |
| nemotron-3.5-asr-streaming-0.6b-mlx-8bit (este) | 0,6 B | 8 bits | 756 MB | OpenMDW-1.1 | Hugging Face (cagataydev) |
| nemotron-3.5-asr-streaming-0.6b-mlx-6bit | 0,6 B | 6 bits | 617 MB | OpenMDW-1.1 | Hugging Face (cagataydev) |
| nemotron-3.5-asr-streaming-0.6b-mlx-5bit | 0,6 B | 5 bits | 547 MB | OpenMDW-1.1 | Hugging Face (cagataydev) |
| nemotron-3.5-asr-streaming-0.6b-mlx-4bit | 0,6 B | 4 bits | 478 MB | OpenMDW-1.1 | Hugging Face (cagataydev) |

No hay comparativa con otros modelos ASR (por ejemplo, Whisper u otros) en la informacion disponible.

## Limitaciones y advertencias

- El autor reporta que, en sus pruebas, el modelo falla a menudo con frases cortas en turco de 1 a 3 segundos, mientras que frases turcas mas largas y frases cortas en ingles funcionan correctamente.
- La evaluacion se realizo sobre audio limpio de frases leidas (FLEURS); el rendimiento en audio ruidoso, conversacional o con acentos no esta documentado.
- Con solo 100 clips por idioma, las diferencias de aproximadamente un punto de WER pueden ser ruido estadistico.
- El modelo esta cuantizado a 8 bits; aunque la degradacion medida es minima en turco e ingles, no se han publicado evaluaciones de la cuantizacion en el resto de los 32 idiomas.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; no se detallan en la informacion disponible las restricciones concretas de dicha licencia.
- El formato MLX limita el despliegue a hardware y software de Apple; no es directamente utilizable en servidores Linux con GPU NVIDIA sin reconversion.
- No se documentan mecanismos de puntuacion, marcas de tiempo, diarizacion ni deteccion de silencios, lo que puede requerir postprocesado en produccion.
- Riesgo de alucinacion en transcripcion: no se aportan datos especificos sobre inserciones o texto inventado en audio ambiguo o silencioso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Version 6 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Version 5 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Version 4 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
