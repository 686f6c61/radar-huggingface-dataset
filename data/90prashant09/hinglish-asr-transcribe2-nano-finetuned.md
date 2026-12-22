# 90prashant09/hinglish-asr-transcribe2-nano-finetuned

## Resumen

El modelo `90prashant09/hinglish-asr-transcribe2-nano-finetuned` es un ajuste fino completo en FP16 del checkpoint Cohere Transcribe 2.0 Nano de CohereLabs, especializado en reconocimiento automático del habla (ASR) para Hinglish, es decir, audio con alternancia de idiomas entre hindi e inglés indio. Lo publica el usuario 90prashant09 con licencia Apache 2.0 y está pensado para transcribir audio code-switched a transcripciones en escritura romanizada, siguiendo el estilo representado en los datos de entrenamiento.

El modelo conserva la arquitectura del checkpoint Nano original: un encoder FastConformer de 24 capas y un decoder Transformer de 4 capas. El repositorio ocupa 2,7 GB, aunque los pesos en safetensors suman aproximadamente 916 MB en FP16. La relevancia actual radica en que el Hinglish es un fenómeno muy extendido en el sur de Asia y los modelos ASR genéricos suelen degradarse notablemente con audio code-switched; este ajuste reduce el WER de referencia del 43,27 % al 6,94 % en el subconjunto de evaluación interno del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer de 24 capas + decoder Transformer de 4 capas (speech-to-text seq2seq) |
| Parametros totales | No disponible (pesos FP16 de aproximadamente 916 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clips de audio limitados a 30 segundos en entrenamiento) |
| Tipos de cuantizacion | FP16 (este checkpoint), INT8 y NF4 INT4 (variantes comparadas por el autor) |
| Idiomas soportados | Hindi (hi) e inglés (en), con foco en code-switching Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La arquitectura es un modelo seq2seq de reconocimiento del habla con encoder FastConformer de 24 capas y decoder Transformer de 4 capas, heredado del checkpoint Cohere Transcribe 2.0 Nano. El ajuste fino es de parámetros completos: se entrenaron todos los pesos con precisión FP32 y autocast FP16 con gradient scaling en CUDA, y se guardaron en FP16 para esta release. El objetivo de entrenamiento es pérdida de secuencia supervisada sobre tokens de transcripción usando el formato de plantilla de chat verbatim del modelo.

Los datos proceden de un corpus Parquet de audio y transcripciones troceado en clips convertidos a mono a 16 kHz con una duración máxima de 30 segundos. El optimizador es AdamW con learning rate de 1e-5, weight decay de 0,01, schedule lineal con 10 % de warmup, cinco épocas y clipping de gradiente a 1,0. El batch efectivo nominal es de 16 (micro-batch 2 con acumulación de gradientes sobre 8 micro-batches). Se aplicó aumento de datos con perturbación de velocidad a 0,9x y 1,1x con probabilidad 0,5 y ruido aditivo con probabilidad 0,3 y SNR muestreado entre 10 y 30 dB. La partición de datos usó semilla 21 con aproximadamente 80/10/10 train/validation/holdout agrupado por ID de fuente o por transcripción normalizada. No se documenta el origen del dataset, su licencia ni el consentimiento de los hablantes.

## Capacidades

- Reconocimiento automático del habla para audio Hinglish con alternancia hindi-inglés.
- Generación de transcripciones en estilo romanizado, conforme a las convenciones de los datos de entrenamiento.
- Soporte de modo de transcripción verbatim mediante la plantilla de chat del modelo.
- Procesamiento de audio mono a 16 kHz.
- Funcionamiento en CUDA en FP16 y en CPU en FP32.
- Integración con la librería Transformers mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción de atención al cliente en centros de contacto indios: el modelo puede procesar llamadas donde el agente y el cliente alternan hindi e inglés, generando transcripciones romanizadas aptas para sistemas de análisis de calidad y CRM.
- Subtitulado de contenido audiovisual para plataformas de streaming regionales: útil para vídeos, pódcast o directos de creadores que hablan Hinglish y necesitan subtítulos en escritura latina.
- Generación de actas y resúmenes de reuniones internas en empresas con equipos bilingües hindi-inglés, aprovechando la salida romanizada para alimentar pipelines de resumen posteriores.
- Análisis de encuestas de voz y feedback de usuarios en aplicaciones con base de usuarios india, donde las respuestas mezclan idiomas de forma natural.
- Sistemas de accesibilidad y transcripción en tiempo cuasi real: con un RTF medido de 0,00866 en el hardware del autor, el modelo es apto para transcripción por lotes o streaming con latencia baja.
- Investigación en code-switching y ASR multilingüe: sirve como punto de partida para estudiar normalización de transcripciones, evaluación de WER en habla mixta y ajuste de modelos ASR en dominios específicos.
- Indexación y búsqueda de archivos de audio corporativos: transcribir grabaciones históricas en Hinglish para hacerlas consultables mediante búsqueda de texto.

