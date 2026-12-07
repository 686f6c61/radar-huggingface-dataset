# aoiandroid/whisper-ta-small-whisperkit-coreml-macos

## Resumen

Este repositorio contiene una conversión a Core ML, en el formato que espera WhisperKit, del modelo de reconocimiento automático del habla `vasista22/whisper-tamil-small`, un ajuste fino de `openai/whisper-small` para tamil desarrollado por el SPRING Lab y el Speech Lab del IIT Madras. El autor del repositorio (aoiandroid) no entrena ningún modelo nuevo: únicamente transforma los pesos originales de PyTorch a Core ML con las herramientas de Argmax (`whisperkittools`) para que puedan ejecutarse de forma nativa en macOS y iOS mediante WhisperKit, sin depender de PyTorch en tiempo de inferencia.

El modelo resuelve la transcripción de audio en tamil con un encoder-decoder transformer de tipo Whisper en su variante small (unos 244 millones de parámetros), con una ventana de audio de 30 segundos por segmento y una longitud máxima de decodificación de 448 tokens. Su relevancia es práctica: permite integrar ASR en tamil en aplicaciones de escritorio y móviles de Apple con aceleración por Neural Engine y un consumo de memoria reducido gracias a la cuantización float16.

El paquete incluye los tres submodelos habituales de WhisperKit (`MelSpectrogram`, `AudioEncoder` y `TextDecoder`), junto con `config.json`, `generation_config.json` y los ficheros del tokenizador. No incluye el módulo opcional `TextDecoderContextPrefill`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) convertido a Core ML |
| Parametros totales | Aproximadamente 244 millones (whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento; decodificacion con KV de 448 tokens |
| Tipos de cuantizacion | Float16 en los tres submodelos Core ML |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`MelSpectrogram.mlmodelc`, `AudioEncoder.mlmodelc`, `TextDecoder.mlmodelc`), float16 |
| Libreria de inferencia | WhisperKit |
| Modelo base | vasista22/whisper-tamil-small (fine-tune de openai/whisper-small) |
| Tamano del repositorio | 0,5 GB |
| PSNR de conversion (torch a Core ML) | Decoder 49, encoder 67 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: un encoder de audio que procesa espectrogramas mel de 80 canales sobre ventanas de 30 segundos y un decoder autoregresivo que genera tokens de texto condicionados por el encoder. El ajuste fino para tamil lo realizó el SPRING Lab del IIT Madras partiendo de `openai/whisper-small`; no se detalla en la información disponible el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

La contribución de este repositorio es exclusivamente de formato. La conversión se realizó con `whisperkittools` (commit 84f77a83, comando `whisperkit-generate-model`) y el autor indica que los pesos no se modifican más allá del cambio de formato: el `pytorch_model.bin` original se volvió a guardar como `model.safetensors` antes de la conversión. Los valores PSNR reportados (49 para el decoder y 67 para el encoder) sirven como indicador de fidelidad numérica del proceso de conversión. El decoder se exporta con KV cache de longitud 448 y precisión float16.

## Capacidades

- Transcripción de voz a texto en tamil a partir de audio de hasta 30 segundos por segmento.
- Ejecución nativa en macOS e iOS mediante Core ML y WhisperKit, con posible uso del Neural Engine.
- Inferencia sin PyTorch en tiempo de ejecución, lo que reduce el tamaño del binario y las dependencias.
- Detección de idioma y tokenización multilingüe heredadas de Whisper, aunque el ajuste fino está orientado a tamil.
- No incluye tool calling, function calling ni capacidades de agente.
- No incluye modo de razonamiento explícito, visión ni audio más allá del ASR.
- No se documentan capacidades de traducción de voz a texto en otros idiomas más allá de lo que herede el modelo base.

## Casos de uso

