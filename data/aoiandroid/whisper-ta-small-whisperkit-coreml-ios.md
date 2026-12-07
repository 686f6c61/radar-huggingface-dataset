# aoiandroid/whisper-ta-small-whisperkit-coreml-ios

## Resumen

Whisper small Tamil — WhisperKit Core ML es una conversion al formato Core ML del modelo `vasista22/whisper-tamil-small`, un ajuste fino de `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tamil. El modelo original fue desarrollado por SPRING Lab y Speech Lab del IIT Madras, y esta version ha sido convertida por el usuario aoiandroid con el objetivo declarado de integrarla en una aplicacion iOS de traduccion (TranslateBlue). El paquete sigue el layout de WhisperKit, la libreria de Argmax para ejecutar Whisper de forma nativa en dispositivos Apple.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un ajuste adicional, sino de una redistribucion sin modificaciones de pesos en un formato distinto (Core ML, float16). El interes practico esta en que permite ejecutar ASR en tamil en iPhone, iPad o Mac sin dependencias de Python ni de PyTorch, algo poco habitual para lenguas de bajos recursos como el tamil.

El modelo conserva la arquitectura encoder-decoder de Whisper small (alrededor de 244 millones de parametros), con una longitud de contexto de audio de 30 segundos por ventana y una longitud KV de 448 tokens en el decoder. El repo ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), convertido a Core ML |
| Parametros totales | Aproximadamente 244 millones (heredados de openai/whisper-small) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana; KV length 448 en el decoder |
| Tipos de cuantizacion | float16 (unica precision incluida en el paquete Core ML) |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`): MelSpectrogram, AudioEncoder y TextDecoder; mas config.json, generation_config.json, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small de OpenAI: un transformer encoder-decoder entrenado originalmente para transcripcion y traduccion multilingue sobre audio de 16 kHz. El ajuste fino para tamil lo realizo el IIT Madras partiendo de los pesos de OpenAI, especializando el modelo en una unica lengua. Esta version no modifica los pesos: solo los convierte de PyTorch (reempaquetados previamente de `pytorch_model.bin` a `model.safetensors`) a Core ML mediante `whisperkittools` (commit 84f77a83, comando `whisperkit-generate-model`).

La conversion reporta valores PSNR de 49 para el decoder y 67 para el encoder, lo que indica una perdida numerica muy baja respecto al modelo original en PyTorch. El paquete incluye MelSpectrogram, AudioEncoder y TextDecoder en float16 con KV length 448, y omite el modulo opcional `TextDecoderContextPrefill` de WhisperKit. No se aportan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste original; esa informacion corresponderia a la model card de `vasista22/whisper-tamil-small`, no incluida aqui.

## Capacidades

- Reconocimiento automatico del habla en tamil a partir de audio de 16 kHz.
- Transcripcion de audio en ventanas de hasta 30 segundos, con procesamiento por segmentos para audios mas largos.
- Ejecucion nativa en dispositivos Apple mediante Core ML y WhisperKit, sin Python ni PyTorch en tiempo de inferencia.
- Integracion en aplicaciones iOS y macOS a traves de la API de WhisperKit.
- No soporta traduccion a otros idiomas: el ajuste esta especializado en transcripcion en tamil.
- No incluye tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo puramente ASR.
- No dispone de capacidades de vision ni de audio mas alla del pipeline ASR estandar de Whisper.

## Casos de uso

- Transcripcion de voz en aplicaciones iOS: el paquete Core ML permite transcribir audio en tamil directamente en el dispositivo con WhisperKit, sin enviar datos a un servidor, lo que resulta adecuado para apps de notas de voz o dictado.
- Subtitulado offline de contenido en tamil: se puede procesar un archivo de audio o video por ventanas de 30 segundos y generar subtitulos sin conexion, util para periodistas o creadores que trabajan con material en tamil.
- Asistentes de voz para hablantes de tamil: integrado en un pipeline de reconocimiento de intenciones, el modelo convierte la entrada de voz en texto que luego se procesa con reglas o un LLM, todo dentro de la app.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo real de conversaciones presenciales en tamil en un iPhone o iPad, gracias a la inferencia local y a la baja latencia esperada en hardware Apple.
- Aplicaciones de traduccion (el caso declarado del autor): el modelo alimenta la etapa de ASR de una app que traduce tamil a otros idiomas, combinando la transcripcion local con un servicio de traduccion posterior.
- Investigacion sobre ASR de bajos recursos en dispositivos: sirve como referencia para comparar el rendimiento de variantes Core ML frente a PyTorch en lengua tamil, tal como hace la propia model card con la metrica de cobertura.
- Digitalizacion de archivos orales: transcripcion por lotes de entrevistas o grabaciones en tamil en un Mac, aprovechando la ejecucion nativa sin dependencias de CUDA.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son una evaluacion cualitativa realizada por el autor en un Mac el 2026-12-07, sobre un clip de 60 segundos del test de FLEURS en tamil con su transcripcion humana. La metrica de cobertura es la cobertura ponderada por frecuencia de palabras de contenido del transcript comprometido frente a la referencia, medida dentro de una sesion de voz en vivo.

