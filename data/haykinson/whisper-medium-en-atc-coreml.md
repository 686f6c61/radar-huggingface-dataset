# haykinson/whisper-medium.en-atc-coreml

## Resumen

Whisper medium.en-atc-coreml es una conversión a CoreML del modelo jacktol/whisper-medium.en-fine-tuned-for-ATC, un ajuste fino de Whisper medium.en especializado en transcripción de comunicaciones de control de tráfico aéreo (ATC). Lo publica el desarrollador haykinson y su propósito es permitir la transcripción ATC en dispositivo (on-device) sobre Apple Silicon, empaquetando los pesos en el formato que consume WhisperKit. El modelo base procede de OpenAI (Whisper medium.en) y el ajuste fino original es de jacktol; este repositorio solo reempaqueta los pesos, sin entrenamiento adicional.

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con un encoder convolucional de espectrograma Mel, en su variante medium con 769 millones de parámetros y entrenada solo para inglés. La conversión se realizó con whisperkittools en fp16 y sin cuantización, generando los componentes MelSpectrogram, AudioEncoder y TextDecoder en formato .mlmodelc, con un tamaño aproximado de 1,4 GB.

Su relevancia es práctica: demuestra que un modelo especializado en dominio ATC puede ejecutarse en tiempo real en hardware de consumo Apple, con un factor de tiempo real de 0,23 en un M4 MacBook Air, y con una tasa de error de palabra del 5,0 % en el conjunto de prueba limpio y del 6,0 % sobre audio recomprimido a MP3 de 16 kbps. Está pensado como motor de transcripción por defecto de la aplicación LiveATC para macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium.en) con encoder de espectrograma Mel |
| Parametros totales | 769 millones (Whisper medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16, sin cuantizacion en la conversion CoreML |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | CoreML (.mlmodelc: MelSpectrogram, AudioEncoder, TextDecoder) |

## Arquitectura y entrenamiento

El modelo es una conversión CoreML del ajuste fino jacktol/whisper-medium.en-fine-tuned-for-ATC, que a su vez parte de Whisper medium.en de OpenAI. Whisper emplea un transformer encoder-decoder: el encoder procesa un espectrograma Mel de la señal de audio y el decoder genera la transcripción de forma autorregresiva, con marcas de tiempo y detección de idioma integradas en el modelo original. La variante medium tiene 769 millones de parámetros y está entrenada exclusivamente en inglés.

No se dispone en la información proporcionada de detalles sobre el dataset de ajuste fino original (número de tokens, composición, uso de RLHF o DPO). La conversión a CoreML se realizó con whisperkittools mediante el comando whisperkit-generate-model, en precisión fp16 y sin cuantización. No se introducen innovaciones arquitectónicas respecto a Whisper; el valor añadido es el empaquetado para Apple Silicon y Neural Engine, junto con la especialización de dominio del ajuste fino ATC.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, especializado en comunicaciones de control de tráfico aéreo.
- Transcripción de audio con marcas de tiempo (timestamps) propias de Whisper.
- Manejo de terminología ATC: indicativos de llamada (callsigns), números, altitudes y frecuencias, con normalización específica de dominio.
- Ejecución on-device en Apple Silicon mediante WhisperKit, con soporte de Neural Engine.
- Detección de idioma integrada de Whisper (aunque el modelo está ajustado solo para inglés).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No soporta visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Transcripción en tiempo real de comunicaciones ATC en aplicaciones de escritorio macOS: el modelo se integra con WhisperKit y procesa audio de streams de LiveATC con un factor de tiempo real de 0,23 en un M4, lo que permite seguimiento en directo sin latencia perceptible.
- Aplicaciones de monitoreo de tráfico aéreo para aficionados y profesionales: la app LiveATC para macOS lo usa como motor de transcripción por defecto, mostrando el texto de las comunicaciones junto al audio.
- Análisis posterior de grabaciones ATC: al soportar audio recomprimido a MP3 de 16 kbps (el formato de los streams de LiveATC), es adecuado para procesar archivos históricos con calidad degradada, con un 6,0 % de WER en ese escenario.
- Extracción de indicativos y datos numéricos: con un 87,6 % de callsigns correctos y un 95,4 % de números correctos sobre MP3, sirve para tareas de indexación y búsqueda de vuelos en archivos de audio.
- Herramientas de accesibilidad para controladores y estudiantes: transcripción local sin enviar audio a la nube, útil en entornos con requisitos de privacidad o conectividad limitada.
- Investigación en ASR de dominio específico: sirve como referencia de despliegue CoreML de un modelo ajustado, permitiendo comparar el rendimiento PyTorch frente a CoreML (5,0 % frente a 4,7 % de WER en el conjunto limpio).
- Prototipado de asistentes de formación ATC: la transcripción local y rápida permite construir simuladores o herramientas de entrenamiento que muestren en pantalla lo que se dice en las comunicaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados con WhisperKit en un M4 MacBook Air (16 GB) sobre el split de test de jacktol/ATC-ASR-Dataset: 813 enunciados, 46 minutos de ATC europeo de UWB-ATCC y ATCO2. La columna "mp3" corresponde al mismo audio recomprimido a MP3 mono de 16 kbps. Las métricas se calculan dígito a dígito tras normalización específica de ATC.

| Modelo (WhisperKit, windowClipTime = 0) | WER | WER (mp3) | Números correctos (mp3) | Callsigns correctos (mp3) | Factor de tiempo real |
|---|---:|---:|---:|---:|---:|
| Este modelo (medium.en ATC) | 5,0 % | 6,0 % | 95,4 % | 87,6 % | 0,23 |
| whisper-large-v3 ATC (haykinson/whisper-large-v3-atc-coreml) | 6,7 % | 8,2 % | 93,2 % | 83,3 % | 0,64 |
| openai whisper-large-v3-turbo (sin ajuste ATC) | 45,5 % | 53,7 % | 59,6 % | 13,6 % | 0,16 |

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en memoria unificada de Apple Silicon. El repositorio ocupa 1,5 GB y la carpeta del modelo unos 1,4 GB en fp16.
- Hardware recomendado: Apple Silicon (M1 o posterior). El benchmark se realizó en un M4 MacBook Air con 16 GB de memoria unificada.
- Cabe en equipos de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente (16 GB es el escenario probado).
- Despliegue: WhisperKit (Swift) con los modelos CoreML; también es posible usar el modelo base en PyTorch con las herramientas habituales de Whisper, aunque este repositorio está empaquetado específicamente para CoreML.
- Latencia y throughput: factor de tiempo real de 0,23 en M4 MacBook Air, es decir, procesa aproximadamente 4,3 veces más rápido que el tiempo real. Con whisper-large-v3 ATC el factor es 0,64 y con large-v3-turbo 0,16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (mp3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (medium.en ATC, CoreML) | 769 M | ventana de 30 s | 6,0 % | MIT | Hugging Face, CoreML/WhisperKit |
| whisper-large-v3 ATC (haykinson) | 1,55 B (large-v3) | ventana de 30 s | 8,2 % | no disponible en la información | Hugging Face, CoreML |
| openai whisper-large-v3-turbo | 809 M | ventana de 30 s | 53,7 % | MIT (OpenAI) | Hugging Face, múltiples formatos |
| jacktol/whisper-medium.en-fine-tuned-for-ATC (base PyTorch) | 769 M | ventana de 30 s | 5,9 % (referencia PyTorch) | MIT | Hugging Face, safetensors |

## Limitaciones y advertencias

- El conjunto de prueba está reservado respecto al ajuste fino, pero procede de los mismos corpus (mismos aeropuertos y muchos de los mismos hablantes), por lo que se esperan tasas de error más altas en tráfico de EE. UU. y en condiciones distintas.
- Solo inglés; no está pensado para otros idiomas ni para mezcla de idiomas.
- El ajuste fino es específico de ATC; su rendimiento en conversación general o dominios ajenos no está documentado.
- Riesgo de alucinación inherente a Whisper en segmentos de audio con ruido o silencio; la configuración recomendada (windowClipTime = 0) evita que se omitan clips cortos como "roger", pero puede aumentar el riesgo de transcripciones espurias en silencios.
- La verificación numérica del decoder CoreML frente a PyTorch dio un PSNR de 18–34, por debajo del umbral de 35 de whisperkittools, por lo que los tests por defecto se relajaron para completar la conversión; aun así, las transcripciones finales coinciden estrechamente (5,0 % frente a 4,7 % de WER en limpio).
- Licencia MIT heredada del modelo base, que permite uso comercial; conviene revisar igualmente las condiciones del modelo Whisper original de OpenAI y del ajuste fino de jacktol.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haykinson/whisper-medium.en-atc-coreml
- Modelo base (ajuste fino ATC de jacktol): https://huggingface.co/jacktol/whisper-medium.en-fine-tuned-for-ATC
- Dataset de evaluación: https://huggingface.co/datasets/jacktol/ATC-ASR-Dataset
- WhisperKit: https://github.com/argmaxinc/WhisperKit
- whisperkittools: https://github.com/argmaxinc/whisperkittools
- Aplicación LiveATC para macOS: https://github.com/haykinson/liveatc-macos
- Modelo comparable whisper-large-v3 ATC (CoreML): https://huggingface.co/haykinson/whisper-large-v3-atc-coreml
