# kinit/whisper-small-sk

## Resumen

kinit/whisper-small-sk es un ajuste fino completo del modelo openai/whisper-small para reconocimiento automatico del habla (ASR) en eslovaco, desarrollado por el equipo KInIT (Kempelen Institute of Intelligent Technologies). El modelo parte de la arquitectura encoder-decoder de Whisper, con aproximadamente 242 millones de parametros, y resuelve el problema de la baja precision del Whisper original en eslovaco: el modelo base obtiene un WER del 58,33% en Common Voice 24.0, mientras que este ajuste lo reduce al 13,64%.

La relevancia del modelo radica en su especializacion: mantiene un rendimiento competitivo en eslovaco incluso en condiciones de ruido real (WER del 7,90% en el conjunto interno de KInIT, con dos tercios de muestras aumentadas con ruido), y conserva la competencia del modelo base en seis idiomas adicionales (checo, ingles, polaco, ucraniano, hungaro y aleman) gracias a la inclusion deliberada de datos de replay durante el entrenamiento. Esta incluido en SLAIH, el catalogo de recursos de PLN eslovaco.

Con licencia Apache 2.0 y un tamano de repositorio de 1,9 GB en formato safetensors, es un modelo ligero y desplegable en hardware modesto, lo que lo hace adecuado para transcripcion en produccion sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) |
| Parametros totales | 241.734.912 (~0,24B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Eslovaco (principal); checo, ingles, polaco, ucraniano, hungaro y aleman (secundarios, con rendimiento cercano al base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un Whisper small completo: un encoder-decoder transformer con aproximadamente 242 millones de parametros, disenado originalmente por OpenAI para ASR multilingue. El ajuste fino fue completo (todos los parametros), no mediante adaptadores, sobre un corpus interno curado de habla eslovaca compilado en KInIT. El corpus combina datasets publicos (SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leida, Mozilla Common Voice 24.0, TEDxSK y JumpSK Lecture Speech Corpus, FLEURS en eslovaco) con grabaciones internas de KInIT. Las grabaciones con datos personales fueron anonimizadas y las muestras se filtraron por calidad mediante un umbral de CER validado contra multiples modelos ASR.

Durante el entrenamiento, el 75% de los lotes se aumentaron en tiempo real con ruido de fondo sintetico para mejorar la robustez en condiciones de grabacion reales. Para preservar los seis idiomas secundarios, se mezclaron datos de habla publica con transcripciones humanas en esos idiomas: checo (ParCzech4Speech, VoxPopuli, Common Voice 27.0, Vystadial 2013), ingles (Common Voice 27.0, VoxPopuli) y otros. No se menciona el uso de RLHF ni DPO, ya que se trata de una tarea de ASR supervisada.

## Capacidades

- Reconocimiento automatico del habla en eslovaco con alta precision, incluyendo habla leida, conferencias, sesiones municipales y grabaciones ruidosas.
- Transcripcion en checo, ingles, polaco, ucraniano, hungaro y aleman con rendimiento cercano al modelo base (diferencias de hasta 5 puntos de WER en FLEURS).
- Robustez ante ruido de fondo gracias al aumento de datos con ruido sintetico en el 75% de los lotes de entrenamiento.
- Generacion de transcripciones con puntuacion y mayusculas (heredado de Whisper).
- Compatible con la pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles del Hub.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de ASR.
- Capacidades multilingues limitadas a los siete idiomas indicados; otros idiomas se degradan severamente (WER medio de 132,1% en 31 idiomas FLEURS adicionales).

## Casos de uso

- Transcripcion de reuniones y sesiones de ayuntamiento: el modelo esta entrenado especificamente con grabaciones de sesiones de consejos municipales, por lo que maneja vocabulario administrativo y condiciones acusticas de sala con WER del 7,90% en el conjunto interno.
- Subtitulado de conferencias y charlas TEDx: el corpus TEDxSK y JumpSK forma parte del entrenamiento, lo que lo hace adecuado para generar subtitulos de charlas divulgativas en eslovaco.
- Atencion al cliente por voz en eslovaco: con 242M de parametros puede desplegarse en CPU o GPU modesta para transcribir llamadas en tiempo casi real mediante chunking de audio de 30 segundos.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de archivos de audio eslovacos para indexacion y busqueda textual, aprovechando el bajo coste de inferencia del modelo small.
- Investigacion en PLN eslovaco: incluido en el catalogo SLAIH, sirve como baseline o componente en pipelines de investigacion sobre ASR en lenguas eslavas.
- Transcripcion de literatura leida y audiolibros: el corpus incluye literatura leida, lo que mejora la precision en habla clara y pausada.
- Sistemas de dictado para profesionales en Eslovaquia: el modelo puede integrarse en aplicaciones de escritorio o moviles mediante cuantizacion (aunque no se especifican los formatos disponibles) para dictado en eslovaco.

## Benchmarks y rendimiento

Resultados de WER y CER en eslovaco (menor es mejor):

| Modelo | CV24 WER | CV24 CER | Interno WER | Interno CER |
|---|---:|---:|---:|---:|
| kinit/whisper-small-sk | 13,64% | 3,72% | 7,90% | 3,59% |
| openai/whisper-small | 58,33% | 16,99% | 47,90% | 19,36% |

WER en FLEURS test para los seis idiomas secundarios:

| Idioma | Base WER | Ajustado WER |
|---|---:|---:|
| Checo | 41,1% | 23,1% |
| Ingles | 7,5% | 11,9% |
| Polaco | 17,2% | 19,7% |
| Ucraniano | 21,0% | 23,8% |
| Hungaro | 44,2% | 31,1% |
| Aleman | 10,6% | 12,8% |

Comparativa de tamanos Whisper en el conjunto interno eslovaco (WER):

| Modelo | Base WER | Ajustado WER |
|---|---:|---:|
| Whisper Large v3 | 16,22% | 4,98% |
| Whisper Large v3 Turbo | 18,35% | 5,46% |
| Whisper Medium | 29,19% | 6,02% |
| Whisper Small | 47,90% | 7,90% |
| Whisper Base | 76,38% | 13,64% |
| Whisper Tiny | 99,47% | 18,97% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 para los 242M de parametros, mas el overhead de activaciones y buffers de audio; en la practica, menos de 2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para transcripcion por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles del Hub, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real o mas rapida en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER eslovaco (interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-small-sk | ~242M | 30 s de audio | 7,90% | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~242M | 30 s de audio | 47,90% | Apache 2.0 | Hugging Face |
| kinit/whisper-large-v3-turbo-sk-lora | ~809M (base) + LoRA | 30 s de audio | 6,62% | Apache 2.0 | Hugging Face |
| Whisper Medium ajustado (KInIT) | ~769M | 30 s de audio | 6,02% | Apache 2.0 | Hugging Face (coleccion KInIT) |

El modelo small ajustado ofrece un equilibrio entre precision (7,90% WER) y coste computacional, con una diferencia de solo 1,88 puntos frente al Medium ajustado y 3,68 puntos frente al Large v3, pero con un tercio de los parametros de este ultimo.

## Limitaciones y advertencias

- Idiomas fuera de los siete soportados se degradan severamente: en 31 idiomas FLEURS adicionales el WER medio pasa de 49,0% (base) a 132,1%; para esos casos debe usarse el modelo base o el adaptador LoRA de KInIT.
- El ingles empeora respecto al base (de 7,5% a 11,9% en FLEURS), aunque la degradacion es moderada.
- No apto para streaming en tiempo real sin chunking adecuado, segun la model card.
- No debe usarse para transcripcion en entornos criticos de seguridad sin revision humana.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos de silencio o audio de baja calidad.
- Sesgos potenciales derivados del corpus de entrenamiento (predominio de habla leida, sesiones municipales y grabaciones internas de KInIT), lo que puede infrarepresentar variedades dialectales o habla espontanea.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre precision en dominios no cubiertos.
- El conjunto de evaluacion interno no es publico, lo que limita la reproducibilidad de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-small-sk
- Modelo base: https://huggingface.co/openai/whisper-small
- Adaptador LoRA alternativo: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Coleccion ASR de KInIT: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Ficha en SLAIH: https://slaih.sk/en/catalog/whisper-small-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Mozilla Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Vystadial 2013: https://www.openslr.org/6/