| Sistema ASR | Cobertura | CER |
|---|---|---|
| Este paquete Core ML (WhisperKit) | 0,65–0,71 (3 sesiones) | 0,26 (sesion ta-en) |
| Omnilingual CTC 300M (Core ML) | 0,57–0,59 (2 sesiones) | No disponible |
| openai/whisper-small (WhisperKit estandar) | 0,25 | No disponible |
| vasista22/whisper-tamil-small (PyTorch, offline, mismo clip) | No disponible | 0,327 |

No se han publicado resultados de benchmarks estandar (WER sobre FLEURS completo, Common Voice, MMLU u otros) en la informacion disponible. Los datos anteriores proceden de una unica muestra y deben interpretarse como indicativos, no como una evaluacion sistematica.

## Requisitos de hardware

- Inferencia exclusivamente en hardware Apple con soporte Core ML (iPhone, iPad, Mac con chip Apple Silicon o Intel con Neural Engine/GPU compatible).
- VRAM estimada: no aplica en el sentido tradicional; el paquete pesa 0,5 GB en disco y en float16 ocupa del orden de 0,5 GB de memoria unificada durante la inferencia, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no aplica; el modelo esta pensado para Neural Engine y GPU integrada de Apple. No se ha validado en A100, H100 ni RTX 4090, y no se distribuyen pesos en formatos compatibles con CUDA.
- Cabe en cualquier dispositivo Apple moderno con al menos 2 GB de RAM disponible; no esta pensado para GPU de consumo NVIDIA.
- Opciones de despliegue: WhisperKit (libreria oficial de Argmax) sobre Core ML. No se incluyen pesos GGUF ni safetensors listos para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles. La model card solo menciona que la evaluacion se hizo en sesiones de voz en vivo en un Mac, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Este paquete (Whisper small Tamil, Core ML) | ~244 M | 30 s por ventana | Tamil | Apache 2.0 | Core ML / WhisperKit |
| vasista22/whisper-tamil-small (origen) | ~244 M | 30 s por ventana | Tamil | Apache 2.0 | PyTorch / safetensors |
| openai/whisper-small | ~244 M | 30 s por ventana | Multilingue (99 idiomas) | Apache 2.0 | PyTorch, safetensors, GGUF, Core ML |
| Omnilingual CTC 300M (Core ML, citado en la model card) | ~300 M | No disponible | Multilingue | No disponible en la informacion proporcionada | Core ML |

La comparativa se limita a estos modelos porque la informacion proporcionada no incluye otros sistemas ASR para tamil. La diferencia clave frente al modelo origen es el formato de despliegue, no la calidad esperada; frente a `openai/whisper-small` estandar, la especializacion en tamil deberia reducir el CER, aunque los datos disponibles solo cubren un clip.

## Limitaciones y advertencias

- Modelo especializado en un unico idioma (tamil); no transcribe ni traduce otras lenguas de forma fiable.
- La evaluacion publicada se basa en un unico clip de 60 segundos de FLEURS y en tres sesiones; no hay evidencia estadistica solida de su calidad general.
- El CER de 0,26 en la sesion ta-en y el 0,327 en PyTorch para el mismo clip indican un margen de error considerable; no es adecuado para transcripcion legal o medica sin revision humana.
- Al ser una redistribucion sin modificaciones de pesos, hereda los sesgos y las limitaciones del ajuste original del IIT Madras, que no se documentan en esta model card.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o audio musical; conviene aplicar deteccion de actividad de voz antes de la transcripcion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y no se especifican condiciones adicionales del modelo base mas alla de las de OpenAI y del IIT Madras.
- El paquete omite `TextDecoderContextPrefill`, marcado como opcional en WhisperKit; algunas integraciones que lo esperen pueden requerir ajustes.
- Solo se distribuye en float16 para Core ML; no hay variantes cuantizadas a int8 ni pesos para otras plataformas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aoiandroid/whisper-ta-small-whisperkit-coreml-ios
- Modelo base (ajuste fino en tamil): https://huggingface.co/vasista22/whisper-tamil-small
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Herramienta de conversion: https://github.com/argmaxinc/whisperkittools
- Libreria de inferencia WhisperKit: https://github.com/argmaxinc/WhisperKit
