# icig/non-native-korean-speech-asr

## Resumen

`icig/non-native-korean-speech-asr` es un modelo de reconocimiento automático del habla (ASR) en coreano, obtenido mediante ajuste fino de `openai/whisper-base`, desarrollado por el autor `icig` en el marco del proyecto `icig-korean-eval`. Su objetivo específico es transcribir habla coreana producida por hablantes no nativos (con acento o errores de pronunciación), un escenario en el que los modelos Whisper preentrenados pierden precisión de forma notable.

La arquitectura es `WhisperForConditionalGeneration` con aproximadamente 72,6 millones de parámetros en precisión FP32, pesos en formato `safetensors` y un tamaño de repositorio de 0,3 GB. La entrada es audio mono a 16 kHz convertido a espectrograma log-Mel de 80 bins mediante `WhisperProcessor`, y la salida es texto coreano en hangul. La licencia es Apache 2.0.

Es relevante porque aborda un nicho poco cubierto: la evaluación de pronunciación y la práctica conversacional de estudiantes extranjeros de coreano. El autor declara una tasa de error de caracteres (CER) del 2,1 % sobre un conjunto de test equilibrado de 1.512 muestras del dataset AI Hub Foreigners' Korean Speech, aunque la métrica figura como no verificada (`verified: false`) en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (transformer encoder-decoder seq2seq) |
| Parametros totales | 72.593.920 (~72,6 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder de tipo seq2seq para ASR con unos 72,6 M de parámetros. La entrada se procesa como espectrograma log-Mel de 80 bins a partir de audio mono de 16 kHz, y la decodificación genera tokens de texto coreano. El ajuste fino se realizó con `transformers.Seq2SeqTrainer` (PyTorch, `transformers==4.46.1`), con tasa de aprendizaje `1e-5`, 500 pasos de calentamiento, 4.000 pasos totales (aproximadamente 2,7 épocas sobre 23.824 muestras), tamaño de lote de entrenamiento 16 y de evaluación 8, `fp16=True` y `gradient_checkpointing=True`. La selección del checkpoint se hizo evaluando CER cada 1.000 pasos sobre el split de validación y cargando el de menor CER.

Los datos de entrenamiento provienen del dataset AI Hub «Korean Speech by Foreigners for AI Learning» (unas 4.300 horas, 1,2 M de pares, 340 GB). Por restricciones de una sola GPU, el autor construyó un subconjunto equilibrado: cuatro grupos de lengua materna (inglés, chino, vietnamita y japonés), filtro de duración entre 8 y 14 segundos, exclusión de audio ausente o ilegible (587.320 etiquetas de entrenamiento, 395.023 dentro del rango de duración, 365.882 archivos legibles) y cuatro categorías temáticas (`culture1`, `general`, `life1`, `life2`; se excluyó `culture2` porque el chino tenía 0 muestras). El preprocesado de texto priorizó `ReadingLabelText` con respaldo en `AnswerLabelText`, eliminando caracteres especiales salvo hangul, letras latinas, dígitos, espacios y `? ! .`. El reparto final es de 23.824 muestras de entrenamiento (1.489 por celda × 4 lenguas × 4 categorías), 4.620 de validación y 1.512 de test.

## Capacidades

- Transcripción de voz a texto en coreano (hangul) para hablantes no nativos con acento o pronunciación imperfecta.
- Reconocimiento de habla con entrada de audio mono a 16 kHz procesada como espectrograma log-Mel de 80 bins.
- Especialización en enunciados de duración media (8-14 segundos), que es el rango usado en el entrenamiento.
- Cobertura de cuatro trasfondos lingüísticos de hablantes: inglés, chino, vietnamita y japonés.
- Integración con el ecosistema `transformers` mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- No dispone de tool calling, modo de razonamiento, visión, audio generativo ni capacidades de agente; es exclusivamente un modelo ASR.

## Casos de uso

- Evaluación de pronunciación para estudiantes de coreano: el modelo transcribe el audio del alumno y el texto resultante se compara con la referencia para calcular errores de pronunciación, aprovechando su ajuste específico sobre habla no nativa.
- Práctica conversacional con corrección automática: integrado en un backend de evaluación (el autor referencia `icig-korean-eval/korean-eval-backend`), permite transcribir turnos de conversación de aprendices y devolver retroalimentación.
- Sistemas de tutoría de idiomas: al estar especializado en hablantes extranjeros, reduce la tasa de error frente a Whisper base en acentos de inglés, chino, vietnamita y japonés, lo que mejora la experiencia en aplicaciones de aprendizaje.
- Transcripción de entrevistas o clases con participantes no nativos: útil en contextos académicos o de investigación donde los hablantes tienen acento marcado y se necesita texto en hangul.
- Generación de subtítulos para contenido en el que participan aprendices de coreano: el modelo puede alimentar pipelines de subtitulado con audio de 8-14 segundos por segmento.
- Prototipado rápido en local: con 72,6 M de parámetros y 0,3 GB de pesos, cabe en GPU de consumo y permite desplegar un servicio de transcripción en equipos modestos para pruebas de concepto.
- Análisis lingüístico de corpus de habla no nativa: permite transcribir muestras del dataset AI Hub para estudios de errores fonéticos y léxicos por lengua materna.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion | Verificado |
|---|---|---|---|
| CER (Character Error Rate) | 2,1 % | AI Hub Foreigners' Korean Speech, split de test equilibrado (1.512 muestras) | No (`verified: false`) |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, WER, MMLU o HumanEval, que no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (~72,6 M de parámetros); el consumo real depende del tamaño de lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable en audio corto.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también en CPU.
- Opciones de despliegue: `transformers` (referencia del autor), y por compatibilidad con el formato Whisper, potencialmente `llama.cpp`/`whisper.cpp`, `Ollama` o servidores compatibles con el pipeline `automatic-speech-recognition` de Hugging Face; el autor no documenta backend de serving distinto de `transformers`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `icig/non-native-korean-speech-asr` | ~72,6 M | Ventana de 30 s (Whisper) | CER 2,1 % en test no nativo (no verificado) | Apache 2.0 | Hugging Face, 2 descargas |
| `openai/whisper-base` | ~74 M | Ventana de 30 s (Whisper) | No disponible en la información; es el modelo base sin ajuste específico a habla no nativa | MIT (según el modelo original) | Hugging Face |
| `icig/announcer-korean-ipa-translation` | No disponible (wav2vec2-base) | No disponible | No disponible | No disponible | Hugging Face |
| `icig/normal-korean-ipa-translation` | No disponible (wav2vec2-base) | No disponible | No disponible | No disponible | Hugging Face |

Los dos modelos de transcripción a IPA del mismo autor están orientados a la representación fonética del coreano estándar, no a la transcripción ortográfica de habla no nativa, por lo que son complementarios más que alternativas directas.

## Limitaciones y advertencias

- Cobertura de lenguas maternas limitada: el entrenamiento solo incluye hablantes de inglés, chino, vietnamita y japonés; el rendimiento con hablantes de otros trasfondos lingüísticos no se ha evaluado.
- Duración de los enunciados: entrenado exclusivamente con audio de 8 a 14 segundos; segmentos muy cortos o muy largos pueden comportarse de forma distinta.
- El reparto train/validación/test se hizo de forma aleatoria a nivel de enunciado, lo que puede sobreestimar el rendimiento si existen hablantes o condiciones compartidas entre splits (la model card queda truncada en este punto).
- La métrica CER de 2,1 % está marcada como no verificada (`verified: false`) en el model-index; debe tratarse como dato declarado por el autor.
- Riesgo de alucinación: como cualquier modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido.
- Sesgos: al estar entrenado con un subconjunto equilibrado por lengua y categoría temática, puede no representar la distribución real de acentos ni de temas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso del dataset AI Hub original, que puede tener términos propios.
- El modelo solo transcribe; no realiza evaluación de pronunciación ni corrección por sí mismo, sino que debe integrarse en un pipeline posterior.
- Uso en producción: con solo 2 descargas y 0 likes, no hay evidencia de adopción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icig/non-native-korean-speech-asr
- Modelo base: https://huggingface.co/openai/whisper-base
- Proyecto `icig-korean-eval`: https://github.com/icig-korean-eval
- Código de entrenamiento: https://github.com/icig-korean-eval/korean-asr
- Backend de evaluación: https://github.com/icig-korean-eval/korean-eval-backend
- Modelo relacionado (IPA para locutores): https://huggingface.co/icig/announcer-korean-ipa-translation
- Modelo relacionado (IPA general): https://huggingface.co/icig/normal-korean-ipa-translation
- Dataset AI Hub Foreigners' Korean Speech: https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=&topMenu=&aihubDataSe=data&dataSetSn=505
