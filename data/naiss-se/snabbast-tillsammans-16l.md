# naiss-se/snabbast-tillsammans-16l

## Resumen

Snabbast Tillsammans 16L es un modelo de reconocimiento automático del habla (ASR) especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) como parte de la familia Tillsammans. Parte del encoder acústico de 32 capas de KBLab/kb-whisper-large (congelado en la revisión "strict") y aplica una poda del decoder a la mitad, pasando de 32 a 16 capas inicializadas desde capas equiespaciadas [0, 2, 4, ..., 30]. El objetivo es ofrecer una alternativa rápida y con licencia estrictamente abierta (Apache 2.0) para transcripción de audio en sueco.

El modelo se entrena mediante destilación de conocimiento con divergencia KL sobre logits suaves compartiendo encoder en línea (0.85 KL con T=2.0 + 0.15 CE, KL final de 0.161) sobre 252,4 horas de audio sueco con licencia abierta (KTH/nst CC0-1.0 y KBLab/rixvox-v2 CC-BY 4.0), usando los IDs de token exactos generados por el profesor. Con 1.123.712.000 parámetros y 4,5 GB de repositorio, prioriza el rendimiento en inferencia: procesa una hora de audio sueco en 13,6 segundos en una NVIDIA H100 (263,9× RTFx con Silero VAD y batch de 32).

Es relevante ahora porque cubre un hueco práctico: ASR de alta calidad para sueco con licencia Apache 2.0, sin las restricciones de modelos derivados de Whisper con licencias más limitantes, y con pesos listos para CTranslate2/faster-whisper además del formato estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), encoder de 32 capas congelado de kb-whisper-large, decoder podado a 16 capas |
| Parametros totales | 1.123.712.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, con procesamiento por lotes y VAD para audio largo) |
| Tipos de cuantizacion | int8_float16 (CTranslate2), fp16 (ct2_fp16); bfloat16 en transformers |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers en la raíz del repo) y CTranslate2 (carpeta ct2_fp16/) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper: un encoder transformer de 32 capas que procesa espectrogramas de audio y un decoder autorregresivo. La innovación clave es la poda del decoder de 32 a 16 capas, inicializadas desde capas equiespaciadas del modelo original (0, 2, 4, ..., 30), manteniendo el encoder acústico intacto. Esto reduce el coste computacional del decoder sin sacrificar la representación acústica aprendida por el profesor.

El entrenamiento emplea destilación de conocimiento en línea con encoder compartido: se minimiza una combinación de divergencia KL sobre logits suaves a temperatura 2.0 (peso 0.85) y entropía cruzada (peso 0.15), alcanzando una KL final de 0.161. El corpus de destilación son 252,4 horas de audio sueco con licencia abierta (KTH/nst, CC0-1.0, y KBLab/rixvox-v2, CC-BY 4.0) usando los IDs de token exactos generados por el profesor kb-whisper-large. El modelo incluye pesos en CTranslate2 fp16 listos para faster-whisper, lo que facilita el despliegue en producción con decodificación por lotes y VAD.

## Capacidades

- Reconocimiento automático del habla en sueco con alta precisión (3,926% WER en Klang Dialects, 7,589% WER en FLEURS sv_se).
- Transcripción de audio de formato largo mediante procesamiento por lotes con filtro VAD (Silero VAD), alcanzando 263,9× RTFx en H100.
- Inferencia de baja latencia en clips individuales (43,6–63,2× RTFx con beam=5).
- Compatibilidad con faster-whisper y CTranslate2 para despliegue optimizado, y con transformers para uso estándar.
- Soporte de decodificación con beam search (beam=5) y opción de condicionamiento sobre texto previo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad monolingüe: solo sueco.

## Casos de uso

- Transcripción de podcasts y programas de radio en sueco: con 263,9× RTFx en H100, una hora de audio se procesa en 13,6 segundos usando BatchedInferencePipeline con VAD, lo que permite transcribir archivos completos de horas en minutos.
- Subtitulado automático de vídeo en sueco: la baja latencia en clips individuales (43,6–63,2× RTFx) y el beam search con beam=5 permiten generar subtítulos sincronizados con buena precisión (3,926% WER en dialectos).
- Actas y minutas de reuniones: el procesamiento por lotes con VAD maneja grabaciones de reuniones largas con múltiples hablantes y silencios, generando transcripciones en tiempo casi real en hardware de datacenter.
- Atención al cliente con transcripción de llamadas: la licencia Apache 2.0 permite integrar el modelo en sistemas comerciales de análisis de llamadas en sueco sin restricciones de licencia derivadas de Whisper.
- Investigación lingüística y corpus académicos: el modelo se entrenó sobre corpus abiertos (KTH/nst, KBLab/rixvox-v2) y su licencia permisiva facilita su uso en proyectos de investigación que requieren redistribución.
- Accesibilidad y documentación: transcripción de contenido audiovisual sueco para personas con discapacidad auditiva, con despliegue en contenedores mediante faster-whisper y CTranslate2.
- Procesamiento por lotes en pipelines de datos: la combinación de CTranslate2 int8_float16 y batch_size=32 permite transcribir grandes volúmenes de audio con coste computacional reducido.

