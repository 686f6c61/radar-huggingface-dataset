# 0xanto/eg2-tamil

## Resumen

eg2-tamil es un modelo de reconocimiento automático del habla (ASR) especializado en tamil, desarrollado por el usuario 0xanto. Se construye sobre el codificador de audio de EmbeddingGemma 2 de Google, al que se añade una cabeza CTC y un lector transformer de 6 capas que produce directamente texto en escritura tamil. El modelo lee audio a 16 kHz y genera transcripciones mediante decodificación CTC voraz, con la opción de incorporar un modelo de lenguaje de palabras para mejorar los resultados.

La propuesta es poco convencional: en lugar de entrenar un ASR desde cero, reutiliza un codificador preentrenado de un modelo de embeddings y solo ajusta las dos capas superiores del codificador (las 10 inferiores quedan congeladas), el mezclador de activaciones y el lector. Con 70,6 millones de parámetros entrenables y un repositorio de 0,7 GB, el modelo está pensado para inferencia ligera, incluso en CPU.

Es relevante por su eficiencia y por su enfoque de bajo coste: se entrenó en una única NVIDIA L4 durante unos 18.270 pasos sobre 462 horas de audio tamil, y alcanza un WER del 24,2 % en IISc-MILE y del 38,4 % en FLEURS ta_in en decodificación voraz. La licencia Apache 2.0 facilita su uso comercial, aunque los resultados en FLEURS dejan margen de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador conformer de EmbeddingGemma 2 (12 capas, 25 frames/s) + mezcla aprendida de 13 activaciones + lector transformer de 6 capas (d=512) + cabeza CTC |
| Parametros totales | 70.599.951 (parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio procesado en segmentos; el script corta audio de más de 30 s en puntos silenciosos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

El modelo parte del codificador de audio de EmbeddingGemma 2, compuesto por 12 capas conformer que generan 25 frames por segundo. Las 10 capas inferiores permanecen congeladas y solo se ajustan las 2 superiores. Una mezcla aprendida combina las 13 activaciones del codificador, que alimentan un lector transformer de 6 capas con dimensión 512. La cabeza CTC tiene una fila por cada una de las 1.024 unidades BPE del tamil, y cada fila se inicializa a partir de los embeddings de texto de Gemma correspondientes a esa unidad.

El entrenamiento utilizó 462 horas de audio tamil: 340 horas de la parte Common Voice de Prajwal-143/ASR-Tamil-cleaned, 116 horas de la parte MILE del mismo dataset y 6 horas de google/fleurs (ta_in). Se realizó en una NVIDIA L4 en bf16 durante 18.270 pasos de 600 s de audio con padding (unas 6,3 épocas), con AdamW, warmup y decaimiento coseno, además de SpecAugment. La preparación de datos elimina identificadores de clip ya vistos, leyendo primero los de test, luego los de validación y por último los de entrenamiento, de modo que ningún clip de test o validación aparece en el conjunto de entrenamiento. Como ablación destacable, con el codificador congelado y unidades BPE se obtuvo un 56,5 % de WER medio en validación, frente al 50,0 % al ajustar las 2 capas superiores.

## Capacidades

- Reconocimiento de voz en tamil: transcribe audio a 16 kHz a texto en escritura tamil.
- Decodificación CTC voraz como modo por defecto, sin necesidad de modelo de lenguaje.
- Decodificación con beam search y modelo de lenguaje KenLM de 4-gramas de palabras (opcional) para reducir errores.
- Normalización inversa de texto (ITN) opcional que convierte números hablados de 10 o más a dígitos; se desactiva con `--no_itn`.
- Procesamiento de audio largo: el script corta audio de más de 30 s en puntos silenciosos y une los textos resultantes.
- Inferencia en CPU: funciona a 11–16 veces tiempo real en una CPU de portátil de 8 núcleos.
- No soporta tool calling, agentes, visión ni audio más allá del ASR; el modelo es exclusivamente de reconocimiento de voz.

## Casos de uso

- Transcripción de reuniones y entrevistas en tamil: el script segmenta audio largo en puntos silenciosos y permite procesar grabaciones completas sin GPU, lo que encaja en flujos de trabajo ofimáticos.
- Subtitulado automático de vídeo en tamil: la velocidad de 11–16x tiempo real en CPU permite generar subtítulos en lote para catálogos de contenido sin infraestructura de GPU.
- Archivado y búsqueda de material audiovisual: transcribir grabaciones históricas o de archivo en tamil para indexarlas y hacerlas buscables por texto.
- Asistentes de voz y atención al cliente en tamil: integrar el modelo como etapa de ASR en un pipeline de voz a texto previo a un LLM, aprovechando su licencia Apache 2.0 para uso comercial.
- Investigación lingüística y corpus: generar transcripciones de corpus orales tamil para análisis fonético o estadístico, con la opción del modelo de lenguaje para mejorar la calidad.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en dispositivos de gama baja o sin GPU, gracias a sus 70,6 M de parámetros y su funcionamiento en CPU.
- Preprocesado de datos para entrenamiento de otros modelos: usar las transcripciones como etiquetas para datasets de voz en tamil.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), decodificación CTC voraz:

