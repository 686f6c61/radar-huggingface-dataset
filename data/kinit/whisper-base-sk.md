# kinit/whisper-base-sk

## Resumen

`kinit/whisper-base-sk` es un ajuste fino completo de `openai/whisper-base` (arquitectura encoder-decoder de Whisper, unos 73 millones de parametros) desarrollado por el equipo KInIT para reconocimiento automatico del habla en eslovaco. El modelo parte del checkpoint base de OpenAI y se reentrena con un corpus eslovaco curado que combina datasets publicos (SloPalSpeech, Common Voice 24.0, TEDxSK/JumpSK, FLEURS en eslovaco) con grabaciones internas de KInIT, anonimizadas y filtradas por umbral de CER.

La relevancia practica del modelo esta en la magnitud de la mejora: el WER en eslovaco baja del 87,61% al 24,52% en Common Voice 24.0 y del 76,38% al 13,64% en el conjunto interno de evaluacion, es decir, una reduccion del 72% y del 82% respectivamente. Ademas, se mezclaron pequenas porciones de checo, ingles, polaco, ucraniano, hungaro y aleman como datos de replay para no degradar esas lenguas, con resultados que en cinco de las seis se mantienen a menos de 3 puntos de WER del modelo base.

Con licencia Apache 2.0, 73M de parametros y un repositorio de 0,6 GB, es un modelo ligero pensado para transcripcion en eslovaco en entornos con recursos limitados, publicado tambien en el catalogo SLAIH de recursos NLP eslovacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) |
| Parametros totales | 72.593.920 (~73M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Eslovaco (`sk`) como idioma principal; checo, ingles, polaco, ucraniano, hungaro y aleman con degradacion controlada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura original de Whisper Base: un encoder-decoder de tipo transformer disenado para transcripcion de audio, con unos 73M de parametros. El ajuste se realizo con fine-tuning completo de todos los parametros (no LoRA ni adaptadores), sobre un corpus eslovaco interno curado en KInIT que mezcla fuentes publicas (SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leida, Common Voice 24.0, TEDxSK y JumpSK, FLEURS eslovaco) con grabaciones internas. Las muestras con datos personales se anonimizaron antes de su uso y se filtraron con un umbral de CER validado contra varios modelos ASR.

Como innovacion de entrenamiento, el 75% de los batches se aumento en tiempo real con ruido de fondo sintetico para mejorar la robustez ante condiciones de grabacion reales. Para preservar las otras seis lenguas se incorporaron datos de replay con transcripciones humanas (ParCzech4Speech, VoxPopuli y Common Voice 27.0 para checo, entre otros). No se menciona uso de RLHF ni DPO, ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en eslovaco, con evaluacion en dos conjuntos: Common Voice 24.0 y un conjunto interno estratificado por dominio y genero del hablante.
- Transcripcion robusta en condiciones de ruido reales gracias al aumento con ruido sintetico en el 75% de los batches de entrenamiento.
- Cobertura secundaria de checo, ingles, polaco, ucraniano, hungaro y aleman, con precision proxima al modelo base.
- Salida de texto con puntuacion y mayusculas segun el formato estandar de Whisper (no se detalla en la informacion disponible).
- Integracion directa con la libreria `transformers` (pipeline `automatic-speech-recognition`) y compatibilidad con endpoints.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y sesiones municipales: el corpus de entrenamiento incluye grabaciones de consejos municipales, por lo que el modelo esta adaptado al registro formal y a hablantes multiples en sala; su tamano de 73M permite ejecutarlo en CPU o GPU modesta para procesar horas de audio por lotes.
- Subtitulado de contenido audiovisual eslovaco: con un WER del 24,52% en Common Voice y del 13,64% en el conjunto interno, es adecuado para generar subtitulos borrador que un revisor humano corrige, especialmente en dominios cercanos a los datos de entrenamiento.
- Servicios de atencion al cliente en eslovaco: transcripcion de llamadas o mensajes de voz para analitica y busqueda, aprovechando la robustez ante ruido de fondo aprendida con el aumento sintetico.
- Investigacion en NLP eslovaco: linea base ligera y reproducible (licencia Apache 2.0, pesos safetensors) para experimentos de ASR, comparacion de tecnicas de aumento de datos o ajuste posterior.
- Procesamiento en el borde o en dispositivos con recursos limitados: los 73M de parametros y el repositorio de 0,6 GB permiten desplegar transcripcion local sin depender de la nube, util para privacidad de datos.
- Analisis de corpus orales (literatura leida, charlas TEDx, conferencias): el modelo cubre esos dominios en entrenamiento, por lo que sirve para indexar y buscar contenido en archivos de audio eslovacos.
- Transcripcion multilingue de apoyo en contextos centroeuropeos: para checo y hungaro mejora claramente al modelo base (41,1% y 49,7% de WER en FLEURS frente a 72,9% y 89,9%), lo que lo hace util en entornos mixtos eslovaco-checo.

## Benchmarks y rendimiento

WER y CER (menor es mejor). Eslovaco evaluado en Common Voice 24.0 test (5.239 muestras) y en un conjunto interno de KInIT (9.317 muestras, un tercio limpio y dos tercios con ruido aumentado):

| Modelo | CV24 WER | CV24 CER | Interno WER | Interno CER |
|---|---:|---:|---:|---:|
| kinit/whisper-base-sk | 24,52% | 7,24% | 13,64% | 6,06% |
| openai/whisper-base | 87,61% | 28,50% | 76,38% | 31,53% |

WER en FLEURS test para las seis lenguas de replay (sin datos FLEURS de esas lenguas en entrenamiento):

| Idioma | Base WER | Fine-tuned WER |
|---|---:|---:|
| Checo | 72,9% | 41,1% |
| Ingles | 11,8% | 17,1% |
| Polaco | 36,1% | 36,4% |
| Ucraniano | 45,2% | 45,8% |
| Hungaro | 89,9% | 49,7% |
| Aleman | 19,9% | 22,4% |

Comparativa entre tamanos de Whisper en el conjunto interno eslovaco (WER antes y despues del ajuste):

| Modelo | Base WER | Fine-tuned WER |
|---|---:|---:|
| Whisper Large v3 | 16,22% | 4,98% |
| Whisper Large v3 Turbo | 18,35% | 5,46% |
| Whisper Medium | 29,19% | 6,02% |
| Whisper Small | 47,90% | 7,90% |
| Whisper Base | 76,38% | 13,64% |
| Whisper Tiny | 99,47% | 18,97% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 73M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 0,29 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU para procesamiento por lotes.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints compatibles; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (Whisper no es un modelo de solo texto, por lo que las opciones habituales son transformers, faster-whisper o Whisper.cpp, aunque no aparecen en la informacion proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER eslovaco (interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-base-sk | ~73M | 30 s (Whisper) | 13,64% | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~73M | 30 s (Whisper) | 76,38% | Apache 2.0 | Hugging Face |
| kinit/whisper-small-sk (fine-tune de Small) | no disponible | 30 s (Whisper) | 7,90% | no disponible | Coleccion KInIT ASR |
| kinit/whisper-large-v3-turbo-sk-lora | no disponible | 30 s (Whisper) | 6,62% | no disponible | Hugging Face |

La coleccion KInIT ASR incluye los seis tamanos de Whisper ajustados y fine-tunes de NVIDIA NeMo (Canary, Parakeet). Para eslovaco, el tamano Base es la opcion mas ligera; Small y Medium mejoran el WER interno a 7,90% y 6,02% a cambio de mas recursos. Para escenarios multilingues, el adaptador LoRA sobre Large v3 Turbo mantiene las 31 lenguas FLEURS adicionales a una media de 5 puntos del base.

## Limitaciones y advertencias

- Idiomas fuera del eslovaco y de las seis lenguas de replay se degradan gravemente: en 31 lenguas FLEURS adicionales el WER medio pasa de 73,2% (base) a 142,3%. Para esos casos se recomienda el modelo base o el adaptador LoRA `kinit/whisper-large-v3-turbo-sk-lora`.
- El ingles empeora 5,3 puntos de WER (17,1% frente a 11,8%) respecto al modelo base.
- En eslovaco, el WER del 24,52% en Common Voice implica que aproximadamente una de cada cuatro palabras puede ser erronea en audio no visto; no es apto para transcripcion critica sin revision humana.
- El conjunto de evaluacion interno no es publico, lo que limita la reproducibilidad de esa cifra.
- El modelo no esta pensado para streaming en tiempo real sin un troceado adecuado.
- Riesgo de alucinacion tipico de Whisper en audio con ruido extremo, silencios o dominios muy alejados de los datos de entrenamiento (no se documenta de forma especifica en la informacion disponible).
- Sesgos: no se documentan sesgos conocidos, aunque la estratificacion del conjunto interno por genero del hablante sugiere que se evaluo esa dimension.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones de los datasets de entrenamiento (Common Voice, FLEURS, ParCzech4Speech, VoxPopuli) si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-base-sk
- Modelo base: https://huggingface.co/openai/whisper-base
- Adaptador LoRA multilingue: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Coleccion KInIT ASR: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Organizacion KInIT: https://huggingface.co/kinit
- Catalogo SLAIH: https://slaih.sk/en/catalog/whisper-base-sk
- Dataset SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- Common Voice 24.0 (changelog): https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- Dataset ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
