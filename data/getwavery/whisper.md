# getwavery/whisper

## Resumen

getwavery/whisper es un repositorio que recopila los modelos de reconocimiento automático del habla (ASR) de OpenAI Whisper convertidos al formato GGUF y cuantizados a Q6_K, listos para usar con el motor transcribe.cpp. No es un modelo entrenado desde cero: es una recopilación de conversiones derivadas de diez checkpoints oficiales de OpenAI (desde whisper-tiny hasta whisper-large-v3, incluidas las variantes .en de inglés exclusivo). Las conversiones originales las realizó el proyecto handy-computer (transcribe.cpp) y este repositorio distribuye copias sin modificar.

La relevancia práctica del repositorio está en que agrupa en un único punto de descarga las variantes cuantizadas de toda la familia Whisper, lo que facilita elegir el equilibrio entre tamaño y precisión para inferencia local en CPU o GPU sin depender del framework original de PyTorch. Whisper es una arquitectura encoder-decoder transformer entrenada para transcripción y traducción de audio; los modelos van desde aproximadamente 39 millones de parámetros (tiny) hasta 1.550 millones (large-v3).

El repositorio acumula 969 descargas y su tamaño total es de 4,5 GB, coherente con la suma de diez archivos GGUF cuantizados a 6 bits. La licencia declarada es Apache 2.0, heredada de los modelos originales de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (familia Whisper de OpenAI); formato de pesos GGUF para transcribe.cpp |
| Parametros totales | Variable segun variante: ~39 M (tiny), ~74 M (base), ~244 M (small), ~769 M (medium), ~1.550 M (large-v2/large-v3) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos por segmento; el dato de contexto en tokens no se explicita en la informacion disponible) |
| Tipos de cuantizacion | Q6_K (6 bits) en todos los archivos; no se ofrecen otras precisiones en este repositorio |
| Idiomas soportados | Las variantes sin sufijo .en son multilingues (idiomas concretos no disponibles en la informacion); las variantes .en transcriben unicamente ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Archivos incluidos en el repositorio:

| Archivo | Modelo original | Precision |
|---|---|---|
| whisper-tiny-Q6_K.gguf | openai/whisper-tiny | Q6_K |
| whisper-tiny.en-Q6_K.gguf | openai/whisper-tiny.en | Q6_K |
| whisper-base-Q6_K.gguf | openai/whisper-base | Q6_K |
| whisper-base.en-Q6_K.gguf | openai/whisper-base.en | Q6_K |
| whisper-small-Q6_K.gguf | openai/whisper-small | Q6_K |
| whisper-small.en-Q6_K.gguf | openai/whisper-small.en | Q6_K |
| whisper-medium-Q6_K.gguf | openai/whisper-medium | Q6_K |
| whisper-medium.en-Q6_K.gguf | openai/whisper-medium.en | Q6_K |
| whisper-large-v2-Q6_K.gguf | openai/whisper-large-v2 | Q6_K |
| whisper-large-v3-Q6_K.gguf | openai/whisper-large-v3 | Q6_K |

## Arquitectura y entrenamiento

Todos los archivos proceden de los modelos oficiales de OpenAI Whisper, una arquitectura encoder-decoder transformer diseñada para transcripcion automatica del habla y traduccion de audio a texto. El encoder procesa el espectrograma mel del audio y el decoder genera la transcripcion de forma autorregresiva. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) corresponden a los modelos originales de OpenAI y no se documentan en la informacion disponible de este repositorio.

