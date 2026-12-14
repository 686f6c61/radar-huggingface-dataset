# alphaedge-ai/whisper-small-eus-16384

## Resumen

`alphaedge-ai/whisper-small-eus-16384` es una versión podada (trimmed) de `openai/whisper-small` especializada en euskera (código de idioma `eu`). El modelo reduce el vocabulario original de 51.865 tokens a 16.384 tokens, lo que se traduce en una disminución del 68,41 % en el tamaño del vocabulario y del 11,27 % en el número total de parámetros (de 241.734.912 a 214.485.504). El autor es `alphaedge-ai` y la licencia es Apache 2.0.

La poda se realizó mediante la técnica de *trimming* descrita por Hugging Face, usando 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del euskera y eliminar el resto. El resultado es un modelo de reconocimiento automático del habla (ASR) con una huella de memoria menor, pensado para despliegues en entornos con recursos limitados y para el procesamiento de audio en euskera.

El modelo mantiene la arquitectura Whisper original (encoder-decoder transformer con espectrograma log-Mel de 80 canales como entrada) y se distribuye en formato `safetensors` compatible con la librería `transformers`. Su relevancia radica en que permite ejecutar ASR en euskera con un modelo un 11,27 % más pequeño que el original, aunque con la contrapartida de perder cobertura multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | euskera (`eu`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder entrenado para transcripción y traducción de voz. La entrada es un espectrograma log-Mel de 80 canales extraído de audio remuestreado a 16 kHz, y la salida es texto tokenizado. El modelo original fue entrenado con supervisión débil a gran escala (Radford et al., 2022, arXiv:2212.04356).

La innovación de esta variante es la reducción del vocabulario: se minaron 200.000 textos en euskera del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original son relevantes para el idioma, y se eliminaron los restantes. Esto reduce el tamaño del vocabulario de 51.865 a 16.384 tokens y el total de parámetros en un 11,27 %. No se indica en la información disponible si hubo reentrenamiento adicional tras la poda ni qué datos de audio o texto se usaron para ello.

## Capacidades

- Reconocimiento automático del habla (ASR) en euskera, con transcripción de audio remuestreado a 16 kHz.
- Soporte de la tarea de transcripción (`task: transcribe`) mediante `generate_kwargs`.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- No se documentan capacidades de traducción, diarización, timestamps por palabra ni tool calling.
- No se documentan modos de razonamiento ni etiquetas think.
- Capacidad multilingüe limitada: el autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en euskera.

## Casos de uso

- Transcripción de audio en euskera en entornos con recursos limitados: al ser un 11,27 % más pequeño que `whisper-small`, encaja en dispositivos con poca memoria y permite ejecutar ASR local sin depender de la nube.
- Subtitulado automático de contenido audiovisual en euskera: el pipeline de `transformers` permite procesar audio de 16 kHz y generar transcripciones para vídeos, podcasts o grabaciones institucionales.
- Atención al cliente en euskera: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, usando el modelo como primer paso de un pipeline de ASR + NLP.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en euskera, con un modelo de huella reducida desplegable en servidores modestos.
- Investigación lingüística y corpus: transcripción masiva de grabaciones en euskera para construir corpus o analizar variación dialectal, aprovechando la reducción de memoria para procesar lotes grandes.
- Integración en aplicaciones de voz en euskera: como componente ASR en asistentes o interfaces de voz, con despliegue mediante `transformers` y el pipeline `automatic-speech-recognition`.
- Prototipado de ASR en euskera: al ser un modelo pequeño y con licencia Apache 2.0, sirve como base para experimentos de ajuste fino o comparación con el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 0,4 GB y el modelo tiene 214.485.504 parámetros, lo que sugiere que cabe en GPUs consumer de gama media-alta en precisión completa, aunque no se especifica la cuantización.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (no se especifican modelos concretos).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), según la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-eus-16384 | 214.485.504 | no disponible (audio 30 s) | euskera | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | no disponible (audio 30 s) | multilingüe | apache-2.0 | Hugging Face |
| openai/whisper-tiny | no disponible | no disponible (audio 30 s) | multilingüe | apache-2.0 | Hugging Face |

El modelo comparado más directo es `openai/whisper-small`, del que deriva: es un 11,27 % más pequeño y está especializado en euskera, pero pierde cobertura multilingüe. `whisper-tiny` es una alternativa más pequeña de la familia Whisper, aunque no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que el modelo puede no funcionar bien en otros idiomas distintos del euskera, porque se eliminaron tokens del vocabulario no usados en euskera.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa del impacto de la poda en la precisión de transcripción.
- La poda del vocabulario puede degradar el rendimiento en dominios con vocabulario técnico o nombres propios poco frecuentes en el corpus de minería.
- No se documenta si hubo reentrenamiento tras la poda, lo que introduce incertidumbre sobre la calidad final.
- Riesgo de alucinación en ASR: como todos los modelos Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con silencios.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- El modelo requiere audio remuestreado a 16 kHz; no procesar audio con otra frecuencia sin remuestreo previo.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-eus-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
