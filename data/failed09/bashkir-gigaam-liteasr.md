# failed09/bashkir-gigaam-liteasr

## Resumen

Bashkir GigaAM LiteASR es una familia de dos modelos compactos de reconocimiento automático de voz (ASR) para idioma bashkir, derivados del modelo `AigizK/GigaAM-Bashkir-CV25` (220,71 M de parámetros) mediante una compresión estructural sin reentrenamiento basada en reducción de rango PCA (método LiteASR). El autor es `failed09` y la licencia es MIT. El objetivo es llevar un ASR de calidad a dispositivos móviles y CPU de gama baja sin sacrificar precisión en hablantes no vistos.

La compresión aplica factorización PCA en float64 (algoritmo de Chan) sobre las 128 capas lineales del encoder (FFN y self-attention), reduciendo el tamaño entre un 36 % y un 47 % sin reentrenar. Se distribuyen dos variantes: "balanced" (τ=0,99, 139,72 M de parámetros) y "compact" (τ=0,980, 115,72 M de parámetros), cada una en ONNX INT8 dinámico y en LiteRT INT8 con múltiples firmas (ventanas de 4 s, 8 s y 12 s).

El modelo es relevante por su enfoque de despliegue on-device: los artefactos LiteRT no contienen operaciones Flex ni custom (0 en las tres subgrafías), lo que permite ejecución nativa con XNNPACK en Android. La arquitectura es Conformer-CTC de 16 capas, con dimensión oculta 768 y FFN de 3072, y salida CTC sobre 43 tokens (41 caracteres cirílicos bashkir en minúscula, espacio y blank).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (16 capas, dim. oculta 768, FFN 3072, LiteASR low-rank en FFN y attention) |
| Parametros totales | 139,72 M (τ=0,99) / 115,72 M (τ=0,980) frente a 220,71 M del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 4 s, 8 s y 12 s (firmas `infer_4s`, `infer_8s`, `serving_default`) |
| Tipos de cuantizacion | INT8 dinámico (ONNX), INT8 con activaciones FP32 (`dynamic_wi8_afp32` en LiteRT) |
| Idiomas soportados | Bashkir (código `ba`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`), LiteRT/TFLite (`.tflite`); no se incluyen checkpoints PyTorch ni grafos FP32 |
| Entrada de audio | PCM mono 16 kHz, STFT `n_fft=320`, `hop=160` (10 ms), 64 bins log-mel (preprocesador externo) |
| Vocabulario de salida | 43 tokens CTC (41 caracteres cirílicos bashkir + espacio + blank ID 42) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `AigizK/GigaAM-Bashkir-CV25`, un Conformer-CTC de 16 capas con dimensión oculta 768 y FFN de 3072, entrenado originalmente para bashkir. Sobre ese checkpoint se aplica LiteASR: una factorización PCA en float64 mediante el algoritmo de Chan sobre las 128 capas lineales del encoder (FFN y self-attention), calibrada con audio bashkir revisado. No hay reentrenamiento ni fine-tuning posterior a la compresión; la reducción de rango se aplica directamente sobre los pesos y se ajusta el umbral τ para controlar el equilibrio tamaño/precisión.

El preprocesador es externo al grafo: se calcula un espectrograma log-mel de 64 bins a partir de audio PCM mono de 16 kHz con STFT de `n_fft=320` y `hop=160` (ventana Hann de 320 muestras). Los artefactos LiteRT incluyen tres subgrafías (`infer_4s`, `infer_8s`, `serving_default` de 12 s) que comparten aproximadamente el 99,9 % de los buffers de pesos, con un factor de compartición de 2,997× (141,08 MB compartidos frente a 422,74 MB lógicos para τ=0,99). Las tres subgrafías contienen 0 operaciones Flex y 0 custom ops, con 2.663 operaciones integradas por subgrafo compatibles con XNNPACK.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el modelo base se asocia a Common Voice 25 para bashkir.

## Capacidades

- Reconocimiento de voz offline (ASR) para bashkir, con salida CTC de texto en cirílico bashkir en minúsculas.
- Procesamiento por ventanas de audio de 4 s, 8 s y 12 s mediante firmas LiteRT separadas.
- Ejecución on-device en Android (arm64-v8a) con XNNPACK y en CPU mediante ONNX Runtime.
- Compresión estructural sin reentrenamiento que preserva la precisión en hablantes no vistos y audio literario fuera de dominio.
- Preprocesador log-mel reproducible en Python/NumPy (`.npz`) y en tablas binarias para Kotlin/C++ (ventana Hann y filterbank).
- No se documentan tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales; es un modelo puramente ASR.
- No se documentan capacidades multilingües más allá del bashkir.

## Casos de uso

- Subtitulado offline en dispositivos Android: el artefacto `tau99_int8.tflite` se integra en una app con LiteRT y procesa fragmentos de 4, 8 o 12 s sin conexión, usando XNNPACK y sin operaciones Flex, lo que simplifica el empaquetado.
- Transcripción de audio literario y audiolibros en bashkir: el modelo mantiene precisión en audio fuera de dominio (narración de audiolibros), adecuado para digitalizar archivos culturales o educativos.
- Dictado por voz en teclados y asistentes móviles: la variante compacta (128,50 MB en LiteRT) encaja en presupuestos de almacenamiento y memoria de móviles de gama media con 6 GB de RAM.
- Procesamiento por lotes en servidor CPU: el ONNX INT8 dinámico (144,01 MB) permite transcribir corpus de Common Voice u otros conjuntos en máquinas sin GPU usando ONNX Runtime.
- Investigación en ASR de bajos recursos: sirve como referencia reproducible de compresión LiteASR sobre un modelo Conformer-CTC, con artefactos y hashes publicados para comparar metodologías.
- Aplicaciones de accesibilidad para hablantes de bashkir: transcripción en tiempo casi real de conversaciones cortas en el dispositivo, sin enviar audio a la nube.
- Preservación lingüística: transcripción de grabaciones de campo y entrevistas en bashkir para archivos y corpus lingüísticos, con vocabulario CTC específico del idioma.

## Benchmarks y rendimiento

| Metrica | τ=0,99 (balanced) | τ=0,980 (compact) |
|---|---|---|
| WER en LiteRT INT8 (Multi-Sig) | 16,21 % | 17,26 % |
| WER en suite móvil de 70 clips no vistos | 15,19 % | no disponible |
| CER en suite móvil de 70 clips no vistos | 3,92 % | no disponible |
| WER en conjunto retenido de 712 clips | 16,21 % | 17,26 % |
| CER en conjunto retenido de 712 clips | 6,59 % | 6,87 % |
| Delta WER frente al baseline | +1,06 pp | no disponible |
| Parametros | 139,72 M | 115,72 M |
| Tamano ONNX INT8 | 144,01 MB | 120,01 MB |
| Tamano LiteRT INT8 | 152,81 MB | 128,50 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso on-device; en CPU, el modelo ONNX INT8 ocupa 144,01 MB (τ=0,99) o 120,01 MB (τ=0,980) en disco y una huella de memoria del orden de cientos de MB durante la inferencia.
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU y móvil. Cualquier GPU compatible con ONNX Runtime o LiteRT podría usarse, pero no hay datos publicados.
- Cabe en GPU de consumo: sí, por tamaño, aunque el modelo está pensado para CPU y Android; no se documentan requisitos de VRAM específicos.
- Dispositivo móvil de referencia: Android 13, arm64-v8a, MediaTek Helio G96 (MT6781), 6 GB de RAM, con ejecución nativa XNNPACK.
- Opciones de despliegue: ONNX Runtime (CPU), LiteRT/TFLite con XNNPACK (Android), motores Kotlin/C++ con tablas de preprocesador binarias. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bashkir GigaAM LiteASR τ=0,99 | 139,72 M | 4/8/12 s | 16,21 % (LiteRT INT8) | MIT | ONNX + LiteRT |
| Bashkir GigaAM LiteASR τ=0,980 | 115,72 M | 4/8/12 s | 17,26 % (LiteRT INT8) | MIT | ONNX + LiteRT |
| GigaAM-Bashkir-CV25 (base) | 220,71 M | no disponible | no disponible (baseline de referencia) | no disponible | PyTorch/ONNX |
| Whisper (variantes multilingües) | no disponible | 30 s | no disponible para bashkir | MIT | múltiples formatos |

No se dispone de datos de benchmarks de alternativas comparables para bashkir en la información proporcionada; la comparación con Whisper u otros ASR multilingües no está cuantificada.

## Limitaciones y advertencias

- El modelo solo soporta bashkir (`ba`); no es multilingüe y no transcribe otros idiomas de forma fiable.
- La salida CTC está restringida a 41 caracteres cirílicos bashkir en minúscula más espacio; no genera mayúsculas ni puntuación.
- El preprocesador log-mel es externo al grafo; un error en la ventana Hann o en el filterbank degrada la transcripción sin aviso.
- La compresión LiteASR introduce una pérdida de precisión medible (+1,06 pp de WER en τ=0,99 frente al baseline); la variante compacta pierde más precisión (17,26 % WER).
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o hablantes fuera de la distribución de calibración; los WER publicados corresponden a conjuntos concretos y no garantizan el rendimiento en otros dominios.
- Sesgos no documentados: no se detalla la composición demográfica del corpus de calibración ni posibles sesgos por género, edad o región.
- No se incluyen checkpoints PyTorch ni grafos FP32, lo que limita el ajuste fino o la inspección del modelo base.
- Uso comercial permitido por licencia MIT, pero deben respetarse las atribuciones del modelo upstream indicadas en `NOTICE`.
- No se documentan latencia, throughput ni consumo energético, datos relevantes para validar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-gigaam-liteasr
- Modelo base: https://huggingface.co/AigizK/GigaAM-Bashkir-CV25
