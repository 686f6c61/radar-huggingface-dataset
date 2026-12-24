# Nampfiev1995/nemotron-stream06b-la0-muse-glimmer-1.5-30b-asr

## Resumen

El repositorio `Nampfiev1995/nemotron-stream06b-la0-muse-glimmer-1.5-30b-asr` contiene checkpoints piloto de un sistema de reconocimiento automático del habla (ASR) en streaming, formado por un encoder Nemotron 3.5 de 0,6B con lookahead 0 (totalmente causal) emparejado con el decoder externo Muse-Glimmer-1.5-30B. El autor es el usuario de Hugging Face Nampfiev1995, y el trabajo se apoya en el código `Tien-Nam-Lumi/Audio-LLMs` (rama `muse-nemotron-stream06b-la0`). El problema que aborda es la transcripción incremental con latencia mínima: el encoder procesa audio a 12,5 Hz con ventana causal estricta (`num_lookahead_tokens` 0) y el decoder de 30B genera el texto asistente condicionado por tokens suaves de prefijo y sufijo.

Es relevante ahora como evidencia temprana de la integración entre el encoder ASR de Nemotron 3.5 y el decoder Muse 1.5 mediante un proyector `latent_ctc` de 1024 a 6656 dimensiones. No es un modelo autónomo: el repositorio incluye únicamente componentes acústicos (encoder, proyector y 8+8 tokens suaves), carece de estado de optimizador y no sirve para reanudar el entrenamiento. Tampoco funciona con Muse 1.0, porque los embeddings de tokens de ambos decoders no están relacionados.

El tamaño del repositorio es de 5,0 GB y contiene dos checkpoints utilizables (`pilot200k-step-00500` y `pilot200k-step-00959`) más dos experimentos fallidos conservados como referencia (`proj18k-step-00500` y `proj18k-step-01000`), que no son aptos para transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Nemotron 3.5 ASR streaming 0.6B (causal, lookahead 0, salida 1024-D a 12.5 Hz) + proyector `latent_ctc` (Linear 1024 a 6656) + decoder externo congelado Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible con precision; el encoder es de 0,6B y el decoder externo de 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (limite de generacion observado: 128 tokens en la evaluacion) |
| Tipos de cuantizacion | Decoder convertido localmente a FP8 con bloques 128x128 y computo BF16; encoder entrenado con pesos FP32 bajo autocast BF16 |
| Idiomas soportados | No disponibles de forma explicita; los datos de entrenamiento son principalmente vietnamita e ingles (GigaSpeech, LSVSC, VLSP2020) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas. El encoder, derivado de `luvox-ai/nemotron-3.5-asr-streaming-0.6b-finetuned` (revision `e25edc30`), produce representaciones de 1024 dimensiones a 12,5 Hz con `num_lookahead_tokens` igual a 0, es decir, completamente causal. El proyector `latent_ctc` es una capa lineal de 1024 a 6656 con objetivo RMS de 1,0 y sin LoRA, que ademas almacena 8+8 tokens suaves de prefijo y sufijo inicializados con ruido gaussiano N(0, 0,02). El decoder es `meta-models/Muse-Glimmer-1.5-30B` (revision `4bc2b405`) congelado durante todo el entrenamiento y convertido a FP8 por bloques 128x128 con computo BF16; los ficheros FP8 no se incluyen en el repositorio y se recrean con `tools/quantize_fp8_block.py`.

El entrenamiento tuvo dos fases. Primero, un calentamiento CTC de 1.500 pasos sobre unidades nativas de Muse con blank 200002, con el encoder congelado y proyector nuevo; el mejor checkpoint fue el 1.578 con CER de validacion del 36,1%. Despues, una fase ASR de 959 pasos con el encoder descongelado, objetivo de entropia cruzada causal solo sobre el asistente (transcripcion) y tokens suaves en N(0, 0,02). Se uso AdamW con weight decay 0,01, recorte de gradiente 1,0, schedule coseno con 5% de warmup y tasas de aprendizaje de 1e-5 para el encoder (layer decay 0,95), 1e-4 para el proyector y 1e-3 para los tokens suaves. El lote fue de 3.072 tokens por microbatche y 18.432 por actualizacion, en una unica H100 con semilla 42. El plan de coseno preveia 1.100 pasos, pero los datos se agotaron en el 959.

