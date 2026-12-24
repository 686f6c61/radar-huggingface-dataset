# ekremcet/neutts-mini-1-tr

## Resumen

`ekremcet/neutts-mini-1-tr` es un ajuste fino al turco de `neuphonic/neutts-mini-1`, un sistema de síntesis de voz (TTS) orientado a streaming en tiempo real sobre CPU, con clonación de voz zero-shot y marcas de tiempo a nivel de palabra con resolución de 20 ms. Lo publica el autor independiente Ekrem Çetinkaya (`ekremcet`) bajo la NeuTTS Open License v1.1.

El modelo combina un backbone causal `minitts` de tipo Transformer con cabeza de flow matching en latentes continuos (unos 37 M de parámetros) y un vocoder causal SEANet `minidec` (unos 10 M de parámetros), que operan a 12,5 Hz (80 ms por trama) y generan PCM a 24 kHz. El total ronda los 47 M de parámetros, de modo que el conjunto completo en GGUF Q8_0 ocupa aproximadamente 122 MB (52 MB de backbone, 23 MB de vocoder y 47 MB del codificador de voz `voiceenc`).

Su relevancia radica en que demuestra que un TTS turco de calidad razonable puede ejecutarse en CPU a más de 20 veces el tiempo real (RTF 0,04-0,05 con 4 hilos), sin GPU, e incorpora un normalizador específico para turco (`TurkishNormaliser` v2) que trata diacríticos, circunflejos, formatos bancarios/IBAN, correo, web, moneda y deletreo fonético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `minitts` con cabeza de rectified flow matching + vocoder causal SEANet `minidec` + codificador de voz `voiceenc` (12,5 Hz) |
| Parametros totales | ~47 M (~37 M backbone `minitts` + ~10 M `minidec`); 37.043.921 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | GGUF Q8_0 (backbone, vocoder y voice encoder); pesos FP32 en safetensors |
| Idiomas soportados | Turco (`tr`) |
| Licencia | NeuTTS Open License v1.1 (`neutts-open-license-1.1`) |
| Formato de pesos | GGUF (`neutts-backbone-q8_0.gguf`, vocoder `minidec` Q8_0, `neutts-voice-encoder-q8_0.gguf`) y safetensors FP32 (`neutts-backbone-fp32.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `neuphonic/neutts-mini-1` en cuatro rondas sobre habla turca. El backbone `minitts` es un Transformer causal con cabeza de rectified flow matching que genera latentes continuos a 12,5 Hz; el vocoder `minidec` es un SEANet causal que convierte esos latentes en PCM a 24 kHz. El codificador de voz `voiceenc` (12,5 Hz, Apache 2.0) extrae el condicionamiento para la clonación zero-shot. Los pesos FP32 se incluyen junto a los GGUF Q8_0, y los ajustes óptimos de muestreo (`steps=6`, `temp=0.2`, `voice=0.3`) están incorporados en el GGUF del backbone.

El entrenamiento usó 96.934 enunciados verificados por hablante de 1.300 hablantes, extraídos de `fsicoli/common_voice_22_0`, `atasoglu/turkish-emotional-speech-100h`, `cloud0day3/antalia-voice-corpus` y habla sintética de dominio abierto filtrada por WER y alineamiento. El procedimiento incluyó BF16 más EMA y entrenamiento perceptual con pérdidas MultiResSTFT/Mel sobre MiniDec. La evaluación se realizó con `faster-whisper` `large-v3-turbo` en FP16, F0 con `librosa.pyin` y el wheel de `TurkishNormaliser` v2 en Linux, sobre 114 prompts por 4 hablantes (456 clips).

## Capacidades

- Síntesis de voz turca a 24 kHz con prosodia y fonética multi-hablante (`language="tr"`).
- Clonación de voz zero-shot a partir de audio de referencia mediante `voiceenc`.
- Streaming TTS: generación por tramas a 12,5 Hz (80 ms por trama), apta para reproducción incremental.
- Marcas de tiempo a nivel de palabra con resolución de 20 ms.
- Normalización textual específica para turco: `ğ ş ı İ ö ü ç`, distinción de circunflejos (`hala` frente a `hâlâ`), geminación, formatos bancarios/IBAN, correo electrónico, web, armonía de sufijos de moneda y deletreo fonético de letras.
- Inferencia en CPU sin GPU con RTF 0,04-0,05 en 4 hilos.
- Reproducibilidad y reentrenamiento mediante los pesos FP32 en safetensors.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo permite generar respuestas habladas en streaming con baja latencia en CPU, lo que facilita desplegar servicios de voz en infraestructura sin GPU y con costes predecibles.
- Lectura de textos con números y formatos especiales: gracias a `TurkishNormaliser` v2 y al entrenamiento específico, es adecuado para locutar IBAN, importes con sufijos de moneda, correos y URL, casos donde los TTS genéricos fallan sistemáticamente.
- Audiolibros y contenido largo con marcas de tiempo: las marcas a nivel de palabra con resolución de 20 ms permiten sincronizar subtítulos o resaltado de texto en reproductores y aplicaciones de lectura.
- Accesibilidad y lectores de pantalla: la generación en CPU con RTF inferior a 0,05 habilita la síntesis en tiempo real en equipos de escritorio o dispositivos embebidos sin acelerador gráfico.
- Clonación de voz para doblaje y personalización: la clonación zero-shot con `voiceenc` permite generar voces de referencia concretas para prototipos de doblaje o avatares, siempre sujeto a los términos de la licencia.
- Integración en pipelines de voz para agentes conversacionales: el streaming por tramas de 80 ms encaja en arquitecturas de ASR más LLM más TTS donde la latencia extremo a extremo es crítica.
- Evaluación e investigación en TTS turco: la publicación de pesos FP32, GGUF y una batería de benchmarks reproducible (WER estricto, plegado, canónico y normalizado, CER, similitud de hablante y F0) facilita la comparación con otros sistemas.

## Benchmarks y rendimiento

Evaluación sobre 114 prompts por 4 hablantes (456 clips), con `faster-whisper` `large-v3-turbo` FP16, `librosa.pyin` y `TurkishNormaliser` v2. Se incluyen hablantes vistos (`v01`, `v02`) y no vistos (`ahenk_f022`, `v04`).

| Modelo | WER Strict (raw) | WER Fold (raw) | WER Canon | CER Fold (raw) | WER Norm (acústico) | Similitud de hablante | Brecha F0 F-M | Inversiones masculinas | Inversiones femeninas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Step-0 (`neuphonic/neutts-mini-1` + norm. TR) | 0,8093 | 0,8065 | — | 0,3156 | 0,7009 | 0,4917 | 52,81 Hz | 0/228 | 0/228 |
| Release anterior (R1+R2, `s6_t0.2_v0.5`) | 0,1683 | 0,1592 | 0,1044 | 0,0615 | 0,2651 | 0,3671 | 51,96 Hz | 19/228 | 1/228 |
| Ronda 4 (`ekremcet/neutts-mini-1-tr`, `s6_t0.2_v0.3`) | 0,1534 | 0,1451 | 0,0989 | 0,0526 | 0,2643 | 0,3835 | 87,69 Hz | 7/228 | 1/228 |

Desglose por subconjunto del modelo final:

| Subconjunto | Clips | WER Strict | WER Fold | WER Canon | CER Fold | WER Norm | Similitud de hablante |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline_14` | 56 | 0,0667 | 0,0310 | 0,0310 | 0,0075 | 0,0548 | 0,2847 |
| `turkish_conversational` | 40 | 0,0254 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,4053 |
| `turkish_numbers_abbrev` | 40 | 0,1669 | 0,1669 | 0,1189 | 0,0499 | 0,4359 | 0,3992 |
| `mihuai_eval` | 320 | 0,1829 | 0,1805 | 0,1207 | 0,0675 | 0,3126 | 0,3961 |

Mejoras por categoría (release anterior frente a ronda 4):

| Categoría | Clips | WER Fold | WER Canon | CER Fold |
|---|---:|---:|---:|---:|
| `banking` | 16 | 0,5777 a 0,3970 | 0,2135 a 0,1209 | 0,1414 a 0,0575 |
| `phonetic_spelling` | 16 | 0,3346 a 0,2735 | 0,3346 a 0,2735 | 0,0615 a 0,0389 |
| `mixed_formats` | 16 | 0,3187 a 0,2771 | 0,2027 a 0,1889 | 0,2040 a 0,1880 |
| `email_web` | 16 | 0,5955 a 0,5556 | 0,4394 a 0,4140 | 0,3367 a 0,3195 |
| `numbers_codes` | 48 | 0,2580 a 0,2325 | 0,0422 a 0,0584 | 0,1187 a 0,1020 |
| `foreign_abbreviations` | 24 | 0,1285 a 0,1121 | 0,1215 a 0,0982 | 0,0502 a 0,0208 |

Desglose por hablante del modelo final:

| Hablante | Partición | Género | F0 de referencia | F0 generada (mediana) | Inversiones | WER Fold | WER Canon | CER Fold | Similitud de hablante |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `v01` | Vista | femenino | 185,0 Hz | 204,09 Hz | 0/114 | 0,1444 | 0,0944 | 0,0498 | 0,3418 |
| `v02` | Vista | masculino | 136,21 Hz | 120,65 Hz | 6/114 | 0,1394 | 0,0983 | 0,0524 | 0,1277 |
| `ahenk_f022` | No vista | femenino | 215,6 Hz | 211,29 Hz | 1/114 | 0,1438 | 0,0951 | 0,0529 | 0,6137 |
| `v04` | No vista | masculino | 116,54 Hz | 119,26 Hz | 1/114 | 0,1528 | 0,1079 | 0,0555 | 0,4508 |

No se han publicado resultados en benchmarks estándar generales (MMLU, HumanEval, GSM8K) porque se trata de un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecuta en CPU con RTF 0,04-0,05 usando 4 hilos en streaming.
- Tamaño en disco del conjunto GGUF Q8_0: aproximadamente 52 MB (backbone) + 23 MB (vocoder) + 47 MB (voice encoder), unos 122 MB en total; el repositorio completo ocupa 0,5 GB por incluir pesos FP32.
- GPU: no se documenta ninguna recomendada; el diseño está optimizado para CPU. Cualquier GPU compatible con los runtimes de GGUF puede usarse sin requisitos específicos publicados.
- Cabe en cualquier GPU de consumo, ya que el modelo completo en Q8_0 queda muy por debajo de 1 GB; de hecho no necesita GPU.
- Opciones de despliegue: los pesos GGUF apuntan a runtimes tipo llama.cpp u Ollama; el autormentea una integración con `TurkishNormaliser` v2. No se mencionan vLLM ni TGI (no orientados a este formato).
- Latencia y throughput: RTF 0,04-0,05 en streaming con 4 hilos de CPU, es decir, más de 20 veces el tiempo real; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto / tasa de trama | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ekremcet/neutts-mini-1-tr` | ~47 M | Turco | 12,5 Hz, marcas de 20 ms | NeuTTS Open License v1.1 | Hugging Face, GGUF y safetensors |
| `neuphonic/neutts-mini-1` (base) | ~47 M | Multilingüe / inglés | 12,5 Hz | NeuTTS Open License v1.1 | Hugging Face |
| Alternativas TTS neuronales para turco de tamaño comparable | no disponible | Turco | no disponible | no disponible | no disponible |

No se dispone de datos publicados sobre otros modelos comparables de TTS turco de tamaño similar en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: la evaluación muestra una brecha de F0 entre géneros de 87,69 Hz y 7 inversiones de género en 228 clips masculinos; la similitud de hablante es baja para algunos hablantes vistos (0,1277 en `v02`).
- Riesgo de pronunciación incorrecta en dominios fuera del conjunto de entrenamiento: el WER canónico en `mihuai_eval` es 0,1207 y el WER normalizado acústico 0,3126; en `email_web` el WER normalizado es 0,4359.
- Limitaciones de idioma: solo turco; para otros idiomas debe usarse el modelo base o un ajuste específico.
- Restricciones de licencia: NeuTTS Open License v1.1; requiere revisar los términos antes de uso comercial y de la distribución de audios generados.
- F0 medido con `librosa.pyin` y transcripción con `faster-whisper`, por lo que las métricas dependen de los sistemas de evaluación; no son equiparables a cifras de otros papers.
- El modelo es un ajuste fino de terceros; la calidad y el soporte dependen del autor y no de Neuphonic.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria publicada.
- No se documentan mecanismos de detección de contenido sintético ni marcas de agua en el audio generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/neutts-mini-1-tr
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Dataset `atasoglu/turkish-emotional-speech-100h`: https://huggingface.co/datasets/atasoglu/turkish-emotional-speech-100h
- Dataset `fsicoli/common_voice_22_0`: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset `cloud0day3/antalia-voice-corpus`: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/ekremcet/neutts-mini-1-tr/blob/main/LICENSE
