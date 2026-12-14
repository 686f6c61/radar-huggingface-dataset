# alphaedge-ai/whisper-small-haw-32768

## Resumen

whisper-small-haw-32768 es una variante podada (trimmed) de openai/whisper-small, desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) para el idioma hawaiano (haw). El modelo reduce el vocabulario original de Whisper de 51.865 a 32.768 tokens mediante la técnica de trimming descrita por Hugging Face, lo que elimina los tokens poco relevantes para el hawaiano y reduce el tamaño total del modelo en un 6,07 %, pasando de 241.734.912 a 227.068.416 parámetros.

La poda se realizó a partir de 71.087 textos del conjunto de datos lbourdois/fineweb-2-trimming, seleccionados para identificar qué tokens del vocabulario original son realmente necesarios para el hawaiano. El resultado es un modelo más ligero en memoria con un rendimiento esperado similar al original para ese idioma, aunque degradado para otros idiomas cuyos tokens fueron eliminados.

Es relevante porque muestra una estrategia práctica de compresión de modelos ASR para lenguas de bajos recursos: mantener la arquitectura Whisper intacta y reducir únicamente el vocabulario, lo que permite desplegar transcripción en hawaiano con menor huella de memoria sin reentrenar el modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, estándar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no especificada en la model card) |
| Idiomas soportados | hawaiano (haw) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de openai/whisper-small: un transformer encoder-decoder entrenado para transcripción y traducción de voz, con una ventana de audio de 30 segundos y muestreo a 16 kHz. No se ha reentrenado la arquitectura; el cambio consiste en la reducción del vocabulario del tokenizer de 51.865 a 32.768 tokens (una reducción del 36,82 %) y el recorte correspondiente de las matrices de embedding y de la capa de salida, lo que explica la reducción del 6,07 % en parámetros totales.

La selección de tokens se hizo mediante minería sobre 71.087 textos del dataset lbourdois/fineweb-2-trimming, identificando los tokens relevantes para el hawaiano. No se dispone de información sobre datos de audio de entrenamiento, número de tokens de audio procesados, ni sobre si hubo ajuste fino posterior, RLHF o DPO. La model card no documenta innovaciones técnicas adicionales más allá del procedimiento de trimming.

## Capacidades

- Reconocimiento automático del habla (transcripción) en hawaiano.
- Transcripción de audio con ventana de 30 segundos, estándar de la familia Whisper.
- Soporte de la tarea de transcripción mediante `generate_kwargs` con `language: "hawaiian"` y `task: "transcribe"`.
- Integración nativa con la librería transformers mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatible con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de archivos de audio en hawaiano: el modelo convierte grabaciones de 16 kHz en texto mediante el pipeline de transformers, siendo adecuado para archivos de voz en ese idioma gracias a su vocabulario podado y especializado.
- Subtitulado de contenido audiovisual en hawaiano: se puede integrar en un pipeline que segmenta audio en ventanas de 30 segundos y genera transcripciones para subtítulos.
- Digitalización de archivos orales en hawaiano: útil para proyectos de preservación lingüística que transcriben entrevistas o grabaciones históricas, con una huella de memoria menor que el modelo original.
- Integración en aplicaciones de transcripción en el borde: al reducir el tamaño en un 6,07 %, el modelo es más fácil de desplegar en entornos con memoria limitada, aunque sigue requiriendo GPU para inferencia cómoda.
- Investigación en compresión de modelos ASR: sirve como referencia para estudiar el efecto del trimming de vocabulario en lenguas de bajos recursos, comparando su rendimiento con openai/whisper-small.
- Servicio de transcripción vía API: al ser compatible con endpoints y con licencia Apache 2.0, puede exponerse como servicio REST para transcripción en hawaiano.
- Evaluación comparativa de técnicas de poda: útil como caso de estudio para medir la pérdida de rendimiento frente al modelo base en tareas multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227 millones de parámetros en fp32 se sitúa en torno a 0,9 GB de pesos, y en fp16 alrededor de 0,45 GB, más el overhead de activaciones y del pipeline.
- GPU recomendadas: no especificadas en la model card; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers (pipeline de ASR), endpoints de Hugging Face; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-haw-32768 | 227.068.416 | 32.768 tokens | hawaiano | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 tokens | multilingüe | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | no disponible | multilingüe | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva y a la variante base de la familia Whisper; no se dispone de datos de rendimiento comparado ni de otros modelos podados para hawaiano en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para hawaiano; la model card advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens del vocabulario.
- Riesgo de alucinación inherente a los modelos Whisper en audio ruidoso o silencioso; no se documenta mitigación específica.
- No hay benchmarks publicados que confirmen el rendimiento real frente al modelo original en hawaiano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base openai/whisper-small también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (7) y ningún like, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de la ventana estándar de 30 segundos de Whisper.
- La cuantización no está especificada; el despliegue en entornos con poca memoria requeriría cuantizar los pesos por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-haw-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
