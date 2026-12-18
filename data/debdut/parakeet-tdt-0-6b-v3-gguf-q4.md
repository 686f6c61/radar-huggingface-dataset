# debdut/parakeet-tdt-0.6b-v3-gguf-q4

## Resumen

Parakeet-TDT-0.6B-v3 GGUF (q4) es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por el usuario debdut para su uso con `transcribe.cpp`. El modelo original emplea la arquitectura FastConformer con cabecera TDT (Token-and-Duration Transducer), con 627 millones de parámetros en total, y está orientado a transcripción de voz en 25 idiomas europeos.

La relevancia de esta ficha radica en que el formato GGUF permite ejecutar un modelo ASR de calidad cercana al estado del arte en CPU o GPUs modestas, con un peso en disco de aproximadamente 464 MB y un tiempo de carga de 0,25 segundos. El modelo conserva características del original como la puntuación y capitalización automática, marcas de tiempo y evaluación por lotes mediante manifiestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627.052.166 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4 (GGUF) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | no disponible |
| Formato de pesos | GGUF (transcribe.cpp, arquitectura `parakeet` TDT) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-TDT de NVIDIA, una variante de Conformer optimizada para ASR que combina bloques de atención y convolución con submuestreo de secuencia. La cabecera TDT predice conjuntamente tokens y duraciones, con el conjunto de duraciones `[0,1,2,3,4]`, lo que permite una decodificación más eficiente que un transducer clásico. Esta versión es una cuantización q4 en GGUF generada para `transcribe.cpp`, que preserva la arquitectura TDT, la puntuación, la capitalización y las marcas de tiempo del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base está entrenado para 25 idiomas europeos, lo que sugiere un dataset multilingüe europeo, pero no se detallan sus características.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos (incluido español).
- Puntuación y capitalización automática en la salida.
- Generación de marcas de tiempo mediante la opción `--timestamps`.
- Evaluación por lotes mediante manifiestos (`--manifest`).
- Decodificación TDT con duraciones `[0,1,2,3,4]` para mayor eficiencia.
- No se ha documentado soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio multi-hablante en texto con puntuación y marcas de tiempo, útil para generar actas o subtítulos.
- Subtitulado automático de vídeo: las marcas de tiempo permiten alinear el texto con el audio para generar ficheros SRT en varios idiomas europeos.
- Atención al cliente con voz: integrado en un pipeline de ASR en tiempo real, transcribe las llamadas entrantes para su análisis posterior o para alimentar un chatbot.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones históricas mediante `--manifest`, habilitando búsqueda por texto sobre el contenido.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido audiovisual en español u otros idiomas europeos.
- Análisis de contenido multimedia: extracción de texto de podcasts o entrevistas para su posterior procesamiento con modelos de lenguaje.
- Evaluación de calidad ASR: el formato GGUF y la evaluación por manifiestos facilitan la comparación de WER/CER en distintos idiomas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tamaño en disco | 464,1 MB |
| Tiempo de carga | 0,25 s |
| RTFx | 16,4 |
| WER global | 5,00 % |
| CER global | 1,52 % |

Resultados por idioma (WER / CER):

| Idioma | WER | CER |
|---|---|---|
| de | 4,3 % | 0,8 % |
| en | 4,5 % | 1,2 % |
| es | 5,1 % | 2,4 % |
| fr | 7,5 % | 1,3 % |
| it | 0,0 % | 0,0 % |
| pt | 8,7 % | 3,7 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el peso en disco de 464 MB sugiere que puede ejecutarse en CPU y en GPUs con poca memoria.
- GPU recomendadas: no disponible; por el tamaño, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, dado el tamaño reducido del fichero GGUF.
- Opciones de despliegue: `transcribe.cpp` (formato nativo de esta cuantización); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 16,4 y tiempo de carga de 0,25 s según la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada. Como referencia estructural, el modelo base `nvidia/parakeet-tdt-0.6b-v3` es la alternativa directa en formato original (no cuantizado), pero no se han facilitado sus métricas para comparar.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3` antes de usarlo en producción.
- Solo cubre 25 idiomas europeos; no se ha documentado soporte para otros idiomas.
- El WER varía notablemente entre idiomas (0,0 % en italiano frente a 8,7 % en portugués), por lo que el rendimiento en español (5,1 % WER) puede no ser adecuado para dominios muy técnicos sin ajuste.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, acentos marcados o solapamiento de voces.
- No se ha documentado el comportamiento con audio de larga duración ni la longitud máxima de contexto.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una publicación reciente o poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/parakeet-tdt-0.6b-v3-gguf-q4
- Modelo base: `nvidia/parakeet-tdt-0.6b-v3` (referenciado en la model card, sin URL directa proporcionada)
- Repositorio de `transcribe.cpp`: no disponible en la información proporcionada.
