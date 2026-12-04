# Baonenha1/speecht5-ljspeech-audio-course

## Resumen

SpeechT5 on LJ Speech es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por el usuario Baonenha1 como ejercicio practico del curso de audio de Hugging Face (unidad 6). Se trata de un ajuste fino del modelo base microsoft/speecht5_tts sobre un subconjunto del dataset LJ Speech, con el objetivo de demostrar el flujo completo de entrenamiento de un sintetizador de voz: preparacion de datos, extraccion de embeddings de hablante, entrenamiento supervisado y evaluacion con transcripcion automatica.

El modelo parte de la arquitectura SpeechT5, un transformer encoder-decoder que mapea texto a espectrogramas mel, y que se complementa con un vocoder HiFi-GAN externo para generar la forma de onda final. Cuenta con 144.433.890 parametros totales, aunque solo se actualizaron 10.766.402 durante el ajuste fino (la ultima capa del decoder transformer y el postnet del decoder de voz). La longitud de contexto no esta definida como ventana de tokens al uso, ya que es un modelo TTS que procesa secuencias de texto de entrada y genera audio.

Su relevancia es principalmente didactica: sirve como referencia reproducible de como ajustar un modelo TTS preentrenado con pocos datos (256 utterances, 23,45 minutos) en hardware de consumo (una RTX 4050 Laptop GPU). No esta pensado como un sistema de produccion ni como un modelo multilingue, sino como una demostracion tecnica documentada con manifiestos de datos, metricas de perdida y un script de reproduccion completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (transformer encoder-decoder para texto a espectrograma mel) |
| Parametros totales | 144.433.890 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa secuencias de texto, no ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/speecht5_tts |
| Dataset de ajuste | keithito/lj_speech |
| Parametros entrenados | 10.766.402 (ultima capa del decoder transformer y postnet) |
| Frecuencia de muestreo | 16 kHz |
| Vocoder | microsoft/speecht5_hifigan (externo) |
| Embedding de hablante | x-vector de 512 dimensiones (SpeechBrain) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SpeechT5 del checkpoint microsoft/speecht5_tts. SpeechT5 es un marco unificado que emplea un encoder y un decoder tipo transformer con prenets y postnets especificos para cada modalidad; en la tarea text-to-speech, el encoder procesa los tokens de texto y el decoder genera espectrogramas mel, que posteriormente se convierten en audio mediante el vocoder HiFi-GAN. El ajuste fino congela la mayor parte de la red y solo actualiza la ultima capa del decoder transformer y el postnet del decoder de voz, lo que explica que solo 10.766.402 de los 144.431.684 parametros reciban gradientes.

El entrenamiento utilizo 256 utterances (23,45 minutos) del dataset LJ Speech, con 24 utterances (2,21 minutos) reservadas para evaluacion. El script selecciono las primeras 280 utterances elegibles del primer shard Parquet fijado y las mezclo con semilla 614; los clips elegibles tenian entre 2 y 8 segundos y entre 5 y 180 tokens con vocabulario conocido. Cada clip se remuestreo a 16 kHz y se emparejo con un x-vector normalizado de 512 dimensiones de SpeechBrain; el embedding de hablante distribuido es la media normalizada de los vectores de entrenamiento. Se realizaron dos epocas con AdamW, tamano de batch 2 y tasa de aprendizaje 1e-5, lo que produjo 256 actualizaciones del optimizador en una RTX 4050 Laptop GPU. La perdida media en el conjunto de validacion bajo de 0,58561 (modelo preentrenado) a 0,45640 tras la primera epoca y a 0,44665 tras la segunda. La evaluacion uso teacher forcing y la misma semilla aleatoria en cada checkpoint, ya que el prenet del decoder muestrea mascaras de dropout durante la inferencia.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con una unica voz representada por el embedding de hablante incluido.
- Generacion de audio a 16 kHz mediante el vocoder HiFi-GAN de Microsoft.
- Reproduccion determinista del ejemplo publicado fijando la semilla 614 (el decoder prenet muestrea dropout en inferencia).
- Procesamiento de frases cortas; el ejemplo documentado es una frase de 2,24 segundos.
- Integracion con la libreria transformers mediante SpeechT5ForTextToSpeech, SpeechT5Processor y SpeechT5HifiGan.
- Verificacion de calidad mediante transcripcion automatica con Whisper tiny en ingles (cubre un unico prompt).
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.
- No es multilingue: solo ingles.

## Casos de uso