Los datos de una epoca suman 189.103 muestras y 252,4 horas: GigaSpeech-S (99.370 muestras, 105,8 h), LSVSC train (36.183 muestras, 61,7 h) y VLSP2020 ViNAI 100h train (53.550 muestras, 84,8 h). Los clips duran entre 0,5 y 15 s, con minusculas, numeros escritos en palabras y sin puntuacion; se descartaron filas de GigaSpeech con digitos ASCII. No hubo aumento de datos lejano ni ruido, ni datos de comandos de hogar inteligente.

## Capacidades

- Reconocimiento automatico del habla en streaming con causalidad estricta (lookahead 0), adecuado para transcripcion en tiempo real.
- Generacion de transcripciones mediante el decoder externo Muse-Glimmer-1.5-30B condicionado por tokens suaves de prefijo y sufijo.
- Soporte de prompts con la plantilla: `<|begin_of_text|><|start|>user<|message|>[audio]<|eot|><|start|>assistant to=user<|message|>`.
- Entrenamiento y evaluacion sobre vietnamita e ingles (GigaSpeech, LSVSC y VLSP2020), aunque la model card no declara oficialmente los idiomas soportados.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni vision segun la informacion disponible.
- No se ha ejecutado VoiceBench ni pruebas de servicio; el entrenamiento multimodal de audio a texto se limita a la tarea ASR.
- No funciona con Muse 1.0: los embeddings de tokens de ambos decoders son independientes.

## Casos de uso

- Transcripcion en tiempo real de audio de baja latencia: el encoder causal sin lookahead permite alimentar audio por fragmentos y emitir texto incremental con 12,5 Hz de tasa de representacion, apropiado para subtitulacion en directo experimental.
- Investigacion sobre encoders ASR acoplados a LLM: el proyector `latent_ctc` y los tokens suaves sirven de base para estudiar la conexion entre un encoder de 0,6B y un decoder de 30B sin reentrenar el decoder.
- Prototipado de ASR en vietnamita e ingles: los datos de entrenamiento provienen de GigaSpeech, LSVSC y VLSP2020, por lo que es un punto de partida para experimentos en esos idiomas, con WER de 2,92% en LibriSpeech clean test y 8,65% en GigaSpeech XS con el paso 959.
- Evaluacion de tecnicas de cuantizacion: el pipeline incluye conversion FP8 por bloques 128x128 con computo BF16, replicable con `tools/quantize_fp8_block.py`, util para comparar precision y coste de memoria en inferencia.
- Reproduccion de entrenamiento ASR de dos fases: la receta CTC de calentamiento mas CE causal solo sobre asistente, con learning rates y schedule documentados, sirve como referencia metodologica para otros encoders.
- Auditoria de fallos de generacion: los checkpoints conservan un caso real de decodificacion desbocada (tres clips de PW733 que repiten una frase hasta el limite de 128 tokens), util para estudiar estabilidad de decodificacion en streaming.
- No se recomienda su uso en produccion ni en atencion al cliente sin validacion adicional, dado que no se han auditado solapamientos train/eval ni ejecutado benchmarks de servicio.

## Benchmarks y rendimiento

Evaluacion de validacion durante el entrenamiento, con tokens suaves activados. Decodificacion directa en entrenamiento, no un benchmark servido; los subconjuntos son datos de desarrollo.

| Subconjunto | Muestras | WER paso 500 | CER paso 500 | WER paso 959 | CER paso 959 |
|---|---:|---:|---:|---:|---:|
| PW733 (comandos de hogar inteligente) | 225 | 27,65% | 15,22% | 51,05% | 37,89% |
| GigaSpeech XS test | 74 | 9,11% | 4,57% | 8,65% | 4,29% |
| LibriSpeech clean test | 96 | 3,40% | 1,09% | 2,92% | 0,97% |
| LSVSC test | 99 | 5,33% | 2,79% | 5,09% | 2,60% |
| Media de los cuatro | 494 | 10,07% | 4,98% | 14,36% | 8,89% |

En PW733 con el paso 959, el aumento proviene de decodificacion desbocada: tres clips de una misma frase repiten "cái này" hasta el limite de 128 tokens y causan 378 de los 707 errores de palabra; sin esos tres clips el WER es del 24,17%. El paso 500 no presenta ese comportamiento. No se ejecutaron VoiceBench, pruebas personales VI/EN ni servicio; no se ha auditado el solapamiento train/eval. Las puntuaciones no son directamente comparables con el WER publicado del modelo Muse 1.0, que puede usar otro conjunto de clips.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 5,0 GB; el decoder de 30B en FP8 con bloques 128x128 es la mayor parte de la memoria, pero no se documentan cifras de inferencia.
- GPU recomendadas: el entrenamiento se realizo en 1x H100; no se indican GPU alternativas.
- Cabe en GPU de consumo: no disponible (la cuantizacion FP8 con bloques y un decoder de 30B sugieren requisitos altos, sin datos confirmados).
- Opciones de despliegue: el paquete no es un modelo autonómo; requiere `config.yaml` apuntando a un directorio local FP8 del decoder Muse-Glimmer-1.5-30B y `chat_template` relativo a la raiz del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el codigo base es `Tien-Nam-Lumi/Audio-LLMs` y el run de W&B fue offline (`46aa08595d38afe2`, no sincronizado).
- El registro de pesos se verifico con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este piloto (Nemotron 0.6B LA0 + Muse-Glimmer-1.5-30B) | Encoder 0,6B + decoder 30B externo | No disponible (limite de generacion de 128 tokens en evaluacion) | WER medio 10,07% (paso 500) y 14,36% (paso 959) en 494 clips de desarrollo | No disponible | Repositorio HF de 5,0 GB, componentes acusticos solamente |
| `luvox-ai/nemotron-3.5-asr-streaming-0.6b-finetuned` | Encoder 0,6B | No disponible | No disponible en la informacion | No disponible | HF; usado como encoder congelado en el calentamiento |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B | No disponible | No disponible en la informacion | No disponible | Externo, congelado como decoder |
| Run ASR de Muse 1.0 (paso 18916) | No disponible | No disponible | WER publicado no comparable (puede usar otro conjunto de clips) | No disponible | No disponible; sus pesos no se usan en estos checkpoints |

## Limitaciones y advertencias

- No es un modelo autonómo: solo incluye encoder, proyector y tokens suaves; el decoder Muse-Glimmer-1.5-30B es una dependencia externa que hay que convertir a FP8 localmente.
- No contiene estado de optimizador, por lo que no permite reanudar el entrenamiento.
- Incompatible con Muse 1.0 por embeddings de tokens independientes.
- Los ficheros de los hiperparametros `proj18k-step-00500` y `proj18k-step-01000` no son aptos para transcripcion; la perdida de entrenamiento solo bajo de 4,83 a aproximadamente 3,40 al paso 1000 frente a 0,33 en una ejecucion desde el proyector del paso 500.
- La puntuacion de PW733 empeora de 27,65% a 51,05% entre pasos por decodificacion desbocada con repeticiones hasta el limite de 128 tokens, un riesgo claro de bucles en produccion.
- Las licencias de los datasets (GigaSpeech-S, LSVSC, VLSP2020) no se revisaron para redistribucion ni uso comercial; la licencia del propio repositorio no esta disponible.
- No se ha auditado el solapamiento entre entrenamiento y evaluacion, y no se han ejecutado VoiceBench, pruebas VI/EN ni servicio.
- El entrenamiento no incluyo captura lejana, ruido ni comandos de hogar inteligente, por lo que el rendimiento en PW733 es debil incluso en el mejor paso.
- Los idiomas soportados no estan declarados oficialmente; inferir vietnamita e ingles depende de los conjuntos de datos.
- Riesgo de alucinacion propio de un decoder generativo de 30B no evaluado en tareas abiertas; las puntuaciones son de decodificacion directa en entrenamiento, no de un benchmark servido.
- El chunk de la ficha no indica el pipeline oficial (`no disponible`), y la ausencia de descargas y likes complica verificar el uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nampfiev1995/nemotron-stream06b-la0-muse-glimmer-1.5-30b-asr
- Repositorio de codigo (rama `muse-nemotron-stream06b-la0`): Tien-Nam-Lumi/Audio-LLMs, commit base `96883d8` (sin URL directa en la informacion)
- Encoder de origen: `luvox-ai/nemotron-3.5-asr-streaming-0.6b-finetuned` (revision `e25edc30b487a046a5b2d8ecc3e52d4bda7e25bc`)
- Decoder: `meta-models/Muse-Glimmer-1.5-30B` (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- Datasets: `giangndm/gigaspeech-opus` (revision `502509611fffec59434246c11fdaed1532422c3d`), `doof-ferb/LSVSC` (revision `269de0604fd94765648cbfcaed4341ef65a31e50`), `doof-ferb/vlsp2020_vinai_100h` (revision `7d58a85358da9f5208426e8beb843cb2dfa40178`)
- Run de W&B offline: `46aa08595d38afe2` (no sincronizado)
- No se indican URLs de papers, blogs ni demos en la informacion disponible.
