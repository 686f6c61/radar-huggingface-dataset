# kesamot11/wav2vec2-robust-ami

## Resumen

wav2vec2-robust-ami es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario kesamot11 en Hugging Face. Se trata de un ajuste fino mediante CTC sobre caracteres del modelo facebook/wav2vec2-large-robust, partiendo del conjunto etiquetado de 10 horas de Libri-light y anadiendo aproximadamente 20 horas de reuniones del corpus AMI captadas con microfonos de diadema. El objetivo es cubrir el habla espontanea y con acento, terreno donde el modelo original entrenado solo con audiolibros se degrada notablemente.

El modelo tiene 315.468.445 parametros (unos 315 M) y una arquitectura transformer de tipo wav2vec2 con cabecera CTC, con pesos en safetensors y un peso total de repositorio de 1,7 GB. Es un modelo unicamente de ingles, con licencia Apache 2.0, y su interes practico radica en que incluye artefactos de decodificacion completos: un vocabulario en formato lista id-a-simbolo y dos modelos de lenguaje KenLM (3-gram y 4-gram) entrenados sobre texto de libros.

La relevancia actual es limitada pero concreta: es un ejemplo de ajuste fino ligero (1 h 50 min en una GPU A10) orientado a dominios conversacionales, y publica resultados de WER desglosados por dominio que muestran con claridad el compromiso entre decodificacion greedy, beam search y beam con LM. Sirve como referencia para quienes necesiten transcribir reuniones o audio espontaneo en ingles con recursos de computo modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer wav2vec2 con cabecera CTC (Wav2Vec2ForCTC) |
| Parametros totales | 315.468.445 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por la extraccion de caracteristicas, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; pesos en safetensors en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), config.json, preprocessor_config.json, vocab.json, lm/3gram.binary, lm/4gram.binary |
| Modelo base | facebook/wav2vec2-large-robust |
| Tarea (pipeline) | automatic-speech-recognition |
| Frecuencia de muestreo | 16 kHz |
| Vocabulario | lista id-a-simbolo en vocab.json (id 0 = blank CTC, `|` = separador de palabra) |
| Modelos de lenguaje | KenLM 3-gram y 4-gram entrenados sobre 1/10 del corpus LM de LibriSpeech (perplejidad dev-clean 225 / 211) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large-robust de Facebook: un extractor de caracteristicas convolucional sobre audio a 16 kHz seguido de un codificador transformer y una cabeza de clasificacion CTC sobre caracteres. El ajuste fino se realizo con CTC sobre caracteres, partiendo del conjunto etiquetado de 10 horas de Libri-light y anadiendo aproximadamente 20 horas de reuniones del corpus AMI grabadas con microfonos de diadema, con segmentos de 1 segundo o mas. El entrenamiento consistio en 12.000 pasos con batch de 8, completado en 1 hora y 50 minutos sobre una GPU Modal A10.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo ASR. La innovacion practica del repositorio esta en el empaquetado: incluye el vocabulario como lista explicita id-a-simbolo (no como tokenizer de Hugging Face) y dos modelos de lenguaje KenLM listos para decodificacion con beam search, junto con el codigo de decodificacion en un repositorio de GitHub. El ajuste hibrido audiolibros mas reuniones busca mejorar la robustez ante habla espontanea sin perder demasiado rendimiento en audio leido.

## Capacidades

- Reconocimiento automatico del habla en ingles a partir de audio a 16 kHz, con salida a nivel de caracter.
- Transcripcion de habla leida (audiolibros) con WER bajo cuando se usa beam search con modelo de lenguaje.
- Transcripcion de habla espontanea y con acento (reuniones AMI con microfonos de diadema).
- Decodificacion greedy, beam search sin LM y beam search con LM de 3-gram o 4-gram.
- Manejo de rellenos y frases cortadas propio del habla conversacional (aunque el LM entrenado en libros no ayuda en ese dominio).
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de ASR ni modo de razonamiento.
- Capacidad multilingue: no, unicamente ingles.

## Casos de uso

