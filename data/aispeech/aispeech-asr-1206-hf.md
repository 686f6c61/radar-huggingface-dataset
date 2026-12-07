# AISpeech/aispeech-ASR-1206-hf

## Resumen

aispeech-ASR-1206-hf es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por AISpeech, publicado en formato nativo de Transformers para la arquitectura Qwen3-ASR. Se trata de un ajuste fino en dos etapas sobre Musci-ASR-qwen-1019, que a su vez deriva de Qwen/Qwen3-ASR-1.7B-hf. El modelo tiene 2.038.052.480 parametros (2,04B reales, aunque el nombre upstream "1.7B" los subestima) y se distribuye en bfloat16 en un unico fichero safetensors de 4,08 GB.

El modelo resuelve la transcripcion de audio a texto en ingles con un rendimiento competitivo en el Open ASR Leaderboard, con un WER medio del 4,00% en los nueve conjuntos publicos y del 4,73% en los siete splits por defecto. Su relevancia actual radica en que combina ajuste fino supervisado con seleccion de datos mediante SURE-Tagger y aprendizaje por refuerzo GSPO con recompensas compuestas inspiradas en READ, una combinacion poco habitual en modelos ASR de este tamano.

La licencia Apache 2.0 y su integracion nativa en Transformers (sin necesidad de trust_remote_code ni del paquete qwen-asr) lo hacen directamente desplegable en pipelines de produccion. El contexto de audio no se especifica en la informacion disponible; la generacion esta limitada a max_new_tokens=512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer multimodal audio-texto, formato nativo Transformers) |
| Parametros totales | 2.038.052.480 (2,04B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se publica y decodifica en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico fichero de 4,08 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3-ASR, un transformer multimodal que procesa audio a 16 kHz mono y genera transcripciones mediante decodificacion autorregresiva. El checkpoint se entreno originalmente en el formato del paquete qwen-asr y se convirtio al formato nativo de Transformers con el script oficial convert_qwen3_asr_to_hf.py (commit 2e12b325d5c4532f3ec5b0ec54e1ff0b7e0db397), usando Transformers 5.26.0 y PyTorch 2.8.0+cu128. La conversion es sin perdida: los 707 tensores del fichero convertido coinciden bit a bit con el mapeo del checkpoint fuente. El checkpoint original usa tie_word_embeddings=True; antes de la carga estricta se restauro thinker.lm_head.weight como alias de thinker.model.embed_tokens.weight, sin inicializacion aleatoria de pesos.

El entrenamiento consta de dos etapas. La primera es un ajuste fino supervisado (SFT) sobre habla en ingles pseudo-etiquetada, curada mediante el framework de seleccion de datos SURE-Tagger (arxiv:2610.32198). La segunda etapa aplica aprendizaje por refuerzo GSPO con un diseno de recompensa compuesto que combina recompensas estandar relacionadas con WER con senales adicionales inspiradas en READ (arxiv:2606.04680). El adaptador LoRA resultante se fusiono en los pesos publicados. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Reconocimiento automatico del habla en ingles: transcripcion de audio a texto con WER competitivo en dominios diversos (conversacional, telefonico, reuniones, lectura).
- Procesamiento de audio de entrada: el processor convierte automaticamente cualquier fichero de audio a 16 kHz mono, por lo que acepta WAV estereo a 44,1 kHz sin preprocesado manual.
- Fijacion de idioma: la llamada apply_transcription_request(language="en") fija el idioma en lugar de dejar que el modelo lo identifique.
- Decodificacion configurable: generation_config.json establece num_beams=3 por defecto (beam search); se puede pasar num_beams=1 para decodificacion greedy mas rapida.
- Generacion con limite de max_new_tokens=512 por transcripcion.
- Integracion nativa en Transformers mediante Qwen3ASRForConditionalGeneration, sin trust_remote_code ni paquetes externos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo obtiene un 6,43% de WER en AMI-Cleaned, lo que lo hace adecuado para generar actas automaticas de reuniones con multiples hablantes y audio de sala.
- Subtitulado de contenido audiovisual: con 1,67% de WER en SPGISpeech y 1,75% en VoxPopuli, es apropiado para generar subtitulos de audio limpio de lectura y discursos parlamentarios.
- Transcripcion de llamadas de atencion al cliente: su 5,14% de WER en Earnings22 (audio financiero y telefonico) lo hace util para analitica de llamadas y control de calidad en centros de contacto.
- Indexacion y busqueda de archivos de audio: el throughput de 192,8 RTFx medio en A800 permite procesar grandes volumenes de audio en lote para construir indices de busqueda sobre transcripciones.
- Accesibilidad y dictado: transcripcion en tiempo casi real en GPU de consumo para aplicaciones de dictado o subtitulado en vivo, dado el bajo coste computacional de un modelo de 2,04B.
- Investigacion en ASR: punto de partida para ajustes finos en otros dominios o idiomas, gracias a la licencia Apache 2.0 y al formato nativo Transformers.
- Evaluacion comparativa de tecnicas de RL para ASR: el modelo sirve como referencia reproducible de la combinacion SFT + GSPO con recompensas compuestas.

## Benchmarks y rendimiento

Resultados autoevaluados con run_eval.py del Open ASR Leaderboard (commit 8a49f1c), en una NVIDIA A800-SXM4-80GB, bfloat16, atencion SDPA, max_new_tokens=512, beam search con num_beams=3, batch 64. No verificados por el leaderboard.

| Dataset | WER (%) | RTFx |
|---|---:|---:|
| AMI-Cleaned | 6,43 | 161,6 |
| Earnings22-Cleaned-AA-chunked | 5,14 | 124,3 |
| GigaSpeech-Cleaned | 6,65 | 172,5 |
| SPGISpeech | 1,67 | 210,2 |
| URGENT2024 | 8,29 | 188,7 |
| Voice Arena Monsoon en-IN | 3,15 | 155,6 |
| VoxPopuli-AA-Cleaned | 1,75 | 178,6 |
| Media de los 7 splits publicos por defecto | 4,73 | 192,8 |
| LibriSpeech test.clean | 0,91 | 189,3 |
| LibriSpeech test.other | 1,98 | 179,4 |
| Media de los 9 conjuntos publicos | 4,00 | 192,2 |

Las medias son medias aritmeticas simples de los WER por conjunto; el RTFx es agrupado (audio total entre tiempo total de decodificacion). Earnings22 se puntua por llamada (341 fragmentos que se fusionan en 6 llamadas). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,1 GB solo para pesos, mas memoria de activaciones y cache; en la practica cabe en GPUs con 8 GB o mas.
- GPU recomendadas: NVIDIA A800-SXM4-80GB (la usada en la evaluacion oficial); H100 y A100 para throughput maximo en produccion.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia en bfloat16.
- Opciones de despliegue: Transformers nativo (version 5.26.0 o superior con implementacion Qwen3-ASR), con soporte de atencion SDPA. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx de 124,3 a 210,2 segun conjunto en A800, con media agrupada de 192,8. El RTFx depende de la GPU, por lo que solo es comparable con mediciones en el mismo hardware. La decodificacion greedy (num_beams=1) es mas rapida que el beam search por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (9 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aispeech-ASR-1206-hf | 2,04B | no disponible | 4,00% (autoevaluado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B-hf | ~1,7B (nominal) | no disponible | no disponible | no disponible | Hugging Face |
| Musci-research/Musci-ASR-qwen-1019 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria no puede completarse con datos de rendimiento porque la informacion proporcionada no incluye resultados de benchmarks de los modelos base ni de terceros. El modelo se posiciona como un ajuste fino del linaje Qwen3-ASR, por lo que sus alternativas naturales son los modelos de esa familia.

## Limitaciones y advertencias

- Cobertura limitada al ingles: el unico idioma declarado es en; no se garantiza rendimiento en otros idiomas aunque el modelo base sea multilingue.
- Resultados no verificados: los numeros del Open ASR Leaderboard son autoevaluados por el autor y no han sido validados por el leaderboard.
- Sensibilidad al hardware en RTFx: las cifras de throughput solo son comparables con mediciones en la misma GPU.
- Riesgo de alucinacion en audio ruidoso o dominios no vistos: el WER sube a 8,29% en URGENT2024 (audio de emergencias) y 6,65% en GigaSpeech, lo que indica degradacion en condiciones acusticas adversas.
- Limite de generacion: max_new_tokens=512 por transcripcion puede truncar audios largos si no se segmentan previamente.
- Sin datos sobre sesgos: no se documentan evaluaciones de sesgo demografico, acento o dialecto en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del linaje upstream.
- Configuracion sin auto_map: config.json elimina la entrada auto_map del convertidor, por lo que trust_remote_code=True falla; es necesario usar la implementacion nativa de Transformers.
- Requiere Transformers 5.26.0 o superior; versiones anteriores no incluyen la implementacion nativa de Qwen3-ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AISpeech/aispeech-ASR-1206-hf
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-qwen-1019
- Version HF del modelo base: https://huggingface.co/Musci-research/Musci-ASR-qwen-1019-hf
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Open ASR Leaderboard: https://github.com/huggingface/open_asr_leaderboard
- Paper SURE-Tagger: https://arxiv.org/abs/2610.32198
- Paper READ: https://arxiv.org/abs/2606.04680
