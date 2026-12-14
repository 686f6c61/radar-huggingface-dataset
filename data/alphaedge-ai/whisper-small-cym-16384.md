# alphaedge-ai/whisper-small-cym-16384

## Resumen

`whisper-small-cym-16384` es una version recortada (trimmed) de `openai/whisper-small` optimizada para gales (cym), publicada por alphaedge-ai. El modelo reduce el vocabulario original de 51.865 tokens a 16.384 tokens, lo que se traduce en una reduccion del 68,41% en el tamano del vocabulario y del 11,27% en el numero total de parametros (de 241.734.912 a 214.485.504). El objetivo es obtener un modelo de reconocimiento automatico del habla (ASR) especifico para gales con una huella de memoria menor y un rendimiento similar al original en ese idioma.

La tecnica de trimming consiste en eliminar del vocabulario los tokens poco o nada utilizados en el idioma objetivo, manteniendo intacta la arquitectura base de Whisper. El modelo se ha construido a partir de 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. Es relevante para desarrolladores que necesitan desplegar ASR en gales en entornos con recursos limitados, ya que reduce el peso del repositorio a unos 0,4 GB y mantiene compatibilidad con la libreria `transformers`.

Al estar especializado en gales, el modelo no deberia emplearse para transcribir otros idiomas, ya que los tokens eliminados del vocabulario afectan a su capacidad multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 214.485.504 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gales (cy) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`, un transformer encoder-decoder disenado para reconocimiento automatico del habla, con un encoder que procesa representaciones mel-espectrograma de audio a 16 kHz y un decoder autorregresivo que genera tokens de texto. La innovacion principal de esta variante es la reduccion del vocabulario: se eliminaron los tokens no utilizados habitualmente en gales, pasando de 51.865 a 16.384 tokens, lo que reduce el tamano del embedding y de la capa de salida del decoder.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero total de tokens de audio utilizados en el entrenamiento original de Whisper ni sobre si se aplico un ajuste fino adicional tras el trimming. Tampoco se especifica si hubo etapas de RLHF o DPO, algo que en Whisper original no se emplea.

## Capacidades

- Transcripcion de audio a texto en gales (tarea `transcribe`).
- Traduccion de audio en gales a texto (tarea `translate`, segun el pipeline estandar de Whisper, aunque el modelo esta optimizado para transcripcion).
- Procesamiento de audio a 16 kHz con ventanas de hasta 30 segundos por segmento.
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con `generate_kwargs` para fijar idioma (`welsh`) y tarea (`transcribe`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de grabaciones en gales para archivos audiovisuales: el modelo convierte audio de 16 kHz en texto con un vocabulario reducido especifico para gales, adecuado para digitalizar contenido en ese idioma con menor consumo de memoria que el Whisper original.
- Subtitulado automatico de videos en gales: se puede integrar en un pipeline que segmenta el audio en ventanas de 30 segundos y genera subtitulos mediante el pipeline de `transformers`, con un peso de repositorio de 0,4 GB.
- Atencion al cliente en gales: el modelo puede transcribir llamadas o mensajes de voz de usuarios galesoparlantes para alimentar un sistema de ticketing o un chatbot, aprovechando que el vocabulario esta especializado en gales.
- Investigacion linguistica sobre gales: permite transcribir corpus orales en gales con un modelo ligero que cabe en GPUs de gama media, facilitando estudios foneticos o de analisis de discurso.
- Despliegue en dispositivos con recursos limitados: al reducir el numero de parametros un 11,27% y el vocabulario un 68,41%, el modelo es adecuado para entornos edge o servidores con VRAM reducida donde el Whisper-small completo no cabe con holgura.
- Accesibilidad para personas con discapacidad auditiva en entornos galesoparlantes: transcripcion en tiempo casi real de reuniones o clases en gales, con la ventaja de un modelo mas pequeno que reduce la latencia de carga.
- Pipeline de mineria de datos en gales: transcripcion masiva de audio para construir datasets de texto en gales, aprovechando la compatibilidad con `transformers` y el formato safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 214,5 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,86 GB, y en fp16 alrededor de 0,43 GB, aunque estos calculos no estan confirmados en la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, por el tamano de parametros (214,5 M) es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-cym-16384 | 214.485.504 | no disponible (ventanas de 30 s) | gales | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | no disponible (ventanas de 30 s) | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 11,27% los parametros respecto a `openai/whisper-small` y un 68,41% el vocabulario, a costa de perder soporte para idiomas distintos del gales. Frente a `whisper-base`, no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en gales; su rendimiento en otros idiomas sera degradado porque se eliminaron tokens del vocabulario.
- No se han publicado benchmarks que confirmen que el rendimiento en gales sea equivalente al de `openai/whisper-small`; la model card indica que "deberia" comportarse de forma similar, pero no lo demuestra con metricas.
- Riesgo de alucinacion en transcripciones de audio con ruido o silencios, comportamiento heredado de la familia Whisper.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas mas alla de las de la licencia.
- El modelo no incluye cuantizaciones publicadas (GGUF, etc.), por lo que el despliegue en entornos sin `transformers` requeriria conversion manual.
- No se especifica la longitud maxima de contexto en tokens de texto ni el comportamiento con audios superiores a 30 segundos sin segmentacion previa.
- El numero de descargas (28) y likes (0) indica un modelo poco validado por la comunidad, lo que supone un riesgo adicional para produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/alphaedge-ai/whisper-small-cym-16384)
- [Modelo base openai/whisper-small](https://huggingface.co/openai/whisper-small)
- [Dataset lbourdois/fineweb-2-trimming](https://huggingface.co/datasets/lbourdois/fineweb-2-trimming)
- [Blog Introduction to Trimming](https://huggingface.co/blog/lbourdois/introduction-to-trimming)
- [Paper Whisper: Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356)
