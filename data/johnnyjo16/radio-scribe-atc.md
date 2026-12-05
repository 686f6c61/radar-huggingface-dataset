# johnnyjo16/radio-scribe-atc

## Resumen

radio-scribe-atc es una conversión a Core ML del modelo jacktol/whisper-medium.en-fine-tuned-for-ATC, un Whisper Medium en inglés afinado específicamente para el dominio de control de tráfico aéreo (ATC, Air Traffic Control). El autor, johnnyjo16, publica esta variante empaquetada para WhisperKit con el objetivo de integrarla en la aplicación Radio Scribe, una app de transcripción de comunicaciones aeronáuticas.

El modelo hereda la arquitectura transformer encoder-decoder de Whisper Medium (unos 769 millones de parámetros) y el ajuste fino realizado sobre los corpus ATCO2 y UWB-ATCC, que contienen grabaciones reales de radio entre controladores aéreos y pilotos. El resultado es un sistema de reconocimiento automático de voz (ASR) especializado en vocabulario aeronáutico, fraseología estándar y condiciones acústicas de radio VHF, donde los Whisper genéricos suelen fallar por la presencia de ruido, jerga y abreviaturas.

Su relevancia es doble: por un lado, demuestra el flujo de conversión de modelos Whisper a Core ML para ejecución local en dispositivos Apple con WhisperKit; por otro, ilustra un caso de uso vertical (transcripción ATC) donde el ajuste fino de dominio supera a los modelos generalistas. La ficha siguiente describe el modelo con la información disponible en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium), convertido a Core ML |
| Parametros totales | no disponible (el modelo base Whisper Medium tiene ~769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Medium procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (formato Core ML empaquetado para WhisperKit) |
| Idiomas soportados | inglés (modelo base .en) |
| Licencia | MIT (modelo publicado); el dataset UWB-ATCC usado en el ajuste es CC BY-NC-SA 4.0 |
| Formato de pesos | Core ML (paquete para WhisperKit); tamano del repo 1.5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Medium: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado originalmente por OpenAI para ASR multilingüe y traducción de voz. Esta variante se ha convertido a Core ML mediante herramientas de conversión (presumiblemente whisper-coreml o el pipeline de WhisperKit), lo que permite ejecución en el Neural Engine de los chips Apple (M-series y A-series) sin dependencia de GPU externa.

El ajuste fino del modelo base jacktol/whisper-medium.en-fine-tuned-for-ATC se realizó sobre los corpus ATCO2 y UWB-ATCC, que contienen grabaciones de comunicaciones aire-tierra con transcripciones. No se dispone en la información proporcionada de detalles sobre el número de tokens de audio, la composición exacta del dataset, el uso de RLHF/DPO (no aplicable típicamente a ASR) ni hiperparámetros de entrenamiento. La innovación principal es la especialización de dominio y el empaquetado Core ML para inferencia local en Apple Silicon.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, especializado en comunicaciones de control de tráfico aéreo.
- Transcripción de audio con vocabulario aeronáutico: indicativos, altitudes, rumbos, frecuencias y fraseología estándar.
- Robustez ante ruido de radio VHF y condiciones acústicas degradadas (herencia del ajuste sobre ATCO2 y UWB-ATCC).
- Ejecución local en dispositivos Apple mediante Core ML y WhisperKit (sin conexión a servicios en la nube).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (modelo .en).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de comunicaciones ATC en tiempo real: la app Radio Scribe puede capturar audio de radio y transcribirlo localmente en dispositivos Apple, aprovechando el ajuste de dominio para reducir errores en fraseología aeronáutica.
- Análisis post-vuelo de grabaciones: investigadores y aerolíneas pueden procesar horas de audio de torre para auditar instrucciones, detectar incidencias o generar registros textuales.
- Asistencia a controladores en formación: transcripción de sesiones simuladas para revisión y evaluación de la comunicación.
- Búsqueda y recuperación en archivos de audio: convertir grabaciones históricas de radio en texto indexable para consultas posteriores.
- Monitorización de seguridad operacional: detección de desviaciones de fraseología estándar o comunicaciones ambiguas mediante transcripción automática.
- Integración en apps de aviación para pilotos: transcripción local de comunicaciones en cabina sin enviar audio a la nube, preservando privacidad y cumpliendo con requisitos de operación offline.
- Prototipado de pipelines ASR de dominio específico: servir como referencia de conversión Core ML y ajuste fino de Whisper para otras verticales (marítimo, ferroviario, emergencias).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en el Neural Engine o GPU integrada de Apple Silicon. El repositorio ocupa 1.5 GB, lo que orienta sobre el espacio en disco necesario.
- GPU recomendadas: chips Apple M1/M2/M3/M4 (y variantes Pro/Max/Ultra) con Neural Engine; también puede ejecutarse en iPhone/iPad recientes compatibles con Core ML.
- Cabe en GPU de consumo: sí, en el ecosistema Apple; no está pensado para GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: WhisperKit (librería nativa para Core ML), Core ML directamente, y potencialmente conversión a otros formatos (GGUF, ONNX) a partir del modelo base, aunque no se proporcionan artefactos para ello.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip Apple concreto y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radio-scribe-atc (este) | ~769 M (Whisper Medium) | ventanas de 30 s | inglés | MIT (modelo), dataset NC | Hugging Face, Core ML |
| openai/whisper-medium.en | ~769 M | ventanas de 30 s | inglés | MIT | Hugging Face, múltiples formatos |
| jacktol/whisper-medium.en-fine-tuned-for-ATC | ~769 M | ventanas de 30 s | inglés | MIT | Hugging Face (modelo base del ajuste) |
| openai/whisper-large-v3 | ~1.55 B | ventanas de 30 s | multilingüe | MIT | Hugging Face, múltiples formatos |

La ventaja de este modelo frente a Whisper Medium genérico es la especialización en ATC; frente a Whisper Large-v3, menor tamaño y ejecución local en Apple Silicon, a costa de menor cobertura lingüística y de parámetros.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no transcribe otros idiomas.
- El ajuste fino se realizó sobre datos ATC; el rendimiento fuera de ese dominio puede degradarse respecto a Whisper Medium genérico.
- El dataset UWB-ATCC empleado en el ajuste está licenciado CC BY-NC-SA 4.0, lo que puede restringir el uso comercial del modelo derivado pese a que la licencia publicada sea MIT. La model card indica explícitamente "personal, non-commercial use".
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos con silencio o ruido extremo; conviene validar transcripciones críticas.
- Sesgos acústicos: el modelo puede rendir peor con acentos, equipos de radio o condiciones distintas a las de ATCO2/UWB-ATCC.
- Formato Core ML limita el despliegue a plataformas Apple; para otros entornos habría que reconvertir desde el modelo base.
- Sin datos publicados de benchmarks, WER ni evaluaciones independientes; no se puede verificar su calidad objetiva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnnyjo16/radio-scribe-atc
- Modelo base: https://huggingface.co/jacktol/whisper-medium.en-fine-tuned-for-ATC
- Whisper Medium original de OpenAI: https://huggingface.co/openai/whisper-medium.en
- WhisperKit (librería de despliegue Core ML): https://github.com/argmaxinc/WhisperKit
- Corpus ATCO2: https://atco2.org/
- Corpus UWB-ATCC: no disponible (referenciado en la model card)
