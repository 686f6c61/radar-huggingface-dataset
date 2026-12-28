# mazeduldev/bengaliai-whisper-medium-coreml

## Resumen

`mazeduldev/bengaliai-whisper-medium-coreml` es una conversión a Core ML del modelo de reconocimiento automático del habla `bengaliAI/tugstugi_bengaliai-asr_whisper-medium`, un ajuste fino de Whisper Medium para bengalí. El modelo original proviene de bengaliAI y la conversión ha sido realizada por Omnixima (publicada bajo la cuenta mazeduldev) con el objetivo de ejecutarlo en el Apple Neural Engine mediante WhisperKit, la librería de inferencia on-device de Argmax.

El problema que resuelve es la dictación offline en bengalí sobre dispositivos Apple: en iOS, las apps en segundo plano no pueden usar la GPU, por lo que la transcripción de voz desde un teclado debe ejecutarse en el Neural Engine. Este repositorio empaqueta el encoder y el decoder en formato `.mlmodelc` con cuantización palettizada de 6 bits, reduciendo el peso de 1,4 GB (FP16) a unos 557 MB sin pérdida medible de precisión según la model card.

Es relevante porque demuestra un caso completo de despliegue de un modelo ASR de tamaño medio (Whisper Medium, aproximadamente 769 millones de parámetros) en hardware de consumo Apple, con métricas comparadas frente a la versión FP16 y a una conversión GGUF del mismo modelo base. El repositorio tiene 24 descargas y 0 likes en el momento de la consulta, y fue creado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) convertido a Core ML |
| Parametros totales | aproximadamente 769 millones (Whisper Medium; la model card no publica el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper de 30 s) |
| Tipos de cuantizacion | palettizada a 6 bits (k-means, por tensor); conversión FP16 también mencionada como referencia (1,4 GB) |
| Idiomas soportados | bengalí (`bn`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` compilados y `.mlpackage` fuente): `AudioEncoder.mlmodelc`, `TextDecoder.mlmodelc`, `MelSpectrogram.mlmodelc`; además `config.json`, `generation_config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de OpenAI Whisper Medium: un encoder de audio y un decoder de texto basados en transformer, con extracción previa de mel-espectrograma. La conversión a Core ML generada con `whisperkittools` separa el pipeline en tres artefactos compilados: `MelSpectrogram.mlmodelc`, `AudioEncoder.mlmodelc` y `TextDecoder.mlmodelc`. Los pesos del encoder y del decoder se cuantizaron con `coremltools.optimize.coreml.palettize_weights` a 6 bits usando k-means por tensor con objetivo iOS 17, y después se compilaron con `xcrun coremlcompiler`.

Sobre el entrenamiento no hay información detallada en la model card más allá de que se parte de `bengaliAI/tugstugi_bengaliai-asr_whisper-medium`, un ajuste fino de Whisper Medium para bengalí. No se especifican número de tokens, composición del dataset, ni uso de RLHF o DPO. La conversión añade los tokens de marcas temporales de Whisper (`timestamp tokens`) al `tokenizer.json`, ya que el tokenizador original del ajuste fino carecía de ellos y WhisperKit los necesita para decodificar. Este detalle es importante: el tokenizer modificado debe mantenerse junto al modelo.

## Capacidades

- Reconocimiento automático del habla en bengalí (`bn`) sobre audio de 16 kHz en mono con muestras en `Float`.
- Transcripción sin marcas temporales (`withoutTimestamps: true` en el ejemplo de decodificación), que es la configuración documentada en la model card.
- Decodificación greedy con temperatura 0 y prompt de prefill activado (`usePrefillPrompt: true`).
- Ejecución on-device en el Apple Neural Engine, configurable con distintas asignaciones de cómputo (`melCompute`, `audioEncoderCompute`, `textDecoderCompute`, `prefillCompute`).
- Integración con WhisperKit mediante la variante `bengaliai-whisper-medium` descargable desde el repositorio.
- Detección de idioma desactivable; en el ejemplo se fija `language: "bn"` y `detectLanguage: false`.
- Soporte para saltar tokens especiales durante la decodificación (`skipSpecialTokens: true`).
- No se documentan capacidades de traducción, vision, audio etiquetado ni tool calling; es exclusivamente ASR.

## Casos de uso

- Dictado por voz offline en teclados de iOS: el modelo está pensado para transcribir audio desde el teclado sin salir del dispositivo, aprovechando el Neural Engine porque las apps en segundo plano no tienen acceso a la GPU. Es el caso de uso principal de la app Kothon.
- Notas de voz en bengalí en iPhone: grabar una nota y transcribirla localmente sin enviar audio a la nube, con latencia de aproximadamente 1,1 s para 2,1 s de habla en iPhone 16 Pro Max una vez cargado el modelo.
- Transcripción por lotes en macOS con Apple Silicon: ejecutar el modelo en el Neural Engine de un M2 Max, donde rinde 2,8 s por clip FLEURS de media (factor de tiempo real 0,19).
- Preprocesamiento de datasets de habla bengalí: usar el modelo para generar transcripciones automáticas de corpus de audio en bengalí sobre Mac, con una calidad documentada de 8,1 % WER y 4,8 % CER en FLEURS bengalí con 200 clips.
- Accesibilidad: aplicaciones de apoyo a personas con dificultades de escritura que necesiten dictar texto en bengalí sin conectividad.
- Evaluación comparativa de formatos de despliegue: el repositorio sirve como referencia para medir el impacto de la cuantización palettizada de 6 bits frente a FP16 y GGUF en un mismo modelo ASR.
- Integración en apps nativas Swift que usen WhisperKit: descargar la variante y llamar a `transcribe` con el array de muestras a 16 kHz en mono.

## Benchmarks y rendimiento

La model card incluye métricas de precisión (WER/CER) con idioma fijado a `bn`, decodificación greedy y sin marcas temporales. Se comparan las configuraciones Core ML FP16, 8 bits y 6 bits.

| Modelo | FLEURS bn, 200 clips: WER / CER | Grabaciones propias, 3 clips: WER / CER |
|---|---|---|
| Core ML FP16 | 8,2 % / 4,9 % | 2,3 % / 1,3 % |
| Core ML 8-bit | 8,1 % / 4,8 % | 2,3 % / 1,3 % |
| Core ML 6-bit (este repositorio) | 8,1 % / 4,8 % | 2,3 % / 1,3 % |

Datos de velocidad documentados:

- iPhone 16 Pro Max, Neural Engine, invocado desde el teclado con la app en segundo plano: 2,1 s de habla transcritas en 1,1 s una vez cargado el modelo.
- Primera carga en dispositivo: Core ML compila el modelo para el Neural Engine, lo que tarda aproximadamente 1,5 minutos. Las cargas posteriores tardan alrededor de un segundo tras el almacenamiento en caché de la compilación.
- M2 Max, en caliente, Neural Engine: 2,8 s por clip FLEURS de media (factor de tiempo real 0,19).

No se publican benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- Almacenamiento del modelo: unos 557 MB en cuantización de 6 bits; la conversión FP16 ocupa 1,4 GB. El tamaño total del repositorio es de 0,6 GB.
- Ejecución en Neural Engine de chips Apple Silicon: iPhone 16 Pro Max documentado; M2 Max documentado.
- Caché de compilación: el dispositivo necesita espacio libre adicional para la caché de compilación de Core ML, ya que la primera carga tarda unos 1,5 minutos y las posteriores alrededor de 1 segundo.
- Opciones de despliegue: WhisperKit (librería nativa en Swift). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI; existe una versión GGUF separada del mismo modelo base en `omnixima/bengaliai-whisper-medium-gguf`, fuera de este repositorio.
- Latencia y rendimiento: 1,1 s para 2,1 s de audio en iPhone 16 Pro Max; RTF 0,19 en M2 Max.
- No se documentan requisitos de VRAM ni compatibilidad con GPU NVIDIA o AMD; el formato Core ML está orientado a hardware Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS bn WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mazeduldev/bengaliai-whisper-medium-coreml` (6 bits) | ~769 M | no disponible | 8,1 % | Apache-2.0 | Hugging Face, formato Core ML |
| `bengaliAI/tugstugi_bengaliai-asr_whisper-medium` (base) | ~769 M | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| `omnixima/bengaliai-whisper-medium-gguf` | ~769 M | no disponible | no disponible con cifras en la información proporcionada (se usa como referencia de scoring) | no disponible | Hugging Face, formato GGUF |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos ASR en bengalí distintos de los derivados del mismo modelo base.

## Limitaciones y advertencias

- Idioma restringido: el modelo está ajustado exclusivamente para bengalí (`bn`); no se documenta soporte para otros idiomas.
- Métricas de precisión basadas en muestras pequeñas: la evaluación en grabaciones propias usa solo 3 clips, por lo que esa cifra (2,3 % WER) tiene poca fiabilidad estadística. La cifra más sólida es la de FLEURS con 200 clips.
- Dependencia del tokenizer modificado: si se usa el tokenizer original del ajuste fino en lugar del `tokenizer.json` incluido, la decodificación con WhisperKit puede fallar por falta de los tokens de marcas temporales.
- Coste de primera carga: la compilación inicial de Core ML tarda unos 1,5 minutos y requiere espacio libre en el dispositivo para la caché.
- Cualquier uso fuera de Apple Silicon o del Neural Engine no está soportado por el formato Core ML.
- Riesgo de alucinación habitual en modelos Whisper con audio ruidoso o silencios largos; la model card no documenta mitigaciones específicas más allá de la decodificación greedy con temperatura 0.
- No se documentan sesgos concretos del ajuste fino en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; el modelo base es de bengaliAI y la arquitectura Whisper es de OpenAI.
- No se documentan garantías de producción, versionado del modelo ni procesos de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mazeduldev/bengaliai-whisper-medium-coreml
- Modelo base: https://huggingface.co/bengaliAI/tugstugi_bengaliai-asr_whisper-medium
- Versión GGUF del mismo modelo: https://huggingface.co/omnixima/bengaliai-whisper-medium-gguf
- WhisperKit (librería de inferencia): https://github.com/argmaxinc/WhisperKit
- whisperkittools (conversión a Core ML): https://github.com/argmaxinc/whisperkittools
- App Kothon: https://github.com/Omnixima/kothon
- Organización bengaliAI: https://huggingface.co/bengaliAI
