# KeisukeMiyamoto/lambda-audio-v6

## Resumen

LambdaAudio v6 es un modelo de reconocimiento automático del habla (ASR) especializado en japonés, desarrollado por Keisuke Miyamoto. Convierte audio en texto japonés combinando un codificador de audio Zipformer con un decodificador de lenguaje LFM2.5 de 230M parámetros, ambos adaptados previamente a audio y transcripciones en japonés antes de su entrenamiento conjunto. El modelo completo suma aproximadamente 350M parámetros y acepta segmentos de audio de 16 kHz de hasta 30 segundos.

Su relevancia radica en la relación entre precisión y velocidad: según los datos declarados por el autor, alcanza un CER del 6,05 % en el subconjunto japonés de FLEURS, muy cerca del 5,83 % de Whisper large-v3-turbo, pero transcribiendo 2,3 veces más rápido. Frente a alternativas como Kotoba-Whisper v2.2 o ReazonSpeech wav2vec2, mejora tanto en precisión como en tiempo de transcripción en los tres conjuntos evaluados.

El modelo se publica con licencia no disponible y está orientado exclusivamente al idioma japonés. Su tamaño contenido (9,8 GB de repositorio, 350M de parámetros) lo hace apto para despliegues con requisitos de cómputo moderados en comparación con los modelos Whisper de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: codificador Zipformer + adaptador de audio + decodificador LFM2.5 con atención cruzada con compuertas (gated cross-attention) |
| Parámetros totales | 350M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por segmento; intervalo de características de 20 ms tras el encoder y 40 ms tras el adaptador |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio PyTorch; no se detalla safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder. El codificador Zipformer extrae características de audio a 16 kHz; un adaptador de audio reduce la longitud de la secuencia y proyecta las características a la dimensión oculta del decodificador. Los bloques de atención completa del decodificador LFM2 incorporan atención cruzada con compuertas que permite al decodificador utilizar las características de audio para predecir el siguiente token de texto. La salida es texto de transcripción en japonés.

El entrenamiento se realizó en tres etapas. Primero, preentrenamiento continuado del codificador con el dataset Whisper Cluster Audio (Internet Archive, pódcasts y radio de acceso público, con 500 etiquetas de clúster derivadas de las características del encoder de Whisper large-v3-turbo). Segundo, preentrenamiento continuado del decodificador con transcripciones japonesas de archivos de NHK y pódcasts tecnológicos (Japanese Audio Transcripts). Tercero, entrenamiento conjunto ASR con el Lambda Audio Corpus, compuesto por archivos de NHK, pódcasts tecnológicos y ReazonSpeech. No se detalla el número total de tokens ni el uso de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en japonés a partir de audio de 16 kHz.
- Procesamiento de segmentos de audio de hasta 30 segundos.
- Reconocimiento sobre audio diverso: archivos de NHK, pódcasts tecnológicos, radio y corpus como ReazonSpeech y Common Voice.
- Salida de texto plano en japonés, sin puntuación ni características adicionales documentadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el modelo está entrenado y evaluado solo en japonés.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de pódcasts tecnológicos en japonés: el modelo fue entrenado con pódcasts de este tipo y procesa segmentos de hasta 30 segundos, lo que permite dividir episodios largos en fragmentos y transcribirlos con un CER bajo en dominios similares a los de entrenamiento.
- Subtitulado de archivos audiovisuales de NHK y medios públicos: el uso de archivos de NHK en el corpus de entrenamiento hace que el modelo sea adecuado para contenido informativo y documental japonés con locución clara.
- Generación de actas y notas de reuniones en japonés: con 350M de parámetros y un coste de cómputo moderado, puede desplegarse en servidores modestos para transcribir reuniones divididas en segmentos de 30 segundos.
- Indexación y búsqueda de archivos de audio: la transcripción rápida (2,3 veces más rápida que Whisper large-v3-turbo según el autor) permite procesar grandes volúmenes de audio para construir índices de texto searchables.
- Atención al cliente con voz en japonés: puede alimentar pipelines de transcripción de llamadas o mensajes de voz para su posterior análisis, aunque no se documenta integración con sistemas de diálogo.
- Evaluación comparativa de ASR en japonés: al publicar resultados en ReazonSpeech, Common Voice 25 y FLEURS, sirve como referencia ligera para comparar sistemas ASR japoneses en términos de CER y tiempo de transcripción.
- Procesamiento por lotes en entornos con GPU de gama media: su tamaño de 350M parámetros y su velocidad de transcripción lo hacen apto para tareas de transcripción masiva donde Whisper large-v3-turbo resultaría demasiado lento.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER % / tiempo total de transcripción en segundos; menor es mejor):

