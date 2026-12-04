# aoiandroid/nb-whisper-small-whisperkit-coreml

## Resumen

NB-Whisper small en formato WhisperKit CoreML es una conversión de formato del modelo de reconocimiento automático del habla NbAiLab/nb-whisper-small, desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket). No se trata de un modelo nuevo: el repositorio de aoiandroid empaqueta los pesos ya convertidos a CoreML (procedentes de Barrymanalow/nb-whisper-coreml, generados con argmaxinc/whisperkittools) e incorpora el tokenizador para que WhisperKit lo cargue sin descargas adicionales en aplicaciones iOS y macOS.

El modelo resuelve la transcripción de audio en noruego en sus dos estándares escritos (bokmål y nynorsk), además de la etiqueta genérica "no". Su relevancia práctica está en el despliegue en dispositivos Apple: los tres componentes CoreML (MelSpectrogram, AudioEncoder y TextDecoder) permiten inferencia local en el Neural Engine sin depender de servicios en la nube, algo crítico para aplicaciones de accesibilidad, subtitulado o dictado con requisitos de privacidad.

La arquitectura subyacente es la de Whisper small de OpenAI, un transformer encoder-decoder con aproximadamente 244 millones de parámetros y una ventana de contexto de audio de 30 segundos, afinado por NbAiLab sobre datos noruegos. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), convertido a CoreML |
| Parametros totales | ~244 millones (heredados de Whisper small; no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos por segmento (estandar Whisper) |
| Tipos de cuantizacion | Pesos CoreML en precision de la conversion original; no se detallan variantes de cuantizacion |
| Idiomas soportados | Noruego: bokmal (nb), nynorsk (nn), etiqueta generica "no" |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (.mlmodelc): MelSpectrogram, AudioEncoder, TextDecoder; tokenizador en JSON |
| Tamano del repositorio | 0,5 GB |
| Libreria de despliegue | WhisperKit |

## Arquitectura y entrenamiento

El modelo base NbAiLab/nb-whisper-small parte de Whisper small de OpenAI y se afina sobre datos de habla noruega recopilados por la Biblioteca Nacional de Noruega. La arquitectura es la clasica de Whisper: un encoder que procesa el espectrograma mel del audio y un decoder autorregresivo que genera tokens de transcripcion, con tokens especiales de idioma y de tarea. Los detalles del dataset de afinado (numero de horas, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio concreto es de empaquetado: la conversion a CoreML separa el pipeline en tres modelos (MelSpectrogram, AudioEncoder, TextDecoder) que WhisperKit encadena en el dispositivo, y se anaden los ficheros del tokenizador (tokenizer.json, vocab.json, merges.txt, added_tokens.json, special_tokens_map.json, normalizer.json, preprocessor_config.json) para evitar descargas en tiempo de ejecucion. La conversion se realizo con argmaxinc/whisperkittools sobre el commit cd3550b23ae5c90a37614c842656125d4676229e de Barrymanalow/nb-whisper-coreml.

## Capacidades

- Transcripcion de voz a texto en noruego (bokmal y nynorsk) con deteccion de segmentos y marcas temporales propias de Whisper.
- Ejecucion local en dispositivos Apple mediante CoreML y WhisperKit, sin conexion a red.
- Procesamiento por ventanas de 30 segundos, adecuado para audio continuo con segmentacion automatica.
- Soporte de la etiqueta de idioma "no" y de las variantes nb y nn en el decoder.
- No incluye vision, audio generativo, tool calling ni modo de razonamiento extendido; es un modelo exclusivamente ASR.
- Capacidades multilingues limitadas al noruego: no se debe esperar transcripcion fiable de otros idiomas.

## Casos de uso

- Dictado por voz en aplicaciones iOS: integracion de WhisperKit con los modelos CoreML para transcribir en local mientras el usuario habla, sin enviar audio a servidores y con latencia baja gracias al Neural Engine.
- Subtitulado de contenido audiovisual noruego: generacion de subtitulos con marcas temporales en videos de formacion interna, archivos de television o podcasts, usando la ventana de 30 segundos para segmentar el audio.
- Actas y notas de reunion: transcripcion de reuniones en noruego en una app de escritorio macOS, aprovechando que el modelo funciona sin conexion y cumple requisitos de privacidad de datos.
- Accesibilidad para personas con discapacidad auditiva: conversion en tiempo real de conversaciones presenciales en noruego a texto en pantalla en un iPhone o iPad.
- Archivado y busqueda de fondos orales: transcripcion por lotes de grabaciones historicas noruegas para indexacion y busqueda textual en bibliotecas y archivos.
- Prototipado rapido de funciones de voz: validacion de un flujo de ASR noruego en una app antes de invertir en infraestructura de servidores, dado el bajo tamano del repositorio (0,5 GB) y la licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | NB-Whisper small | OpenAI Whisper small |
|---|---|---|
| FLEURS bokmal, WER (%) | 8,3 | 29,6 |

Dato publicado en arXiv 2402.01917 y citado en la model card. No se han publicado en la informacion disponible resultados adicionales (por ejemplo, nynorsk, Common Voice ni latencia medida en dispositivo).

## Requisitos de hardware

- Inferencia en dispositivos Apple con Neural Engine: iPhone y iPad con chip A12 o superior, y Macs con chip Apple Silicon (M1 en adelante) son los objetivos naturales de CoreML.
- VRAM o memoria unificada: no se especifica en la informacion disponible; el repositorio de 0,5 GB sugiere un consumo de memoria moderado, compatible con moviles de gama media-alta.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este formato; los .mlmodelc estan pensados para el runtime de Apple. Para GPU NVIDIA habria que usar los pesos originales de NbAiLab/nb-whisper-small en otro formato.
- Despliegue: WhisperKit es la via prevista; alternativas para el modelo base incluyen transformers, faster-whisper o whisper.cpp, pero no con estos artefactos CoreML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| nb-whisper-small-whisperkit-coreml (este) | ~244 M | Noruego (nb, nn, no) | 30 s por ventana | Apache-2.0 | CoreML |
| NbAiLab/nb-whisper-small | ~244 M | Noruego (nb, nn, no) | 30 s por ventana | Apache-2.0 | safetensors / transformers |
| OpenAI Whisper small | ~244 M | Multilingue (99 idiomas) | 30 s por ventana | MIT | PyTorch y conversiones |
| NbAiLab/nb-whisper-large | no disponible | Noruego | 30 s por ventana | Apache-2.0 | safetensors |

La diferencia clave frente a Whisper small de OpenAI es el WER en bokmal (8,3 frente a 29,6 en FLEURS), a costa de perder cobertura multilingue. Frente al modelo base de NbAiLab, este repositorio solo cambia el formato de despliegue, no la precision.

## Limitaciones y advertencias

- Riesgo documentado de alucinacion idiomatica: si se fuerza la etiqueta de idioma "no" sobre audio que no es noruego, el modelo produce noruego fluido pero inventado. Solo debe enrutarse audio noruego.
- Cobertura limitada a noruego; no es un modelo multilingue utilizable para otros idiomas.
- Es una conversion de formato, no un modelo nuevo: cualquier error o sesgo del modelo base NbAiLab/nb-whisper-small se hereda intacto.
- Ventana de audio de 30 segundos: audios mas largos requieren segmentacion externa, con riesgo de cortes en fronteras de palabras.
- Sin datos publicados sobre sesgos por acento, dialecto, edad o genero en la informacion disponible.
- Dependencia del ecosistema Apple: los artefactos CoreML no son portables a Linux o Android sin reconversion.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene citar la autoria de NbAiLab y verificar los terminos de los datos de entrenamiento originales, no detallados aqui.
- Repositorio con muy poca traccion (14 descargas, 0 likes) y creado en 2026: no hay evidencia de mantenimiento continuo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aoiandroid/nb-whisper-small-whisperkit-coreml
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-small
- Conversion CoreML de origen: https://huggingface.co/Barrymanalow/nb-whisper-coreml
- Herramientas de conversion: https://github.com/argmaxinc/whisperkittools
- Paper de referencia (arXiv 2402.01917): https://arxiv.org/abs/2402.01917