## Benchmarks y rendimiento

Datos publicados en la model card (NVIDIA H100, NAISS Berzelius):

| Modelo | Capas decoder | Tiempo para 1 hora | RTFx H100 (bs=1 / 30m VAD) | FLEURS sv_se WER (CER) | Klang Dialects WER (CER) |
|---|---|---|---|---|---|
| naiss-se/tillsammans | 32 | 17,6 s | 24–28× / 204,5× | 4,815% / 4,977% | 2,288% / 2,427% |
| naiss-se/snabbast-tillsammans-16l | 16 | 13,6 s | 44–63× / 263,9× | 7,589% (2,526%) | 3,926% (1,379%) |
| naiss-se/snabbast-tillsammans-8l | 8 | 11,1 s | 63–71× / 323,7× | 10,149% (3,285%) | 6,278% (2,041%) |
| openai/whisper-large-v3-turbo (zero-shot) | 4 | 10,6 s | 67–79× / 340,0× | 8,778% (2,561%) | 12,604% (4,456%) |
| KlangAI/pianissimo-sv (0,6B FastConformer-TDT) | TDT | 5,0 s | 710–737× | 6,498% (2,303%) | 4,892% (1,737%) |

El modelo supera a openai/whisper-large-v3-turbo en Klang Dialects por más de 3× (3,926% frente a 12,604% WER) y a KlangAI/pianissimo-sv por casi un punto de WER en dialectos (3,926% frente a 4,892%).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,2 GB en fp16 (1,12B parámetros), alrededor de 1,2 GB en int8_float16 (CTranslate2).
- GPU recomendadas: NVIDIA H100 (referencia de benchmarks), A100, L40S, RTX 4090, RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y superiores; también en GPUs con 8 GB o más en int8_float16.
- Opciones de despliegue: faster-whisper (CTranslate2, carpeta ct2_fp16/), transformers con pipeline de automatic-speech-recognition, y despliegue en contenedores con CUDA.
- Latencia y throughput: 263,9× RTFx en H100 con VAD y batch=32 (1 hora en 13,6 s); 43,6–63,2× RTFx en clips individuales con beam=5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Klang Dialects | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snabbast-tillsammans-16l | 1,12B | 30 s por segmento | 3,926% | Apache 2.0 | Hugging Face |
| naiss-se/tillsammans | no disponible | 30 s por segmento | 2,288% | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | 30 s por segmento | 12,604% | MIT (Whisper) | Hugging Face |
| KlangAI/pianissimo-sv | 0,6B | no disponible | 4,892% | no disponible | Hugging Face |

Frente a tillsammans (32 capas), el modelo 16L sacrifica precisión (3,926% frente a 2,288% WER en dialectos) a cambio de mayor velocidad (13,6 s frente a 17,6 s por hora). Frente a whisper-large-v3-turbo, gana en precisión en sueco con un decoder más grande (16 capas frente a 4) y licencia Apache 2.0. Frente a pianissimo-sv, es más preciso en dialectos pero más lento (263,9× frente a 710–737× RTFx).

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe sueco; no soporta otros idiomas.
- Riesgo de alucinación en audio con ruido, silencios largos o habla no sueca; se recomienda usar VAD y condition_on_previous_text=False.
- Precisión inferior al modelo profesor de 32 capas (tillsammans): 3,926% frente a 2,288% WER en Klang Dialects.
- Ventana de contexto de audio de 30 segundos por segmento; para audio largo requiere procesamiento por lotes con VAD.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo deriva de kb-whisper-large (Apache 2.0), por lo que conviene conservar los avisos de atribución.
- Sin datos publicados sobre sesgos demográficos o de acento más allá de los benchmarks de dialectos.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente ASR.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/snabbast-tillsammans-16l
- Colección Tillsammans Swedish Speech Recognition: https://huggingface.co/collections/naiss-se/tillsammans-swedish-speech-recognition-6b15f0404e5f1f493787fd24
- Modelo base: https://huggingface.co/KBLab/kb-whisper-large
- Modelo tillsammans (32 capas): https://huggingface.co/naiss-se/tillsammans
- Modelo snabbast-tillsammans-8l: https://huggingface.co/naiss-se/snabbast-tillsammans-8l
- Informe técnico: https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Dataset KTH/nst: https://huggingface.co/datasets/KTH/nst
- Dataset KBLab/rixvox-v2: https://huggingface.co/datasets/KBLab/rixvox-v2
- Modelo de comparación KlangAI/pianissimo-sv: https://huggingface.co/KlangAI/pianissimo-sv
- Modelo de comparación openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