- Docencia y aprendizaje del pipeline TTS: el modelo sirve como ejemplo reproducible para estudiantes del curso de audio de Hugging Face, que pueden ejecutar prepare, train y check_sample para entender cada etapa del ajuste fino.
- Prototipado de sintesis de voz con una sola voz: util para generar audios de prueba en ingles con una voz concreta (la del narrador de LJ Speech) sin necesidad de entrenar desde cero.
- Generacion de audio para pruebas de integracion: permite validar pipelines de texto a audio en transformers con un checkpoint pequeno (0,6 GB) y licencia MIT.
- Experimentos de ajuste fino con pocos datos: sirve como referencia de cuanto se puede mejorar un TTS preentrenado con solo 23 minutos de audio y dos epocas en una GPU de portatil.
- Evaluacion de metricas de perdida TTS: el modelo documenta perdidas de validacion por checkpoint, util para comparar estrategias de congelacion de capas o tasas de aprendizaje.
- Verificacion de calidad con ASR: el flujo incluye transcripcion con Whisper tiny como comprobacion automatica de inteligibilidad, replicable en otros experimentos.
- Base para demostraciones educativas de embeddings de hablante: el uso de x-vectors de 512 dimensiones y la media normalizada como embedding distribuido es un ejemplo practico de condicionamiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo TTS. La unica metrica publicada es la perdida media en el conjunto de validacion:

| Checkpoint | Perdida media SpeechT5 en validacion |
|---|---:|
| SpeechT5 preentrenado | 0,58561 |
| Tras epoca 1 | 0,45640 |
| Tras epoca 2 (checkpoint publicado) | 0,44665 |

Ademas, la transcripcion del ejemplo generado con Whisper tiny en ingles produjo "She opened the book and began to read.", coincidiendo con el texto de entrada. Esta comprobacion cubre un unico prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 0,6 GB en el repositorio; en precision completa (fp32) los 144,4 M de parametros requieren aproximadamente 0,58 GB solo para pesos, mas el vocoder HiFi-GAN y las activaciones. En la practica cabe en GPUs de consumo con 4 GB o menos, e incluso en CPU para inferencia puntual.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento documentado se realizo en una RTX 4050 Laptop GPU. Para entrenamiento con mayor batch, una RTX 3060/4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en RTX 4050, RTX 3060, RTX 4060 y similares; tambien en CPU para sintesis de frases cortas.
- Opciones de despliegue: transformers (SpeechT5ForTextToSpeech + SpeechT5HifiGan), con soporte de endpoints_compatible segun los tags. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El ejemplo publicado genera 2,24 segundos de audio a 16 kHz; no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Dataset de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baonenha1/speecht5-ljspeech-audio-course | 144.433.890 (10.766.402 entrenados) | en | LJ Speech (256 utterances) | MIT | Hugging Face |
| microsoft/speecht5_tts | no disponible en la informacion | en (multilingue segun checkpoint base, no confirmado) | LibriTTS y otros | MIT | Hugging Face |
| microsoft/speecht5_hifigan | no disponible | no aplica (vocoder) | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y al vocoder asociado, ya que no se proporcionan datos de otros modelos TTS comparables en la informacion disponible. Frente al checkpoint base, este ajuste fino especializa la voz en el narrador de LJ Speech y reduce la perdida de validacion de 0,58561 a 0,44665 en el subconjunto evaluado, a costa de perder generalidad de voces.

## Limitaciones y advertencias

- Modelo de una sola voz: solo reproduce la voz del narrador de LJ Speech representada por el embedding incluido; no permite seleccionar otras voces sin un embedding distinto.
- Solo ingles: no soporta otros idiomas.
- Entrenamiento muy limitado: 256 utterances y dos epocas; la calidad y la generalizacion fuera del dominio de LJ Speech son limitadas.
- Evaluacion reducida: la comprobacion con Whisper tiny cubre un unico prompt y no constituye una evaluacion exhaustiva de inteligibilidad o naturalidad.
- Sesgos: al entrenarse con LJ Speech (audiolibros en ingles de un unico narrador), hereda el sesgo de dominio y estilo de ese corpus; no se documentan analisis de sesgos.
- Riesgo de alucinacion en la sintesis: el modelo puede generar prosodia o pronunciacion incorrecta en textos fuera de distribucion, aunque no se documenta formalmente.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; deben respetarse tambien las licencias del modelo base y del dataset.
- Caveat de produccion: no esta pensado como sistema de produccion; es un ejercicio didactico con documentacion de reproducibilidad (versiones fijadas de PyTorch y torchaudio 2.7.1+cu126, Python 3.12).
- Determinismo limitado: el decoder prenet muestrea dropout en inferencia, por lo que la reproducibilidad exacta requiere fijar la semilla (614 en el ejemplo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Baonenha1/speecht5-ljspeech-audio-course
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder HiFi-GAN: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset LJ Speech: https://huggingface.co/datasets/keithito/lj_speech
- Ejercicio del curso de audio: https://huggingface.co/learn/audio-course/en/chapter6/hands_on
- Encoder de hablante SpeechBrain: https://huggingface.co/speechbrain/spkrec-xvect-voxceleb
- Muestra de audio: https://huggingface.co/Baonenha1/speecht5-ljspeech-audio-course/resolve/main/sample.wav
