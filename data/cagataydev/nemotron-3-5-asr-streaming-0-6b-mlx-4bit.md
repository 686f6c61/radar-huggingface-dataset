# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit

## Resumen

`cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit` es una cuantizacion a 4 bits del modelo de reconocimiento automatico del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA, convertida al formato MLX de Apple por el usuario cagataydev. El modelo original tiene 0,6 mil millones de parametros y esta disenado para transcripcion en streaming: genera texto mientras el hablante sigue hablando, lo que lo hace adecuado para aplicaciones de baja latencia en dispositivos Apple.

La version cuantizada ocupa 478 MB en disco, lo que permite ejecutarla en iPhone, iPad y Mac con memoria unificada, sin necesidad de GPU dedicada. Soporta 34 idiomas, entre ellos espanol, ingles, aleman, frances, italiano, arabe, japones, coreano, portugues, ruso, hindi, chino, vietnamita, hebreo, neerlandes, checo, danes, polaco, noruego, sueco, tailandes, turco, bulgaro, griego, estonio, finlandes, croata, hungaro, lituano, leton, rumano, eslovaco, ucraniano, maltes y esloveno.

Su relevancia actual radica en que ofrece ASR multilingue de calidad razonable en un paquete de menos de 500 MB, ejecutable localmente en hardware de consumo Apple mediante la libreria `mlx-audio`. Es una alternativa practica a servicios cloud de transcripcion cuando se requiere privacidad, funcionamiento offline o latencia minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de NVIDIA, familia Nemotron; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor ofrece tambien versiones de 5, 6 y 8 bits |
| Idiomas soportados | 34 idiomas: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 (terminos del modelo original de NVIDIA) |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | 478 MB (4 bits); 547 MB (5 bits), 617 MB (6 bits), 756 MB (8 bits) |
| Libreria | mlx, mlx-audio |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`. Se trata de un modelo de reconocimiento automatico del habla con capacidad de streaming, es decir, que emite transcripcion parcial mientras se recibe audio. El nombre indica un tamano de 0,6 mil millones de parametros y una variante "streaming" disenada para procesamiento incremental.

Esta version concreta es una cuantizacion a 4 bits del modelo original de NVIDIA, realizada con MLX para ejecucion en silicio Apple. El autor indica que los cambios respecto al original son la conversion a MLX y la cuantizacion; no se ha reentrenado ni ajustado el modelo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 34 idiomas.
- Transcripcion en streaming: el texto aparece mientras el hablante continua hablando.
- Deteccion automatica del idioma (segun la metodologia de evaluacion del autor, el idioma lo detecta el propio modelo).
- Ejecucion local en dispositivos Apple (iOS, macOS) mediante MLX y `mlx-audio`.
- API sencilla de inferencia: `model.generate("speech.wav").text`.
- No se indica soporte de tool calling, agentes, vision, audio generativo ni modos de razonamiento extendido.

## Casos de uso

- Transcripcion offline en iPhone o iPad: el modelo cabe en 478 MB y se ejecuta con MLX en memoria unificada, permitiendo dictado y notas de voz sin conexion y sin enviar audio a la nube.
- Aplicaciones de accesibilidad: subtitulado en tiempo real de conversaciones presenciales en dispositivos Apple, aprovechando la capacidad de streaming para mostrar texto mientras se habla.
- Reuniones y entrevistas multilingues: transcripcion de audio en cualquiera de los 34 idiomas soportados, con deteccion automatica de idioma, para generar actas o notas posteriores.
- Asistentes de voz locales en macOS: integracion en aplicaciones de escritorio que necesitan convertir comandos de voz en texto sin depender de APIs externas, reduciendo latencia y preservando privacidad.
- Pipeline de subtitulos para video: generacion de transcripciones en lote de clips de audio en varios idiomas, con la ventaja de no requerir GPU dedicada en equipos Apple.
- Prototipado de investigacion en ASR: base ligera para experimentos de post-procesado, puntuacion, traduccion o evaluacion de calidad de transcripcion en entornos locales.
- Dictado en aplicaciones de productividad: integracion en editores de texto o gestores de tareas en iOS/macOS que necesitan entrada por voz con baja latencia.

## Benchmarks y rendimiento

El autor publica una evaluacion de tasa de error a nivel de palabra (WER, menor es mejor) sobre los primeros 100 clips de FLEURS por idioma, con audio limpio de frases leidas, ignorando mayusculas y puntuacion:

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 11,9 % | 8,2 % |
| 8 bits | 11,8 % | 8,3 % |

La version de 4 bits **no ha sido evaluada** con este metodo segun el autor. Con 100 clips, diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 478 MB para los pesos en 4 bits, mas el overhead de la libreria MLX y del audio en proceso. En la practica, menos de 1 GB de memoria unificada.
- GPU recomendadas: hardware Apple con silicio M1 o posterior (Mac, iPad, iPhone). No esta pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y en iPhone/iPad recientes; no aplica a GPU dedicadas convencionales.
- Opciones de despliegue: `mlx-audio` (libreria oficial para cargar y ejecutar el modelo en MLX). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y la tarea es ASR.
- Latencia y throughput: no se proporcionan cifras concretas. El modelo esta disenado para streaming de baja latencia, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit | 0,6 B | No disponible | 34 | OpenMDW-1.1 | MLX safetensors (4 bits) | Cuantizacion de NVIDIA Nemotron ASR, 478 MB |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | No disponible | 34 | OpenMDW-1.1 | No disponible | Modelo base original sin cuantizar |
| Versiones MLX 5/6/8 bits del mismo autor | 0,6 B | No disponible | 34 | OpenMDW-1.1 | MLX safetensors | 547 MB, 617 MB y 756 MB respectivamente; la de 8 bits tiene WER medido en turco e ingles |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos ASR de la misma categoria (por ejemplo, Whisper de OpenAI u otros). Se indica "no disponible".

## Limitaciones y advertencias

- La version de 4 bits no ha sido evaluada con el metodo WER del autor; el impacto de la cuantizacion a 4 bits frente a 8 bits en calidad de transcripcion es desconocido.
- El autor reporta que, en sus pruebas, el modelo a menudo pierde frases cortas en turco de uno a tres segundos, mientras que frases turcas mas largas y frases cortas en ingles funcionan bien. Este comportamiento podria afectar a otros idiomas, aunque no se detalla.
- La evaluacion publicada se limita a turco e ingles sobre 100 clips de FLEURS; no hay datos de calidad para el resto de los 34 idiomas.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados, habla solapada o vocabulario tecnico, dado el tamano reducido del modelo (0,6 B).
- La licencia OpenMDW-1.1 impone terminos especificos; es necesario revisar el enlace de licencia antes de uso comercial. El autor indica que se aplican los mismos terminos que al modelo original de NVIDIA.
- El modelo esta orientado exclusivamente a Apple MLX; no es directamente portable a otros entornos sin reconversion.
- No se proporciona informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Modelo base original: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Version 8 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Version 6 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Version 5 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
