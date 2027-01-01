# LekhNayak/indic-whisper-small

## Resumen

indic-whisper-small es un ajuste fino de openai/whisper-small, un modelo transformer encoder-decoder para reconocimiento automático del habla, desarrollado por LekhNayak y publicado en Hugging Face bajo licencia Apache 2.0. El modelo especializa el Whisper-small original en la transcripción de voz en hindi, maratí y guyaratí, tres idiomas indoarios que el modelo base cubre de forma deficiente.

El problema que resuelve es la alta tasa de error del Whisper-small sin ajustar en estos idiomas: el autor reporta una tasa de error por palabra (WER) media de 93,5 % antes del ajuste, que baja a 23,6 % después, medida sobre 3.333 fragmentos no vistos de FLEURS e IndicVoices. Con 241,7 millones de parámetros y un repositorio de 1,0 GB, es un modelo pequeño y desplegable en hardware modesto.

Su relevancia actual es práctica: ofrece una alternativa open source ligera para transcripción en hindi, maratí y guyaratí, con pesos en safetensors, licencia permisiva y un pipeline estándar de Transformers, lo que simplifica su integración en aplicaciones de subtitulado, atención al cliente o procesamiento de audio en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por fragmento en Whisper; el ejemplo usa chunk_length_s=30, 12 para guyaratí) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hindi (hi), maratí (mr), guyaratí (gu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de openai/whisper-small: un transformer encoder-decoder con 241,7 millones de parámetros, preentrenado por OpenAI sobre audio etiquetado de gran escala y ajustado posteriormente en este repositorio para transcripción de voz. El modelo recibe espectrogramas log-mel y genera texto token a token; el ejemplo de la model card utiliza el pipeline de Transformers con `chunk_length_s=30`, y recomienda `chunk_length_s=12` para guyaratí.

Los datos de ajuste provienen de tres corpus con licencia CC BY 4.0: google/fleurs, ai4bharat/IndicVoices y ai4bharat/Kathbath. La model card no detalla el número de tokens de audio, la composición exacta del dataset ni si se empleó RLHF o DPO. El autor reporta una evaluación sobre 3.333 fragmentos no vistos de FLEURS e IndicVoices, con un WER medio que pasa del 93,5 % al 23,6 %.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, maratí y guyaratí.
- Transcripción de audio con ventana por fragmentos de 30 s (12 s recomendado para guyaratí) mediante el pipeline `automatic-speech-recognition` de Transformers.
- Generación de texto en transcripciones; la model card indica que el habla en inglés se transcribe en escritura devanagari.
- Integración directa con Hugging Face Transformers mediante `pipeline`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento многopaso: no disponible.
- Capacidades multilingües: restringidas a hi, mr y gu; otros idiomas no están probados.
- Capacidad de visión o audio adicional: no disponible (solo ASR de audio).

## Casos de uso

- Subtitulado de vídeo o audio en hindi, maratí y guyaratí: el modelo convierte pistas de audio en texto segmentado por fragmentos de 30 s (12 s para guyaratí), apto para generar subtítulos en plataformas de contenido regional.
- Atención al cliente en centros de contacto: transcripción de llamadas en hindi, maratí o guyaratí para análisis de calidad, búsqueda en grabaciones o generación de actas.
- Búsqueda sobre archivos de audio: transcripción masiva de grabaciones (pódcast, entrevistas, reuniones) para indexarlas y hacerlas consultables.
- Accesibilidad: generación de transcripciones y subtítulos para personas con discapacidad auditiva en contenidos en estos tres idiomas.
- Investigación lingüística y sociolingüística: extracción de corpus transcritos de audio en hindi, maratí y guyaratí con un modelo pequeño (241 M de parámetros) y desplegable en GPU de consumo.
- Pipelines de datos para entrenamiento: generación automática de transcripciones de audio sin etiquetar en estos idiomas, con revisión humana posterior por el WER del 23,6 %.
- Sistemas embebidos o de borde: ejecución en hardware con poca VRAM gracias al tamaño reducido del modelo.
- Moda de voces en aplicaciones de dictado: captura de voz en aplicaciones móviles con transcripción local.

## Benchmarks y rendimiento

| Métrica | Whisper-small base | indic-whisper-small |
|---|---|---|
| WER medio sobre 3.333 fragmentos no vistos (FLEURS + IndicVoices) | 93,5 % | 23,6 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 241,7 M de parámetros en precisión de 16 bits, la inferencia cabe holgadamente en menos de 2 GB de VRAM, aunque el autor no lo cuantifica.
- GPU recomendadas: no disponible; por tamaño, el modelo es ejecutable en GPU de consumo.
- Cabe en GPU de consumo: sí, por tamaño (241,7 M de parámetros); no se especifica el modelo concreto.
- Opciones de despliegue: Hugging Face Transformers (pipeline `automatic-speech-recognition`, ejemplo en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-whisper-small | 241,7 M | no disponible | hi, mr, gu | apache-2.0 | Hugging Face (43 descargas) |
| openai/whisper-small | no disponible en la información | no disponible | multilingüe | apache-2.0 (según info de la búsqueda) | Hugging Face |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada más allá de la comparación presentada por el autor entre el modelo base y el ajustado (WER 93,5 % → 23,6 %).

## Limitaciones y advertencias

- Solo cubre hindi, maratí y guyaratí; el habla en inglés u otros idiomas no está probada y, según la model card, el inglés se transcribe en escritura devanagari.
- Ante silencio o ruido, el modelo puede inventar algunas palabras (alucinación).
- WER medio del 23,6 % en fragmentos no vistos: no es apto para transcripción sin revisión en entornos de alta precisión.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial; los datos de entrenamiento son CC BY 4.0.
- En producción, se recomienda validar el rendimiento en el dominio concreto y usar `chunk_length_s=12` para guyaratí.
- Solo 43 descargas y 2 «likes» en el Hub: el modelo es reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LekhNayak/indic-whisper-small
- Repositorio del autor (código y resultados): https://github.com/LekhNayak/indic-whisper
- Modelo base: https://huggingface.co/openai/whisper-small
- Datasets: https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/ai4bharat/IndicVoices, https://huggingface.co/datasets/ai4bharat/Kathbath
