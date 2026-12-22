# ammarrasool123/whisper-medium-balti

## Resumen

Whisper-medium-balti es un ajuste fino completo (full fine-tune) de `openai/whisper-medium` realizado por el usuario ammarrasool123 para reconocimiento automatico del habla (ASR) en balti, una lengua tibetica escrita en escritura nastaliq y codificada como `bft`. El modelo parte de los 763,86 millones de parametros del Whisper medium original y se ha entrenado sobre el dataset `mohdali1/baltivoice-asr`, una coleccion de audio en balti con transcripciones.

El modelo resuelve un problema concreto: el Whisper original de OpenAI no cubre el balti entre sus idiomas soportados, por lo que un ajuste fino sobre datos especificos de esta lengua permite transcribir audio en balti con una tasa de error de palabras (WER) del 20,98 % en la configuracion de normalizacion L0 y del 18,21 % en L2, segun la validacion del propio autor sobre 538 clips disjuntos por hablante.

Es relevante para desarrolladores e investigadores que trabajen en tecnologias del lenguaje para lenguas de bajos recursos, en particular lenguas tibeticas con escritura nastaliq, donde existen muy pocos modelos ASR publicos. El repositorio ocupa 3,1 GB y se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium de OpenAI) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | balti (`bft`); la inferencia de ejemplo usa `language="urdu"` |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-medium`, es decir, mantiene la arquitectura encoder-decoder transformer de Whisper con 763,86 millones de parametros. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas mel y genera transcripciones de forma autoregresiva, con soporte nativo de tareas de transcripcion y traduccion y de deteccion de idioma.

El entrenamiento se realizo sobre el dataset `mohdali1/baltivoice-asr` (variante `original_baltivoice`, normalizacion objetivo L0) con los siguientes hiperparametros declarados por el autor: tasa de aprendizaje `1.0e-05`, batch efectivo de 16, 1800 pasos, SpecAugment activado, SpeedPerturb activado, pesos maestros en FP32 con autocast BF16. No se indica el numero total de tokens ni horas de audio de entrenamiento, ni si hubo etapas de RLHF o DPO (en ASR no es habitual).

Como innovacion destacable, la model card reporta metricas de control de calidad poco frecuentes en fichas de ASR: tasa de deriva de escritura (`script drift rate`) de 0.0, tasa de bucles de repeticion (`repetition loop rate`) de 0.0 y tasa de alucinacion (`hallucination rate`) de 0.0 sobre el conjunto de validacion. Estos indicadores sugieren que el ajuste fino no ha degradado el comportamiento estable de decodificacion de Whisper en este dominio.

## Capacidades

- Reconocimiento automatico del habla en balti (`bft`) con escritura nastaliq.
- Transcripcion de audio en ventanas de hasta 30 segundos por segmento, con encadenamiento para audios mas largos mediante el pipeline de `transformers`.
- Inferencia directa con `transformers` mediante `pipeline("automatic-speech-recognition")`.
- Compatibilidad con el ecosistema Whisper: parametros `language` y `task` en `generate_kwargs`.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- No se declara soporte multilingue mas alla del balti; la model card no documenta el rendimiento en otros idiomas.
- No se declara soporte de vision, audio generativo ni modo de razonamiento (etiquetas think no mencionadas).

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en balti: el modelo permite convertir audio de informantes o hablantes nativos en texto nastaliq para corpus linguisticos, con un WER de referencia del 18-21 % segun normalizacion.
- Documentacion de lenguas de bajos recursos: investigadores en linguistica tibetica pueden usar el modelo para transcribir material oral y construir corpus anotados, aprovechando que no existian modelos ASR publicos para `bft`.
- Subtitulado y archivado de contenido audiovisual en balti: integrable en un pipeline de `transformers` que segmenta audio en ventanas de 30 s y genera transcripciones para archivos comunitarios o educativos.
- Sistemas de atencion ciudadana en regiones de habla balti: transcripcion de llamadas o mensajes de voz para su posterior revision humana, con la advertencia de que el WER del 20 % exige supervision.
- Evaluacion comparativa de ASR para lenguas tibeticas: sirve como linea base reproducible (538 clips disjuntos por hablante, intervalos de confianza bootstrap del 95 %) frente a la que medir futuros ajustes.
- Investigacion en normalizacion de texto nastaliq: la model card reporta metricas bajo tres normalizaciones (L0, L1, L2), lo que permite estudiar el impacto de la normalizacion ortografica en la evaluacion ASR.
- Prototipado de aplicaciones de voz para comunidades balti: el pipeline de ejemplo con `language="urdu"` facilita una primera integracion sin entrenamiento adicional.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor sobre `original_baltivoice`, 538 clips disjuntos por hablante:

| Normalizacion | WER | IC bootstrap 95 % | CER |
|---|---|---|---|
| L0 | 20,98 % | [19,65 %, 22,42 %] | 7,99 % |
| L1 | 20,98 % | [19,65 %, 22,42 %] | 7,99 % |
| L2 | 18,21 % | [16,9 %, 19,59 %] | 6,24 % |

Metricas de control adicionales reportadas: `script drift rate` 0.0, `repetition loop rate` 0.0, `hallucination rate` 0.0.

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos ASR en balti.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,6 GB solo para pesos, mas overhead de activaciones y buffers; en la practica unos 2-3 GB para audio de 30 s.
- VRAM estimada en FP32: unos 3,1 GB solo para pesos, mas overhead; alrededor de 4 GB en total.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; el modelo es de tamano medio y no requiere hardware de datacenter.
- Opciones de despliegue: `transformers` (pipeline de `automatic-speech-recognition`, como en el ejemplo de la model card), servidores de inferencia compatibles con Whisper (por ejemplo, TGI con soporte de audio si la version lo permite) y exportaciones a ONNX o CTranslate2 (faster-whisper) no publicadas por el autor pero tecnicamente factibles al ser una arquitectura Whisper estandar.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-balti (este modelo) | 763,86 M | 30 s por ventana | balti (`bft`) | no disponible | Hugging Face, safetensors |
| openai/whisper-medium | 763,86 M | 30 s por ventana | multilingue (sin balti) | MIT (segun el modelo base) | Hugging Face |
| openai/whisper-small | 244 M | 30 s por ventana | multilingue (sin balti) | MIT (segun el modelo base) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | multilingue (sin balti) | MIT (segun el modelo base) | Hugging Face |

La comparativa se limita al ecosistema Whisper porque no se dispone de informacion sobre otros modelos ASR publicos para balti. El modelo base `openai/whisper-medium` no soporta balti de forma nativa, por lo que este ajuste fino aporta cobertura nueva para `bft` a costa de especializarse y perder, previsiblemente, el rendimiento multilingue del original (no documentado).

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial es imprescindible contactar con el autor o verificar la licencia del modelo base `openai/whisper-medium` (MIT) y del dataset `mohdali1/baltivoice-asr`, cuya licencia tampoco se detalla.
- WER del 20,98 % en L0 y 18,21 % en L2: la tasa de error es alta para produccion sin revision humana; no es adecuado para transcripcion automatica sin supervisacion.
- Evaluacion limitada a 538 clips de un unico dataset (`original_baltivoice`): no hay evidencia de generalizacion a otros dominios, acentos, ruido o condiciones de grabacion.
- El ejemplo de inferencia usa `language="urdu"`: no queda claro si el modelo debe forzarse a `urdu` o si detecta `bft` correctamente; conviene validar el comportamiento de deteccion de idioma.
- No se documenta el soporte multilingue: el modelo esta especializado en balti y su rendimiento en otros idiomas es desconocido.
- Riesgo de alucinacion: el autor reporta tasa 0.0 en validacion, pero Whisper es conocido por alucinar en silencios y audio ruidoso; la ausencia de alucinaciones en el conjunto de validacion no garantiza que no ocurra en produccion.
- Sesgos: no se documentan sesgos demograficos ni dialectales; el dataset de entrenamiento podria sobrerrepresentar ciertos hablantes o variantes del balti.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: modelo muy reciente y sin validacion independiente por parte de la comunidad.
- No se publican cuantizaciones GGUF/ONNX ni pesos alternativos, lo que limita el despliegue en entornos sin `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammarrasool123/whisper-medium-balti
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/mohdali1/baltivoice-asr
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
