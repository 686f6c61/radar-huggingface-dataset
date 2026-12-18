# icig/announcer-korean-ipa-translation

## Resumen

`icig/announcer-korean-ipa-translation` es un modelo de reconocimiento automático del habla (ASR) especializado en transcribir audio en coreano directamente a símbolos del Alfabeto Fonético Internacional (IPA), con delimitación por palabras. Lo desarrolla el usuario `icig` como parte del proyecto `icig-korean-eval`, orientado a evaluar la pronunciación de hablantes no nativos de coreano comparando la transcripción IPA generada con una referencia.

El modelo es un fine-tuning de `facebook/wav2vec2-base` con cabeza CTC (`Wav2Vec2ForCTC`), con 94.414.007 parámetros en FP32 y pesos en `safetensors`. Se entrenó sobre el subconjunto de validación del dataset AI Hub News Script and Anchor Speech (35.126 pares audio-transcripción), por lo que está optimizado para voz de locutor profesional de informativos.

Su relevancia radica en que cubre una tarea poco habitual: no transcribe a hangul sino a IPA con reglas fonológicas coreanas aplicadas, lo que permite evaluar pronunciación a nivel de fonema en lugar de a nivel de carácter. La licencia Apache 2.0 facilita su integración en productos de aprendizaje de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer con extractor CNN de características y cabeza CTC) |
| Parametros totales | 94.414.007 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de wav2vec2-base; el modelo no especifica duración máxima en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32, `safetensors`) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Datos adicionales: entrada de audio mono a 16 kHz (`do_normalize=False`), salida de secuencia de fonemas IPA delimitada por palabras, vocabulario de 53 tokens base (50 símbolos IPA + espacio + `[PAD]` + `[UNK]`) más `<s>` y `</s>` (`vocab_size=55`). Tamaño del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-base` y añade una cabeza de clasificación CTC para predecir secuencias de fonemas IPA. El extractor CNN de características se mantuvo congelado (`freeze_feature_extractor=True`) durante el ajuste fino, y la función de pérdida es CTC con `ctc_loss_reduction="mean"`. El entrenamiento usó AdamW con `lr=1e-5`, decaimiento lineal de la tasa de aprendizaje con warmup, recorte de gradiente (`max_norm=0.8`) y acumulación de gradientes, sobre PyTorch y `transformers==4.46.1`.

Los datos provienen del subconjunto de validación del AI Hub News Script and Anchor Speech Dataset: aproximadamente 25 GB y 35.126 pares audio-transcripción, de un total de unas 1.100 horas y 230 GB, limitado por recursos de GPU. El texto se normalizó eliminando anotaciones duplicadas de número/lectura coreana, comillas y puntuación especial, y se descartaron muestras con etiqueta IPA de longitud ≤ 10. Las etiquetas IPA se generaron con una versión modificada de `stannam/hangul_to_ipa` que aplica nueve reglas fonológicas del coreano (palatalización, aspiración, asimilación, fortificación de la regla 23 de pronunciación estándar, simplificación de grupos consonánticos, neutralización de obstruyentes en posición final de sílaba, no alveolarización, sonorización de obstruyentes intervocálicas y vibrante intervocálica; la eliminación opcional de `ㅎ` intervocálica quedó desactivada). El reparto train/test fue 9:1 aleatorio con semilla 42. Para manejar datasets mayores que la RAM se implementó un `IterableDataset` propio (`StreamingDatasetQueue`) con recarga en segundo plano (`max_queue_size=40.000`, `chunk_size=40.000`, `refill_threshold=10.000`).

## Capacidades

- Transcripción de audio en coreano a símbolos IPA con delimitación por palabras (por ejemplo, `nɑnɯn ɯmsʌŋinsiɡi dʑɛmis*ʌjo`).
- Reconocimiento de fonemas orientado a evaluación de pronunciación.
- Aplicación implícita de reglas fonológicas coreanas en la conversión a IPA (las nueve reglas descritas en el entrenamiento).
- Entrada de audio mono a 16 kHz; salida como secuencia de tokens IPA decodificable con `Wav2Vec2Processor`.
- Integración con la librería `transformers` mediante `Wav2Vec2ForCTC` y `Wav2Vec2Processor`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento.

## Casos de uso

- Evaluación de pronunciación de estudiantes de coreano: el modelo transcribe el audio del alumno a IPA y permite compararlo contra una transcripción IPA de referencia, calculando errores a nivel de fonema en lugar de a nivel de carácter.
- Aplicaciones de aprendizaje de idiomas: integrar la transcripción IPA en un pipeline que muestre al usuario qué fonemas ha producido y cuáles difieren del estándar, con retroalimentación por palabra gracias a la delimitación por palabras.
- Investigación en fonética y adquisición de segundas lenguas: generar transcripciones IPA masivas de corpus de hablantes no nativos para analizar patrones de error sistemáticos.
- Control de calidad de locución profesional: verificar la pronunciación de locutores o actores de doblaje frente a un guion de referencia, aprovechando que el modelo se entrenó con voz de locutor de informativos.
- Análisis de dicción en medios audiovisuales: procesar emisiones informativas para auditar la pronunciación estándar y detectar desviaciones.
- Pipeline de datos para entrenamiento de modelos de pronunciación: producir etiquetas IPA alineadas por palabra que sirvan como datos supervisados para otros sistemas.
- Herramientas de accesibilidad y subtitulado fonético: generar transcripciones fonéticas de material en coreano para fines didácticos o de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Korean Speech-to-IPA Transcription | AI Hub News Script and Anchor Speech (Validation 10% Test Split) | CER (Announcer Speech) | 6,87 |
| Korean Speech-to-IPA Transcription | AI Hub Korean Speech (Test Split) | CER (General Speech) | 36,0 |

La diferencia entre ambos valores refleja el dominio de entrenamiento: el modelo rinde bien en voz de locutor profesional (CER 6,87) y degrada de forma marcada en habla general (CER 36). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 94,4 M de parámetros ocupan aproximadamente 0,38 GB de pesos, más activaciones y buffers; en la práctica cabe holgadamente en GPUs de consumo con 4-8 GB. Con cuantización a FP16 o INT8 el consumo sería aún menor, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o una RTX 3060 lo ejecutan sin problemas.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` (referencia oficial, con `Wav2Vec2ForCTC` y `Wav2Vec2Processor`); el proyecto incluye un backend de serving (`icig-korean-eval/korean-eval-backend`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `icig/announcer-korean-ipa-translation` | 94,4 M | no disponible | CER 6,87 (locutor) / 36,0 (habla general) | Apache 2.0 | Hugging Face |
| `icig/normal-korean-ipa-translation` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `icig/non-native-korean-speech-asr` | basado en `openai/whisper-base` | no disponible | no disponible | no disponible | Hugging Face |
| `facebook/wav2vec2-base` | ~94 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

Los tres primeros son modelos del mismo autor y del mismo proyecto: el modelo de esta ficha está orientado a pronunciación estándar estricta de locutor, `normal-korean-ipa-translation` a habla coreana general y `non-native-korean-speech-asr` a transcribir a hangul habla no nativa con Whisper base. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado solo con voz de locutor profesional de informativos; en habla general el CER sube a 36,0, lo que limita su uso fuera de ese dominio.
- El entrenamiento usó únicamente el subconjunto de validación del dataset (35.126 pares de unas 1.100 horas totales), por lo que la cobertura de datos es parcial.
- Solo soporta coreano (`ko`); no hay capacidades multilingües documentadas.
- La salida es IPA, no hangul: no sirve como ASR convencional para transcripción de texto.
- Las etiquetas IPA se generaron con una herramienta automática (`hangul_to_ipa` modificada) y nueve reglas fonológicas; los errores de esa conversión se propagan al modelo.
- Riesgo de alucinación y de transcripciones incorrectas en audio con ruido, acentos no estándar o solapamiento de hablantes; no se documentan medidas de calibración.
- Los resultados de benchmarks están marcados como no verificados por el autor.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del dataset AI Hub utilizado para el entrenamiento.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que puede complicar el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icig/announcer-korean-ipa-translation
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Proyecto `icig-korean-eval`: https://github.com/icig-korean-eval
- Código de entrenamiento: https://github.com/icig-korean-eval/korean-eval-jck
- Backend de serving: https://github.com/icig-korean-eval/korean-eval-backend
- Modelo de habla general: https://huggingface.co/icig/normal-korean-ipa-translation
- Modelo ASR no nativo: https://huggingface.co/icig/non-native-korean-speech-asr
- Dataset AI Hub News Script and Anchor Speech: https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71557
- Herramienta de conversión hangul a IPA: https://github.com/stannam/hangul_to_ipa
