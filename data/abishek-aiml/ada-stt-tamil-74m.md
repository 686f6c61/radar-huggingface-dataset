# abishek-aiml/ada-stt-tamil-74m

## Resumen

ADA-STT Tamil v0.1 es un modelo de reconocimiento automático de voz (ASR) especializado en tamil, desarrollado por abishek-aiml. Se trata de un fine-tuning de OpenAI Whisper base (74 millones de parámetros) orientado a inferencia en CPU mediante CTranslate2 y faster-whisper, sin necesidad de GPU ni conexión a internet. El modelo se distribuye ya convertido a formato CTranslate2 con cuantización int8, ocupando 78 MB y unos 256 MB de RAM en ejecución.

El problema que resuelve es la baja precisión de Whisper en tamil: el modelo base original obtiene tasas de error de carácter (CER) de entre el 28% y el 45% en los conjuntos de prueba en tamil, mientras que este fine-tuning baja hasta el 3-11%. Lo consigue con un modelo 20 veces más pequeño que Whisper large-v3 y superándolo en todos los conjuntos de prueba reportados, lo que lo hace relevante para despliegues en dispositivos de bajos recursos, entornos sin conectividad y aplicaciones de transcripción en tiempo real sobre hardware convencional.

El entrenamiento se realizó sobre 354 horas de audio abierto en tamil de 766 hablantes, con aumentación de datos que simula canal telefónico (8 kHz) y ruido de fondo (10-15 dB) en un 30% de los clips. La licencia es MIT, lo que permite uso comercial sin restricciones sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), convertido a CTranslate2 |
| Parametros totales | 74 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s nativa; recomendado procesar en fragmentos de 15 s o menos |
| Tipos de cuantizacion | int8 (formato publicado); el modelo base admite otras cuantizaciones en CTranslate2 |
| Idiomas soportados | Tamil (ta) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (repo de 0,1 GB); no se publican safetensors ni GGUF en la informacion disponible |
| Modelo base | openai/whisper-base |
| Tamano en disco | 78 MB (int8) |
| RAM en ejecucion | ~256 MB |
| Entrada | Audio mono, ventana de 30 s (recomendado 15 s) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper base: un transformer encoder-decoder con atención completa, preprocesado log-Mel de 80 canales y decodificación autorregresiva con tokens de tarea e idioma. El fine-tuning parte de los pesos de openai/whisper-base y se exporta a CTranslate2 para aprovechar kernels optimizados de CPU, cuantización int8 y decodificación por lotes. No se documentan innovaciones arquitectónicas propias; el valor está en el ajuste de dominio y en el pipeline de despliegue.

Los datos de entrenamiento suman 354 horas de audio tamil de 766 hablantes, procedentes de Mozilla Common Voice Tamil (CC0), AI4Bharat Kathbath (CC BY 4.0) e IISc-MILE Tamil ASR corpus de OpenSLR 127 (CC BY 2.0). Se añadieron 22.000 clips de LibriSpeech train-clean-100 en inglés, presumiblemente para preservar el comportamiento multilingüe del modelo base. El 30% de los clips se transformaron en audio telefónico (canal de 8 kHz) y otro 30% recibió ruido de fondo de 10-15 dB. La selección de checkpoints se hizo únicamente sobre el conjunto de desarrollo, y se declara que ninguna frase ni hablante de test aparece en entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en tamil con salida en escritura tamil.
- Robustez ante audio telefónico simulado (8 kHz) y ruido de fondo de 10-15 dB.
- Detección de actividad de voz integrada a través del pipeline batched de faster-whisper.
- Procesamiento por lotes de fragmentos de audio para aumentar el throughput en CPU.
- Inferencia offline en CPU sin GPU ni conexión a internet.
- Descarte de silencios y ruido sin habla: 0% de clips sin voz generaron texto en las pruebas del autor.
- No soporta tool calling ni function calling (es un modelo ASR).
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingüe limitada: solo tamil; para inglés el autor recomienda usar Whisper base sin fine-tuning.

## Casos de uso

- Transcripción de reuniones y entrevistas en tamil en portátiles sin GPU: con un factor de tiempo real de 0,13 sobre 4 hilos de CPU, una hora de audio se procesa en unos 8 minutos, troceando en fragmentos de 15 s con VAD activo.
- Subtitulado de contenido audiovisual en tamil: el modelo genera texto sin puntuación, por lo que encaja en pipelines que añadan puntuación y segmentación posteriores; su bajo consumo (256 MB de RAM) permite ejecutarlo junto a otros procesos en el mismo servidor.
- Digitalización de archivos de audio telefónico: el entrenamiento con canal de 8 kHz simulado y ruido de 10-15 dB lo hace adecuado para grabaciones de atención al cliente o encuestas telefónicas, donde Whisper base baja al 35,86% de CER y este modelo se queda en 6,53%.
- Aplicaciones de accesibilidad para hablantes de tamil: dictado y transcripción en tiempo real en dispositivos de gama baja, sin dependencia de la nube, con la ventaja de privacidad que supone el procesamiento local.
- Investigación lingüística y creación de corpus: transcripción masiva de grabaciones en tamil para anotación posterior, con la advertencia de que los números salen como palabras tamil y no como dígitos.
- Integración en asistentes de voz embebidos: el tamaño de 78 MB y la licencia MIT permiten incluirlo en imágenes de contenedor pequeñas o en dispositivos edge con CPU ARM, siempre que se respete el troceado de 15 s.
- Preprocesado para pipelines de NLP en tamil: transcripción previa a tareas de traducción, resumen o búsqueda, dado que el modelo produce texto plano sin puntuación que puede normalizarse después.

