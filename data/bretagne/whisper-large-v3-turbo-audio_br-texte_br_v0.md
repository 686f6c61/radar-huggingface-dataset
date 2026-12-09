# Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0

## Resumen

Whisper large-v3-turbo para bretón es un ajuste fino del modelo openai/whisper-large-v3-turbo de OpenAI, publicado por el usuario Bretagne en Hugging Face. Resuelve la transcripción automática de voz (ASR) en lengua bretona, un idioma de bajos recursos para el que apenas existen modelos especializados. El autor lo entrena sobre aproximadamente 700 horas de audio en bretón, reutilizando varias veces una colección limitada de datos anotados (unas 8 épocas), lo que constituye la primera línea base pública de ASR en bretón sobre la arquitectura Whisper turbo.

El modelo parte de la arquitectura encoder-decoder de Whisper (transformer) con 808,9 millones de parámetros, y conserva la ventana de contexto de audio de 30 segundos propia de la familia Whisper large-v3-turbo. El autor lo presenta explícitamente como una experiencia o V0 para establecer una baseline, no como un modelo de producción: lo entrenó aprovechando una GPU A100 disponible durante un fin de semana (38 h 52 min de cómputo).

Su relevancia actual es doble: por un lado, demuestra que un ajuste fino ligero de Whisper turbo sobre pocos cientos de horas permite obtener un WER de 4,516 sobre el split de test de Common Voice 22.0 en bretón; por otro, sirve de punto de partida para técnicas de pseudo-etiquetado y ampliación de datos en idiomas minoritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de 30 segundos por segmento (ventana nativa de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de Whisper, no documentada por el autor) |
| Idiomas soportados | bretón (br) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-large-v3-turbo, un transformer encoder-decoder con 809 M de parámetros y capacidad multilingüe. El autor parte de la premisa de los autores de distil-whisper (Gandhi, Platen y Rush, 2023), que estiman necesarias unas 1.000 horas de audio por idioma para alcanzar un WER inferior a 10 con un modelo de 750 M de parámetros. Como distil-whisper solo está disponible en inglés, utiliza whisper-large-v3-turbo, multilingüe y ya expuesto a bretón y galés durante el preentrenamiento (5 M de horas frente a las 700 K de distil-whisper), con la hipótesis de que se requieren menos horas de ajuste.

El entrenamiento se realizó sobre aproximadamente 700 horas de audio en bretón, aunque en la práctica son los datos de la colección br-audio-finetuning-asr-en-breton vistos unas 8 veces, ya que no existen suficientes horas anotadas en bretón. Esto implica un riesgo alto de sobreajuste y de generalización limitada. Los datos se agruparon en paquetes de 30 segundos antes de alimentar al modelo, siguiendo la observación de los autores de distil-whisper de que secuencias de esa longitud mejoran los resultados. El cómputo empleado fue una A100 PCIe 40/80 GB durante 38 h 52 min, con una huella estimada de 195 g de CO2 equivalente. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Transcripción automática de voz (ASR) en bretón a partir de audio a 16 kHz.
- Manejo de segmentos de audio de hasta 30 segundos, con agregación de frases cortas en paquetes de 30 s durante el entrenamiento.
- Salida de texto en ortografía bretona, incluyendo caracteres propios como el apóstrofo modificador (ʼ).
- Capacidad multilingüe heredada del modelo base, aunque el ajuste fino está orientado exclusivamente al bretón.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio más allá de ASR, ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de archivos de audio en bretón para archivos sonoros y patrimonio oral: el modelo convierte grabaciones de entrevistas, cuentos o radio en texto, aprovechando su ventana de 30 s por segmento y su WER de 4,516 sobre Common Voice 22.0.
- Subtitulado automático de vídeos y programas en bretón: se puede integrar en un pipeline de ASR que genere subtítulos por segmentos de 30 s y los sincronice con la pista de audio.
- Pseudo-etiquetado de audio sin transcripción: tal como propone el autor, el modelo sirve para generar transcripciones aproximadas de audio libre de derechos y ampliar así el corpus anotado en bretón.
- Investigación en lenguas de bajos recursos: sirve como baseline reproducible para comparar futuras técnicas de aumento de datos, incorporación de galés o modelos de corrección de salida.
- Herramientas de accesibilidad para hablantes de bretón: transcripción en tiempo casi real de conversaciones o clases, con la salvedad de que el modelo no está pensado para producción.
- Evaluación de calidad de ASR en bretón: permite medir el WER sobre Common Voice 22.0 y comparar con otros ajustes finos o con el modelo base multilingüe.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| WER en split de test de Common Voice 22.0 (br) | 4,516 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de texto, ya que el modelo es de ASR. Tampoco se ofrece comparación numérica con el modelo base ni con otras alternativas en bretón.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,6-2 GB para los 809 M de parámetros, más el coste de activaciones y del procesador de audio.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1 GB; en 4 bits, en torno a 0,5-0,7 GB (estimaciones a partir del número de parámetros, no documentadas por el autor).
- GPU recomendadas: A100 (la usada en el entrenamiento), H100, L40S o RTX 4090 para mayor throughput; también funciona en GPUs consumer de gama media como RTX 3060 o superiores.
- Cabe en GPUs consumer: sí, incluso en modelos con 6-8 GB de VRAM en fp16 y en GPUs integradas con cuantización agresiva.
- Opciones de despliegue: pipeline de transformers (AutoModelForSpeechSeq2Seq y pipeline de automatic-speech-recognition), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper, faster-whisper y WhisperX son alternativas habituales para ASR.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0 | 808,9 M | 30 s | br | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s | multilingüe | MIT (modelo base de OpenAI) | Hugging Face |
| distil-whisper (variantes) | ~756 M | 30 s | en | MIT | Hugging Face |
| whisper-large-v3 | 1.550 M | 30 s | multilingüe | MIT | Hugging Face |

No se dispone de resultados comparativos de WER en bretón para el modelo base ni para otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es una experiencia o V0 sin pretensión de producción, pensada para establecer una baseline.
- Riesgo alto de sobreajuste: los datos de entrenamiento son una colección limitada vista unas 8 veces, por lo que la generalización a audio real fuera de Common Voice puede degradarse notablemente.
- El WER de 4,516 sobre Common Voice 22.0 puede estar inflado por la familiaridad con esos datos; no debe extrapolarse a otros dominios.
- Solo soporta bretón; no se ha evaluado su comportamiento en otros idiomas ni en audio con ruido, acentos o habla espontánea.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Riesgo de alucinación de texto en pasajes de audio ambiguos o silenciosos, comportamiento conocido en la familia Whisper.
- No se documentan sesgos demográficos ni de acento; al estar entrenado sobre Common Voice, puede heredar los sesgos de ese corpus.
- El modelo no incluye corrección posterior de la salida; el autor sugiere entrenar un modelo de corrección para limpiar las transcripciones.
- No se documentan requisitos de latencia ni throughput, por lo que la planificación de producción requiere mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de evaluación: https://huggingface.co/datasets/Bretagne/common_voice_22.0_br
- Colección de datos de ajuste fino: https://huggingface.co/collections/Bretagne/br-audio-finetuning-asr-en-breton-67a27f1fcf9d856beb5c97b9
- Repositorio distil-whisper: https://github.com/huggingface/distil-whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Paper de distil-whisper (Gandhi, Platen y Rush, 2023): https://arxiv.org/abs/2311.00430
- Calculadora de impacto medioambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