- Transcripción de reuniones y notas de voz en tamil en aplicaciones macOS: el paquete Core ML permite procesar audio localmente con WhisperKit sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de vídeo en tamil: el modelo puede generar transcripciones por segmentos de 30 segundos que después se alinean con la pista de vídeo en un pipeline de postproducción.
- Asistentes de voz para aplicaciones iOS dirigidas a hablantes de tamil: la conversión a Core ML facilita la integración en apps nativas con latencia baja y sin dependencias de Python.
- Digitalización de archivos orales y entrevistas: útil para proyectos de preservación lingüística que necesiten transcribir corpus en tamil de forma local y por lotes.
- Accesibilidad: generación de subtítulos en tiempo real para personas con discapacidad auditiva en contenido en tamil, ejecutándose en el dispositivo.
- Investigación en ASR de bajos recursos: sirve como punto de partida o referencia para comparar variantes de Whisper ajustadas a tamil y para medir el impacto de la conversión a Core ML frente a PyTorch.
- Integración en herramientas de transcripción de escritorio para Mac: al estar en formato WhisperKit, se puede cargar directamente en aplicaciones que ya usan esa librería sin conversión adicional.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son una evaluación informal del autor sobre un clip de 60 segundos del conjunto de test de FLEURS en tamil, con su transcripción humana como referencia. La métrica de cobertura es la cobertura ponderada por frecuencia de palabras de contenido de la transcripción generada frente a la referencia, medida en una sesión de voz en vivo.

| Sistema ASR | Cobertura | CER |
|---|---|---|
| Este paquete Core ML (WhisperKit) | 0,65–0,71 (3 sesiones) | 0,26 (sesión ta-en) |
| Omnilingual CTC 300M (Core ML) | 0,57–0,59 (2 sesiones) | No disponible |
| openai/whisper-small (WhisperKit estándar) | 0,25 | No disponible |
| vasista22/whisper-tamil-small (PyTorch, offline, mismo clip) | No disponible | 0,327 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo ASR. Los datos de CER y cobertura deben interpretarse con cautela: proceden de una única muestra de audio y de un número reducido de sesiones.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 0,5 GB en float16; en ejecución, WhisperKit añade el estado del decoder y buffers intermedios, por lo que se recomienda reservar al menos 1–1,5 GB de memoria.
- GPU recomendadas: cualquier Mac con Apple Silicon (M1 o posterior) puede ejecutar el paquete mediante Core ML; no está pensado para GPU NVIDIA ni para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 8 GB o más; también en iPhone y iPad recientes compatibles con Core ML.
- Opciones de despliegue: WhisperKit (librería nativa para macOS/iOS), Core ML directamente y, con conversión adicional, otras herramientas; no se distribuye en formato GGUF ni safetensors listo para llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación del autor se realizó en un Mac en diciembre de 2026, pero no se reportan tiempos por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este paquete (whisper-tamil-small Core ML) | ~244 M | 30 s por segmento, 448 tokens de decodificacion | Tamil | Apache 2.0 | Core ML float16 |
| vasista22/whisper-tamil-small | ~244 M | 30 s por segmento | Tamil | Apache 2.0 | PyTorch / safetensors |
| openai/whisper-small | ~244 M | 30 s por segmento | Multilingue (99 idiomas) | Apache 2.0 | PyTorch, safetensors, GGUF, Core ML |
| Omnilingual CTC 300M (Core ML) | ~300 M | No disponible | Multilingue | No disponible en la informacion | Core ML |

La comparación principal es frente al modelo original en PyTorch: este paquete no mejora la calidad del ASR, sino que ofrece el mismo modelo en un formato ejecutable en el ecosistema Apple. Frente a `openai/whisper-small` sin ajuste, la evaluación del autor sugiere una cobertura notablemente mayor en tamil (0,65–0,71 frente a 0,25), aunque se trata de una medición informal.

## Limitaciones y advertencias

- El modelo solo está ajustado para tamil; su uso en otros idiomas producirá transcripciones de baja calidad.
- La evaluación publicada se basa en un único clip de 60 segundos y en pocas sesiones, por lo que no es representativa de un rendimiento general.
- Riesgo de alucinación típico de Whisper: en segmentos con silencio, ruido o audio musical puede generar texto inventado o repetir frases.
- La ventana de 30 segundos por segmento limita la transcripción de audio largo a un procesamiento por trozos, con posibles errores en las fronteras.
- El CER reportado (0,26 en una sesión ta-en y 0,327 en PyTorch) indica una tasa de error considerable para producción sensible a la precisión.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el modelo y remite a los autores originales del ajuste fino.
- El repositorio no incluye el módulo opcional `TextDecoderContextPrefill`, lo que puede afectar a ciertas optimizaciones de WhisperKit.
- No hay soporte para GPU NVIDIA ni para ecosistemas de servidor como vLLM o TGI; el despliegue está restringido a plataformas Apple.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aoiandroid/whisper-ta-small-whisperkit-coreml-macos
- Modelo base del ajuste fino: https://huggingface.co/vasista22/whisper-tamil-small
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Herramientas de conversión: https://github.com/argmaxinc/whisperkittools
- WhisperKit: https://github.com/argmaxinc/WhisperKit
