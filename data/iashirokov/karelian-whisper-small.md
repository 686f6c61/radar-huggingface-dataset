# IAShirokov/karelian-whisper-small

## Resumen

`IAShirokov/karelian-whisper-small` es un ajuste fino (*fine-tuning*) completo de `openai/whisper-small` para reconocimiento automático del habla (ASR) en carelio (codigo ISO 639-3 `krl`), una lengua fino-ugrica en peligro de extincion hablada en la Republica de Carelia (Rusia) y en comunidades de Finlandia. El modelo lo publica el usuario IAShirokov en el Hub de Hugging Face y esta disenado especificamente para transcribir grabaciones de un unico hablante procedentes de corpus de documentacion linguistica.

El problema que aborda es la ausencia de carelio en la cobertura linguistica de Whisper: el modelo original de OpenAI no dispone de un token de idioma para `krl` ni ha sido expuesto de forma significativa a esta lengua. La solucion propuesta entrena todos los parametros de Whisper small (241.734.912 pesos) sobre datos de dos corpus reales, FINKA (Universidad de Finlandia Oriental, con grabaciones del Instituto de Lenguas de Finlandia) y VepKar (Carnc RAS), y fuerza el prefijo de idioma `fi` (finlandes) durante la inferencia como aproximacion al carelio.

Es relevante porque documenta una mejora medible sobre alternativas: reduce el WER del 94,82 % de Whisper small y del 84,33 % de MMS `krl` hasta el 73,23 %, aunque el error sigue siendo alto. El contexto de entrada es de 30 segundos de audio (16 kHz, mono), el estandar de la familia Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 s de audio de entrada (16 kHz, mono); salida maxima 360 tokens en el ejemplo |
| Tipos de cuantizacion | no disponible oficialmente (pesos en safetensors; admite cuantizacion estandar de transformers, no verificada por el autor) |
| Idiomas soportados | carelio (`krl`), inferido con prefijo de idioma `fi` |
| Licencia | no disponible en el Hub; el autor indica Apache 2.0 para la base Whisper small y CC BY 4.0 para FINKA, con condiciones de VepKar pendientes de acordar |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de `openai/whisper-small`: un encoder-decoder transformer con espectrograma de Mel como entrada, entrenado para transcripcion y traduccion. El autor ha realizado un *full fine-tuning* de todos los parametros durante una epoca, con 125 pasos de optimizador AdamW, learning rate inicial de 0,00001 y tamano de batch efectivo de 4. Dado que Whisper no tiene token de idioma para `krl`, se emplea el prefijo `fi` como aproximacion durante el entrenamiento y la inferencia.

Los datos de entrenamiento son 500 pares audio-texto: 490 fragmentos del corpus FINKA (procedentes de Salmi, Suistamo y Suojarvi) y 10 fragmentos de VepKar. El autor refiere un total de 1.009 horas. En FINKA se usaron las pistas de los informantes extraidas de ficheros TextGrid; en VepKar se alineo voz y texto mediante MMS_FA. Se eliminaron turnos del entrevistador, solapamientos de voces y fragmentos sin transcripcion fiable. El conjunto de evaluacion (test FINKA) consta de 1.627 segmentos de habla de seis informantes, 2,58 horas, con separacion previa de hablantes y grabaciones relacionadas. No se menciona RLHF, DPO ni ningun otro post-entrenamiento.

## Capacidades

- Transcripcion de voz a texto en carelio para grabaciones de un unico hablante.
- Procesamiento de audio de hasta 30 segundos por inferencia en formato WAV mono a 16 kHz.
- Salida con prediccion autoregresiva estandar de Whisper (`num_beams=1`, `do_sample=False` en el ejemplo del autor).
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles (`endpoints_compatible`).
- Uso con `WhisperProcessor` y `WhisperForConditionalGeneration` de `transformers==4.55.4`.
- No se declaran capacidades de tool calling, agentes, vision, audio multilingue ni modos de razonamiento extendido.

## Casos de uso

- Documentacion linguistica de campo: transcribir entrevistas grabadas a informantes carelios y acelerar la anotacion manual, dado que el modelo ha sido entrenado especificamente con segmentos de habla aislada de informantes (no de entrevistadores).
- Preservacion de lenguas minoritarias: generar borradores de transcripcion de archivos FINKA y VepKar para su posterior revision humana y publicacion en repositorios abiertos.
- Investigacion en ASR de bajos recursos: servir como linea base reproducible para comparar estrategias de adaptacion (prefijo de idioma, fine-tuning parcial, modelos multilingues como MMS) sobre un idioma con escasez de datos.
- Archivado de audio historico: procesar colecciones de grabaciones de 16 kHz ya digitalizadas en bloques de 25-30 segundos y almacenar transcripciones preliminares con marcas de revision pendiente.
- Sistemas de busqueda sobre audio: indexar contenido hablado en carelio para permitir busqueda por texto en archivos etnograficos, aceptando el nivel de error actual como borrador.
- Prototipos educativos y comunitarios: ofrecer a hablantes y estudiantes una herramienta local (via `transformers` o exportacion a `llama.cpp`/ONNX, no verificada) para transcribir muestras cortas de habla propia con fines de aprendizaje.
- Evaluacion comparativa de errores: usar el modelo para identificar patrones sistematicos de sustitucion y omision de palabras en carelio y guiar la recoleccion de datos adicionales.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son WER y CER sobre el test FINKA (1.627 segmentos, seis informantes, 2,58 horas), calculados por suma de ediciones sobre todo el test; en CER se excluyen espacios.

| Modelo | WER | CER |
|---|---:|---:|
| Whisper small (base, sin ajustar) | 94,82 % | 46,82 % |
| MMS `krl` | 84,33 % | 25,36 % |
| Whisper small tras fine-tuning (este modelo) | 73,23 % | 23,64 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y los benchmarks estandar de texto no aplican a un modelo ASR de este tipo.

## Requisitos de hardware

- VRAM estimada en FP32: alrededor de 1 GB solo para pesos (241,7 M de parametros); en FP16/BF16 aproximadamente 0,5 GB, mas el *overhead* de activaciones y cache de atencion para audio de 30 s.
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; tambien en CPU (mas lento) y en Apple Silicon via MPS.
- GPUs de datacenter (A100, H100, L40S) sobredimensionadas para este tamano, utiles solo para procesar lotes grandes.
- Opciones de despliegue: `transformers` (verificado por el autor con `transformers==4.55.4`, `torch` y `soundfile`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan verificadas para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles numericamente; el ejemplo del autor usa `num_beams=1`, decodificacion greedy y `max_new_tokens=360`, lo que minimiza latencia frente a busqueda en haz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (test FINKA) | CER (test FINKA) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `IAShirokov/karelian-whisper-small` (este) | 241,7 M | 30 s audio | 73,23 % | 23,64 % | no disponible en Hub; condiciones pendientes para VepKar | Hugging Face (repo de 1,0 GB) |
| `openai/whisper-small` | 241,7 M | 30 s audio | 94,82 % | 46,82 % | Apache 2.0 | Hugging Face |
| MMS `krl` (Meta MMS, fine-tuned) | no disponible en la informacion | no disponible en la informacion | 84,33 % | 25,36 % | no disponible en la informacion | MMS de Meta |

El modelo propio supera a Whisper small base en 21,59 puntos de WER y 23,18 puntos de CER, y a MMS `krl` en 11,10 puntos de WER y 1,72 puntos de CER (en CER, mejora pequena).

## Limitaciones y advertencias

- Rendimiento ASR limitado: el WER de 73,23 % implica que la mayoria de las palabras presentan errores; el autor senala sustituciones frecuentes de palabras y omisiones de partes de frases.
- Dependencia de dominio: el resultado corresponde a tres localidades (Salmi, Suistamo, Suojarvi) y a habla de informantes ya segmentada; para entrevistas completas es necesario diarizar o separar hablantes.
- No apto para transcripcion automatica sin revision: el propio autor advierte que hay que comprobar las transcripciones manualmente.
- Sin token de idioma nativo: se usa el prefijo `fi` como aproximacion al carelio, lo que puede introducir sesgo hacia el finlandes.
- Entrenamiento muy pequeno: 500 pares audio-texto, una epoca y 125 pasos, lo que limita la generalizacion a otras voces, acentos, ruido y condiciones de grabacion distintas.
- Sesgos conocidos: no se documentan analisis de sesgo por sexo, edad o variante dialectal del carelio.
- Licencia ambigua: la licencia del modelo no figura en el Hub; el autor condiciona la publicacion de los pesos al acuerdo con los propietarios de los materiales VepKar, y los audios y transcripciones originales no se distribuyen con el modelo.
- Produccion: el estado de investigacion, el WER y las condiciones de licencia hacen que no sea adecuado como unico componente en un flujo de produccion sin supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAShirokov/karelian-whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de codigo, datos y reproduccion: https://github.com/shirokovv/karelian_whisper/tree/eea527980bce9b4c20bb622fa3584b8d943ada47
- Corpus FINKA (descripcion y condiciones): http://urn.fi/urn:nbn:fi:lb-2017121322
- Corpus VepKar: https://dictorpus.krc.karelia.ru/ y guia de citacion: https://dictorpus.krc.karelia.ru/en/page/how_to_cite