- Transcripcion de reuniones corporativas en ingles: el modelo se ajusto especificamente con el corpus AMI, con microfonos de diadema y segmentos cortos, por lo que es adecuado para diarizacion previa y transcripcion por turnos en entornos de sala de juntas.
- Subtitulado de audiolibros y podcasts leidos: con beam search y el 4-gram LM alcanza WER en torno al 7,8 % en test-clean, suficiente para generar subtitulos que luego se revisan manualmente.
- Generacion de actas automaticas: combinado con un postprocesado de puntuacion, permite obtener borradores de actas de reuniones en ingles con bajo coste de computo.
- Investigacion en ASR de bajo recurso: el repositorio incluye vocabulario, LMs y codigo de decodificacion, lo que lo convierte en una base reproducible para experimentos de ajuste fino con CTC y decodificacion con KenLM.
- Prototipado en hardware modesto: con 315 M de parametros y 1,7 GB de pesos, se puede ejecutar en una GPU de consumo para pruebas de transcripcion por lotes.
- Evaluacion comparativa de decodificadores: los resultados publicados por dominio permiten comparar el impacto de greedy frente a beam y LM en audio leido versus audio espontaneo.
- Transcripcion de entrevistas o grabaciones con acento: el ajuste sobre AMI busca mejorar la robustez frente al modelo solo de audiolibros, aunque el WER en test de AMI sigue siendo alto (25-26 %).

## Benchmarks y rendimiento

Resultados publicados por el autor (WER en %, beam 16, alpha 1.0, beta 4, ajustado en dev-clean). AMI corresponde a microfonos de diadema individuales y al primer shard de cada split (dev ~1,8 h).

| Decodificador | dev-clean | test-clean | AMI dev | AMI test |
|---|---|---|---|---|
| greedy | 15,18 | 15,21 | 16,47 | 25,59 |
| beam, sin LM | 14,56 | 14,51 | 15,78 | 25,01 |
| beam + 4-gram LM | 7,75 | 7,78 | 15,70 | 26,07 |

Observacion del autor: el LM esta entrenado sobre texto de libros, por lo que mejora mucho en audiolibros y no aporta en reuniones (rellenos, frases incompletas). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en fp32 para los 315 M de parametros, mas el espacio de activaciones segun la longitud del audio; en la practica cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una Modal A10. Para lotes grandes, A100 o H100; para uso individual, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (Wav2Vec2ForCTC) con el codigo de decodificacion del repositorio de GitHub; tambien es compatible con endpoints de Hugging Face (tag endpoints_compatible). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato de computo es el tiempo de entrenamiento (1 h 50 min en una A10 para 12.000 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kesamot11/wav2vec2-robust-ami | 315 M | audio 16 kHz, sin cifra de ventana publicada | en | Apache 2.0 | Ajuste fino con AMI; WER test-clean 7,78 % con 4-gram LM; WER AMI test 25-26 % |
| facebook/wav2vec2-large-robust | ~315 M | audio 16 kHz | en (multilingue en variantes) | Apache 2.0 | Modelo base; sin ajuste a reuniones; rendimiento en habla espontanea inferior segun el autor |
| facebook/wav2vec2-large-960h | ~315 M | audio 16 kHz | en | Apache 2.0 | Entrenado en LibriSpeech 960 h; buen WER en audio leido, debil en habla espontanea |
| Whisper (variantes small/medium) | 244 M / 769 M | audio 30 s por ventana | multilingue | MIT | Modelo encoder-decoder con multitarea; no comparable directamente en WER sin datos del autor |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada mas alla de los resultados del propio modelo; no se han publicado cifras de WER de los modelos comparados en este repositorio.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- WER alto en habla espontanea: 25-26 % en AMI test incluso con LM, lo que limita su uso en produccion sin revision humana.
- El modelo de lenguaje esta entrenado sobre texto de libros, por lo que no aporta mejoras en reuniones y puede incluso empeorar ligeramente el WER en AMI test (26,07 % frente a 25,01 % sin LM).
- Riesgo de alucinacion y errores de sustitucion propios de CTC: sin LM, el modelo tiende a producir transcripciones foneticamente plausibles pero incorrectas.
- El vocabulario no es un tokenizer de Hugging Face: es una lista id-a-simbolo, por lo que es obligatorio usar el codigo de decodificacion del repositorio de GitHub; un uso incorrecto produce salidas ilegibles.
- Sin datos publicados sobre sesgos por acento, genero o edad mas alla de la mencion generica a habla con acento.
- No hay informacion sobre cuantizaciones ni sobre rendimiento en otros dominios (telefonia, audio de baja calidad, multiples hablantes simultaneos).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- Fecha de creacion del repositorio: 2026-12-03; verificar la integridad de los artefactos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kesamot11/wav2vec2-robust-ami
- Repositorio de codigo de decodificacion y LMs: https://github.com/kesamot11/speech-recognition
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-robust
- Corpus LibriSpeech: https://huggingface.co/datasets/librispeech_asr
- Corpus AMI: https://huggingface.co/datasets/edinburghcstr/ami
