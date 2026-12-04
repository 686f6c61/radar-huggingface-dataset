# heymeowcat/whisper-small-sinhala

## Resumen

Whisper small fine-tuned para sinhala (`si`) por el usuario heymeowcat, publicado como parte de la familia de modelos que acompaña al benchmark SinhalaASR-Bench. Se trata de un ajuste fino del checkpoint `openai/whisper-small` sobre 207,1 horas de voz abierta en sinhala procedente de OpenSLR-52, con el objetivo de resolver un problema concreto: el modelo base no conoce este idioma en absoluto. Segun la model card, el whisper-small original obtiene un 443,2 % de WER sobre una muestra identica de estos clips, y el propio whisper-large-v3-turbo zero-shot obtiene un 443,15 %, lo que confirma que no se trata de un idioma mal cubierto sino de uno ausente del entrenamiento original.

El modelo alcanza un 17,03 % de WER (IC 95 %: 16,59-17,51) sobre el split de test `read` de OpenSLR-52, con 9.292 enunciados y 11,3 horas, y un CER-ns del 3,42 %. La relevancia actual reside en que cubre una lengua de bajos recursos con un modelo pequeno (241,7 M de parametros) que puede ejecutarse en hardware modesto, y en que publica predicciones por enunciado para que cualquiera pueda recalcular las metricas.

