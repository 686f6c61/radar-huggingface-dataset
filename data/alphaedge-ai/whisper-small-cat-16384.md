# alphaedge-ai/whisper-small-cat-16384

## Resumen

`whisper-small-cat-16384` es una versión recortada (trimmed) de `openai/whisper-small`, publicada por el usuario `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en catalán. El modelo reduce el vocabulario original de Whisper de 51.865 a 16.384 tokens mediante la técnica de trimming descrita por Loïck Bourdois en el blog de Hugging Face, lo que elimina los tokens poco frecuentes en catalán y reduce el número total de parámetros un 11,27 % (de 241.734.912 a 214.485.504) y el tamaño del repositorio a unos 0,4 GB.

La motivación es doble: por un lado, disminuir la huella de memoria del modelo (especialmente relevante en despliegues en dispositivos con recursos limitados o en entornos de inferencia en el borde); por otro, mantener un rendimiento comparable al Whisper-small original para transcripción en catalán. El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la librería `transformers` y con endpoints de Hugging Face.

Es relevante ahora porque el catalán es un idioma con menos recursos que el inglés o el castellano en el ecosistema ASR, y las técnicas de trimming de vocabulario permiten adaptar modelos multilingües grandes a un idioma concreto sin necesidad de reentrenar desde cero, reduciendo costes de despliegue y latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con encoder de audio) |
| Parámetros totales | 214.485.504 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se especifica en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | catalán (`ca`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con un encoder convolucional que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo que genera tokens de texto. Whisper fue entrenado originalmente por OpenAI con 680.000 horas de audio débilmente supervisado (paper arXiv:2212.04356). Esta versión no se reentrena desde cero: parte de los pesos de `openai/whisper-small` y aplica trimming de vocabulario, es decir, elimina los tokens del vocabulario que no son frecuentes en catalán y reindexa las matrices de embeddings y de proyección de salida.

El proceso de selección de tokens se realizó con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, un corpus de texto en catalán utilizado para determinar qué tokens del vocabulario de Whisper son relevantes. El resultado es un vocabulario de 16.384 tokens (reducción del 68,41 % respecto a los 51.865 originales). No se especifica en la model card si hubo un ajuste fino posterior tras el trimming, ni detalles sobre RLHF/DPO (Whisper no usa RLHF; es un modelo supervisado de ASR).

## Capacidades

- Reconocimiento automático del habla (ASR) en catalán: transcripción de audio a texto.
- Traducción de audio a texto (task `translate` de Whisper), aunque la model card solo ejemplifica `transcribe` y advierte de que el rendimiento en otros idiomas puede degradarse.
- Procesamiento de audio a 16 kHz (requisito de Whisper, indicado en el ejemplo de uso con `librosa.load(..., sr=16000)`).
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en tags).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento (thinking mode); no aplica a un modelo ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en catalán: el modelo convierte audio de 16 kHz en texto con un vocabulario reducido y un tamaño de 0,4 GB, adecuado para despliegue en servidores modestos o en el borde.
- Subtitulado automático de vídeo en catalán: se puede integrar en pipelines de postproducción para generar subtítulos con menor huella de memoria que el Whisper-small original.
- Asistentes de voz para atención al ciudadano en Cataluña: el modelo puede transcribir consultas orales en catalán antes de pasarlas a un sistema de NLU o a un LLM, reduciendo el coste de inferencia frente a modelos multilingües más grandes.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones en catalán para indexación y búsqueda textual posterior, aprovechando el menor tamaño del modelo para procesar lotes en paralelo.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real en aplicaciones de vídeo o streaming, con latencia reducida al tener menos parámetros.
- Investigación en ASR de bajos recursos: el modelo sirve como punto de partida para experimentos de trimming y adaptación de vocabulario en catalán, con una base reproducible (dataset de minería y blog de referencia).
- Despliegue en dispositivos con memoria limitada: al reducir el vocabulario y el número de parámetros, el modelo es candidato para entornos con menos de 1 GB de RAM/VRAM, aunque no se publican cifras de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo "debería rendir de forma similar al original" con 16.384 tokens y una huella de memoria menor, pero no aporta métricas de WER (word error rate) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 214,5 M de parámetros en fp32 serían unos 0,86 GB; en fp16 unos 0,43 GB; en int8 unos 0,21 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados en la model card.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU, pero no se documentan recomendaciones oficiales.
- Cabe en consumer GPU: sí, por el tamaño de parámetros (0,4 GB de repo), aunque no se especifica en la model card.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (Whisper no es un modelo de texto generativo estándar y su soporte en esos motores es limitado o inexistente).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-cat-16384` | 214.485.504 | no disponible (ventana de audio de 30 s) | catalán | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | no disponible (ventana de audio de 30 s) | multilingüe | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la información | no disponible | multilingüe | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 11,27 % los parámetros y un 68,41 % el vocabulario respecto a `openai/whisper-small`, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento (WER) para comparar con `whisper-small` ni con `whisper-base`.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para catalán; la model card advierte de que puede no rendir bien en otros idiomas porque se eliminaron tokens poco frecuentes en catalán.
- Riesgo de alucinación: Whisper es conocido por generar transcripciones plausibles pero incorrectas en segmentos de silencio o audio ruidoso; no se documenta mitigación específica en esta versión.
- Sesgos: no se documentan sesgos conocidos, pero al provenir de Whisper-small hereda los sesgos del entrenamiento original (datos débilmente supervisados de fuentes diversas).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat de producción: no se publican métricas de WER ni benchmarks; antes de usar en producción conviene evaluar el modelo en el dominio concreto (acento, ruido, calidad de audio) y comparar con `openai/whisper-small`.
- El proceso de trimming se realizó con 200.000 textos de `lbourdois/fineweb-2-trimming`; no se detalla la composición ni la calidad de ese corpus.
- No se documenta si hubo ajuste fino tras el trimming, por lo que el rendimiento real puede diferir del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-cat-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
