# icig/normal-korean-ipa-translation

## Resumen

`icig/normal-korean-ipa-translation` es un modelo de reconocimiento automático del habla (ASR) especializado en transcribir audio de coreano hablado directamente a símbolos del Alfabeto Fonético Internacional (IPA), en lugar de a texto en hangul. Lo desarrolla el usuario `icig` como parte del proyecto `icig-korean-eval`, orientado a la evaluación de la pronunciación de hablantes no nativos de coreano.

Se trata de un fine-tuning de `facebook/wav2vec2-base` con cabeza CTC (`Wav2Vec2ForCTC`), 94,4 millones de parámetros, licencia Apache 2.0 y una ventana de contexto de audio de aproximadamente 10 segundos por pasada (limitación inherente de wav2vec2-base, no declarada explícitamente en la model card). Su salida es una secuencia IPA delimitada por palabras, lo que permite comparar la transcripción del audio del estudiante con una transcripción IPA de referencia y calcular métricas de error fonético.

Su relevancia radica en que cubre un nicho poco atendido: la conversión directa de voz coreana a IPA para evaluación de pronunciación, con un vocabulario cerrado de 53 tokens base (50 símbolos IPA más espacio, `[PAD]` y `[UNK]`). Frente a la versión entrenada con voz de locutores profesionales (`icig/announcer-korean-ipa-translation`), esta variante se entrena con hablantes cotidianos diversos y está pensada para evaluar pronunciación estándar de Seúl en habla natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer convolucional + encoder de atención, cabeza CTC) |
| Parametros totales | 94.414.007 (~94,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; wav2vec2-base procesa ventanas de audio de ~10 s |
| Tipos de cuantizacion | no disponible (pesos en FP32; safetensors) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,4 GB) |
| Entrada | audio mono a 16 kHz (`do_normalize=False`) |
| Salida | secuencia IPA delimitada por palabras |
| Vocabulario | 53 tokens base (50 símbolos IPA + espacio + `[PAD]` + `[UNK]`), más `<s>` / `</s>` (`vocab_size=55`) |
| Modelo base | `facebook/wav2vec2-base` |
| Librería | transformers (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-base` y añade una cabeza de clasificación CTC (`Wav2Vec2ForCTC`). El extractor de características convolucional se mantiene congelado (`freeze_feature_extractor=True`) durante el fine-tuning, y se optimiza la parte transformer con pérdida CTC (`ctc_loss_reduction="mean"`). El entrenamiento usa AdamW con `lr=1e-5` y `weight_decay=1e-7`, decaimiento lineal de la tasa de aprendizaje con 2 épocas de warmup, 30 épocas, batch de 10 con acumulación de gradientes de 120 pasos (batch efectivo de 1.200) y clipping de gradiente con `max_norm=0.8`. Se implementó un `IterableDataset` propio (`StreamingDatasetQueue`) con recarga en segundo plano (`max_queue_size=40.000`, `chunk_size=40.000`, `refill_threshold=10.000`) para transmitir el dataset de 72 GB sin exceder la RAM del sistema.

Los datos provienen del AI Hub Korean Speech Dataset (~1.000 horas, ~72 GB, predominantemente habla estándar). El filtrado parte de 622.545 ficheros de transcripción, de los que se excluyen 1.745 con errores de codificación (quedan 620.800); se normalizan las anotaciones duales `(número)/(lectura coreana)` conservando solo la lectura coreana, se eliminan marcadores de ruido y puntuación, y quedan 603.978 enunciados solo en hangul (~97 %). El audio `.pcm` se decodifica a formas de onda de 16 kHz en coma flotante y se descartan muestras con etiqueta IPA de longitud ≤ 10. Las etiquetas IPA se generan con una versión modificada de `stannam/hangul_to_ipa` que aplica 9 reglas fonológicas del coreano (`pastcnovr`: palatalización, aspiración, asimilación, regla 23 de pronunciación estándar, simplificación de grupos consonánticos, neutralización de obstruyentes en coda, no alveolarización, sonorización de obstruyentes intervocálicas y flap líquido intervocálico; la eliminación opcional de `ㅎ` intervocálica queda desactivada). La partición es 8:2 aleatoria con semilla 42.

## Capacidades

- Transcripción de voz coreana directamente a IPA, con delimitación por palabras (por ejemplo, `나는 음성인식이 재밌어요` → `nɑnɯn ɯmsʌŋinsiɡi dʑɛmis*ʌjo`).
- Reconocimiento de fonemas y evaluación de pronunciación mediante comparación con una transcripción IPA de referencia.
- Salida CTC alineada a nivel de fotograma, apta para análisis temporal de fonemas.
- Procesamiento de audio mono a 16 kHz sin normalización adicional (`do_normalize=False`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acústico-fonético.
- No dispone de capacidades multimodales más allá del audio de entrada; no genera texto en hangul, solo IPA.
- Capacidad multilingüe limitada al coreano (`ko`); no se declaran otros idiomas.

## Casos de uso

- Evaluación de pronunciación de estudiantes de coreano: el modelo transcribe el audio del aprendiz a IPA y el sistema compara esa secuencia con la IPA de referencia generada a partir del texto objetivo, calculando distancia de edición fonética para dar retroalimentación por fonema.
- Aplicaciones de aprendizaje de idiomas: integrado en una app de práctica oral, permite señalar qué consonantes o vocales concretas se desvían de la pronunciación estándar de Seúl, gracias a la salida IPA delimitada por palabras.
- Investigación en fonética y lingüística computacional: sirve para obtener transcripciones IPA automáticas de corpus de habla coreana cotidiana y estudiar fenómenos como la sonorización intervocálica o la neutralización de obstruyentes en coda.
- Sistemas de corrección de acento para hablantes no nativos: combinado con `icig/non-native-korean-speech-asr` (que transcribe a hangul), permite separar errores léxicos de errores puramente fonéticos.
- Análisis de habla en entornos clínicos o logopédicos: la salida IPA a nivel de fonema facilita la detección de patrones de articulación atípicos en pacientes coreanohablantes.
- Pipelines de anotación de datos de voz: el modelo puede preetiquetar automáticamente audio coreano con transcripciones IPA para acelerar la creación de corpus fonéticos etiquetados.
- Evaluación comparativa de modelos ASR: al ser un modelo pequeño (94,4 M de parámetros) y con licencia Apache 2.0, es fácil de desplegar en servidores modestos para experimentos reproducibles de transcripción fonética.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Korean Speech-to-IPA Transcription | AI Hub Korean Speech (20 % Test Split) | CER (General Speech) | 8,32 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El CER de 8,32 corresponde a la transcripción IPA sobre el split de test del AI Hub Korean Speech.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en FP32 para los pesos (94,4 M de parámetros), más overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU para audio corto.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (PyTorch) es la vía oficial documentada; también es compatible con el backend de servicio del proyecto `icig-korean-eval/korean-eval-backend`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (wav2vec2 no es un modelo de lenguaje generativo, por lo que estas herramientas no aplican directamente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `icig/normal-korean-ipa-translation` | 94,4 M | audio 16 kHz, ventana ~10 s | CER 8,32 (IPA, AI Hub test) | Apache 2.0 | Hugging Face |
| `icig/announcer-korean-ipa-translation` | no disponible (mismo base wav2vec2-base) | audio 16 kHz | no disponible | Apache 2.0 (según repo) | Hugging Face |
| `icig/non-native-korean-speech-asr` | no disponible (base `openai/whisper-base`) | audio, salida en hangul | no disponible | no disponible | Hugging Face |
| `facebook/wav2vec2-base` | 94,4 M | audio 16 kHz | ASR inglés (no IPA) | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con `icig/announcer-korean-ipa-translation`: misma arquitectura base y mismo objetivo (IPA), pero entrenado con voz de locutores profesionales y orientado a evaluación de pronunciación estándar estricta, mientras que esta versión cubre habla cotidiana diversa. `icig/non-native-korean-speech-asr` resuelve la tarea complementaria de transcribir a hangul en lugar de IPA.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa predominantemente habla estándar de Corea del Sur del AI Hub; el rendimiento en dialectos regionales, habla muy coloquial o audio con ruido de fondo puede degradarse y no se cuantifica.
- Riesgo de alucinación: al ser un modelo CTC con vocabulario cerrado de 50 símbolos IPA, no genera texto libre, pero puede producir transcripciones fonéticas incorrectas en audio degradado o fuera de dominio.
- Limitaciones de contexto o idioma: solo coreano (`ko`); la ventana de audio de wav2vec2-base (~10 s) obliga a trocear audios largos. No se documenta manejo de solapamientos entre segmentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el dataset de entrenamiento (AI Hub Korean Speech) tiene sus propias condiciones de uso que conviene revisar antes de explotar el modelo comercialmente.
- Caveats para producción: el benchmark declarado (CER 8,32) está marcado como no verificado (`verified: false`) y procede del propio autor; el modelo tiene solo 8 descargas y 0 likes, por lo que no cuenta con validación comunitaria. La salida IPA depende de las 9 reglas fonológicas implementadas en el conversor `hangul_to_ipa` modificado, de modo que el modelo reproduce esas convenciones y no necesariamente otras notaciones IPA.
- No se documentan cuantizaciones oficiales ni soporte para aceleradores distintos de PyTorch; el despliegue en entornos sin GPU requiere validar latencia en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/icig/normal-korean-ipa-translation
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Modelo relacionado (voz de locutor): https://huggingface.co/icig/announcer-korean-ipa-translation
- Modelo relacionado (ASR no nativo): https://huggingface.co/icig/non-native-korean-speech-asr
- Proyecto `icig-korean-eval`: https://github.com/icig-korean-eval
- Código de entrenamiento: https://github.com/icig-korean-eval/korean-eval-jck
- Backend de servicio: https://github.com/icig-korean-eval/korean-eval-backend
- Conversor hangul a IPA: https://github.com/stannam/hangul_to_ipa
- Dataset AI Hub Korean Speech: https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=&topMenu=&aihubDataSe=data&dataSetSn=123
- Paper del dataset: https://www.mdpi.com/2076-3417/10/19/6936
