# alphaedge-ai/whisper-small-bul-32768

## Resumen

`whisper-small-bul-32768` es una variante podada (trimmed) de `openai/whisper-small` desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en búlgaro. El modelo reduce el vocabulario original de Whisper de 51.865 a 32.768 tokens eliminando los tokens poco relevantes para el búlgaro, lo que se traduce en una reducción del 36,82% en el tamaño del vocabulario y del 6,07% en el número total de parámetros (de 241.734.912 a 227.068.416).

La poda se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar qué tokens conservar. El resultado es un modelo más ligero en memoria con un rendimiento esperado similar al original en búlgaro, aunque degradado en otros idiomas. Es relevante para despliegues de ASR en producción con recursos limitados y para el ecosistema europeo de IA open source (tag `region:eu`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 227.068.416 (original: 241.734.912) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | Bulgaro (`bg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Datos adicionales: tamano del repositorio 0,5 GB, vocabulario de 32.768 tokens (frente a 51.865 del original), pipeline `automatic-speech-recognition`, libreria `transformers`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder disenado para transcripcion de audio, con entrada de audio remuestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado el modelo desde cero; la modificacion consiste en una poda del vocabulario (trimming) y el ajuste de las matrices de embedding y de la capa de salida al nuevo tamano de vocabulario.

El proceso de minado de tokens utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son prescindibles en búlgaro. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas mas alla del propio metodo de trimming. El modelo base fue entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356).

## Capacidades

- Transcripcion de voz a texto (ASR) en bulgaro.
- Traduccion de audio a texto en ingles (tarea `translate` de Whisper), aunque no verificada en la model card para este modelo podado.
- Deteccion de idioma y marcas de tiempo a nivel de segmento (capacidades heredadas de Whisper).
- Procesamiento de audio en ventanas de 30 segundos con remuestreo a 16 kHz.
- Integracion con la pipeline `automatic-speech-recognition` de `transformers` y con `AutoProcessor`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision ni modos de razonamiento: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en bulgaro: el modelo convierte audio de 16 kHz en texto con una huella de memoria reducida, adecuado para servicios de actas automaticas en empresas búlgaras.
- Subtitulado de contenido audiovisual: generacion de subtitulos en bulgaro para videos, con marcas de tiempo segmentadas propias de Whisper.
- Atencion al cliente por voz: integracion en IVR o call centers para transcribir llamadas en búlgaro antes de pasarlas a un sistema de analitica o a un LLM.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones (podcasts, entrevistas, radio) para indexacion y busqueda textual posterior.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de habla búlgara.
- Despliegue en edge o entornos con poca VRAM: al ser un 6,07% mas pequeno que `whisper-small`, encaja mejor en GPUs consumer o CPUs para inferencia por lotes.
- Pipelines de investigacion en linguistica búlgara: corpus de transcripciones para estudios foneticos o de reconocimiento de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" en búlgaro, sin cifras de WER (word error rate) ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (227 M parametros x 4 bytes), mas overhead de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Hugging Face Inference Endpoints (tag `endpoints_compatible`); no se mencionan GGUF, vLLM ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-bul-32768` | 227.068.416 | 32.768 | 30 s (Whisper) | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | 51.865 | 30 s | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | ~74 M | 51.865 | 30 s | Apache 2.0 | Hugging Face |
| `openai/whisper-medium` | ~769 M | 51.865 | 30 s | Apache 2.0 | Hugging Face |

Frente a `whisper-small` original, este modelo reduce un 6,07% los parametros y un 36,82% el vocabulario, a costa de perder cobertura multilingue. Frente a `whisper-base` es mas preciso (hereda la capacidad de `small`) pero mas pesado. Frente a `whisper-medium` es mucho mas ligero pero menos preciso. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en bulgaro: los tokens eliminados del vocabulario degradan el rendimiento en otros idiomas, por lo que no debe usarse como ASR multilingue.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla no búlgara.
- No se han publicado cifras de WER ni evaluaciones formales del modelo podado; el rendimiento real en búlgaro no esta verificado mas alla de la afirmacion del autor.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base es de OpenAI y se recomienda revisar los terminos de uso de Whisper.
- El modelo no soporta otras modalidades (texto generativo, vision, tool calling), solo ASR.
- Requiere remuestreo del audio a 16 kHz y ventanas de 30 segundos, lo que limita el procesamiento de audios muy largos sin segmentacion previa.
- El repositorio tiene pocas descargas (31) y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-bul-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
