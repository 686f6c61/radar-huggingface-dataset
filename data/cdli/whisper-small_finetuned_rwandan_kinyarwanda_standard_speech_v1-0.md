# cdli/whisper-small_finetuned_rwandan_kinyarwanda_standard_speech_v1.0

## Resumen

El modelo `cdli/whisper-small_finetuned_rwandan_kinyarwanda_standard_speech_v1.0` es un ajuste fino de `openai/whisper-small` para reconocimiento automatico del habla (ASR) en kinyarwanda (idioma `rw`), desarrollado por el equipo de CDLI. Forma parte de una iniciativa para mejorar la tecnologia del habla en lenguas con pocos recursos, donde los sistemas ASR convencionales rinden de forma deficiente. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros totales, y ha sido ajustado en todos sus parametros (encoder, decoder y proyeccion de salida).

El ajuste se realizo sobre el dataset Afrivoice Kinyarwanda de Digital Umuganda, en concreto sobre la version `ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2`, usando el split de entrenamiento y el de validacion para seleccionar el mejor checkpoint. Un detalle tecnico relevante es que, aunque el modelo transcribe kinyarwanda, se decodifica con el ajuste de idioma `sw` (swahili), el idioma soportado por Whisper mas proximo al kinyarwanda.

El modelo reporta un WER estandar (a nivel de corpus) de 0.31 sobre 8431 ejemplos del split de test, con una media por enunciado de 0.29. Es relevante para desarrolladores que necesiten transcripcion de voz en kinyarwanda con una licencia abierta (CC BY-SA 4.0) y un tamano contenido que permite despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; los enunciados de mas de 30 s se excluyeron en la evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | kinyarwanda (`rw`); decodificacion con ajuste de idioma `sw` |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-small`, un transformer encoder-decoder disenado para ASR. Se ajustaron todos los parametros: encoder, decoder y proyeccion de salida. El entrenamiento utilizo el split `train` del dataset Afrivoice Kinyarwanda (via `ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2`) y el split `dev` para seleccionar el mejor checkpoint. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

Una innovacion practica del ajuste es el uso del ajuste de idioma `sw` (swahili) en lugar de `rw`, ya que Whisper no soporta kinyarwanda de forma nativa y el swahili es el idioma mas cercano entre los que soporta. La evaluacion se realizo con decodificacion greedy (`num_beams=1`, `do_sample=False`), tarea `transcribe`, y con una normalizacion especifica de apostrofes del kinyarwanda (unificacion de glifos y eliminacion del apostrofo de elision) antes de calcular el WER con `BasicTextNormalizer` de Whisper.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en kinyarwanda.
- Transcripcion de voz estandar (el modelo esta etiquetado como `non-standard-speech`, orientado a habla no estandar).
- Procesamiento de enunciados de hasta 30 segundos (los mas largos se excluyeron en la evaluacion).
- Decodificacion mediante el ajuste de idioma `sw` para aproximar el kinyarwanda.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio mas alla de ASR, ni modo de razonamiento (thinking mode).
- Capacidad multilingue limitada al kinyarwanda (con soporte subyacente de Whisper para otros idiomas, no evaluado en esta ficha).

## Casos de uso

- Transcripcion de reuniones y actas en kinyarwanda: el modelo puede convertir audio de reuniones en texto para documentacion, aprovechando su ajuste especifico al idioma y su WER de 0.31 a nivel de corpus.
- Subtitulado automatico de contenido audiovisual en kinyarwanda: util para medios de comunicacion y creadores que necesiten subtitulos en esta lengua con una licencia abierta.
- Atencion al cliente por voz en kinyarwanda: integrado en un pipeline ASR + NLU, permite transcribir consultas de usuarios para su procesamiento posterior.
- Digitalizacion de archivos orales y patrimonio cultural: transcripcion de grabaciones historicas o etnograficas en kinyarwanda para su indexacion y busqueda.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en kinyarwanda.
- Investigacion linguistica: obtencion de transcripciones a escala para analisis de corpus orales en kinyarwanda, dado el volumen de ejemplos evaluados (8431).
- Prototipado rapido en aplicaciones de voz: su tamano (241 M de parametros) y formato safetensors permiten desplegarlo en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split `test` del dataset (8431 ejemplos, enunciados de hasta 30 s, decodificacion greedy con `language=sw`):

| Modelo | WER estandar (corpus) | WER medio por enunciado |
|---|---|---|
| Este modelo | 0.31 | 0.29 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 241 M de parametros, la inferencia en fp32 requiere aproximadamente 1 GB de pesos, y en fp16 alrededor de 0,5 GB, mas memoria para activaciones y audio.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4090, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: compatible con `transformers` y `endpoints_compatible`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (kinyarwanda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (whisper-small fine-tuned) | 241.734.912 | ventana de audio de 30 s | 0.31 (corpus) / 0.29 (por enunciado) | cc-by-sa-4.0 | Hugging Face |
| openai/whisper-small (base) | no disponible en la informacion | ventana de audio de 30 s | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos ASR para kinyarwanda | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos para kinyarwanda, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo se decodifica con el ajuste de idioma `sw` (swahili), no con `rw`, lo que puede introducir sesgos o errores derivados de la aproximacion entre idiomas.
- Los enunciados de mas de 30 segundos no se evaluaron y pueden requerir segmentacion previa.
- WER de 0.31 implica que aproximadamente un tercio de las palabras presentan errores; no es adecuado para transcripcion de precision sin revision humana.
- La evaluacion reporta 0 hablantes en el split de test, lo que limita la caracterizacion de la variabilidad entre hablantes.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no representados en el dataset de entrenamiento.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.
- El modelo esta orientado a habla no estandar, pero la informacion disponible no detalla la composicion demografica ni la cobertura dialectal del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cdli/whisper-small_finetuned_rwandan_kinyarwanda_standard_speech_v1.0
- Pagina de CDLI en Hugging Face: https://huggingface.co/cdli
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset Afrivoice Kinyarwanda (Digital Umuganda): https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Kinyarwanda
- Dataset utilizado: https://huggingface.co/datasets/ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2
- Cuneiform Digital Library Initiative: https://cdli.earth/