Arquitectura transformer encoder-decoder de Whisper (modelo de reconocimiento automatico del habla), ventana de 30 segundos por chunk, licencia CC-BY-SA-4.0 heredada del corpus de entrenamiento. Solo se publica el checkpoint de `transformers`; no hay exportacion a CTranslate2 ni GGUF en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por chunk (Whisper estandar) |
| Tipos de cuantizacion | no disponible (solo checkpoint `transformers` en safetensors; sin GGUF ni CTranslate2) |
| Idiomas soportados | sinhala (`si`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

Arquitectura Whisper estandar: encoder-decoder transformer con embeddings de audio tipo log-Mel y decodificacion autoregresiva de tokens de texto. El ajuste fino parte de `openai/whisper-small` y se entrena sobre 207,1 horas de OpenSLR-52 (CC-BY-SA-4.0) con split de entrenamiento disjunto por hablante, splits congelados en `splits.json` con semilla 42. El schedule es de 6,0 epocas a 3e-05 seguido de una cola de 1.200 pasos a LR bajo (1e-05) para calibracion de fin de texto; batch de 4 con 8 pasos de acumulacion, precision bf16 con pesos maestros en fp32. Aumento de datos con probabilidad 0,3 de cambio de velocidad y 0,1 de ruido. La normalizacion de etiquetas (`canonical_label`) conserva ZWJ/ZWNJ y geminadas, mientras que la de evaluacion (`normalize_for_eval`) elimina puntuacion y pasa a minusculas el latin. El WER de desarrollo al final del entrenamiento fue del 18,66 %.

La innovacion metodologica destacable no esta en la arquitectura sino en la evaluacion: se reportan tres metricas (WER, CER y CER-ns) porque los limites de palabra en sinhala no estan anotados de forma consistente, de modo que un modelo puede perder WER solo por segmentacion. El CER-ns elimina los espacios en ambos lados; su mediana por enunciado es del 0,00 % y el 14,6 % de las hipotesis tienen un numero de palabras distinto al de la referencia. Se publican las hipotesis por enunciado (`predictions/whisper-small-sinhala.jsonl`) junto a las referencias.

## Capacidades

- Transcripcion de voz a texto en sinhala (`language=si`, `task=transcribe`).
- Reconocimiento de voz de lectura (read speech) con calidad medida sobre OpenSLR-52.
- Manejo de audio largo mediante chunking con VAD (`sinhala_asr.inference.chunk_long_audio`), no con cortes fijos de 30 s.
- Salida de texto sin garantia de puntuacion (la puntuacion en sinhala es inconsistente en las fuentes de entrenamiento).
- Sin marcas de tiempo en las configuraciones publicadas (los timestamps penalizan el WER); una variante con timestamps seria un repo separado.
- Capacidad multilingue limitada: el modelo esta especializado en sinhala y no conserva de forma fiable el resto de idiomas del Whisper original.
- Sin soporte declarado de tool calling, function calling ni razonamiento multi-paso (no es un modelo de ese tipo).

## Casos de uso

- Transcripcion de audiolibros y contenido leido en sinhala: es el caso para el que el modelo esta medido (17,03 % WER en `read`), adecuado para digitalizar corpus de voz leida con revision humana posterior.
- Subtitulado de archivos de audio de lectura en sinhala: con chunking por VAD se puede procesar audio largo, aunque sin timestamps la alineacion debe hacerse con una herramienta externa.
- Investigacion en ASR de bajos recursos: el modelo sirve como linea base reproducible gracias a las predicciones publicadas y al scorer comun `sinhala_asr.scoring`.
- Preprocesado de corpus para entrenamiento de modelos de lenguaje en sinhala: transcripcion masiva de grabaciones de lectura para generar texto, con control de calidad sobre el CER-ns del 3,42 %.
- Accesibilidad: conversion de notas de voz leidas en sinhala a texto en aplicaciones de asistencia, con la advertencia de que el habla espontanea y el code-switching sinhala/ingles son el punto debil.
- Despliegue en hardware modesto: con 241,7 M de parametros el modelo cabe en GPU de consumo y permite transcripcion local sin depender de servicios en la nube, util para organizaciones con requisitos de privacidad.
- Evaluacion comparativa de ASR en sinhala: forma parte de la familia SinhalaASR-Bench y permite comparar variantes de tamano con el mismo scorer y las mismas particiones.

## Benchmarks y rendimiento

Resultados publicados en la model card, con intervalos de confianza bootstrap al 95 %, evaluados con `sinhala_asr.scoring`. Ajustes de inferencia: batch 8, beam 1, `language=si`, `task=transcribe`, sin LM externo ni post-procesado mas alla de `normalize_for_eval`.

| Track | Enunciados | Horas | WER % | IC 95 % | CER % | CER-ns % |
|---|---:|---:|---:|---|---:|---:|
| `read` (OpenSLR-52 test) | 9.292 | 11,3 | 17,03 | 16,59-17,51 | 3,67 | 3,42 |

Comparacion antes y despues del ajuste fino (misma arquitectura, tokenizer, scorer y ajustes de decodificacion):

| Sistema | Enunciados | WER % | IC 95 % | CER-ns % |
|---|---:|---:|---|---:|
| `openai/whisper-small`, zero-shot | 500 | 443,23 | 393,87-490,28 | 879,88 |
| este modelo, mismos 500 enunciados | 500 | 16,07 | 14,06-18,13 | 3,12 |
| `openai/whisper-large-v3-turbo`, zero-shot | 9.292 | 443,15 | 404,97-483,99 | 294,72 |

Desglose de errores por script dominante: sinhala en 8.912 enunciados (95,9 %) y latin en 380 (4,1 %). El caso latin no es ruido de acento: el modelo decidio que el audio era otro idioma y todos los tokens son erroneos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 241,7 M de parametros, en fp32 el peso ronda 1 GB y en bf16/fp16 unos 0,5 GB; a ello hay que sumar el coste de activaciones y del buffer de audio de 30 s.
- GPU recomendadas: no disponible en la informacion. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM deberia poder ejecutarlo; no se han publicado mediciones.
- GPU de consumo: el tamano del modelo (241,7 M de parametros) es compatible con GPU de consumo, aunque no se han publicado pruebas concretas ni requisitos oficiales.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`. No se publican exportaciones a CTranslate2, GGUF, vLLM, TGI ni Ollama en esta release.
- Latencia y throughput: no disponible. Los unicos ajustes de inferencia documentados son batch 8 y beam 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en sinhala (read) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| este modelo (`whisper-small-sinhala`) | 241,7 M | 30 s por chunk | 17,03 % (IC 16,59-17,51) | CC-BY-SA-4.0 | Hugging Face, `transformers` |
| `openai/whisper-small` zero-shot | 241,7 M | 30 s por chunk | 443,23 % (sobre 500 enunciados) | MIT (modelo base) | Hugging Face |
| `openai/whisper-large-v3-turbo` zero-shot | no disponible en la informacion | 30 s por chunk | 443,15 % | MIT (modelo base) | Hugging Face |

No se dispone de datos de otros ajustes finos de Whisper para sinhala en la informacion proporcionada.

## Limitaciones y advertencias

- El WER de habla leida (17,03 %) no representa el rendimiento en habla espontanea; el code-switching sinhala/ingles es el punto debil declarado por el autor.
- Sin marcas de tiempo en las configuraciones publicadas; una variante con timestamps seria un repo separado.
- Sin garantia de puntuacion: la puntuacion en sinhala es inconsistente en las fuentes y debe tratarse como orientativa.
- Los numeros, fechas y nombres propios son la clase de error dominante.
- El audio largo requiere chunking por VAD; un chunking mal hecho genera errores que parecen del modelo.
- Riesgo de alucinacion: en el 4,1 % de los enunciados el modelo decide que el audio esta en otro idioma y produce texto latin completamente erroneo, sin posibilidad de rescate por normalizacion posterior.
- Licencia CC-BY-SA-4.0: impone atribucion y compartir-al-igual; para uso comercial permisivo hay que consultar con un abogado. La atribucion requerida es Kjartansson et al., *Crowd-Sourced Speech Corpora for Javanese, Sundanese, Sinhala, Nepali, and Bangladeshi Bengali*, SLTU 2018.
- Solo se publica el checkpoint de `transformers`; no hay CTranslate2 ni GGUF, lo que limita el despliegue en algunos runtimes.
- Sesgos conocidos: no se documentan sesgos demograficos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heymeowcat/whisper-small-sinhala
- Dataset del benchmark: https://huggingface.co/datasets/heymeowcat/SinhalaASR-Bench
- Modelo base: https://huggingface.co/openai/whisper-small
- Referencia del corpus OpenSLR-52: Kjartansson et al., *Crowd-Sourced Speech Corpora for Javanese, Sundanese, Sinhala, Nepali, and Bangladeshi Bengali*, SLTU 2018 (sin enlace directo en la informacion proporcionada)
- Paper, blog, repositorio de codigo y demo: no disponible en la informacion proporcionada.