| Modelo | ReazonSpeech | Common Voice 25 Japanese | FLEURS Japanese |
|---|---:|---:|---:|
| LambdaAudio v6 | 10,75 / 121,55 | 23,87 / 167,84 | 6,05 / 20,75 |
| Whisper large-v3-turbo | 11,42 / 354,04 | 26,40 / 592,25 | 5,83 / 47,82 |
| Kotoba-Whisper v2.2 | 11,70 / 322,53 | 22,89 / 541,39 | 7,35 / 46,15 |
| ReazonSpeech wav2vec2 | 14,01 / 49,35 | 31,43 / 68,22 | 15,04 / 9,22 |
| Parakeet tdt_ctc-0.6b-ja | 10,62 / 55,10 | 19,99 / 82,28 | 5,94 / 9,74 |
| Cohere Transcribe 03-2026 | 6,45 / 176,00 | 21,58 / 227,42 | 4,36 / 30,77 |

En el model-index oficial se declara un CER del 6,05 % en FLEURS Japanese (config ja_jp, split test), marcado como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 350M parámetros, la inferencia en fp32 requeriría aproximadamente 1,4 GB solo para pesos, y en fp16/bf16 alrededor de 0,7 GB, aunque estas cifras son estimaciones a partir del tamaño y no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 350M parámetros, pero no se documenta oficialmente.
- Opciones de despliegue: no disponible. El repositorio es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor reporta tiempos totales de transcripción en sus benchmarks (20,75 s en FLEURS, 121,55 s en ReazonSpeech, 167,84 s en Common Voice 25), pero no se especifica el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | CER FLEURS ja | Tiempo FLEURS (s) | Licencia |
|---|---|---|---:|---:|---|
| LambdaAudio v6 | 350M | Japonés | 6,05 | 20,75 | no disponible |
| Whisper large-v3-turbo | no disponible | Multilingüe | 5,83 | 47,82 | no disponible |
| Kotoba-Whisper v2.2 | no disponible | Japonés | 7,35 | 46,15 | no disponible |
| Parakeet tdt_ctc-0.6b-ja | 0,6B | Japonés | 5,94 | 9,74 | no disponible |
| Cohere Transcribe 03-2026 | no disponible | no disponible | 4,36 | 30,77 | no disponible |

LambdaAudio v6 ofrece un equilibrio entre precisión y velocidad: supera a Whisper large-v3-turbo y Kotoba-Whisper v2.2 en CER en ReazonSpeech y Common Voice 25, y es más rápido que ambos en los tres conjuntos. Parakeet y Cohere Transcribe obtienen mejor CER en FLEURS y, en el caso de Parakeet, menor tiempo de transcripción, pero LambdaAudio v6 mantiene un tamaño de parámetros reducido (350M).

## Limitaciones y advertencias

- El modelo solo soporta japonés; no se debe esperar un rendimiento adecuado en otros idiomas.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados en el model-index.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- No se documentan sesgos conocidos, pero el entrenamiento con archivos de NHK, pódcasts tecnológicos y ReazonSpeech puede introducir sesgos de dominio y de estilo de locución.
- Riesgo de alucinación inherente a los modelos encoder-decoder de ASR, especialmente con audio ruidoso o fuera de dominio; no se documenta mitigación específica.
- El límite de 30 segundos por segmento obliga a segmentar audios largos, lo que puede introducir errores en las fronteras.
- No se documentan formatos de pesos ni herramientas de despliegue, lo que dificulta la integración en producción sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeisukeMiyamoto/lambda-audio-v6
- Codificador base: https://huggingface.co/KeisukeMiyamoto/zipformer-cpt
- Decodificador base: https://huggingface.co/KeisukeMiyamoto/lfm2.5-230m-cpt
- Dataset Whisper Cluster Audio: https://huggingface.co/datasets/KeisukeMiyamoto/whisper-cluster-audio
- Dataset Japanese Audio Transcripts: https://huggingface.co/datasets/KeisukeMiyamoto/audio-transcript
- Dataset Lambda Audio Corpus: https://huggingface.co/datasets/KeisukeMiyamoto/lambda-audio-courpus
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Kotoba-Whisper v2.2: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.2
- ReazonSpeech wav2vec2: https://huggingface.co/reazon-research/japanese-wav2vec2-base-rs35kh
- Parakeet tdt_ctc-0.6b-ja: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Cohere Transcribe 03-2026: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