Lo especifico de este repositorio es el proceso de conversion: el proyecto transcribe.cpp (handy-computer) convirtio los pesos originales a GGUF y los cuantizo a 6 bits con el esquema Q6_K. Segun la model card, los modelos no se reentrenaron y pueden transcribir de forma distinta a los originales; los archivos son copias sin modificar de la fuente. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), tarea principal del pipeline automatic-speech-recognition.
- Transcripcion multilingue en las variantes sin sufijo .en; transcripcion solo en ingles en las variantes .en.
- Traduccion de audio a texto en ingles, capacidad propia de los modelos Whisper multilingues (no verificada especificamente en la informacion de este repositorio).
- Ejecucion mediante transcribe.cpp, lo que permite inferencia local con pesos GGUF cuantizados.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: con un archivo GGUF de la variante small o medium ejecutado en transcribe.cpp se puede transcribir audio sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de video: la variante large-v3 en Q6_K ofrece la mayor precision de la familia para generar subtitulos, mientras que tiny o base permiten subtitulado rapido en equipos modestos.
- Dictado por voz en aplicaciones de escritorio: la variante base o small en Q6_K ocupa pocos cientos de MB y se integra en herramientas de escritorio basadas en transcribe.cpp para dictado en tiempo casi real.
- Procesamiento por lotes de archivos de audio: un pipeline que recorra grabaciones archivadas y use medium o large-v2 en Q6_K para obtener transcripciones de mayor calidad sin coste de API.
- Transcripcion de contenido en ingles con maxima eficiencia: las variantes .en estan especializadas en ingles y pueden rendir mejor que las multilingues del mismo tamano en ese idioma (comportamiento propio de la familia Whisper; no verificado con datos en este repositorio).
- Prototipado y evaluacion de ASR: disponer de todos los tamanos en un mismo formato permite comparar precision y velocidad entre tiny, base, small, medium y large para elegir el punto de equilibrio antes de desplegar.
- Accesibilidad: generacion de transcripciones para contenido educativo o institucional en entornos sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, MMLU ni de ningun otro tipo, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado. Como referencia orientativa basada en el tamano de los modelos originales cuantizados a 6 bits, las variantes tiny y base caben en menos de 0,5 GB, small en torno a 0,5-1 GB, medium en torno a 1,5-2 GB y large-v2/large-v3 en torno a 2-3 GB; estas cifras son estimaciones, no datos del repositorio.
- GPU recomendadas: no disponibles en la informacion. Por el tamano de los modelos, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) deberia poder ejecutar large-v3 en Q6_K; las variantes pequenas pueden ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente todas las variantes, dado que el mayor archivo corresponde a large-v3 (~1.550 M de parametros a 6 bits); no hay confirmacion documentada en el repositorio.
- Opciones de despliegue: transcribe.cpp (motor objetivo segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/whisper (Q6_K) | ~39 M a ~1.550 M segun variante | No disponible | GGUF | Apache 2.0 | Hugging Face, 969 descargas |
| openai/whisper-large-v3 (original) | ~1.550 M | Ventanas de audio de 30 s | PyTorch (safetensors) | Apache 2.0 | Hugging Face, oficial de OpenAI |
| handy-computer/whisper-*-gguf (fuente) | Mismos parametros | No disponible | GGUF | Apache 2.0 | Hugging Face, repositorio fuente de las conversiones |
| Modelos ASR alternativos (por ejemplo, wav2vec 2.0 de Meta) | No disponible | No disponible | No disponible | No disponible | No evaluado en la informacion disponible |

La diferencia principal frente a los originales de OpenAI es el formato (GGUF en lugar de PyTorch) y la cuantizacion a 6 bits, orientada a inferencia ligera con transcribe.cpp; la licencia es la misma (Apache 2.0).

## Limitaciones y advertencias

- Al estar cuantizados a Q6_K, los modelos pueden transcribir de forma distinta a los originales de OpenAI, segun advierte la propia model card. No hubo reentrenamiento.
- No hay metricas de calidad (WER) publicadas para estas versiones cuantizadas, por lo que la perdida de precision frente a los originales no esta cuantificada.
- Las variantes .en transcriben unicamente ingles; no deben usarse para otros idiomas.
- El repositorio no lista los idiomas concretos soportados por las variantes multilingues.
- Solo hay una precision disponible (Q6_K); no se ofrecen variantes de 4 bits o 8 bits para ajustar el equilibrio tamano/precision.
- El formato GGUF de este repositorio esta pensado para transcribe.cpp; la compatibilidad con otros motores GGUF (llama.cpp, Ollama, etc.) no esta documentada.
- Riesgo de alucinacion: los modelos Whisper originales son conocidos por generar texto inventado en segmentos de silencio o audio ruidoso; este comportamiento no se documenta ni se mitiga en el repositorio.
- No se documentan sesgos especificos, pero al ser derivados de Whisper heredan los del modelo base de OpenAI.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de la licencia; no se documentan restricciones adicionales en el repositorio.
- El repositorio tiene 0 likes y 969 descargas; la validacion comunitaria es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/whisper
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelos fuente de OpenAI:
  - https://huggingface.co/openai/whisper-tiny
  - https://huggingface.co/openai/whisper-tiny.en
  - https://huggingface.co/openai/whisper-base
  - https://huggingface.co/openai/whisper-base.en
  - https://huggingface.co/openai/whisper-small
  - https://huggingface.co/openai/whisper-small.en
  - https://huggingface.co/openai/whisper-medium
  - https://huggingface.co/openai/whisper-medium.en
  - https://huggingface.co/openai/whisper-large-v2
  - https://huggingface.co/openai/whisper-large-v3
- Conversiones fuente (handy-computer):
  - https://huggingface.co/handy-computer/whisper-tiny-gguf
  - https://huggingface.co/handy-computer/whisper-tiny.en-gguf
  - https://huggingface.co/handy-computer/whisper-base-gguf
  - https://huggingface.co/handy-computer/whisper-base.en-gguf
  - https://huggingface.co/handy-computer/whisper-small-gguf
  - https://huggingface.co/handy-computer/whisper-small.en-gguf
  - https://huggingface.co/handy-computer/whisper-medium-gguf
  - https://huggingface.co/handy-computer/whisper-medium.en-gguf
  - https://huggingface.co/handy-computer/whisper-large-v2-gguf
  - https://huggingface.co/handy-computer/whisper-large-v3-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