## Benchmarks y rendimiento

Tasas de error de carácter (CER %, menor es mejor) reportadas por el autor sobre listas de test fijas, en CPU de portátil, int8, beam 5 y VAD activo:

| Conjunto de prueba | ADA-STT v0.1 (74M) | Whisper large-v3 (1.55B) | large-v3-turbo (809M) | Whisper small (244M) | Whisper base (74M) |
|---|---|---|---|---|---|
| Common Voice ta | 7,05 | 10,98 | 17,30 | 17,62 | 27,96 |
| Kathbath, hablantes no vistos | 5,12 | 11,33 | 15,92 | 19,05 | 32,02 |
| Kathbath, hablantes conocidos | 4,47 | 11,04 | 15,82 | 18,51 | 31,51 |
| IISc-MILE, hablantes no vistos | 4,54 | 13,79 | 16,58 | 19,66 | 30,62 |
| IISc-MILE, hablantes conocidos | 3,13 | 11,47 | 16,03 | 18,99 | 28,06 |
| FLEURS ta, clips sin dígitos | 10,68 | 16,07 | 28,56 | 27,49 | 44,93 |
| Kathbath, línea telefónica | 6,53 | 13,00 | 18,32 | 20,86 | 35,86 |
| Kathbath, ruido 10 dB | 7,52 | 14,19 | 19,91 | 24,24 | 39,37 |
| Kathbath, teléfono y ruido | 7,18 | 13,99 | 19,64 | 23,40 | 39,08 |
| IISc-MILE, línea telefónica | 4,82 | 14,52 | 16,14 | 20,22 | 31,54 |

Rendimiento en velocidad (CPU de portátil, 4 hilos, int8): factor de tiempo real de 0,13 (5 s de audio en ~0,65 s), frente a 1,65 de Whisper large-v3 en el mismo hardware. Una grabación de 3 minutos alcanzó un CER del 4,1%.

## Requisitos de hardware

- VRAM: no requiere GPU; consume aproximadamente 256 MB de RAM en CPU con int8.
- GPU recomendadas: no aplica; el formato publicado es CTranslate2 para CPU. Podría ejecutarse en GPU mediante CTranslate2 con soporte CUDA, pero no está documentado por el autor.
- GPU de consumo: irrelevante para el caso de uso previsto; el modelo está pensado para CPU.
- Despliegue: faster-whisper (WhisperModel y BatchedInferencePipeline), paquete `ada-speech` con el comando `ada-stt`, y la API `ada.stt.Transcriber`. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: RTF de 0,13 con 4 hilos de CPU e int8, es decir, unas 7,7 veces más rápido que el tiempo real. Para audio largo, trocear en fragmentos de 15 s o menos y mantener el VAD activo; con ventanas planas de 30 s el modelo omite frases completas.
- Almacenamiento: 78 MB de pesos en un repositorio de 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER en tamil (Common Voice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v0.1 | 74M | 30 s nativo, recomendado 15 s | 7,05 | MIT | Hugging Face, formato CTranslate2 |
| Whisper base (original) | 74M | 30 s | 27,96 | MIT | Hugging Face, multiples formatos |
| Whisper small | 244M | 30 s | 17,62 | MIT | Hugging Face, multiples formatos |
| Whisper large-v3-turbo | 809M | 30 s | 17,30 | MIT | Hugging Face, multiples formatos |
| Whisper large-v3 | 1.55B | 30 s | 10,98 | MIT | Hugging Face, multiples formatos |

La comparación se limita a la familia Whisper porque no se dispone de datos de otros modelos ASR específicos para tamil en la información proporcionada.

## Limitaciones y advertencias

- Los números se transcriben como palabras tamil (இருபத்தி நான்கு en lugar de 24) y la salida no incluye puntuación.
- Entrenado con habla leída; no se han probado llamadas telefónicas reales, solapamiento de hablantes ni dialectos marcados. Los resultados de teléfono y ruido son simulados.
- No se han probado frases que mezclan tamil e inglés (code-switching).
- El audio largo funciona con fragmentos de 15 s; solo se ha validado en grabaciones de pocos minutos, no de horas. Con ventanas de 30 s omite frases.
- Solo tamil: para inglés el autor recomienda el Whisper base original, mucho mejor en ese idioma.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con ruido o silencio, aunque el autor reporta 0% de texto en clips sin habla con VAD activo.
- Sesgos no documentados: no se detalla la distribución demográfica de los 766 hablantes ni posibles sesgos de dialecto o género.
- Licencia MIT en los pesos, pero se pide atribuir los corpus de entrenamiento (Common Voice CC0, Kathbath CC BY 4.0, IISc-MILE CC BY 2.0, LibriSpeech CC BY 4.0).
- El repo tiene 40 descargas y 2 likes en el momento de la consulta; es un modelo reciente con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-74m
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
- IISc-MILE, subword dictionary learning: https://arxiv.org/abs/2207.13331
- IISc-MILE, subword grammar modeling: https://arxiv.org/abs/2207.13333
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- AI4Bharat Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- IISc-MILE Tamil ASR corpus (OpenSLR 127): https://www.openslr.org/127/
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