| Conjunto de test | WER | CER |
|---|---|---|
| FLEURS ta_in (591 utts) | 38,4 % | 15,1 % |
| IISc-MILE (10.844 utts) | 24,2 % | 4,5 % |

Con beam search y modelo de lenguaje KenLM 4-gramas de palabras:

| Conjunto de test | WER voraz | WER con LM | CER voraz | CER con LM |
|---|---|---|---|---|
| FLEURS ta_in | 38,5 % | 31,6 % | 15,2 % | 13,8 % |
| IISc-MILE | 24,3 % | 21,7 % | 4,5 % | 3,8 % |

Con normalización ITN (WER con LM):

| Conjunto de test | Bruto | ITN en la salida | Normalizado |
|---|---|---|---|
| FLEURS ta_in | 31,6 % | 30,0 % | 29,6 % |
| IISc-MILE | 21,7 % | 24,7 % | 21,8 % |

Ablaciones en validación en el paso 1.250 (WER medio, menor es mejor): unidades BPE con codificador congelado 56,5 %; unidades de token Gemma (3.793) con codificador congelado 63,0 %; unidades BPE con las 2 capas superiores ajustadas 50,0 % (comparación no controlada, según el autor).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es lo bastante pequeño (70,6 M de parámetros, repo de 0,7 GB) para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una NVIDIA L4. Cualquier GPU con suficiente memoria para cargar los pesos en bf16 sería suficiente.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: script `scripts/transcribe.py` del repositorio GitHub 0xAnto/eg2-tamil; inferencia en CPU con 8 núcleos a 11–16x tiempo real. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Memoria adicional: el modelo de lenguaje KenLM (366 MB) requiere unos 0,7 GB de RAM para el decodificador.
- Latencia y throughput: 11–16x tiempo real en CPU de portátil de 8 núcleos; sin datos de GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables de ASR en tamil (por ejemplo, variantes de Whisper o modelos de AI4Bharat) con los que contrastar parámetros, contexto o WER. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | WER FLEURS ta_in | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eg2-tamil | 70,6 M (entrenables) | No disponible | 38,4 % (voraz) / 31,6 % (con LM) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta tamil; no es multilingüe.
- El WER en FLEURS ta_in es alto (38,4 % voraz, 31,6 % con LM), lo que limita su uso en dominios o acentos alejados de los datos de entrenamiento.
- El modelo escribe únicamente en escritura tamil y los números como palabras; las referencias que conservan dígitos y letras latinas cuentan como errores, lo que infla el CER en FLEURS.
- La deduplicación de datos se hace por identificador de clip, no por texto: pueden existir clips distintos con contenido textual solapado entre entrenamiento y test.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o acentos no representados en los 462 h de entrenamiento.
- El modelo de lenguaje opcional añade 366 MB de disco y unos 0,7 GB de RAM, y su instalación requiere `--no-deps` por un conflicto de versiones de numpy con pyctcdecode.
- El corte de audio de más de 30 s en puntos silenciosos puede degradar la transcripción en grabaciones sin pausas claras.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de origen (Common Voice, FLEURS, MILE, Sangraha, Wikipedia) antes de un despliegue en producción.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xanto/eg2-tamil
- Repositorio GitHub: https://github.com/0xAnto/eg2-tamil
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset Prajwal-143/ASR-Tamil-cleaned: https://huggingface.co/datasets/Prajwal-143/ASR-Tamil-cleaned
- Dataset deepdml/iisc-mile-tamil-asr: https://huggingface.co/datasets/deepdml/iisc-mile-tamil-asr
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- KenLM: https://github.com/kpu/kenlm
- pyctcdecode: https://github.com/kensho-technologies/pyctcdecode
