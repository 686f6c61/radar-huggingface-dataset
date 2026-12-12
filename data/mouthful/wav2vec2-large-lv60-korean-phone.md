# mouthful/wav2vec2-large-lv60-korean-phone

## Resumen

El modelo `mouthful/wav2vec2-large-lv60-korean-phone` es un reconocedor de fonemas (phone recognizer) para coreano, desarrollado por el usuario Mouthful como componente del motor de pronunciación de su juego homónimo. Se trata de un fine-tuning del checkpoint `facebook/wav2vec2-lv-60-espeak-cv-ft`, un wav2vec2-large preentrenado sobre Libri-Light y ajustado originalmente sobre Common Voice, que aquí se especializa en la transcripción fonética del coreano con un inventario de etiquetas de estilo MFA (Montreal Forced Aligner), donde se distinguen consonantes tensas, vocales y codas finales.

La relevancia del modelo es acotada pero clara: no es un sistema de reconocimiento de voz general, sino una herramienta de evaluación fonética que permite comparar la pronunciación de un hablante con la esperada y detectar qué sonidos concretos se han producido. Con unos 315 millones de parámetros y un repositorio de 1,3 GB en safetensors, el modelo es ligero y desplegable en hardware modesto.

El modelo se publica bajo licencia Apache-2.0 y solo declara soporte para coreano. No hay pipeline declarado en Hugging Face ni resultados de benchmarks más allá del error de fonemas retenido del 9,06 % reportado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + encoder transformer, preentrenamiento auto-supervisado) |
| Parametros totales | 315.482.795 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada típica de wav2vec2 de unos 10 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de wav2vec2-large: un extractor de características convolucional que convierte la onda de audio en una secuencia de representaciones latentes, seguido de un encoder transformer que produce estados contextuales, sobre los que se aplica una cabeza de clasificación de fonemas. El modelo parte de `facebook/wav2vec2-lv-60-espeak-cv-ft`, que ya incorpora un vocabulario fonético basado en eSpeak, lo que facilita el ajuste a un inventario de fonemas específico del coreano.

El ajuste fino se realizó sobre aproximadamente 90 horas de audio con licencias abiertas: Zeroth-Korean (CC BY 4.0), FLEURS coreano (CC BY 4.0), Common Voice coreano (CC0) y los fragmentos de YODAS coreano con subtítulos manuales (CC BY 4.0), filtrando los clips de YODAS que no coincidían con la predicción de un modelo entrenado con el resto de datos. Las etiquetas se obtuvieron aplicando las reglas de g2pK a la transcripción para derivar la pronunciación y dividirla en el conjunto de tokens MFA-style (G/GG/Kh, A/EO/EU, codas k/t/p separadas de las onsets). El autor indica que no se usó ningún corpus privado ni de investigación restringida y que los scripts de entrenamiento y preparación de manifiestos están en el repositorio del juego.

## Capacidades

- Reconocimiento de fonemas del coreano con inventario MFA-style, incluyendo distinción de consonantes tensas y codas finales.
- Evaluación de pronunciación: permite comparar la secuencia de fonemas producida con la esperada para detectar errores concretos.
- Procesamiento de audio a 16 kHz con ventana de entrada típica de wav2vec2.
- Salida a nivel de frame alineable con la transcripción esperada.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-step.
- Capacidad multilingüe limitada al coreano; el modelo base tenía cobertura multilingüe vía eSpeak, pero el fine-tuning está especializado en coreano.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Evaluación de pronunciación en juegos y aplicaciones educativas: el modelo escucha al jugador y devuelve la secuencia de fonemas producida, lo que permite al motor del juego comparar con la esperada y puntuar o corregir sonidos concretos. Es el caso de uso original del autor.
- Herramientas de aprendizaje de coreano para extranjeros: integrado en una app, permite detectar confusiones típicas entre consonantes tensas y laxas (G/GG/Kh) o entre codas (k/t/p) y ofrecer retroalimentación específica.
- Investigación fonética y lingüística: alineamiento forzado y extracción de inventarios fonéticos en corpus de coreano con licencias abiertas, usando el modelo como etiquetador automático.
- Anotación semiautomática de corpus: generación de transcripciones fonéticas para conjuntos de audio coreano que carecen de ese nivel de anotación, con revisión humana posterior.
- Sistemas de verificación de pronunciación en entornos de logopedia o entrenamiento oral, donde se necesita una señal fonética por frame y no una transcripción ortográfica.
- Preprocesamiento para pipelines de síntesis de voz o reconocimiento de voz: la salida fonética puede alimentar modelos de TTS o de corrección de ASR en coreano.
- Filtrado de calidad de datasets de audio: detectar clips cuya pronunciación no coincide con la transcripción esperada y descartarlos.

## Benchmarks y rendimiento

El autor reporta un error de fonemas (phone error rate) del 9,06 % sobre los clips de desarrollo retenidos de Zeroth y FLEURS. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de reconocimiento fonético.

| Metrica | Valor | Conjunto |
|---|---|---|
| Phone error rate | 9,06 % | Zeroth/FLEURS dev (held-out) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3 GB de pesos más activaciones; en la práctica, menos de 4 GB en fp16.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más; también en CPU para audio corto.
- GPU recomendadas para producción: A10, L4, A100 o H100 si se procesa audio en lote a gran escala.
- Opciones de despliegue: PyTorch con `transformers` (clase `Wav2Vec2ForCTC` o equivalente), ONNX Runtime, o `torchaudio`; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, que no están orientados a modelos de audio de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tamaño del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-korean-phone | 315 M | audio ~10 s a 16 kHz | coreano | Apache-2.0 | Fine-tuning fonético para coreano |
| facebook/wav2vec2-lv-60-espeak-cv-ft | ~315 M | audio ~10 s a 16 kHz | multilingüe (eSpeak) | Apache-2.0 | Modelo base, no especializado en coreano |
| facebook/wav2vec2-large-xlsr-53 | ~300 M | audio ~10 s a 16 kHz | multilingüe | Apache-2.0 | Alternativa multilingüe para ASR/fonemas |
| Modelos ASR coreanos comerciales (p. ej. Whisper large-v3) | ~1,5 B | audio 30 s | multilingüe | MIT | Transcripción ortográfica, no fonética; no comparable directamente |

No se dispone de comparativas de rendimiento publicadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre coreano; su uso con otros idiomas producirá salidas sin sentido.
- El inventario de fonemas es específico (MFA-style con g2pK) y no coincide necesariamente con otros esquemas fonéticos; hay que mapear las etiquetas antes de integrarlo.
- Riesgo de alucinación fonética en audio ruidoso, con acentos no estándar o con solapamiento de hablantes; el error retenido del 9,06 % es sobre clips de desarrollo relativamente limpios.
- Sesgos potenciales derivados de los corpus de entrenamiento (Common Voice, FLEURS, Zeroth, YODAS): pueden estar sobrerrepresentados ciertos registros, géneros o variedades del coreano.
- La licencia Apache-2.0 permite uso comercial, pero el autor pide mantener el aviso de licencia y los créditos de los corpus al redistribuir.
- No es un modelo de lenguaje: no admite tool calling, agentes ni generación de texto.
- No hay pipeline declarado en Hugging Face ni documentación sobre cuantización, lo que puede complicar el despliegue en entornos con restricciones de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas
