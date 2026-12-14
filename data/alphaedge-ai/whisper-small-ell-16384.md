# alphaedge-ai/whisper-small-ell-16384

## Resumen

`whisper-small-ell-16384` es una variante podada (trimmed) de `openai/whisper-small`, publicada por alphaedge-ai y optimizada para reconocimiento automático del habla (ASR) en griego moderno (`el`). La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 16.384 tokens mediante la técnica de trimming descrita en el blog de Hugging Face, lo que elimina los tokens poco frecuentes en griego y reduce el tamaño del modelo un 11,27% (de 241.734.912 a 214.485.504 parámetros).

El modelo conserva la arquitectura encoder-decoder transformer de Whisper (Radford et al., 2022) y la licencia Apache 2.0 del original, pero con una huella de memoria menor y un vocabulario especializado. Es relevante para despliegues en producción de transcripción en griego donde el ahorro de memoria y el tamaño reducido del repositorio (0,4 GB) importan, especialmente en entornos con recursos limitados o inferencia en el borde. El modelo está etiquetado como `region:eu` y es compatible con los endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, estándar en Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego (`el`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer con atención estándar, entrenado originalmente por OpenAI con supervisión débil a gran escala sobre 680.000 horas de audio (según el paper arXiv:2212.04356). La innovación de esta variante es la poda del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en griego y se recortó el vocabulario de 51.865 a 16.384 tokens (una reducción del 68,41%).

El recorte del vocabulario implica que la matriz de embeddings y la capa de proyección de salida del decoder son más pequeñas, lo que explica la reducción del 11,27% en parámetros totales. No se ha publicado información sobre reentrenamiento adicional, fine-tuning con RLHF/DPO ni datos de entrenamiento específicos para esta variante podada; la model card indica que el modelo debería comportarse de forma similar al original en griego, pero puede degradarse en otros idiomas porque se eliminaron tokens no usados en la selección.

## Capacidades

- Reconocimiento automático del habla (ASR) en griego moderno, con transcripción de audio a texto.
- Traducción de audio griego a texto (tarea `translate` de Whisper, aunque no verificada específicamente en esta variante).
- Procesamiento de audio a 16 kHz, ventana estándar de 30 segundos por segmento.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR, no un LLM generativo de propósito general).
- Capacidades multilingües limitadas: el vocabulario podado está optimizado para griego y puede degradarse en otros idiomas.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y llamadas en griego: el modelo puede convertir audio de 16 kHz en texto para actas y resúmenes, con una huella de memoria reducida que facilita el despliegue en servidores modestos.
- Subtitulado automático de vídeo en griego: integrado en pipelines de postproducción para generar subtítulos en griego con menor coste de memoria que el Whisper-small original.
- Atención al cliente con voz en griego: transcripción de llamadas entrantes para su posterior análisis o enrutamiento, aprovechando la ventana de 30 s por segmento de Whisper.
- Archivado y búsqueda de audio histórico en griego: indexación de grabaciones para búsqueda por texto, con el ahorro de almacenamiento del repositorio de 0,4 GB.
- Accesibilidad para contenido en griego: generación de transcripciones para personas con discapacidad auditiva en plataformas educativas o institucionales.
- Investigación lingüística sobre griego: corpus de transcripciones para estudios fonéticos o sociolingüísticos, con la ventaja de un vocabulario especializado en griego.
- Despliegue en el borde (edge): el menor tamaño de parámetros permite ejecutar ASR en dispositivos con recursos limitados, aunque no se han publicado datos de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "debería comportarse de forma similar al original" en griego, sin cifras de WER (Word Error Rate) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (214 M parámetros, ~0,4 GB en safetensors), se estima que cabe en GPUs consumer de gama media, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí (modelo de ~214 M parámetros), pero no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), compatible con endpoints de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-ell-16384 | 214.485.504 | no disponible (30 s audio) | griego | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | no disponible (30 s audio) | multilingüe | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la información | no disponible | multilingüe | apache-2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han proporcionado cifras de rendimiento (WER) para ninguno de los modelos en la información recibida.

## Limitaciones y advertencias

- El vocabulario podado está optimizado para griego; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no usados en la selección.
- No se han publicado métricas de WER ni benchmarks que confirmen el rendimiento real en griego.
- Riesgo de alucinación en transcripciones de audio con ruido, acentos marcados o vocabulario técnico no representado en el vocabulario podado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base `openai/whisper-small`.
- La ventana de audio de Whisper es de 30 segundos por segmento; audios más largos requieren segmentación previa.
- No se especifican requisitos de hardware ni datos de latencia, lo que dificulta la planificación de producción.
- El modelo tiene 29 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-ell-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
