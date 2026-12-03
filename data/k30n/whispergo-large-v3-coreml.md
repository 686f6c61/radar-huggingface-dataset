# K30N/whispergo-large-v3-coreml

## Resumen

WhisperGo Large-v3 (Core ML) es un repositorio de distribucion que empaqueta los pesos de Whisper large-v3 de OpenAI ya convertidos al formato Core ML, junto con los recursos de tokenizacion necesarios para su uso con WhisperKit. No se trata de un modelo entrenado por el autor del repositorio (K30N), sino de un espejo byte a byte de la conversion realizada por Argmax, publicada bajo licencia MIT, destinado a la aplicacion WhisperGo.

El modelo subyacente, Whisper large-v3, es un sistema de reconocimiento automatico del habla (ASR) de tipo transformer encoder-decoder entrenado por OpenAI sobre aproximadamente 680.000 horas de audio supervisado debilmente y 5 millones de horas de audio sin supervisar. Es la variante de mayor tamano de la familia Whisper, con 1.550 millones de parametros, y esta disenada para transcripcion multilingue, traduccion al ingles y deteccion de idioma.

La relevancia de este repositorio concreto reside en el formato: los pesos estan compilados para Core ML, lo que permite ejecutar inferencia acelerada por hardware en dispositivos Apple (CPU, GPU y Neural Engine) a traves de WhisperKit, sin necesidad de CUDA ni de infraestructura en la nube. Esto lo hace adecuado para aplicaciones de transcripcion local en macOS e iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a Core ML |
| Parametros totales | 1.550 millones (modelo base Whisper large-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (caracteristica de Whisper) |
| Tipos de cuantizacion | no disponible; el repositorio incluye variantes Core ML (incluida una "accurate" de 947 MB) |
| Idiomas soportados | no disponibles en la informacion proporcionada (Whisper large-v3 soporta multilingue, pero el repositorio no lista idiomas) |
| Licencia | MIT (pesos Core ML de Argmax); tokenizadores Apache 2.0; modelo base Whisper de OpenAI |
| Formato de pesos | Core ML (paquetes `.mlmodelc` / `.mlpackage`); tokenizadores en formato Whisper |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3 de OpenAI, un transformer encoder-decoder con atencion completa. El encoder procesa espectrogramas Mel de audio de 30 segundos y el decoder genera tokens de texto de forma autoregresiva, con tokens especiales para deteccion de idioma, transcripcion, traduccion y marcas de tiempo. Whisper large-v3 se entreno sobre una mezcla a gran escala de audio web supervisado debilmente y audio sin etiquetar, con un esquema de multitarea que unifica transcripcion, traduccion y deteccion de idioma en un unico formato de secuencia.

La innovacion de este repositorio no esta en el entrenamiento, sino en la conversion: Argmax transformo los pesos originales a Core ML para su ejecucion optimizada en el ecosistema Apple, incluyendo una variante "accurate" de 947 MB. No se documentan en la informacion disponible procesos de RLHF, DPO ni ajustes posteriores al entrenamiento original de OpenAI.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Traduccion de audio a ingles (capacidad heredada de Whisper).
- Deteccion automatica de idioma.
- Generacion de marcas de tiempo a nivel de segmento.
- Procesamiento de segmentos de audio de hasta 30 segundos.
- Inferencia local acelerada por hardware Apple (CPU, GPU, Neural Engine) mediante Core ML y WhisperKit.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidades multilingues: heredadas de Whisper large-v3, aunque el repositorio no enumera los idiomas concretos.

## Casos de uso

- Transcripcion local en aplicaciones macOS e iOS: integracion mediante WhisperKit para convertir audio a texto sin enviar datos a la nube, aprovechando la aceleracion Core ML en el Neural Engine.
- Subtitulado automatico de video: generacion de transcripciones con marcas de tiempo que pueden convertirse en subtitulos SRT/VTT en herramientas de edicion locales.
- Dictado por voz en aplicaciones de productividad: el modelo puede alimentar funciones de entrada por voz en apps de escritorio Apple con baja latencia al ejecutarse en el dispositivo.
- Actas y notas de reuniones: transcripcion de grabaciones de audio de reuniones procesadas por segmentos de 30 segundos, manteniendo la privacidad al no requerir servicios externos.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos sin conectividad.
- Traduccion de contenido hablado al ingles: uso de la tarea de traduccion de Whisper para generar transcripciones en ingles a partir de audio en otros idiomas.
- Procesamiento por lotes en equipos Apple: automatizacion de transcripciones masivas en Mac con GPU integrada o chips de la serie M, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en memoria unificada de dispositivos Apple. El repositorio ocupa 5,4 GB e incluye una variante "accurate" de 947 MB.
- Hardware recomendado: equipos Apple con chip de la serie M (M1 o posterior) para aprovechar Core ML y el Neural Engine; tambien puede ejecutarse en CPU.
- GPU NVIDIA: no soportadas por este formato Core ML; para CUDA seria necesario usar los pesos originales de Whisper large-v3 en PyTorch.
- Despliegue: WhisperKit (libreria indicada en el repositorio); no aplica vLLM, llama.cpp ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperGo Large-v3 (Core ML) | 1.550 M | Core ML | 30 s por segmento | MIT (Core ML) / Apache 2.0 (tokenizadores) | Hugging Face (este repo) |
| Whisper large-v3 (OpenAI) | 1.550 M | PyTorch / safetensors | 30 s por segmento | MIT (pesos) / Apache 2.0 | Hugging Face (openai/whisper-large-v3) |
| WhisperKit Core ML (Argmax) | 1.550 M | Core ML | 30 s por segmento | MIT | Hugging Face (argmaxinc/whisperkit-coreml) |
| Whisper large-v3 variante 626 MB (Argmax) | 1.550 M | Core ML | 30 s por segmento | MIT | Hugging Face (argmaxinc) |

## Limitaciones y advertencias

- El repositorio es un espejo de la conversion de Argmax; no aporta mejoras ni ajustes propios sobre Whisper large-v3.
- Formato exclusivo Core ML: no es utilizable directamente en entornos Linux con CUDA ni en pipelines estandar de PyTorch sin conversion.
- Whisper puede alucinar texto en segmentos con silencio, ruido o audio de baja calidad, especialmente en pasajes ambiguos.
- Sesgos heredados del entrenamiento de OpenAI sobre datos web: posible peor rendimiento en variedades dialectales, acentos poco representados y dominios especializados (medico, legal, tecnico).
- La ventana de 30 segundos por segmento limita el contexto de audio; audios mas largos requieren segmentacion y gestion de solapamientos.
- La licencia MIT del repositorio cubre los pesos Core ML, pero los tokenizadores son Apache 2.0 y el modelo base Whisper tiene sus propias condiciones; conviene revisar `LICENSE`, `LICENSE-OPENAI-WHISPER` y las licencias de tokenizadores antes de uso comercial.
- El repositorio no declara idiomas soportados explicitamente; la cobertura multilingue debe asumirse a partir del modelo base, no de la documentacion de este repo.
- Solo 203 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado, sin evidencia publica de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/K30N/whispergo-large-v3-coreml
- Conversion Core ML de Argmax (whisperkit-coreml): https://huggingface.co/argmaxinc/whisperkit-coreml/tree/0f63a7800b00dd0226abd051b906c246e1907482/openai_whisper-large-v3
- Variante accurate 947 MB (Argmax): https://huggingface.co/argmaxinc/whisperkit-coreml/tree/0f63a7800b00dd0226abd051b906c246e1907482/openai_whisper-large-v3_947MB
- Whisper large-v3 de OpenAI: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- WhisperKit (Argmax): no disponible en la informacion proporcionada