## Benchmarks y rendimiento

Los resultados proceden de una evaluación interna del proyecto sobre un subconjunto emparejado de 321 ejemplos (aproximadamente 100,2 minutos de audio). El autor indica explícitamente que no son resultados de benchmark público. WER y CER usan el código de normalización y tokenización del proyecto; ITN es un paso determinista de reglas aplicado a referencias e hipótesis para puntuar, no forma parte de los pesos del modelo.

| Checkpoint | Tamano (MB) | Raw WER / CER | ITN WER / CER | Inferencia (s) | RTF |
|---|---:|---:|---:|---:|---:|
| Base | 933 | 43,27 / 24,57 | 43,10 / 24,56 | 49,31 | 0,00820 |
| Fine-tuned FP16 (este modelo) | 916 | 6,94 / 4,69 | 6,91 / 4,65 | 52,07 | 0,00866 |
| Fine-tuned INT8 | 561 | 7,07 / 4,76 | 7,04 / 4,72 | 161,57 | 0,02688 |
| Fine-tuned NF4 INT4 | 375 | 7,17 / 4,81 | 7,14 / 4,78 | 68,73 | 0,01143 |

Las métricas del entrenamiento son separadas y no deben compararse directamente con la tabla: 16,36 % de ITN WER de validación en la época cinco y 16,33 % de ITN WER en el holdout del script de entrenamiento (319 ejemplos). Los tiempos provienen de una única ejecución sin registrar hardware, versiones de runtime ni repeticiones, y sin intervalos de confianza. El hecho de que INT8 resultase más lento en esa medición no debe generalizarse.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en FP16 para los pesos, más overhead del runtime y del buffer de audio; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: el autor no documenta la GPU usada. Por tamaño de modelo, cabría en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en FP16; las variantes INT8 (561 MB) e INT4 NF4 (375 MB) reducen aún más el requisito.
- Opciones de despliegue: Transformers con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`; requiere una versión de Transformers con soporte para Cohere Transcribe 2 y dependencias PyTorch/audio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF medido de 0,00866 en FP16, 0,02688 en INT8 y 0,01143 en NF4 INT4, sobre hardware no especificado. El RTF inferior a 0,01 en FP16 indica transcripción mucho más rápida que tiempo real en el entorno del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Hinglish ASR fine-tune) | ~916 MB en FP16 | No disponible (clips de hasta 30 s en entrenamiento) | 6,94 % WER raw / 6,91 % ITN WER en evaluación interna de 321 ejemplos | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 Nano (base) | ~933 MB en FP16 | No disponible | 43,27 % WER raw en la misma evaluación interna | No disponible en la información proporcionada | Hugging Face (CohereLabs) |
| Fine-tuned INT8 del mismo proyecto | ~561 MB | No disponible | 7,07 % WER raw / 7,04 % ITN WER | Apache 2.0 | Variante del mismo autor |
| Fine-tuned NF4 INT4 del mismo proyecto | ~375 MB | No disponible | 7,17 % WER raw / 7,14 % ITN WER | Apache 2.0 | Variante del mismo autor |

No se dispone de comparativas con otros modelos ASR públicos (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de un único subconjunto de evaluación específico del proyecto, sin intervalos de confianza ni envíos a benchmarks independientes.
- No se ha establecido una evaluación con hablantes disjuntos; la partición se agrupó por ID de fuente o transcripción normalizada, lo que no garantiza separación por hablante.
- El rendimiento en Hinglish depende de las convenciones de ortografía romanizada y de transcripción de los datos de entrenamiento.
- No se ha establecido el rendimiento en hindi estándar por separado.
- Las reglas opcionales de ITN del proyecto solo cubren algunas formas numéricas, de moneda y de porcentaje, y pueden reescribir palabras incorrectamente en contextos no numéricos.
- No se documenta la procedencia del dataset, su licencia, el consentimiento de los hablantes, el manifiesto exacto de particiones, el hardware ni las versiones de dependencias.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el corpus o dominios léxicos alejados del entrenamiento; no hay mediciones específicas de este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre licencia y consentimiento del dataset de entrenamiento introduce incertidumbre legal que conviene resolver antes de un despliegue en producción.
- El modelo está limitado a clips de hasta 30 segundos según la configuración de entrenamiento; para audio más largo habrá que segmentar.

## Enlaces

- Hugging Face: https://huggingface.co/90prashant09/hinglish-asr-transcribe2-nano-finetuned
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
